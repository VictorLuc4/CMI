"""Étape 1 — catalogue des points d'observation (tâche 1.3 du plan).

Génère `outputs/catalogue.md` à partir du modèle chargé : nom de chaque point, module où il est lu,
moment de lecture, forme du tenseur, et point d'application des perturbations de vérification.

Les formes sont exprimées en fonction de L (longueur de la séquence). Pour le savoir sans rien
supposer, on capture deux cas de longueurs différentes : une dimension qui change entre les deux
est une dimension de séquence.

Lancement, depuis la racine du projet : `uv run step_1/catalogue.py`
"""

# Path : chemins des fichiers de sortie.
from pathlib import Path

# Les cas de travail (données).
from cases import CASES

# L'instrumentation de l'étape.
import instrument

# Dossier de sortie de l'étape, à côté de ce script.
OUTPUT = Path(__file__).parent / "outputs"


def symbolic_shape(shape_a: tuple, shape_b: tuple, length_a: int, length_b: int) -> str:
    """Forme lisible : une dimension égale à la longueur de séquence dans les deux captures devient "L"."""
    # Chaque dimension, comparée entre les deux captures.
    dims = []
    for a, b in zip(shape_a, shape_b):
        # Même taille dans les deux captures : dimension fixe (ex. 1024).
        if a == b:
            dims.append(str(a))
        # Taille égale à la longueur de séquence dans chaque capture : dimension de séquence.
        elif a == length_a and b == length_b:
            dims.append("L")
        # Tout autre cas serait inattendu : on le signale plutôt que de deviner.
        else:
            raise ValueError(f"dimension inattendue : {shape_a} vs {shape_b}")
    return "(" + ", ".join(dims) + ")"


def main() -> None:
    # Chargement du modèle sur le device de référence.
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    # Longueur (en tokens) de chaque cas de travail.
    lengths = {c["id"]: len(instrument.encode(model, c["state"], {"type": "noul", "instructions": c["question"]})[0])
               for c in CASES}
    # Le cas le plus court et le plus long, pour faire varier L.
    short = min(CASES, key=lambda c: lengths[c["id"]])
    long = max(CASES, key=lambda c: lengths[c["id"]])
    if lengths[short["id"]] == lengths[long["id"]]:
        raise ValueError("il faut deux cas de longueurs différentes pour identifier la dimension L")
    # Capture complète de ces deux cas (sans gradient : seules les formes nous intéressent).
    captures = [instrument.run(model, c["state"], {"type": "noul", "instructions": c["question"]}, capture=True)
                for c in (short, long)]
    # Nom complet de chaque module, pour indiquer où chaque point est lu.
    names = instrument.module_names(model)
    # Lignes du tableau des points lus.
    rows = []
    for point in instrument.observation_points(model):
        # Formes du tenseur dans les deux captures.
        shape_a = tuple(captures[0]["acts"][point["name"]].shape)
        shape_b = tuple(captures[1]["acts"][point["name"]].shape)
        # Forme symbolique, en fonction de L.
        shape = symbolic_shape(shape_a, shape_b, lengths[short["id"]], lengths[long["id"]])
        # Moment de lecture, en clair.
        when = "entrée" if point["when"] == "input" else "sortie"
        # Où l'on perturbe ce point pour vérifier son gradient, si ce n'est pas le point lui-même.
        module, perturb_when = point["perturb"]
        same = module is point["module"] and perturb_when == point["when"]
        perturb = "—" if same else f"{'entrée' if perturb_when == 'input' else 'sortie'} de `{names[module]}`"
        # Ligne du tableau.
        rows.append(f"| `{point['name']}` | {when} de `{names[point['module']]}` | {shape} | {perturb} |")
    # Lignes du tableau des grandeurs recalculées : formes lues sur une capture (patterns (1, 16, L, L)).
    recomputed = []
    for pattern, sources in instrument.RECOMPUTED.items():
        # Premier point concret correspondant au motif (ex. "trunk.2.attn.pattern" pour "trunk.{i}...").
        prefix, suffix = pattern.split("{")[0], pattern.split("}")[1]
        concrete = [n for n in captures[0]["acts"] if n.startswith(prefix) and n.endswith(suffix)]
        # Forme symbolique, à partir des deux captures.
        shape = symbolic_shape(tuple(captures[0]["acts"][concrete[0]].shape),
                               tuple(captures[1]["acts"][concrete[0]].shape),
                               lengths[short["id"]], lengths[long["id"]])
        # Couches concernées (ex. "2, 5, 8, 10, 12, 14").
        layers = ", ".join(n[len(prefix):-len(suffix)] for n in concrete)
        recomputed.append(f"| `{pattern}` | {layers} | {shape} | {sources} |")
    # Assemblage du document.
    text = "\n".join([
        "# Catalogue des points d'observation",
        "",
        "Généré par `uv run step_1/catalogue.py`. Ne pas modifier à la main.",
        "",
        f"Modèle : `{instrument.MODEL_ID}`, révision `{instrument.REVISION}`.",
        "",
        "L est la longueur de la séquence en tokens. La première dimension de taille 1 est la dimension de lot "
        "(une seule séquence par passe forward). « Perturbé via » indique où la vérification des gradients "
        "applique sa perturbation, quand ce n'est pas au point lui-même. C'est le cas des états du flux "
        "résiduel, qui ne sont la sortie d'aucun module.",
        "",
        f"## Points lus ({len(rows)})",
        "",
        "| Point | Lu en | Forme | Perturbé via |",
        "|---|---|---|---|",
        *rows,
        "",
        f"## Grandeurs recalculées ({len(captures[0]['acts']) - len(rows)})",
        "",
        "| Grandeur | Couches | Forme | Calculée à partir de |",
        "|---|---|---|---|",
        *recomputed,
        "",
    ])
    # Écriture du fichier.
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "catalogue.md").write_text(text)
    # Résumé à l'écran.
    print(f"{len(rows)} points lus, {len(recomputed)} familles de grandeurs recalculées -> {OUTPUT / 'catalogue.md'}")


# Point d'entrée : n'exécute main() que si le fichier est lancé directement.
if __name__ == "__main__":
    main()
