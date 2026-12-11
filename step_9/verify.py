"""Étape 9, tâche 9.1 — exactitude de la paire générée et des interventions, au bit près.

Pour chaque décision de l'étape 8 qui a une phrase citée (33 sur 36) :
1. la boucle recopiée redonne l'API au bit près sur x, sans hook et avec des hooks de lecture ;
   sur x' (une séquence de jetons, que l'API ne peut pas recevoir), lire ne change rien ;
2. le score de x, le poids par masquage de la phrase citée et ses positions, recalculés ici, sont
   ceux de l'étape 8 ;
3. rejouer les sorties enregistrées de tous les composants redonne le score, sur x et sur x' ;
4. une intervention de chemin par la valeur courante redonne le score ;
5. l'arête directe de chaque rôle d'entrée vers la décision, tous les composants figés, redonne
   le score : le scorer ne lit que les marqueurs ;
6. remplacer les 216 unités d'un coup redonne le score de l'autre entrée, dans les deux sens.

Écrit `outputs/verify.json`. Code de sortie 0 si tous les contrôles passent.
Lancement, depuis la racine : `uv run step_9/verify.py`.
"""

# json : écriture du rapport. sys : code de sortie. time : durées.
import json
import sys
import time

# Path : dossier de sortie.
from pathlib import Path

# torch : passes sans gradient.
import torch

# Seuils, découpage, instrumentation, interventions, chemins et décisions de l'étape 8.
import claims
import elements as el
import instrument
import interventions as iv
import paths
import source

# Dossier de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"


@torch.no_grad()
def replay(model, prep: dict, side: str) -> float:
    """Score obtenu en réinjectant, une par une, les sorties de composants enregistrées pour `side`.

    L'embedding est celui de `side` et chaque composant rend exactement la valeur qu'il avait
    écrite. L'addition se refait dans le même ordre : le score doit être identique au bit près.
    """
    points = {c["point"] for c in instrument.components(model)}
    values = prep["values"][side]

    def at(name, value):
        if name in points:
            # Clone : la suite du calcul ne doit pas modifier la valeur gardée en mémoire.
            return values[name].clone()
        return value

    return instrument.forward(model, *prep["encoded"][side], at=at)["metric"].item()


def identity_edges(bundle: dict) -> list[tuple[str, str]]:
    """Trois arêtes qui exercent chaque sorte de nœud, choisies sur la structure du modèle.

    Le premier et le deuxième composant, l'entrée et la décision, au rôle `citée` : toute paire
    générée en a, et le contrôle vaut quelles que soient les positions.
    """
    first, second = bundle["components"][0]["name"], bundle["components"][1]["name"]
    return [(f"{first}@citée", f"{second}@citée"),
            (paths.SOURCE, f"{first}@citée"),
            (f"{first}@citée", "décision")]


