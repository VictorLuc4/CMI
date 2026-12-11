"""Étape 1 — étude des différences finies : justification du pas et limites de la méthode.

Pour chaque cas de travail et chaque point lu, on compare la norme du gradient à son estimation
par différence finie centrée dans la direction du gradient, pour plusieurs tailles de pas, ainsi
qu'avec l'extrapolation de Richardson. Le résultat (`outputs/fd_study.md`) justifie le pas retenu
dans verify.py et documente pourquoi aucun seuil bloquant n'est appliqué aux différences finies.

Lancement, depuis la racine du projet : `uv run step_1/fd_study.py` (environ 7 minutes sur MPS)
"""

# statistics : médianes.
import statistics

# Path : chemin du fichier de sortie.
from pathlib import Path

# torch : calcul sans gradient.
import torch

# Les cas de travail (données).
from cases import CASES

# L'instrumentation de l'étape, et le hook de perturbation de verify.py (même étape).
import instrument
from verify import attach_perturbation

# Fichier de sortie.
OUTPUT = Path(__file__).parent / "outputs" / "fd_study.md"

# Tailles de pas étudiées, exprimées en variation attendue de la métrique (pas × norme du gradient).
TARGETS = [1e-3, 1e-2, 1e-1, 1.0]

# Pas de base de l'extrapolation de Richardson (même unité).
RICHARDSON_TARGET = 1e-1


@torch.no_grad()
def central_difference(model, encoded: tuple, point: dict, u: torch.Tensor, step: float) -> float:
    """(m(x + pas·u) - m(x - pas·u)) / (2 pas) : dérivée estimée de la métrique dans la direction u."""
    values = []
    for sign in (1, -1):
        # Perturbation de ± pas·u au point de perturbation du point lu.
        handle = attach_perturbation(point, lambda x, s=sign: s * step * u.reshape(x.shape))
        try:
            values.append(instrument.forward(model, *encoded)["metric"].item())
        finally:
            handle.remove()
    return (values[0] - values[1]) / (2 * step)


def stats(errors: list[float]) -> str:
    """Résumé d'une liste d'écarts relatifs : médiane, 90e centile, maximum, parts sous 1e-3 et 1e-2."""
    s = sorted(errors)
    n = len(s)
    return (f"{statistics.median(s):.1e} | {s[int(0.9 * n)]:.1e} | {s[-1]:.1e} | "
            f"{sum(e <= 1e-3 for e in s) / n:.1%} | {sum(e <= 1e-2 for e in s) / n:.1%}")


def worst_points(records: list[tuple[str, str, float]], n_cases: int) -> str:
    """Pire (point, cas), et points au-dessus de 1e-2 dans tous les cas, pour une méthode."""
    # Le couple (cas, point) de plus grand écart.
    case_id, name, error = max(records, key=lambda r: r[2])
    # Nombre de cas où chaque point dépasse 1e-2.
    above = {}
    for _, point_name, e in records:
        above[point_name] = above.get(point_name, 0) + (e > 1e-2)
    # Points qui dépassent 1e-2 dans tous les cas, dans l'ordre du catalogue.
    always = [p for p, count in above.items() if count == n_cases]
    return f"`{name}` ({case_id}, {error:.1e}) | {', '.join(f'`{p}`' for p in always) or '—'}"


def main() -> None:
    # Modèle sur le device de référence.
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    # Écarts relatifs collectés, sous forme (cas, point, écart), pour chaque pas et pour Richardson.
    errors = {target: [] for target in TARGETS}
    richardson = []
    for case in CASES:
        # Entrée sérialisée et gradients du cas.
        question = {"type": "noul", "instructions": case["question"]}
        encoded = instrument.encode(model, case["state"], question)
        result = instrument.run(model, case["state"], question, grad=True)
        for point in instrument.observation_points(model):
            # Norme et direction du gradient.
            g = result["grads"][point["name"]]
            norm = g.norm().item()
            u = g / norm
            # Différence finie simple, pour chaque pas.
            for target in TARGETS:
                fd = central_difference(model, encoded, point, u, target / norm)
                errors[target].append((case["id"], point["name"], abs(fd - norm) / norm))
            # Richardson : D(pas) = dérivée + a·pas² + ..., donc (4·D(pas/2) - D(pas)) / 3 élimine le terme en pas².
            step = RICHARDSON_TARGET / norm
            d_full = central_difference(model, encoded, point, u, step)
            d_half = central_difference(model, encoded, point, u, step / 2)
            richardson.append((case["id"], point["name"], abs((4 * d_half - d_full) / 3 - norm) / norm))
        print(f"{case['id']} : fait")
    # Méthodes étudiées : libellé et écarts collectés.
    methods = [(f"centrée, variation visée {target:g}", errors[target]) for target in TARGETS]
    methods.append((f"Richardson, variation visée {RICHARDSON_TARGET:g}", richardson))
    # Document de sortie : un tableau de statistiques, puis un tableau des pires points.
    lines = ["# Étude des différences finies", "",
             "Généré par `uv run step_1/fd_study.py`. Ne pas modifier à la main.", "",
             f"Écart relatif |différence finie − ‖g‖| / ‖g‖ dans la direction du gradient, "
             f"sur {len(CASES)} cas × {len(errors[TARGETS[0]]) // len(CASES)} points.", "",
             "| Méthode | médiane | 90e centile | max | ≤ 1e-3 | ≤ 1e-2 |", "|---|---|---|---|---|---|"]
    for label, records in methods:
        lines.append(f"| {label} | {stats([r[2] for r in records])} |")
    lines += ["", "## Pires points", "",
              f"| Méthode | écart max : point (cas, écart) | points au-dessus de 1e-2 dans les {len(CASES)} cas |",
              "|---|---|---|"]
    for label, records in methods:
        lines.append(f"| {label} | {worst_points(records, len(CASES))} |")
    lines.append("")
    # Écriture.
    OUTPUT.write_text("\n".join(lines))
    print(f"-> {OUTPUT}")


# Point d'entrée : n'exécute main() que si le fichier est lancé directement.
if __name__ == "__main__":
    main()
