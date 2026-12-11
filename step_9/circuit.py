"""Étape 9 — le calcul d'une décision : effets par unité, circuit glouton, mesures du circuit, arêtes.

Ce module ne lit aucune donnée : il reçoit une paire préparée (`interventions.prepare`). measure.py
l'utilise sur les décisions de l'étape 8, et replay.py sur le seul manifeste.
"""

# Paramètres, instrumentation, interventions et chemins de l'étape.
import claims
import instrument
import interventions as iv
import paths


def sufficiency(model, prep: dict, units: dict, names: list[str]) -> float:
    """Suffisance S(H), la même que `interventions.set_measures`, sans calculer la nécessité.

    On calcule sur x et toutes les unités hors de H reçoivent leur valeur de x'.
    """
    rest = [n for n in units if n not in set(names)]
    m_only, _ = iv.patched(model, prep, iv.set_spec(units, rest), "a")
    return (m_only - prep["metric"]["b"]) / prep["delta"]


def unit_effects(model, prep: dict, units: dict) -> dict:
    """D et N de chaque unité seule, en part de Δm."""
    return {name: iv.effect(model, prep, spec) for name, spec in units.items()}


def greedy(model, prep: dict, units: dict) -> tuple[list[str], list[dict], float]:
    """Le circuit d'une décision et l'historique de la recherche (règle de l'étape 4, une décision).

    Renvoie (circuit, historique, suffisance finale).
    """
    names = list(units)
    # Unité identique au bit près entre x et x' : l'ajouter ne change pas la suffisance.
    noop = {name: iv.unchanged(iv.masks_of(prep["values"]["a"], units[name]),
                               prep["values"]["b"], prep["values"]["a"]) for name in names}
    # Ensemble vide : le complément est l'univers, la suffisance vaut 0 (contrôle 6 de verify.py).
    current_s = sufficiency(model, prep, units, [])
    history = [{"k": 0, "unit": None, "S": current_s, "N": 0.0}]
    chosen, remaining = [], set(names)
    while remaining and current_s < claims.SUFFICIENCY_TARGET:
        best = None
        for name in sorted(remaining):
            s_value = current_s if noop[name] else sufficiency(model, prep, units, chosen + [name])
            # Strictement meilleure suffisance : ce candidat devient le meilleur, sans départage.
            if best is None or s_value > best["S"]:
                best = {"name": name, "S": s_value, "N": None}
            elif s_value == best["S"]:
                # Ex aequo : on compare la nécessité, puis le nom. Le parcours est trié, donc à
                # nécessité égale le premier nom, le plus petit, est conservé.
                if best["N"] is None:
                    best["N"] = iv.necessity(model, prep, units, chosen + [best["name"]])
                n_value = iv.necessity(model, prep, units, chosen + [name])
                if n_value > best["N"]:
                    best = {"name": name, "S": s_value, "N": n_value}
        chosen.append(best["name"])
        remaining.remove(best["name"])
        current_s = best["S"]
        history.append({"k": len(chosen), "unit": best["name"], "S": current_s,
                        "N": iv.necessity(model, prep, units, chosen)})
        # Suivi de la recherche, qui peut durer plusieurs minutes par décision.
        print(f"      +{len(chosen):3d} {best['name']:28s} S = {current_s:+.3f}", flush=True)
    return chosen, history, current_s


def circuit_measures(model, prep: dict, units: dict, circuit: list[str]) -> dict:
    """Nécessité, suffisance, reproduction, inversion, part du modèle et spécificité d'un circuit."""
    row = iv.set_measures(model, prep, units, circuit)
    names = list(units)
    # Spécificité : définie seulement s'il reste assez d'unités hors du circuit pour en tirer autant.
    if len(circuit) > len(names) - len(circuit):
        row["random_N"], row["p_value"] = None, None
        row["specificity_reason"] = (f"le circuit a {len(circuit)} unités : il n'en reste que "
                                     f"{len(names) - len(circuit)} hors de lui")
    else:
        drawn = iv.random_sets(names, circuit, len(circuit), claims.RANDOM_SETS, claims.SEED)
        row["random_N"] = [iv.necessity(model, prep, units, s) for s in drawn]
        row["p_value"] = (1 + sum(1 for x in row["random_N"] if x >= row["N"])) / (len(drawn) + 1)
        row["specificity_reason"] = None
    row["size"] = len(circuit)
    row["coverage"] = iv.coverage(units, circuit, len(prep["roles"]), len(instrument.components(model)))
    return row


def edge_effects(model, prep: dict, circuit: list[str]) -> list[dict]:
    """D et N de chaque arête de la règle, dans l'ordre de `paths.circuit_edges`."""
    bundle = paths.bind(model, prep)
    return [{"sender": s, "receiver": r, **paths.path_effect(model, prep, bundle, s, r)}
            for s, r in paths.circuit_edges(bundle, circuit)]
