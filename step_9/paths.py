"""Étape 9 — nœuds, arêtes et intervention de chemin, recopiés de l'étape 4 sans les têtes.

Une arête va d'un nœud S à un nœud R situé plus tard dans le calcul. L'intervention de chemin
calcule sur une entrée de base et :
- donne à S la valeur qu'il a sur l'autre entrée, à ses seules positions ;
- fige à leur valeur de base tous les composants situés avant R, sauf S, pour que la modification
  n'emprunte pas un autre chemin ;
- laisse R se recalculer, puis laisse libre toute la suite du calcul.

Si R est la décision, tout est figé après S : l'arête mesure l'effet direct de l'écriture de S
sur les marqueurs. Le débruitage D prend b (x', phrase masquée) pour base et a (x) pour source ;
le bruitage N fait l'inverse.

Changements par rapport à l'étape 4 : les têtes d'attention prises une à une sont hors périmètre
(aucune arête de tête n'était stable à l'étape 4), et la liste des arêtes suit la règle de
l'étape 9 (`circuit_edges`).
"""

# torch : sélection exacte par masque.
import torch

# L'instrumentation recopiée et les interventions de l'étape (rôles, comparaison des bits).
import instrument
import interventions as iv

# Séparateur des noms d'arêtes dans les fichiers de sortie. Il n'apparaît pas dans un nom de nœud.
ARROW = " -> "

# Rang d'ordre de la décision : après tous les composants.
DECISION_ORDER = 10**9

# Nom du nœud d'entrée qui porte la phrase citée.
SOURCE = "entrée@citée"


def bind(model, prep: dict) -> dict:
    """Les nœuds d'une paire : mêmes noms pour toutes les décisions, positions calculées sur celle-ci.

    L'ordre d'un composant est son rang dans `instrument.components` : dans chaque couche, le mixer
    puis le MLP. Les unités d'un même composant à des rôles différents ont le même ordre : aucune
    arête ne les relie entre elles.
    """
    components = [{"name": c["name"], "point": c["point"], "order": i}
                  for i, c in enumerate(instrument.components(model))]
    nodes = {}
    for role in iv.ROLES:
        # L'entrée : l'embedding aux positions du rôle.
        nodes[f"entrée@{role}"] = {"kind": "input", "order": -1, "point": "trunk.0.resid_pre",
                                   "positions": prep["positions"][role]}
    for c in components:
        for role in iv.ROLES:
            nodes[f"{c['name']}@{role}"] = {"kind": "component", "order": c["order"], "point": c["point"],
                                            "name": c["name"], "positions": prep["positions"][role]}
    # La décision n'écrit rien : c'est le point d'arrivée, lu aux marqueurs.
    nodes["décision"] = {"kind": "decision", "order": DECISION_ORDER}
    return {"nodes": nodes, "by_point": {c["point"]: c for c in components}, "components": components}


def edge_key(sender: str, receiver: str) -> str:
    """Nom d'une arête, tel qu'il est écrit dans les fichiers."""
    return f"{sender}{ARROW}{receiver}"


def mask_for(node: dict, reference: torch.Tensor) -> torch.Tensor:
    """Masque (L, D) vrai aux positions du nœud."""
    # reference : la valeur du point, (1, L, D). Le masque n'a pas la dimension de lot.
    mask = torch.zeros(reference.shape[1:], dtype=torch.bool, device=reference.device)
    positions = node.get("positions") or []
    if positions:
        mask[list(positions), :] = True
    return mask


