"""Étape 4 — nœuds, arêtes et intervention de chemin (doc/PLAN.md, étape 4).

Une arête va d'un nœud S à un nœud R situé plus tard dans le calcul. L'intervention de chemin
calcule sur une entrée de base et :
- donne à S la valeur qu'il a sur l'autre entrée, à ses seules positions ;
- fige à leur valeur de base tous les composants situés avant R, sauf S, pour que la modification
  n'emprunte pas un autre chemin ;
- laisse R se recalculer, puis laisse libre toute la suite du calcul.

Si R est la décision, tout est figé après S : l'arête mesure l'effet direct de l'écriture de S
sur les marqueurs. Le débruitage D prend b pour base et a pour source ; le bruitage N fait l'inverse.
"""

# torch : sélection exacte par masque, et comparaison des bits.
import torch

# L'instrumentation recopiée, les interventions de l'étape (rôles, raccourci) et les données fixées.
import hypotheses as hy
import instrument
import interventions as iv

# Séparateur des noms d'arêtes dans les fichiers de sortie. Il n'apparaît pas dans un nom de nœud.
ARROW = " -> "

# Rang d'ordre de la décision : après tous les composants.
DECISION_ORDER = 10**9


def structure(model) -> dict:
    """Composants dans l'ordre du calcul, et têtes des attentions du tronc.

    L'ordre est celui de `instrument.components` : dans chaque couche, le mixer puis le MLP.
    Une tête a le même ordre que son attention : elle n'est ni avant ni après les autres têtes
    de la même couche, donc aucune arête ne les relie entre elles.
    """
    # Composants écrivains, avec le point où ils écrivent et leur rang.
    components = [{"name": c["name"], "point": c["point"], "order": i}
                  for i, c in enumerate(instrument.components(model))]
    # Le même, retrouvable par le nom du point de sortie.
    by_point = {c["point"]: c for c in components}
    heads = []
    for h in instrument.heads(model):
        # "trunk.10.attn.h6" -> parent "trunk.10.attn", index 6.
        parent, index = h["name"].rsplit(".h", 1)
        parent_order = next(c["order"] for c in components if c["name"] == parent)
        heads.append({"name": h["name"], "parent": parent, "index": int(index), "point": h["point"],
                      "columns": h["columns"], "order": parent_order})
    return {"components": components, "by_point": by_point, "heads": heads,
            "z_points": {h["point"] for h in heads}}


def bind(model, prep: dict) -> dict:
    """Les nœuds d'une paire : mêmes noms pour toutes les paires, positions calculées sur celle-ci."""
    built = structure(model)
    nodes = {}
    for role in iv.ROLES:
        # L'entrée : l'embedding aux positions du rôle. Pour le rôle « modifiés », ce sont les
        # tokens qui diffèrent entre les deux entrées.
        nodes[f"entrée@{role}"] = {"kind": "input", "order": -1, "point": "trunk.0.resid_pre",
                                   "positions": prep["positions"][role]}
    for c in built["components"]:
        for role in iv.ROLES:
            nodes[f"{c['name']}@{role}"] = {"kind": "component", "order": c["order"], "point": c["point"],
                                            "name": c["name"], "positions": prep["positions"][role]}
    for h in built["heads"]:
        for role in iv.ROLES:
            nodes[f"{h['name']}@{role}"] = {"kind": "head", "order": h["order"], "point": h["point"],
                                            "name": h["name"], "parent": h["parent"], "columns": h["columns"],
                                            "positions": prep["positions"][role]}
    # La décision n'écrit rien : c'est le point d'arrivée, lu aux marqueurs.
    nodes["décision"] = {"kind": "decision", "order": DECISION_ORDER}
    return {"nodes": nodes, "by_point": built["by_point"], "z_points": built["z_points"],
            "components": built["components"], "heads": built["heads"]}


