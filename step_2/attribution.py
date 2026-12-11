"""Étape 2 — attribution le long d'un chemin entre les deux entrées d'une paire contrefactuelle.

Pour une paire alignée (a, b), on fait varier l'embedding d'entrée de b vers a :
    e(α) = (1 - α) · e_b + α · e_a,   α de 0 à 1,
et on suit, à chaque pas, la valeur de chaque point X du calcul et le gradient de la métrique de
décision m par rapport à X. La conductance de X est l'intégrale
    C_X = ∫ ∂m/∂X · dX/dα dα,
calculée par la règle des trapèzes, position par position (somme sur les autres dimensions).

Propriété clé (règle de dérivation en chaîne) : si X est une coupe complète du calcul, la somme
de C_X sur les positions vaut exactement m(a) - m(b). L'écart mesuré est l'erreur d'intégration :
c'est le contrôle de complétude de verify.py.

Ce fichier fournit aussi :
- l'attribution au premier ordre g(a) · (X(a) - X(b)), pour mesurer son écart à la conductance ;
- la lecture de la métrique à travers les couches : la décision qu'on obtiendrait en appliquant la
  normalisation finale et la tête à l'état du flux résiduel d'une couche intermédiaire.
"""

# torch : calcul tensoriel et autograd.
import torch

# L'instrumentation de l'étape.
import instrument


def embeddings(model, ids: list[int]) -> torch.Tensor:
    """Vecteurs d'embedding d'une séquence : (L,) ids -> (L, 1024), sans gradient."""
    with torch.no_grad():
        return model.encoder.embed_tokens(torch.tensor(ids, device=model.device))


def head_counts(model) -> dict[str, int]:
    """Points dont le contenu se découpe par tête d'attention, avec leur nombre de têtes.

    - `trunk.{i}.attn.z` : sortie des 16 têtes d'une couche d'attention du tronc, lue telle quelle ;
    - `head.{j}.attn.z` : sortie des 16 têtes d'une couche de la tête de décision, recalculée à
      chaque pas (voir `path_pass`), car `MultiheadAttention` ne l'expose pas.
    Dans les deux cas, les 1024 dimensions sont 16 blocs consécutifs de 64, un par tête.
    """
    counts = {f"trunk.{i}.attn.z": layer.self_attn.heads
              for i, layer in enumerate(model.encoder.layers) if layer.is_attention_layer}
    counts.update({f"head.{j}.attn.z": layer.self_attn.num_heads for j, layer in enumerate(model.head.head.layers)})
    return counts


def axes(model) -> dict[str, dict]:
    """Pour chaque point (y compris les sorties par tête de la tête de décision) : axe et lot."""
    out = {p["name"]: {"axis": p["axis"], "batch": p["batch"], "cut": p["cut"]}
           for p in instrument.observation_points(model)}
    # La sortie par tête recalculée de la tête de décision est rangée par position, avec lot.
    for j in range(len(model.head.head.layers)):
        out[f"head.{j}.attn.z"] = {"axis": "position", "batch": True, "cut": False}
    return out


def per_index(x: torch.Tensor, spec: dict) -> torch.Tensor:
    """Somme d'un tenseur sur toutes ses dimensions sauf l'axe de rangement : (positions,) ou (marqueurs,).

    Un point sans axe de rangement (ex. `head.type_emb`) donne un seul nombre, de forme (1,).
    """
    # Point sans axe : une seule valeur.
    if spec["axis"] == "none":
        return x.reshape(1, -1).sum(-1)
    # On retire la dimension de lot, de taille 1, si le point en a une : (1, n, ...) -> (n, ...).
    rows = x[0] if spec["batch"] else x
    # Une ligne par position (ou par marqueur), sommée sur tout le reste : (n,).
    return rows.reshape(rows.shape[0], -1).sum(-1)


def per_head(x: torch.Tensor, heads: int) -> torch.Tensor:
    """Somme par position et par tête d'un tenseur (1, L, têtes × 64) : (L, têtes)."""
    return x[0].reshape(x.shape[1], heads, -1).sum(-1)


def path_pass(model, encoded: tuple, e_a: torch.Tensor, e_b: torch.Tensor, alpha: float) -> tuple:
    """Une passe avec gradient où l'embedding d'entrée est remplacé par (1 - α) · e_b + α · e_a.

    Renvoie (métrique, activations, gradients), indexés par nom de point. Le remplacement est fait
    par un hook de sortie sur la table d'embedding, attaché AVANT les hooks de lecture : PyTorch
    passe la sortie remplacée aux hooks suivants, donc le point `embed` lit bien l'embedding interpolé.
    """
    # Séquence de a : même longueur et mêmes marqueurs que b (paire alignée). Ses ids ne servent
    # qu'à construire la passe : l'embedding qu'ils donnent est remplacé.
    ids, markers, q = encoded

    # Hook qui remplace la sortie de la table d'embedding. La forme (1 - α) · e_b + α · e_a redonne
    # exactement e_b pour α = 0 et e_a pour α = 1 (0 · x vaut exactement 0 en flottant).
    # requires_grad_ : ce tenseur, construit à partir de constantes, devient une feuille du graphe
    # d'autograd, pour qu'on puisse dériver la métrique par rapport à lui.
    def interpolate(module, args, output):
        return ((1 - alpha) * e_b + alpha * e_a).requires_grad_(True)

    # Ordre d'attache : interpolation d'abord, lectures ensuite.
    handle = model.encoder.embed_tokens.register_forward_hook(interpolate)
    live = {}
    handles = instrument.attach_readers(model, live)
    try:
        # Passe avec gradient, puis dérivée de la métrique par rapport à chaque point lu.
        with torch.enable_grad():
            out = instrument.forward(model, ids, markers, q)
            names = list(live)
            grads = torch.autograd.grad(out["metric"], [live[n] for n in names])
    finally:
        # Le modèle redevient intact, même si la passe échoue.
        instrument.detach_all(handles)
        handle.remove()
    # Valeurs détachées du graphe (on n'a plus besoin de dériver).
    acts = {n: live[n].detach() for n in names}
    grads = dict(zip(names, grads))
    # Sortie par tête de chaque couche de la tête de décision, recalculée, et son gradient.
    # La couche écrit attn_out = z · W_Oᵀ + biais, donc ∂m/∂z = (∂m/∂attn_out) · W_O.
    for j, layer in enumerate(model.head.head.layers):
        acts[f"head.{j}.attn.z"] = instrument.head_attention_z(model, j, acts[f"head.{j}.attn_in"])
        grads[f"head.{j}.attn.z"] = grads[f"head.{j}.attn_out"] @ layer.self_attn.out_proj.weight
    return out["metric"].detach(), acts, grads


