"""Étape 3 — conductance le long du chemin entre les deux entrées d'une paire (recopiée de l'étape 2).

Le code vient de `step_2/attribution.py`, dupliqué et réduit à la conductance (ni premier ordre, ni
lecture de la métrique). Une seule différence : l'embedding interpolé et la lecture des points
passent par la fonction `at` de la boucle recopiée (instrument.py), et non par des hooks de lecture.

Pour une paire alignée (a, b), on fait varier l'embedding d'entrée de b vers a :
    e(α) = (1 - α) · e_b + α · e_a,   α de 0 à 1,
et on suit, à chaque pas, la valeur de chaque point X et le gradient de la métrique m par rapport
à X. La conductance de X est l'intégrale
    C_X = ∫ ∂m/∂X · dX/dα dα,
calculée par la règle des trapèzes, position par position (somme sur les autres dimensions).
Si X est une coupe complète, la somme de C_X sur les positions vaut m(a) - m(b) : c'est le
contrôle de complétude de conductance.py.
"""

# torch : calcul tensoriel et autograd.
import torch

# L'instrumentation de l'étape.
import instrument


def head_counts(model) -> dict[str, int]:
    """Points `trunk.{i}.attn.z` découpables par tête, avec leur nombre de têtes (16 blocs de 64)."""
    return {f"trunk.{i}.attn.z": layer.self_attn.heads
            for i, layer in enumerate(model.encoder.layers) if layer.is_attention_layer}


def path_pass(model, encoded: tuple, e_a: torch.Tensor, e_b: torch.Tensor, alpha: float) -> tuple:
    """Une passe avec gradient où l'embedding d'entrée est remplacé par (1 - α) · e_b + α · e_a.

    `e_a`, `e_b` : embeddings (1, L, 1024) des deux entrées, c'est-à-dire leur `trunk.0.resid_pre`.
    Renvoie (métrique, valeurs, gradients), indexés par nom de point.
    """
    live = {}

    # À l'entrée du tronc, la valeur est remplacée par l'embedding interpolé. requires_grad_ en fait
    # une feuille du graphe d'autograd. La forme (1 - α) · e_b + α · e_a redonne exactement e_b
    # pour α = 0 et e_a pour α = 1. Chaque point est gardé tel quel, relié au graphe.
    def at(name, value):
        if name == "trunk.0.resid_pre":
            value = ((1 - alpha) * e_b + alpha * e_a).requires_grad_(True)
        live[name] = value
        return value

    with torch.enable_grad():
        out = instrument.forward(model, *encoded, at=at)
        names = list(live)
        # Dérivée de la métrique par rapport à chaque point lu.
        grads = torch.autograd.grad(out["metric"], [live[n] for n in names])
    return out["metric"].detach(), {n: live[n].detach() for n in names}, dict(zip(names, grads))


def reduce(model, contributions: dict) -> dict:
    """Réduit des contributions (mêmes formes que les points, (1, n, D)) aux nombres gardés.

    - pour chaque point : un nombre par position (ou par marqueur), somme sur les D dimensions ;
    - pour chaque `trunk.{i}.attn.z` : un nombre par position et par tête, sous "<point>#heads".
    """
    heads = head_counts(model)
    out = {}
    for name, x in contributions.items():
        # On retire la dimension de lot : (1, n, D) -> (n, D).
        rows = x[0]
        out[name] = rows.sum(-1)
        if name in heads:
            # (n, 16 × 64) -> (n, 16, 64) -> (n, 16).
            out[f"{name}#heads"] = rows.reshape(rows.shape[0], heads[name], -1).sum(-1)
    return out


def to_cpu(values: dict) -> dict:
    """Ramène un dictionnaire de petits tenseurs sur CPU, en float64, en un seul transfert.

    Les sommes sur des centaines de pas sont faites en float64 (absent sur MPS), pour que l'erreur
    d'arrondi de l'accumulation reste négligeable devant l'erreur d'intégration mesurée.
    """
    names = list(values)
    shapes = [values[n].shape for n in names]
    # Tout est mis bout à bout en un seul vecteur, transféré d'un coup.
    flat = torch.cat([values[n].reshape(-1) for n in names]).cpu().double()
    # Découpage du vecteur dans l'ordre d'origine.
    out, start = {}, 0
    for name, shape in zip(names, shapes):
        size = shape.numel()
        out[name] = flat[start:start + size].reshape(shape)
        start += size
    return out


def integrate(model, encoded: tuple, e_a: torch.Tensor, e_b: torch.Tensor, steps: int) -> dict:
    """Conductances de tous les points le long du chemin de b (α = 0) vers a (α = 1), en `steps` pas.

    Règle des trapèzes : C_X = Σ_k ½ (g_{k-1} + g_k) · (X_k - X_{k-1}), où X_k et g_k sont la valeur
    du point et le gradient de la métrique au pas k (α = k / steps).
    """
    total, previous = None, None
    for k in range(steps + 1):
        metric, acts, grads = path_pass(model, encoded, e_a, e_b, k / steps)
        # Extrémité b (α = 0) : sa métrique.
        if k == 0:
            metric_b = metric
        # Contribution du segment [k - 1, k], par la règle des trapèzes.
        if previous is not None:
            prev_acts, prev_grads = previous
            piece = {n: 0.5 * (prev_grads[n] + grads[n]) * (acts[n] - prev_acts[n]) for n in acts}
            piece = to_cpu(reduce(model, piece))
            total = piece if total is None else {n: total[n] + piece[n] for n in total}
        previous = (acts, grads)
    return {"steps": steps, "metric_a": metric.item(), "metric_b": metric_b.item(), "conductance": total}
