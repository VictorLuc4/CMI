"""Étape 4 — exactitude de l'instrumentation et des interventions de chemin (tâche 4.1).

Pour chaque paire des deux jeux :
1. la boucle recopiée redonne l'API au bit près ;
2. rejouer les sorties enregistrées de tous les composants redonne la métrique ;
3. une intervention de chemin par la valeur courante redonne la métrique, pour un composant,
   une tête, l'entrée et la décision ;
4. l'arête directe de chaque rôle d'entrée vers la décision, tous les composants figés, redonne
   la métrique : le scorer ne lit que les marqueurs ;
5. remplacer les 216 unités d'un coup redonne la métrique de l'autre entrée.

Écrit `outputs/verify_report.json`. Code de sortie 0 si tous les critères sont tenus.

Lancement, depuis la racine : `uv run step_4/verify.py`.
"""

# json : écriture du rapport. sys : code de sortie. time : durées.
import json
import sys
import time

# Path : dossier de sortie.
from pathlib import Path

# torch : passes sans gradient, pour rester sur le même chemin de calcul que l'enregistrement.
import torch

# Les jeux, l'instrumentation, les interventions recopiées et les chemins de l'étape.
import instrument
import interventions as iv
import paths
from cases import SELECTION, TEST
import hypotheses as hy

# Dossier de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"


@torch.no_grad()
def replay(model, prep: dict, side: str) -> float:
    """Métrique obtenue en réinjectant, une par une, les sorties de composants enregistrées pour `side`.

    L'embedding est celui de `side` (on calcule sur cette entrée) et chaque composant rend exactement
    la valeur qu'il avait écrite. L'addition se refait dans le même ordre : la métrique doit être
    identique au bit près à celle de la passe enregistrée.
    """
    # Points de sortie des composants : mixer et MLP du tronc, attention et MLP de la tête.
    points = {c["point"] for c in instrument.components(model)}
    values = prep["values"][side]

    def at(name, value):
        if name in points:
            # Clone : la suite du calcul ne doit pas modifier la valeur gardée en mémoire.
            return values[name].clone()
        return value

    return instrument.forward(model, *prep["encoded"][side], at=at)["metric"].item()


def identity_edges(bundle: dict) -> list[tuple[str, str]]:
    """Quatre arêtes qui exercent chaque sorte de nœud, choisies sur la structure du modèle.

    Le premier et le deuxième composant, la première tête et le composant qui la suit, l'entrée
    et la décision. Le rôle est « modifiés » : toute paire en a, et le contrôle vaut aussi quand
    la valeur source est la valeur courante, quelles que soient les positions.
    """
    components = bundle["components"]
    first, second = components[0]["name"], components[1]["name"]
    role = "modifiés"
    edges = [
        (f"{first}@{role}", f"{second}@{role}"),
        (f"entrée@{role}", f"{first}@{role}"),
        (f"{first}@{role}", "décision"),
    ]
    # La première tête du tronc, puis le composant juste après son attention (le MLP de la couche).
    head = bundle["heads"][0]
    nxt = next(c for c in components if c["order"] == head["order"] + 1)
    edges.append((f"{head['name']}@{role}", f"{nxt['name']}@{role}"))
    return edges