def node_orders(model) -> dict:
    """Rang de chaque nom de nœud. Il ne dépend pas de la paire : seulement de la structure."""
    # Une paire factice suffit pour les noms ; les positions n'entrent pas dans l'ordre.
    # On ne charge pas de paire : on reprend la construction de `bind` sans positions.
    built = structure(model)
    orders = {f"entrée@{role}": -1 for role in iv.ROLES}
    orders["décision"] = DECISION_ORDER
    for c in built["components"]:
        for role in iv.ROLES:
            orders[f"{c['name']}@{role}"] = c["order"]
    for h in built["heads"]:
        for role in iv.ROLES:
            orders[f"{h['name']}@{role}"] = h["order"]
    return orders


def edge_key(sender: str, receiver: str) -> str:
    """Nom d'une arête, tel qu'il est écrit dans les fichiers."""
    return f"{sender}{ARROW}{receiver}"


def mask_for(node: dict, reference: torch.Tensor) -> torch.Tensor:
    """Masque (L, D) vrai aux positions du nœud, et dans son bloc de colonnes s'il s'agit d'une tête."""
    # reference : la valeur du point, (1, L, D). Le masque n'a pas la dimension de lot.
    mask = torch.zeros(reference.shape[1:], dtype=torch.bool, device=reference.device)
    positions = node.get("positions") or []
    if positions:
        # Une tête n'occupe qu'un bloc de colonnes ; un composant entier les occupe toutes.
        start, end = node.get("columns", (0, reference.shape[-1]))
        mask[list(positions), start:end] = True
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
    start, end = node.get("columns", (0, prep["values"][base][point].shape[-1]))
    # Les deux tranches, rendues contiguës pour comparer leurs bits (0.0 et -0.0 sont distincts).
    got = prep["values"][source_side][point][0, positions, start:end].contiguous()
    ref = prep["values"][base][point][0, positions, start:end].contiguous()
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
    # Le composant émetteur, s'il est entier (pas une tête, pas l'entrée).
    sender_component = sender["name"] if sender["kind"] == "component" else None
    receiver_component = receiver["name"] if receiver["kind"] == "component" else None
    # L'attention dont on mélange z, quand l'émetteur ou le récepteur est une tête.
    sender_parent = sender.get("parent")
    receiver_parent = receiver.get("parent")

    def at(name, value):
        # z d'une attention du tronc : on ne remplace que le bloc de la tête concernée.
        if name in bundle["z_points"]:
            if sender["kind"] == "head" and name == sender["point"]:
                return paste(base_values[name], source_values[name], sender_mask)
            if receiver["kind"] == "head" and name == receiver["point"]:
                # La tête réceptrice se recalcule ; les autres têtes restent à la base.
                return paste(base_values[name], value, receiver_mask)
            return value
        # Embedding : seul l'émetteur « entrée » le modifie, à ses positions.
        if name == "trunk.0.resid_pre" and sender["kind"] == "input":
            return paste(value, source_values[name], sender_mask)
        comp = bundle["by_point"].get(name)
        if comp is None:
            # Les autres points (flux résiduel, marqueurs) passent : on ne les remplace pas.
            return value
        # Le récepteur entier garde son calcul à ses positions, et la base ailleurs.
        if comp["name"] == receiver_component:
            return paste(base_values[name], value, receiver_mask)
        # L'émetteur entier reçoit la source à ses positions.
        if comp["name"] == sender_component:
            return paste(base_values[name], source_values[name], sender_mask)
        # Tête émettrice ou réceptrice : la projection de sortie vient du z déjà mélangé.
        if comp["name"] in (sender_parent, receiver_parent):
            return value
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