def check(model, d: dict) -> dict:
    """Tous les contrôles d'une décision. Les échecs gardent la valeur obtenue et la valeur attendue."""
    # Positions de la phrase citée, recalculées par la règle de découpage recopiée.
    ids, markers, q = instrument.encode(model, d["state"], iv.question_of(d["question"]))
    found = el.sentences(model, instrument.annotate(model, ids, markers, q))
    sentence = found[d["cited"]["index"]]
    entry = {"state": d["state"], "question": d["question"], "positions": sentence["positions"]}
    prep = iv.prepare(model, entry)
    bundle = paths.bind(model, prep)
    metric = prep["metric"]

    # 1. Boucle recopiée contre l'API sur x ; lecture neutre sur x et sur x'.
    api = instrument.api_probabilities(model, d["state"], iv.question_of(d["question"]))
    with torch.no_grad():
        plain = {s: instrument.forward(model, *prep["encoded"][s]) for s in ("a", "b")}
        read = {s: instrument.forward(model, *prep["encoded"][s], at=instrument.keep) for s in ("a", "b")}
    loop_equals_api = api == plain["a"]["probs"] == read["a"]["probs"]
    reading_neutral = all(plain[s]["probs"] == read[s]["probs"] and plain[s]["metric"].item() == metric[s]
                          and read[s]["metric"].item() == metric[s] for s in ("a", "b"))

    # 2. Score, poids par masquage et positions de l'étape 8.
    step8_equal = {"metric": metric["a"] == d["metric"],
                   "w_mask": metric["a"] - metric["b"] == d["cited"]["w_mask"],
                   "positions": sentence["positions"] == d["cited"]["positions"],
                   "text": sentence["text"] == d["cited"]["text"]}

    # 3. Rejeu des sorties enregistrées.
    replay_exact = {s: replay(model, prep, s) == metric[s] for s in ("a", "b")}

    # 4. Chemin par la valeur courante : la source est la base elle-même, la passe est forcée.
    identity_failures = []
    for sender, receiver in identity_edges(bundle):
        for side in ("a", "b"):
            got = paths.path_run(model, prep, bundle, side, side, sender, receiver)
            if got != metric[side]:
                identity_failures.append({"edge": paths.edge_key(sender, receiver), "base": side,
                                          "got": got, "expected": metric[side]})

    # 5. Entrée vers la décision, valeur de l'autre entrée, tous les composants figés.
    direct_failures = []
    for base, src in (("a", "b"), ("b", "a")):
        for role in iv.ROLES:
            sender = f"entrée@{role}"
            got = paths.path_run(model, prep, bundle, base, src, sender, "décision")
            if got != metric[base]:
                direct_failures.append({"edge": paths.edge_key(sender, "décision"), "base": base,
                                        "got": got, "expected": metric[base]})

    # 6. Les 216 unités remplacées ensemble : on doit retrouver le score de l'autre entrée.
    units = iv.universe(model, prep)
    spec = iv.set_spec(units, list(units))
    universe_exact = {
        "b←a": iv.run(model, prep["encoded"]["b"], iv.masks_of(prep["values"]["b"], spec), prep["values"]["a"]) == metric["a"],
        "a←b": iv.run(model, prep["encoded"]["a"], iv.masks_of(prep["values"]["a"], spec), prep["values"]["b"]) == metric["b"],
    }

    return {
        "id": d["id"], "reliable": d["reliable"], "length": len(prep["roles"]),
        "cited_positions": sentence["positions"], "metric_x": metric["a"], "metric_masked": metric["b"],
        "delta": prep["delta"], "flip": prep["flip"],
        "analysable": abs(prep["delta"]) >= claims.MIN_ABS_DELTA,
        "loop_equals_api": loop_equals_api, "reading_neutral": reading_neutral,
        "step8_equal": step8_equal, "replay_exact": replay_exact,
        "identity_failures": identity_failures, "direct_failures": direct_failures,
        "universe_exact": universe_exact,
    }


def main() -> int:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for d in source.decisions():
        if d["cited"] is None:
            # Aucune phrase citée par l'étape 8 : pas de paire à construire. Rapporté tel quel.
            continue
        start = time.perf_counter()
        row = check(model, d)
        rows.append(row)
        ok = (row["loop_equals_api"] and row["reading_neutral"] and all(row["step8_equal"].values())
              and all(row["replay_exact"].values()) and not row["identity_failures"]
              and not row["direct_failures"] and all(row["universe_exact"].values()))
        row["exact"] = ok
        print(f"  {d['id']:15s} m(x) = {row['metric_x']:+7.3f}  m(x') = {row['metric_masked']:+7.3f}  "
              f"exact : {'oui' if ok else 'NON'}  ({time.perf_counter() - start:.1f} s)", flush=True)
    skipped = [d["id"] for d in source.decisions() if d["cited"] is None]
    summary = {
        "decisions": len(rows), "without_cited_sentence": skipped,
        "loop_equals_api": sum(r["loop_equals_api"] for r in rows),
        "reading_neutral": sum(r["reading_neutral"] for r in rows),
        "step8_equal": sum(all(r["step8_equal"].values()) for r in rows),
        "replay_exact": sum(all(r["replay_exact"].values()) for r in rows),
        "identity_exact": sum(not r["identity_failures"] for r in rows),
        "direct_exact": sum(not r["direct_failures"] for r in rows),
        "universe_exact": sum(all(r["universe_exact"].values()) for r in rows),
        "analysable": sum(r["analysable"] for r in rows),
        "exact": sum(r["exact"] for r in rows),
    }
    report = {"environment": env, "summary": summary, "decisions": rows,
              "duration_s": time.perf_counter() - begin}
    (OUTPUT / "verify.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\n{summary}")
    print(f"Durée : {report['duration_s']:.0f} s. Rapport : {OUTPUT / 'verify.json'}")
    return 0 if summary["exact"] == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