def paste(base: torch.Tensor, source: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
    """Sélection exacte : la source là où le masque est vrai, la base sinon. Aucun calcul."""
    return torch.where(mask, source, base)


def sender_noop(prep: dict, node: dict, base: str, source_side: str) -> bool:
    """La valeur source de S est-elle identique au bit près à sa valeur de base ?

    Si oui, l'intervention ne change rien : l'effet vaut exactement 0 et l'on peut ne pas refaire
    la passe. Un rôle sans position ne remplace rien.
    """
    positions = node.get("positions") or []
    if not positions:
        return True
    point = node["point"]
    # Les deux tranches, rendues contiguës pour comparer leurs bits (0.0 et -0.0 sont distincts).
    got = prep["values"][source_side][point][0, positions].contiguous()
    ref = prep["values"][base][point][0, positions].contiguous()
    return iv.same_bits(got, ref)


@torch.no_grad()
def path_run(model, prep: dict, bundle: dict, base: str, source_side: str, sender_name: str, receiver_name: str) -> float:
    """Métrique de l'intervention de chemin. La passe est toujours faite, même si rien ne change.

    `verify.py` s'en sert pour l'identité : le raccourci de `path_metric` ne doit pas la court-circuiter.
    """
    nodes = bundle["nodes"]
    sender, receiver = nodes[sender_name], nodes[receiver_name]
    if sender["order"] >= receiver["order"]:
        raise ValueError(f"arête à rebours, refusée : {sender_name} -> {receiver_name}")
    base_values = prep["values"][base]
    source_values = prep["values"][source_side]
    # Masques calculés une fois : la forme des tenseurs est connue par les valeurs enregistrées.
    sender_mask = None if sender["kind"] == "decision" else mask_for(sender, base_values[sender["point"]])
    receiver_mask = (mask_for(receiver, base_values[receiver["point"]])
                     if receiver["kind"] not in ("decision", "input") else None)
    # Le composant émetteur et le composant récepteur, s'ils sont des composants.
    sender_component = sender["name"] if sender["kind"] == "component" else None
    receiver_component = receiver["name"] if receiver["kind"] == "component" else None

    def at(name, value):
        # Embedding : seul l'émetteur « entrée » le modifie, à ses positions.
        if name == "trunk.0.resid_pre" and sender["kind"] == "input":
            return paste(value, source_values[name], sender_mask)
        comp = bundle["by_point"].get(name)
        if comp is None:
            # Les autres points (flux résiduel, marqueurs, z des attentions) passent : on ne les remplace pas.
            return value
        # Le récepteur garde son calcul à ses positions, et la base ailleurs.
        if comp["name"] == receiver_component:
            return paste(base_values[name], value, receiver_mask)
        # L'émetteur reçoit la source à ses positions, et la base ailleurs.
        if comp["name"] == sender_component:
            return paste(base_values[name], source_values[name], sender_mask)
        # Avant le récepteur, ou partout si le récepteur est la décision : on fige à la base.
        # Le clone protège la valeur enregistrée : la suite du calcul ne doit pas l'écraser.
        if receiver["kind"] == "decision" or comp["order"] < receiver["order"]:
            return base_values[name].clone()
        # Après le récepteur : la suite du calcul réagit à ce que R vient d'écrire.
        return value

    return instrument.forward(model, *prep["encoded"][base], at=at)["metric"].item()


def path_metric(model, prep: dict, bundle: dict, base: str, source_side: str, sender_name: str, receiver_name: str) -> tuple[float, bool]:
    """Métrique de l'arête, et un booléen vrai si le raccourci exact a évité la passe."""
    sender = bundle["nodes"][sender_name]
    if sender_noop(prep, sender, base, source_side):
        return prep["metric"][base], True
    return path_run(model, prep, bundle, base, source_side, sender_name, receiver_name), False


def path_effect(model, prep: dict, bundle: dict, sender_name: str, receiver_name: str) -> dict:
    """D et N de l'arête, en part de Δm.

    D : base b, source a. Part de Δm restaurée quand seul ce chemin porte la valeur de a.
    N : base a, source b. Part de Δm perdue quand ce chemin reçoit la valeur de b.
    """
    m_d, skip_d = path_metric(model, prep, bundle, "b", "a", sender_name, receiver_name)
    m_n, skip_n = path_metric(model, prep, bundle, "a", "b", sender_name, receiver_name)
    delta = prep["delta"]
    return {"D": (m_d - prep["metric"]["b"]) / delta,
            "N": (prep["metric"]["a"] - m_n) / delta,
            "skipped": int(skip_d) + int(skip_n)}


def circuit_edges(bundle: dict, circuit: list[str]) -> list[tuple[str, str]]:
    """Les arêtes mesurées pour un circuit, selon la règle de l'étape 9, dans un ordre stable.

    1. de l'entrée à la phrase citée vers chaque unité du circuit (qui lit la phrase) ;
    2. entre unités du circuit, dans le sens du calcul ;
    3. de chaque unité du circuit vers la décision (son écriture directe).
    """
    nodes = bundle["nodes"]
    edges = [(SOURCE, unit) for unit in circuit]
    edges += [(s, r) for s in circuit for r in circuit if nodes[s]["order"] < nodes[r]["order"]]
    edges += [(unit, "décision") for unit in circuit]
    return edges
