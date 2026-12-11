"""Étape 1 — capture complète des cas de travail (tâche 1.4 du plan).

Pour chaque cas de travail :
1. capture tous les points d'observation (passe sans gradient) et leurs gradients (passe avec gradient) ;
2. annote chaque position de la séquence ;
3. écrit la capture sur disque (`outputs/captures/<id>.safetensors` et `<id>.json`) ;
4. la relit sans le modèle et vérifie qu'elle est identique à ce qui a été écrit ;
5. mesure le coût : temps d'une passe simple, d'une capture, d'une capture avec gradients, et taille.

Lancement, depuis la racine du projet : `uv run step_1/capture.py`
"""

# json : écriture du résumé des coûts.
import json

# time : mesure des durées.
import time

# Path : chemins des fichiers de sortie.
from pathlib import Path

# torch : synchronisation du GPU pour des mesures de temps justes, comparaison de tenseurs.
import torch

# Les cas de travail (données).
from cases import CASES

# L'instrumentation de l'étape.
import instrument

# Dossier des captures.
CAPTURES = Path(__file__).parent / "outputs" / "captures"

# Nombre de répétitions pour chaque mesure de temps (après une exécution d'échauffement).
N_TIMING = 5


def synchronize(device: str) -> None:
    """Attend la fin des calculs en cours sur le GPU.

    Les opérations GPU sont asynchrones : sans cette attente, on mesurerait le temps de lancement
    des calculs, pas leur durée.
    """
    if device == "mps":
        torch.mps.synchronize()


def timed(fn, device: str) -> float:
    """Durée moyenne d'un appel à `fn`, en millisecondes, après un appel d'échauffement."""
    # Échauffement : le premier appel paie des coûts uniques (compilation de noyaux, allocations).
    fn()
    synchronize(device)
    # Mesure sur N_TIMING appels.
    start = time.perf_counter()
    for _ in range(N_TIMING):
        fn()
    synchronize(device)
    return (time.perf_counter() - start) / N_TIMING * 1000


def nbytes(tensors: dict) -> int:
    """Taille mémoire totale d'un ensemble de tenseurs, en octets."""
    return sum(t.numel() * t.element_size() for t in tensors.values() if t is not None)


def same_tensors(written: dict, read: dict) -> bool:
    """Les tenseurs relus sont exactement ceux qui ont été écrits (mêmes noms, mêmes valeurs)."""
    # Les gradients absents (None) ne sont pas écrits.
    written = {n: t for n, t in written.items() if t is not None}
    return set(written) == set(read) and all(torch.equal(t.cpu(), read[n]) for n, t in written.items())


def main() -> None:
    # Device de référence et modèle.
    device = instrument.REFERENCE_DEVICE
    model = instrument.load_model(device)
    # Environnement, enregistré avec chaque capture.
    env = instrument.environment(device)
    # Dossier de sortie.
    CAPTURES.mkdir(parents=True, exist_ok=True)
    # Une ligne de résumé par cas.
    rows = []
    for case in CASES:
        # La question oui/non du cas.
        question = {"type": "noul", "instructions": case["question"]}
        # 1. Capture complète : activations (passe sans gradient) et gradients (passe avec gradient).
        result = instrument.run(model, case["state"], question, capture=True, grad=True)
        # 2. Annotation de chaque position.
        annotations = instrument.annotate(model, result["ids"], result["markers"], result["question"])
        # 3. Écriture sur disque.
        stem = CAPTURES / case["id"]
        instrument.save_capture(stem, case, result, annotations, env)
        # 4. Relecture sans le modèle, et comparaison avec ce qui a été écrit.
        loaded = instrument.load_capture(stem)
        round_trip = (same_tensors(result["acts"], loaded["acts"]) and same_tensors(result["grads"], loaded["grads"])
                      and loaded["meta"]["annotations"] == annotations
                      and loaded["meta"]["probs_yes_no"] == result["probs"])
        # 5. Coûts : passe simple par l'API, capture sans gradient, capture avec gradients.
        ms_api = timed(lambda: model.probabilities(case["state"], [question]), device)
        ms_capture = timed(lambda: instrument.run(model, case["state"], question, capture=True), device)
        ms_full = timed(lambda: instrument.run(model, case["state"], question, capture=True, grad=True), device)
        row = {
            "case": case["id"],
            "length": len(result["ids"]),
            "n_acts": len(result["acts"]),
            "n_grads": sum(g is not None for g in result["grads"].values()),
            "round_trip_identical": round_trip,
            "ms_api": ms_api,
            "ms_capture": ms_capture,
            "ms_capture_and_grads": ms_full,
            "mb_in_memory": (nbytes(result["acts"]) + nbytes(result["grads"])) / 1e6,
            "mb_on_disk": Path(f"{stem}.safetensors").stat().st_size / 1e6,
        }
        rows.append(row)
        # Résumé à l'écran.
        print(f"{case['id']:16s} L={row['length']:3d}  relecture identique : {'oui' if round_trip else 'NON'}  "
              f"API {ms_api:6.1f} ms  capture {ms_capture:6.1f} ms  capture+gradients {ms_full:7.1f} ms  "
              f"{row['mb_on_disk']:6.1f} Mo")
    # Résumé complet, lu par le README.
    (CAPTURES.parent / "capture_summary.json").write_text(json.dumps(
        {"environment": env, "n_timing": N_TIMING, "cases": rows}, indent=2, ensure_ascii=False))
    # Échec explicite si une relecture diffère de l'écriture.
    if not all(r["round_trip_identical"] for r in rows):
        raise SystemExit("au moins une capture relue diffère de la capture écrite")


# Point d'entrée : n'exécute main() que si le fichier est lancé directement.
if __name__ == "__main__":
    main()