def reduce(model, contributions: dict) -> dict:
    """Réduit des contributions point par point (mêmes formes que les points) aux nombres rapportés.

    - pour chaque point : un nombre par position (ou par marqueur), sous la clé du point ;
    - pour chaque sortie d'attention découpable : un nombre par position et par tête, sous la
      clé "<point>#heads".
    """
    # Axe de rangement de chaque point, et points découpables par tête.
    spec, heads = axes(model), head_counts(model)
    out = {}
    for name, x in contributions.items():
        out[name] = per_index(x, spec[name])
        if name in heads:
            out[f"{name}#heads"] = per_head(x, heads[name])
    return out


def to_cpu(values: dict) -> dict:
    """Ramène un dictionnaire de petits tenseurs sur CPU, en float64, en un seul transfert.

    Les sommes sur des centaines de pas sont faites en float64 (absent sur MPS), pour que l'erreur
    d'arrondi de l'accumulation reste négligeable devant l'erreur d'intégration mesurée.
    """
    # Noms et formes, pour reconstruire après le transfert.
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


def integrate(model, encoded_a: tuple, encoded_b: tuple, steps: int) -> dict:
    """Conductances de tous les points le long du chemin de b (α = 0) vers a (α = 1), en `steps` pas.

    Règle des trapèzes : C_X = Σ_k ½ (g_k + g_{k+1}) · (X_{k+1} - X_k), où X_k et g_k sont la valeur
    du point et le gradient de la métrique au pas k (α = k / steps).
    """
    # Embeddings des deux entrées réelles.
    e_a, e_b = embeddings(model, encoded_a[0]), embeddings(model, encoded_b[0])
    # Sommes accumulées (CPU, float64), et état du pas précédent.
    total, previous = None, None
    for k in range(steps + 1):
        alpha = k / steps
        metric, acts, grads = path_pass(model, encoded_a, e_a, e_b, alpha)
        # Extrémité b (α = 0) : gardée pour la métrique et l'attribution au premier ordre.
        if k == 0:
            start = (metric, acts)
        # Contribution du segment [k - 1, k], par la règle des trapèzes.
        if previous is not None:
            prev_acts, prev_grads = previous
            piece = {n: 0.5 * (prev_grads[n] + grads[n]) * (acts[n] - prev_acts[n]) for n in acts}
            piece = to_cpu(reduce(model, piece))
            total = piece if total is None else {n: total[n] + piece[n] for n in total}
        # Le pas courant devient le pas précédent.
        previous = (acts, grads)
    # Extrémité a (α = 1).
    end_metric, end_acts, end_grads = metric, acts, grads
    # Attribution au premier ordre : gradient en a, multiplié par la différence a - b.
    first_order = {n: end_grads[n] * (end_acts[n] - start[1][n]) for n in end_acts}
    return {
        "steps": steps,
        # Métriques des passes du chemin aux deux extrémités (passes avec gradient).
        "metric_a": end_metric.item(),
        "metric_b": start[0].item(),
        "conductance": total,
        "first_order": to_cpu(reduce(model, first_order)),
    }


def grad_pass_metric(model, encoded: tuple) -> float:
    """Métrique d'une passe avec gradient ordinaire (embedding non remplacé), avec les hooks de lecture.

    C'est la référence des extrémités du chemin : mêmes hooks, même mode gradient, seule l'origine
    de l'embedding diffère.
    """
    live = {}
    handles = instrument.attach_readers(model, live)
    try:
        with torch.enable_grad():
            metric = instrument.forward(model, *encoded)["metric"]
    finally:
        instrument.detach_all(handles)
    return metric.item()


def lens_points(model) -> list[str]:
    """États du flux résiduel du tronc, dans l'ordre du calcul, où l'on lit la métrique."""
    names = []
    for i in range(len(model.encoder.layers)):
        names += [f"trunk.{i}.resid_pre", f"trunk.{i}.resid_mid"]
    # Sortie de la dernière couche, avant la normalisation finale : la lecture y redonne la métrique.
    return names + ["trunk.final_pre"]


@torch.no_grad()
def metric_lens(model, acts: dict, markers: list[int], q) -> dict[str, float]:
    """Métrique de décision obtenue en appliquant la normalisation finale et la tête à chaque état.

    Le calcul du modèle n'est pas modifié : on applique ses propres modules (`embedding_norm`, puis
    `decide`) à des états déjà lus pendant une passe normale. À `trunk.final_pre`, c'est exactement
    le calcul du modèle ; ailleurs, c'est la décision qu'il prendrait si le tronc s'arrêtait là.
    """
    return {name: instrument.decide(model, model.encoder.embedding_norm(acts[name]), markers, q)["metric"].item()
            for name in lens_points(model)}
