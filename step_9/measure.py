"""Étape 9, tâches 9.2 et 9.3 — effets par unité, circuit, mesures du circuit et arêtes, puis manifeste.

Pour chaque décision de l'étape 8 qui a une phrase citée (33) :
- D et N de chacune des 216 unités « composant × rôle », en part de Δm = m(x) − m(x').
Pour chacune des 11 décisions dont l'explication par phrase est fiable, en plus :
- le circuit, choisi par la règle gloutonne de l'étape 4 appliquée à cette seule décision :
  on ajoute l'unité qui donne la plus grande suffisance S, les ex aequo étant départagés par la
  nécessité N puis par le nom, jusqu'à S ≥ SUFFICIENCY_TARGET ou jusqu'à épuisement des unités ;
- ses mesures : nécessité, suffisance, reproduction, inversion, part du modèle, et spécificité
  contre RANDOM_SETS ensembles de même taille tirés hors du circuit (indéfinie si le circuit
  dépasse la moitié des unités) ;
- ses arêtes (règle de `paths.circuit_edges`), avec leurs D et N.

Chaque décision est écrite dans `outputs/measures/<id>.json` dès qu'elle est finie. Une décision
déjà écrite n'est pas recalculée : effacer le dossier force tout le calcul (de l'ordre de l'heure).
Le manifeste `outputs/manifest.json` est écrit à la fin, à partir de ces fichiers.

Lancement, depuis la racine : `uv run step_9/measure.py`.
"""

# json : écriture des résultats. time : durées.
import json
import time

# Path : dossiers de sortie.
from pathlib import Path

# Calcul d'une décision, paramètres, découpage, instrumentation, interventions, décisions de l'étape 8.
import circuit as cc
import claims
import elements as el
import instrument
import interventions as iv
import source

# Dossiers de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"
PER_DECISION = OUTPUT / "measures"


def entry_of(model, d: dict) -> dict:
    """L'entrée de la paire générée : contexte, question et positions de la phrase citée.

    Les positions sont recalculées par la règle de découpage ; verify.py a contrôlé qu'elles sont
    celles de l'étape 8.
    """
    ids, markers, q = instrument.encode(model, d["state"], iv.question_of(d["question"]))
    found = el.sentences(model, instrument.annotate(model, ids, markers, q))
    return {"state": d["state"], "question": d["question"], "positions": found[d["cited"]["index"]]["positions"]}


def measure_decision(model, d: dict) -> dict:
    """Toutes les mesures d'une décision (circuit et arêtes seulement si elle est fiable)."""
    entry = entry_of(model, d)
    prep = iv.prepare(model, entry)
    units = iv.universe(model, prep)
    out = {"id": d["id"], "group": d["group"], "domain": d["domain"], "reliable": d["reliable"],
           "entry": entry, "cited": d["cited"], "answer": d["answer"],
           "metric_x": prep["metric"]["a"], "metric_masked": prep["metric"]["b"], "delta": prep["delta"],
           "flip": prep["flip"], "length": len(prep["roles"]),
           "role_sizes": {r: len(prep["positions"][r]) for r in iv.ROLES}}
    start = time.perf_counter()
    out["unit_effects"] = cc.unit_effects(model, prep, units)
    out["unit_effects_s"] = time.perf_counter() - start
    if not d["reliable"]:
        return out
    if abs(prep["delta"]) < claims.MIN_ABS_DELTA:
        # Δm trop petit pour servir de dénominateur : la décision n'est pas analysée, et on le dit.
        out["circuit"] = None
        out["circuit_reason"] = f"|Δm| = {abs(prep['delta'])} < {claims.MIN_ABS_DELTA}"
        return out
    start = time.perf_counter()
    circuit, history, final_s = cc.greedy(model, prep, units)
    out["search_s"] = time.perf_counter() - start
    out["circuit"], out["history"], out["search_final_S"] = circuit, history, final_s
    out["circuit_measures"] = cc.circuit_measures(model, prep, units, circuit)
    # La suffisance recalculée doit être celle de la fin de la recherche : mêmes opérations.
    if out["circuit_measures"]["S"] != final_s:
        raise RuntimeError(f"{d['id']} : suffisance recalculée {out['circuit_measures']['S']} contre {final_s}")
    start = time.perf_counter()
    out["edges"] = cc.edge_effects(model, prep, circuit)
    out["edges_s"] = time.perf_counter() - start
    return out


def main() -> None:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    PER_DECISION.mkdir(parents=True, exist_ok=True)
    chosen = [d for d in source.decisions() if d["cited"] is not None]
    # Les décisions fiables d'abord : ce sont elles qui portent les critères de l'étape.
    chosen.sort(key=lambda d: not d["reliable"])
    for d in chosen:
        path = PER_DECISION / f"{d['id']}.json"
        if path.exists():
            print(f"  {d['id']:15s} déjà mesurée", flush=True)
            continue
        start = time.perf_counter()
        out = measure_decision(model, d)
        out["environment"] = env
        out["duration_s"] = time.perf_counter() - start
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False))
        extra = ""
        if out.get("circuit"):
            cm = out["circuit_measures"]
            extra = (f"circuit {cm['size']} unités, part {100 * cm['coverage']:.1f} %, S = {cm['S']:+.3f}, "
                     f"N = {cm['N']:+.3f}, p = {cm['p_value']}")
        print(f"  {d['id']:15s} Δm = {out['delta']:+7.3f}  {extra}  ({out['duration_s']:.0f} s)", flush=True)
    # Manifeste : tout ce qu'il faut pour rejouer, sans lire l'étape 8.
    records = [json.loads((PER_DECISION / f"{d['id']}.json").read_text()) for d in chosen]
    manifest = {
        "environment": env,
        "parameters": {name: getattr(claims, name) for name in
                       ("SUFFICIENCY_TARGET", "RANDOM_SETS", "SEED", "P_VALUE", "MIN_ABS_DELTA", "SIGNIFICANCE")},
        "roles": iv.ROLES,
        "decisions": [{"id": r["id"], "group": r["group"], "domain": r["domain"], "reliable": r["reliable"],
                       "entry": r["entry"], "circuit": r.get("circuit"),
                       "search_final_S": r.get("search_final_S")} for r in records],
    }
    (OUTPUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(f"Durée : {time.perf_counter() - begin:.0f} s. Manifeste : {OUTPUT / 'manifest.json'}")


if __name__ == "__main__":
    main()