def _prediction_pairs(model, predictions: list) -> list[tuple[str, str]]:
    """Arêtes nommées par les prédictions. Elles sont mesurées même si la règle ne les contient pas."""
    # Têtes regroupées par attention, dans l'ordre du modèle (pas une liste écrite à la main).
    by_parent = {}
    for h in instrument.heads(model):
        parent = h["name"].rsplit(".h", 1)[0]
        by_parent.setdefault(parent, []).append(h["name"])
    pairs = []
    for pred in predictions:
        if pred["kind"] == "greater_edge":
            pairs.append(tuple(pred["edge"]))
            pairs.append(tuple(pred["than"]))
        elif pred["kind"] == "top_sender":
            pairs.append((pred["sender"], pred["receiver"]))
        elif pred["kind"] == "top_head":
            if pred["component"] not in by_parent:
                raise KeyError(f"{pred['component']} n'a pas de têtes dans ce modèle")
            for hname in by_parent[pred["component"]]:
                pairs.append((f"{hname}@{pred['role']}", pred["receiver"]))
        elif pred["kind"] == "smaller_circuit":
            continue
        else:
            raise ValueError(f"type de prédiction inconnu : {pred['kind']}")
    return pairs


def planned_edges(model, circuit: list[str], predictions: list | None = None) -> list[tuple[str, str]]:
    """La liste d'arêtes fixée par le plan, une fois le circuit connu.

    L'ordre de la liste est stable. Une arête à rebours est une erreur de la règle, pas un cas
    à ignorer.
    """
    predictions = hy.PREDICTIONS if predictions is None else predictions
    orders = node_orders(model)
    # Têtes de chaque attention nommée dans HEAD_COMPONENTS.
    by_parent = {}
    for h in instrument.heads(model):
        parent = h["name"].rsplit(".h", 1)[0]
        by_parent.setdefault(parent, []).append(h["name"])
    for parent in hy.HEAD_COMPONENTS:
        if parent not in by_parent:
            raise KeyError(f"{parent} n'a pas de têtes : HEAD_COMPONENTS est incohérent avec le modèle")
    chosen = list(circuit)
    chosen_set = set(chosen)
    outside = [u for u in hy.H3 if u not in chosen_set]
    edges = []

    def add(sender: str, receiver: str) -> None:
        if sender not in orders or receiver not in orders:
            raise KeyError(f"nœud inconnu dans l'arête {sender} -> {receiver}")
        if orders[sender] >= orders[receiver]:
            raise ValueError(f"arête à rebours, refusée : {sender} -> {receiver}")
        edges.append((sender, receiver))

    # 1. L'entrée, à chaque rôle, vers chaque unité du circuit et vers la décision.
    for role in iv.ROLES:
        sender = f"entrée@{role}"
        for unit in chosen:
            add(sender, unit)
        add(sender, "décision")
    # 2. Entre les unités du circuit, dans le sens du calcul.
    for sender in chosen:
        for receiver in chosen:
            if orders[sender] < orders[receiver]:
                add(sender, receiver)
    # 3. Chaque unité du circuit vers la décision (effet direct).
    for unit in chosen:
        add(unit, "décision")
    # 4. Les unités de H3 laissées hors du circuit : vers les unités du circuit situées plus tard,
    # et vers la décision. Elles disent si ce que la règle a écarté porte encore un chemin.
    for sender in outside:
        for receiver in chosen:
            if orders[sender] < orders[receiver]:
                add(sender, receiver)
        add(sender, "décision")
    # 5. Les arêtes des prédictions, si elles n'y sont pas déjà.
    for sender, receiver in _prediction_pairs(model, predictions):
        add(sender, receiver)
    # 6. Pour chaque arête dont l'émetteur est une attention de HEAD_COMPONENTS, une arête par tête.
    # On part d'une copie : ajouter pendant le parcours mélangerait les têtes entre elles.
    head_edges = []
    for sender, receiver in list(edges):
        component, _, role = sender.rpartition("@")
        if component in hy.HEAD_COMPONENTS:
            for hname in by_parent[component]:
                head_edges.append((f"{hname}@{role}", receiver))
    for sender, receiver in head_edges:
        add(sender, receiver)
    # Chaque arête une seule fois, dans l'ordre de première rencontre.
    seen = set()
    unique = []
    for edge in edges:
        if edge not in seen:
            seen.add(edge)
            unique.append(edge)
    return unique
