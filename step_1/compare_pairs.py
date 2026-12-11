"""Étape 1 — première vue brute des divergences entre paires de cas (« Ce que l'étape 1 doit apprendre »).

Pour chaque paire de cas qui ne diffèrent que par un détail du contexte (`PAIRS` dans cases.py),
on mesure, couche après couche, à quel point le flux résiduel diffère entre les deux cas :

    écart relatif à la position p = ||a_p - b_p|| / ||a_p||

où a_p et b_p sont les vecteurs (1024 nombres) du flux résiduel à la position p dans chaque cas.
Les positions sont regroupées par rôle : tokens qui diffèrent entre les deux cas, reste du contexte,
question, et chaque marqueur d'option. On rapporte l'écart maximal dans chaque groupe.

C'est une mesure brute, sans interprétation ni intervention. Elle n'a de sens que si les deux
séquences ont la même longueur ; une paire de longueurs différentes est signalée et ignorée.

Lancement, depuis la racine du projet : `uv run step_1/compare_pairs.py`
"""

# Path : chemin du fichier de sortie.
from pathlib import Path

# torch : calcul des normes.
import torch

# Les cas de travail et les paires (données).
from cases import CASES, PAIRS

# L'instrumentation de l'étape.
import instrument

# Fichier de sortie.
OUTPUT = Path(__file__).parent / "outputs" / "divergence.md"


def residual_stream(model) -> list[tuple[str, str]]:
    """Les états successifs du flux résiduel, dans l'ordre du calcul : (point, libellé)."""
    # Entrée de chaque couche du tronc (l'entrée de la couche 0 est l'embedding).
    stream = [(f"trunk.{i}.resid_pre", f"tronc, entrée couche {i}") for i in range(len(model.encoder.layers))]
    # Sortie du tronc, avant et après la normalisation finale.
    stream += [("trunk.final_pre", "tronc, sortie"), ("trunk.final", "tronc, sortie normalisée")]
    # Entrée de la tête (avec l'embedding du type de question), puis sortie de chaque couche de la tête.
    stream += [("head.0.resid_pre", "tête, entrée")]
    stream += [(f"head.{j}.resid_post", f"tête, sortie couche {j}") for j in range(len(model.head.head.layers))]
    return stream


def groups(annotations_a: list[dict], annotations_b: list[dict]) -> dict[str, list[int]]:
    """Positions regroupées par rôle, déduites des annotations (jamais du contenu des cas)."""
    # Positions où le token diffère entre les deux cas.
    changed = [a["position"] for a, b in zip(annotations_a, annotations_b) if a["token_id"] != b["token_id"]]
    # Groupes, dans l'ordre d'affichage.
    out = {"tokens modifiés": changed,
           "reste du contexte": [a["position"] for a in annotations_a
                                 if a["segment"] == "state" and not a["is_special"] and a["position"] not in changed],
           "question": [a["position"] for a in annotations_a if a["segment"] == "question" and not a["is_special"]]}
    # Un groupe par marqueur d'option (ex. « marqueur false », « marqueur true »).
    for a in annotations_a:
        if a["is_marker"]:
            out[f"marqueur {a['option']}"] = [a["position"]]
    return out


def main() -> None:
    # Modèle sur le device de référence.
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    # Accès aux cas par identifiant.
    by_id = {c["id"]: c for c in CASES}
    # Lignes du document de sortie.
    lines = ["# Divergences entre paires de cas", "",
             "Généré par `uv run step_1/compare_pairs.py`. Ne pas modifier à la main.", "",
             "Écart relatif maximal du flux résiduel entre les deux cas de chaque paire, par groupe de positions : "
             "||a_p − b_p|| / ||a_p||. Mesure brute, sans interprétation.", ""]
    for id_a, id_b in PAIRS:
        case_a, case_b = by_id[id_a], by_id[id_b]
        # Capture sans gradient des deux cas.
        results = [instrument.run(model, c["state"], {"type": "noul", "instructions": c["question"]}, capture=True)
                   for c in (case_a, case_b)]
        # Annotations des positions de chaque cas.
        annotations = [instrument.annotate(model, r["ids"], r["markers"], r["question"]) for r in results]
        # Titre de la paire, avec la décision de chaque cas.
        lines += [f"## {id_a} / {id_b}", "",
                  f"- `{id_a}` : P(yes) = {results[0]['probs'][0]:.4f}, métrique = {results[0]['metric'].item():.3f}",
                  f"- `{id_b}` : P(yes) = {results[1]['probs'][0]:.4f}, métrique = {results[1]['metric'].item():.3f}", ""]
        # Les positions ne sont comparables que si les deux séquences ont la même longueur.
        if len(results[0]["ids"]) != len(results[1]["ids"]):
            lines += [f"Longueurs différentes ({len(results[0]['ids'])} et {len(results[1]['ids'])} tokens) : "
                      "positions non comparables, paire ignorée.", ""]
            print(f"{id_a} / {id_b} : longueurs différentes, ignorée")
            continue
        # Groupes de positions et tokens modifiés.
        positions = groups(*annotations)
        changed = ", ".join(f"`{annotations[0][p]['token']}` → `{annotations[1][p]['token']}`"
                            for p in positions["tokens modifiés"])
        lines += [f"Tokens modifiés : {changed}", ""]
        # En-tête du tableau : un groupe par colonne.
        lines += ["| État du flux résiduel | " + " | ".join(positions) + " |",
                  "|---|" + "---|" * len(positions)]
        # Une ligne par état du flux résiduel.
        for point, label in residual_stream(model):
            # Vecteurs de chaque position, (L, 1024), sur CPU.
            a = results[0]["acts"][point][0].cpu()
            b = results[1]["acts"][point][0].cpu()
            # Écart relatif à chaque position : (L,).
            rel = (a - b).norm(dim=-1) / a.norm(dim=-1)
            # Écart maximal dans chaque groupe (vide : « — »).
            cells = [f"{rel[idx].max().item():.3f}" if idx else "—" for idx in positions.values()]
            lines.append(f"| {label} | " + " | ".join(cells) + " |")
        lines.append("")
        print(f"{id_a} / {id_b} : comparée")
    # Écriture du document.
    OUTPUT.write_text("\n".join(lines))
    print(f"-> {OUTPUT}")


# Point d'entrée : n'exécute main() que si le fichier est lancé directement.
if __name__ == "__main__":
    main()