def check_pair(model, pair: dict) -> dict:
    """Tous les contrôles d'une paire. Les échecs gardent la valeur obtenue et la valeur attendue."""
    prep = iv.prepare(model, pair)
    bundle = paths.bind(model, prep)
    metric = prep["metric"]

    # 1. Boucle recopiée contre l'API, sans hook et avec des hooks qui ne font que lire.
    api_exact = {}
    for side in ("a", "b"):
        api = instrument.api_probabilities(model, pair[side]["state"], iv.question_of(pair[side]))
        with torch.no_grad():
            plain = instrument.forward(model, *prep["encoded"][side])
            read = instrument.forward(model, *prep["encoded"][side], at=instrument.keep)
        api_exact[side] = api == plain["probs"] == read["probs"] and plain["metric"].item() == metric[side]

    # 2. Rejeu des sorties enregistrées.
    replay_exact = {side: replay(model, prep, side) == metric[side] for side in ("a", "b")}

    # 3. Chemin par la valeur courante : la source est la base elle-même, la passe est forcée.
    identity_failures = []
    for sender, receiver in identity_edges(bundle):
        for side in ("a", "b"):
            got = paths.path_run(model, prep, bundle, side, side, sender, receiver)
            if got != metric[side]:
                identity_failures.append({"edge": paths.edge_key(sender, receiver), "base": side,
                                          "got": got, "expected": metric[side]})

    # 4. Entrée vers la décision, valeur de l'autre entrée, tous les composants figés.
    direct_failures = []
    for base, source in (("a", "b"), ("b", "a")):
        for role in iv.ROLES:
            sender = f"entrée@{role}"
            got = paths.path_run(model, prep, bundle, base, source, sender, "décision")
            if got != metric[base]:
                direct_failures.append({"edge": paths.edge_key(sender, "décision"), "base": base,
                                        "got": got, "expected": metric[base]})

    # 5. Les 216 unités remplacées ensemble : on doit retrouver la métrique de l'autre entrée.
    units = iv.universe(model, prep)
    spec = iv.set_spec(units, list(units))
    universe_exact = {
        "b←a": iv.run(model, prep["encoded"]["b"], iv.masks_of(prep["values"]["b"], spec), prep["values"]["a"]) == metric["a"],
        "a←b": iv.run(model, prep["encoded"]["a"], iv.masks_of(prep["values"]["a"], spec), prep["values"]["b"]) == metric["b"],
    }

    return {
        "id": pair["id"], "format": pair["format"], "changes": pair["changes"],
        "length": len(prep["roles"]), "changed": prep["alignment"]["changed"],
        "metric_a": metric["a"], "metric_b": metric["b"], "delta": prep["delta"], "flip": prep["flip"],
        "analysable": abs(prep["delta"]) >= hy.MIN_ABS_DELTA,
        "api_exact": api_exact, "replay_exact": replay_exact,
        "identity_failures": identity_failures, "direct_failures": direct_failures,
        "universe_exact": universe_exact,
    }


def main() -> int:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    results = {}
    for set_name, pairs in (("selection", SELECTION), ("test", TEST)):
        results[set_name] = []
        for pair in pairs:
            start = time.perf_counter()
            row = check_pair(model, pair)
            results[set_name].append(row)
            ok = (all(row["api_exact"].values()) and all(row["replay_exact"].values())
                  and not row["identity_failures"] and not row["direct_failures"]
                  and all(row["universe_exact"].values()))
            print(f"  {set_name:9s} {pair['id']:13s} m(a) = {row['metric_a']:+7.3f}  "
                  f"m(b) = {row['metric_b']:+7.3f}  exact : {'oui' if ok else 'NON'}  "
                  f"({time.perf_counter() - start:.0f} s)", flush=True)

    everything = results["selection"] + results["test"]
    test = results["test"]
    criteria = {
        "toutes les paires sont analysables (|Δm| ≥ 0,01)": all(r["analysable"] for r in everything),
        "boucle recopiée = API au bit près": all(all(r["api_exact"].values()) for r in everything),
        "rejeu des sorties de composants exact au bit près": all(all(r["replay_exact"].values()) for r in everything),
        "intervention de chemin par la valeur courante exacte au bit près":
            all(not r["identity_failures"] for r in everything),
        "arête directe de chaque rôle d'entrée vers la décision exacte au bit près":
            all(not r["direct_failures"] for r in everything),
        "remplacement des 216 unités exact au bit près, dans les deux directions":
            all(all(r["universe_exact"].values()) for r in everything),
        "le jeu de test a au moins une paire JSON et une paire dont seule la question change":
            any(r["format"] == "json" for r in test) and any(r["changes"] == "question" for r in test),
    }
    report = {"environment": env, "pairs": results, "criteria": criteria,
              "duration_s": time.perf_counter() - begin}
    (OUTPUT / "verify_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\nSélection : {len(results['selection'])} ; test : {len(test)}")
    for name, ok in criteria.items():
        print(f"[{'OK' if ok else 'ÉCHEC'}] {name}")
    print(f"Durée : {report['duration_s']:.0f} s. Rapport : {OUTPUT / 'verify_report.json'}")
    return 0 if all(criteria.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
