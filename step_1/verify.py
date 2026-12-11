"""Étape 1 — script de vérification (tâches 1.1, 1.2, 1.5, 1.6 et 1.7 du plan).

Rejoue toutes les vérifications de l'étape sur tous les cas de travail, écrit les mesures dans
`outputs/verify_report.json`, affiche un résumé, et se termine en échec (code 1) si un critère de
sortie n'est pas tenu sur le device de référence.

Sur les autres devices (CPU si la référence est MPS), les mêmes mesures sont faites à titre
d'information : elles ne conditionnent pas le succès, sauf l'écart entre devices, qui sert de
mesure du bruit numérique.

Lancement, depuis la racine du projet : `uv run step_1/verify.py`
"""

# json : écriture du rapport de mesures.
import json

# statistics : médiane des écarts de différences finies.
import statistics

# sys : code de sortie du script.
import sys

# time : durée totale de la vérification.
import time

# Path : chemins des fichiers de sortie.
from pathlib import Path

# torch : calcul tensoriel et hooks.
import torch

# F : couche linéaire appliquée à des poids donnés (reconstruction de l'attention de la tête).
import torch.nn.functional as F

# Les cas de travail (données).
from cases import CASES

# L'instrumentation de l'étape.
import instrument

# Dossier de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"

# Nombre d'exécutions identiques pour mesurer le déterminisme (tâche 1.1).
N_RUNS = 5

# Tolérance des recalculs par un autre chemin (ex. attention recalculée hors du noyau fusionné) :
# écart relatif maximal de 1e-5, soit environ 80 fois la précision relative du float32 (1.19e-7).
# Les identités qui refont exactement la même opération doivent, elles, tenir au bit près.
RECOMPUTE_REL_TOL = 1e-5

# Différences finies (mesure rapportée, sans seuil bloquant ; voir README.md).
# Pas exprimé en variation attendue de la métrique de décision, choisi d'après fd_study.py :
# c'est la taille de pas qui donne les plus petits écarts sur l'ensemble des cas et des points.
FD_TARGET_CHANGE = 0.01
# Au-delà de cet écart relatif, un point est listé comme « non lisse à l'échelle du pas ».
FD_LISTING_THRESHOLD = 1e-2

# Devices testés : la référence d'abord, puis le CPU s'il n'est pas déjà la référence.
DEVICES = [instrument.REFERENCE_DEVICE] + (["cpu"] if instrument.REFERENCE_DEVICE != "cpu" else [])


# --------------------------------------------------------------------------- outils de comparaison


def question_of(case: dict) -> dict:
    """La question oui/non d'un cas, au format attendu par d1."""
    return {"type": "noul", "instructions": case["question"]}


def max_abs_diff(a: torch.Tensor, b: torch.Tensor) -> float:
    """Plus grand écart absolu entre deux tenseurs de même forme.

    Calculé en float64 sur CPU (MPS ne gère pas le float64), pour que la mesure elle-même
    n'ajoute pas d'arrondi. La copie float32 -> float64 est exacte.
    """
    return (a.cpu().double() - b.cpu().double()).abs().max().item()


def rel_diff(a: torch.Tensor, b: torch.Tensor) -> float:
    """Plus grand écart absolu, rapporté à la plus grande valeur absolue de la référence `b`."""
    return max_abs_diff(a, b) / b.cpu().double().abs().max().item()


def exact(name: str, a: torch.Tensor, b: torch.Tensor) -> dict:
    """Contrôle d'identité au bit près : mêmes formes et mêmes valeurs."""
    ok = a.shape == b.shape and torch.equal(a, b)
    return {"check": name, "kind": "exact", "max_abs_diff": max_abs_diff(a, b) if a.shape == b.shape else None,
            "ok": ok}


def close(name: str, a: torch.Tensor, b: torch.Tensor, tol: float) -> dict:
    """Contrôle de proximité : écart relatif inférieur ou égal à `tol`."""
    rel = rel_diff(a, b)
    return {"check": name, "kind": "relative", "rel_diff": rel, "tol": tol, "ok": rel <= tol}


# --------------------------------------------------------------------------- 1.4 : lecture et annotation


def check_capture(model, result: dict) -> list[dict]:
    """Tous les points du catalogue sont lus, et les annotations reflètent la structure de la séquence."""
    checks = []
    # Noms attendus : tous les points lus...
    expected = {p["name"] for p in instrument.observation_points(model)}
    # ... plus les grandeurs recalculées : un pattern par couche d'attention du tronc,
    # un pattern et une sortie des têtes par couche de la tête.
    expected |= {f"trunk.{i}.attn.pattern" for i, layer in enumerate(model.encoder.layers) if layer.is_attention_layer}
    expected |= {f"head.{j}.attn.{kind}" for j in range(len(model.head.head.layers)) for kind in ("pattern", "z")}
    missing = sorted(expected - set(result["acts"]))
    checks.append({"check": "tous les points lus", "kind": "structure", "missing": missing, "ok": not missing})
    # Annotation des positions.
    annotations = instrument.annotate(model, result["ids"], result["markers"], result["question"])
    # Une annotation par position.
    checks.append({"check": "une annotation par position", "kind": "structure",
                   "ok": len(annotations) == len(result["ids"])})
    # Tous les segments attendus sont présents.
    segments = {a["segment"] for a in annotations}
    checks.append({"check": "segments présents", "kind": "structure", "segments": sorted(segments),
                   "ok": segments == {"bos", "state", "question", "option", "decide"}})
    # Un marqueur par option, rattaché à la bonne option, dans l'ordre du modèle.
    marker_options = [a["option"] for a in annotations if a["is_marker"]]
    checks.append({"check": "un marqueur par option", "kind": "structure", "markers": marker_options,
                   "ok": marker_options == instrument.option_labels(result["question"])})
    return checks


# --------------------------------------------------------------------------- 1.5 : contrôles de cohérence


@torch.no_grad()
def coherence(model, result: dict) -> list[dict]:
    """Reconstructions vérifiées à partir des points lus (tâche 1.5)."""
    # Activations lues et recalculées.
    a = result["acts"]
    checks = []
    # Embedding -> flux résiduel en entrée de la couche 0 (simple mise en lot).
    checks.append(exact("embed = trunk.0.resid_pre", a["embed"][None], a["trunk.0.resid_pre"]))
    # Nombre de couches du tronc.
    n_layers = len(model.encoder.layers)
    for i, layer in enumerate(model.encoder.layers):
        p = f"trunk.{i}"
        # Connexion résiduelle autour du mixer.
        checks.append(exact(f"{p} : resid_pre + mixer_out = resid_mid",
                            a[f"{p}.resid_pre"] + a[f"{p}.mixer_out"], a[f"{p}.resid_mid"]))
        # Connexion résiduelle autour du MLP ; le résultat est l'entrée de la couche suivante.
        following = f"trunk.{i + 1}.resid_pre" if i + 1 < n_layers else "trunk.final_pre"
        checks.append(exact(f"{p} : resid_mid + mlp_out = {following}",
                            a[f"{p}.resid_mid"] + a[f"{p}.mlp_out"], a[following]))
        # Attention : le pattern recalculé, appliqué aux valeurs, redonne la sortie réelle des têtes.
        if layer.is_attention_layer:
            attn = layer.self_attn
            # Valeurs lues : (1, L, 8 × 64) -> (1, 8, L, 64), puis répétées pour les 16 têtes (GQA).
            length = a[f"{p}.attn.v"].shape[1]
            v = a[f"{p}.attn.v"].view(1, length, attn.kv_heads, attn.head_dim).transpose(1, 2)
            v = v.repeat_interleave(attn.heads // attn.kv_heads, dim=1)
            # Pattern @ valeurs, puis concaténation des têtes : (1, L, 16 × 64).
            z = (a[f"{p}.attn.pattern"] @ v).transpose(1, 2).reshape(1, length, -1)
            checks.append(close(f"{p} : pattern recalculé @ v = attn.z", z, a[f"{p}.attn.z"], RECOMPUTE_REL_TOL))
    # Entrée de la tête : sortie du tronc + embedding du type de question.
    checks.append(exact("trunk.final + head.type_emb = head.0.resid_pre",
                        a["trunk.final"] + a["head.type_emb"][:, None, :], a["head.0.resid_pre"]))
    # Couches de la tête.
    n_head = len(model.head.head.layers)
    for j, layer in enumerate(model.head.head.layers):
        p = f"head.{j}"
        # Connexions résiduelles autour de l'attention et du MLP.
        checks.append(exact(f"{p} : resid_pre + attn_out = resid_mid",
                            a[f"{p}.resid_pre"] + a[f"{p}.attn_out"], a[f"{p}.resid_mid"]))
        checks.append(exact(f"{p} : resid_mid + mlp_out = resid_post",
                            a[f"{p}.resid_mid"] + a[f"{p}.mlp_out"], a[f"{p}.resid_post"]))
        # La sortie d'une couche est l'entrée de la suivante.
        if j + 1 < n_head:
            checks.append(exact(f"{p}.resid_post = head.{j + 1}.resid_pre",
                                a[f"{p}.resid_post"], a[f"head.{j + 1}.resid_pre"]))
        # Attention recalculée (pattern @ v, puis projection de sortie) = sortie réelle de l'attention.
        mha = layer.self_attn
        out = F.linear(a[f"{p}.attn.z"], mha.out_proj.weight, mha.out_proj.bias)
        checks.append(close(f"{p} : attention recalculée = attn_out", out, a[f"{p}.attn_out"], RECOMPUTE_REL_TOL))
    # États aux marqueurs = sortie de la dernière couche de la tête, aux positions des marqueurs.
    last = a[f"head.{n_head - 1}.resid_post"]
    markers = torch.tensor(result["markers"], device=last.device)
    checks.append(exact("head.markers = dernière couche aux marqueurs", last[:, markers, :], a["head.markers"]))
    # Le scorer appliqué aux états des marqueurs redonne les logits.
    checks.append(exact("scorer(head.markers) = head.logits", model.head.scorer(a["head.markers"]), a["head.logits"]))
    # Logits -> calibration -> softmax -> ordre de l'API = probabilités renvoyées.
    z = a["head.logits"][0, :, 0]
    p = (z / result["temperature"]).softmax(-1).flip(0)
    checks.append(exact("logits -> probabilités", p, torch.tensor(result["probs"], device=p.device, dtype=p.dtype)))
    # P(yes) = sigmoïde(métrique / T) : la métrique résume bien toute la décision.
    sigmoid = torch.sigmoid(result["metric"] / result["temperature"])
    checks.append(close("P(yes) = sigmoïde(métrique / T)", sigmoid[None],
                        torch.tensor(result["probs"][:1], device=p.device, dtype=p.dtype), RECOMPUTE_REL_TOL))
    return checks


# --------------------------------------------------------------------------- 1.6 : gradients


def attach_perturbation(point: dict, make_delta):
    """Attache, au point de perturbation de `point`, un hook qui ajoute `make_delta(x)` au tenseur x.

    Ce hook MODIFIE le calcul. Il ne sert qu'à vérifier les gradients et n'est jamais actif
    pendant une capture. Renvoie la poignée du hook, à retirer après usage.
    """
    # Module et moment où appliquer la perturbation.
    module, when = point["perturb"]

    # Hook de sortie : ajoute la perturbation à la sortie (au premier élément si c'est un tuple).
    def on_output(mod, args, out):
        if isinstance(out, tuple):
            return (out[0] + make_delta(out[0]),) + out[1:]
        return out + make_delta(out)

    # Hook d'entrée : ajoute la perturbation au premier argument positionnel.
    def on_input(mod, args):
        return (args[0] + make_delta(args[0]),) + args[1:]

    # Attache du hook voulu.
    if when == "output":
        return module.register_forward_hook(on_output)
    return module.register_forward_pre_hook(on_input)


def gradient_presence(model, result: dict) -> list[dict]:
    """Chaque point lu a un gradient, fini et non nul."""
    checks = []
    for point in instrument.observation_points(model):
        g = result["grads"].get(point["name"])
        # Présent, fini partout, et pas identiquement nul.
        ok = g is not None and bool(torch.isfinite(g).all()) and g.norm().item() > 0
        checks.append({"check": f"gradient présent {point['name']}", "kind": "gradient", "ok": ok})
    return checks


def gradient_plumbing(model, encoded: tuple, result: dict) -> list[dict]:
    """Contrôle exact : le gradient lu à chaque point est celui de la grandeur que l'on perturbe.

    On ajoute au point de perturbation un tenseur nul mais différentiable, delta = 0. La passe
    forward n'est donc pas changée en valeur. Le gradient de la métrique par rapport à delta est,
    par définition, le gradient par rapport au point. Il doit être identique, au bit près, au
    gradient lu par les hooks de capture.
    """
    checks = []
    for point in instrument.observation_points(model):
        # Le delta créé pendant la passe, récupéré ici.
        holder = {}

        # Crée un delta nul, de la forme du tenseur perturbé, qui demande un gradient.
        def make_delta(x):
            holder["delta"] = torch.zeros_like(x, requires_grad=True)
            return holder["delta"]

        handle = attach_perturbation(point, make_delta)
        try:
            # Passe avec gradient, puis dérivée de la métrique par rapport à delta.
            with torch.enable_grad():
                metric = instrument.forward(model, *encoded)["metric"]
                (g_delta,) = torch.autograd.grad(metric, [holder["delta"]])
        finally:
            # Retrait du hook : le modèle redevient intact.
            handle.remove()
        # Le tenseur perturbé peut avoir une autre forme que le point (ex. (L, 1024) vs (1, L, 1024)).
        g_read = result["grads"][point["name"]]
        checks.append(exact(f"plomberie {point['name']}", g_delta.reshape(g_read.shape), g_read))
    return checks


@torch.no_grad()
def finite_differences(model, encoded: tuple, result: dict) -> list[dict]:
    """Mesure (non bloquante) : la dérivée par différences finies, comparée au gradient.

    Dans la direction u du gradient (norme 1), la dérivée attendue est la norme du gradient.
    On l'estime par une différence finie centrée, avec un pas tel que la métrique varie
    d'environ FD_TARGET_CHANGE :
        (m(x + pas·u) - m(x - pas·u)) / (2 pas)
    """
    measures = []
    for point in instrument.observation_points(model):
        g = result["grads"][point["name"]]
        # Norme et direction du gradient.
        norm = g.norm().item()
        u = g / norm
        # Pas : au premier ordre, la métrique varie de pas × norme.
        step = FD_TARGET_CHANGE / norm
        # Métrique perturbée dans les deux sens.
        values = []
        for sign in (1, -1):
            handle = attach_perturbation(point, lambda x, s=sign: s * step * u.reshape(x.shape))
            try:
                values.append(instrument.forward(model, *encoded)["metric"].item())
            finally:
                handle.remove()
        # Différence finie centrée et écart relatif à la norme du gradient.
        fd = (values[0] - values[1]) / (2 * step)
        measures.append({"point": point["name"], "grad_norm": norm, "finite_diff": fd,
                         "rel_diff": abs(fd - norm) / norm})
    return measures


# --------------------------------------------------------------------------- 1.1, 1.2, 1.7 : par device


def device_checks(model, device: str) -> dict:
    """Déterminisme, point d'entrée différentiable et non-intrusion, sur un device, pour tous les cas.

    Quatre exécutions par cas :
    (a) API publique, sans hook ;
    (b) API publique, avec tous les hooks de lecture ;
    (c) point d'entrée différentiable, sans gradient, avec tous les hooks de lecture ;
    (d) passe avec gradient du point d'entrée, avec tous les hooks de lecture.
    """
    # Le modèle est déplacé sur le device testé (copie exacte des poids float32).
    model.to(device)
    # Noms des points lus (hors grandeurs recalculées).
    read = [p["name"] for p in instrument.observation_points(model)]
    # Mesures par cas.
    per_case = {}
    for case in CASES:
        state, question = case["state"], question_of(case)
        # (a), N fois : déterminisme (1.1).
        runs = [instrument.api_probabilities(model, state, question)[0] for _ in range(N_RUNS)]
        probs_a = runs[0]
        # (b)
        probs_b, acts_b = instrument.api_probabilities(model, state, question, capture=True)
        # (c) et (d) : `run` fait la passe sans gradient (c), puis la passe avec gradient (d).
        result = instrument.run(model, state, question, capture=True, grad=True)
        # Logits lus par le hook en (b) : (1, k, 1) -> (k,).
        logits_b = acts_b["head.logits"][0, :, 0]
        # Points dont l'activation diffère entre (b) et (c).
        differing = [n for n in read if not torch.equal(acts_b[n], result["acts"][n])]
        # Points dont l'activation diffère entre (c) et (d), dans l'ordre du catalogue (celui du calcul) :
        # le premier indique où la passe avec gradient prend un autre chemin de calcul.
        differing_grad = [n for n in read if not torch.equal(result["acts"][n], result["grad_pass_acts"][n])]
        # Diagnostic : l'API sans hook, mais avec le chemin rapide des couches transformer désactivé,
        # donne-t-elle le même résultat que (b) ? Si oui, c'est ce chemin qui explique un écart (a)/(b).
        torch.backends.mha.set_fastpath_enabled(False)
        probs_no_fastpath = instrument.api_probabilities(model, state, question)[0]
        torch.backends.mha.set_fastpath_enabled(True)
        per_case[case["id"]] = {
            # 1.1 : les N exécutions sont identiques au bit près.
            "deterministic": all(r == probs_a for r in runs),
            # Sorties de référence.
            "probs_yes_no": probs_a,
            "metric": result["metric"].item(),
            # 1.2 et 1.7 : lecture identique au bit près.
            "probs_a_eq_b": probs_b == probs_a,
            "probs_a_eq_c": result["probs"] == probs_a,
            "logits_b_eq_c": torch.equal(logits_b, result["logits"]),
            "acts_b_eq_c_differing_points": differing,
            # Écart (a)/(b) quantifié, utile si la lecture n'est pas identique (ex. CPU).
            "max_abs_diff_probs_a_b": max(abs(x - y) for x, y in zip(probs_a, probs_b)),
            "no_fastpath_equals_b": probs_no_fastpath == probs_b,
            # 1.7 : écart de la passe avec gradient (d) à la passe de référence (c).
            "grad_pass_metric_abs_diff": abs(result["grad_pass_metric"].item() - result["metric"].item()),
            "grad_pass_prob_yes_abs_diff": abs(result["grad_pass_probs"][0] - result["probs"][0]),
            "grad_pass_first_differing_point": differing_grad[0] if differing_grad else None,
            "grad_pass_n_differing_points": len(differing_grad),
        }
    return per_case


def reading_identical(per_case: dict) -> bool:
    """Sur un device : déterminisme et lecture identique au bit près, (a) = (b) = (c), pour tous les cas."""
    return all(m["deterministic"] and m["probs_a_eq_b"] and m["probs_a_eq_c"] and m["logits_b_eq_c"]
               and not m["acts_b_eq_c_differing_points"] for m in per_case.values())


# --------------------------------------------------------------------------- programme principal


def main() -> int:
    # Horodatage du début, pour la durée totale.
    start = time.perf_counter()
    # Chargement du modèle sur le device de référence.
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    # Rapport complet, écrit en JSON à la fin.
    report = {"environment": instrument.environment(instrument.REFERENCE_DEVICE),
              "settings": {"recompute_rel_tol": RECOMPUTE_REL_TOL, "fd_target_change": FD_TARGET_CHANGE,
                           "fd_listing_threshold": FD_LISTING_THRESHOLD, "n_runs": N_RUNS},
              "reference_device": instrument.REFERENCE_DEVICE, "devices": {}, "cases": {}}

    # ---- Sur le device de référence : capture, cohérence, gradients.
    print(f"Device de référence : {instrument.REFERENCE_DEVICE}")
    for case in CASES:
        # Entrée sérialisée et capture complète (activations sans gradient, puis gradients).
        encoded = instrument.encode(model, case["state"], question_of(case))
        result = instrument.run(model, case["state"], question_of(case), capture=True, grad=True)
        # Contrôles bloquants.
        capture = check_capture(model, result)
        coherent = coherence(model, result)
        presence = gradient_presence(model, result)
        plumbing = gradient_plumbing(model, encoded, result)
        # Mesure non bloquante.
        fd = finite_differences(model, encoded, result)
        rels = [m["rel_diff"] for m in fd]
        report["cases"][case["id"]] = {
            "capture": capture, "coherence": coherent, "gradient_presence": presence, "gradient_plumbing": plumbing,
            "finite_differences": fd,
            "finite_differences_summary": {
                "median": statistics.median(rels), "max": max(rels),
                "n_above_listing_threshold": sum(r > FD_LISTING_THRESHOLD for r in rels),
                "points_above_listing_threshold": [m["point"] for m in fd if m["rel_diff"] > FD_LISTING_THRESHOLD],
            },
        }
        # Résumé à l'écran : contrôles passés par famille, puis la mesure par différences finies.
        summary = " | ".join(f"{label} {sum(c['ok'] for c in checks)}/{len(checks)}"
                             for label, checks in (("capture", capture), ("cohérence", coherent),
                                                   ("gradients", presence), ("plomberie", plumbing)))
        print(f"  {case['id']:16s} {summary} | diff. finies : médiane {statistics.median(rels):.1e}, "
              f"max {max(rels):.1e}, {sum(r > FD_LISTING_THRESHOLD for r in rels)} > {FD_LISTING_THRESHOLD:.0e}")

    # ---- Déterminisme, point d'entrée et non-intrusion, sur chaque device.
    for device in DEVICES:
        per_case = device_checks(model, device)
        report["devices"][device] = {"cases": per_case, "reading_identical": reading_identical(per_case)}
        worst = max(m["grad_pass_metric_abs_diff"] for m in per_case.values())
        # Premiers points où la passe avec gradient diffère, tous cas confondus.
        first = sorted({m["grad_pass_first_differing_point"] for m in per_case.values()} - {None})
        print(f"{device} : lecture identique au bit près : {'oui' if reading_identical(per_case) else 'NON'} ; "
              f"écart max de la passe avec gradient sur la métrique : {worst:.1e} ; "
              f"premier point qui diffère : {', '.join(first) or 'aucun'}")

    # ---- Bruit numérique : écart de métrique entre devices, pour les mêmes poids et la même entrée.
    if len(DEVICES) > 1:
        ref, other = (report["devices"][d]["cases"] for d in DEVICES[:2])
        report["cross_device_metric_abs_diff"] = {c: abs(ref[c]["metric"] - other[c]["metric"]) for c in ref}
        noise = max(report["cross_device_metric_abs_diff"].values())
        print(f"Écart de métrique {DEVICES[0]} / {DEVICES[1]} (bruit numérique) : max {noise:.1e}")
    else:
        # Un seul device : le bruit inter-device n'est pas mesurable.
        noise = None
    # Écart maximal de la passe avec gradient, sur le device de référence.
    grad_gap = max(m["grad_pass_metric_abs_diff"] for m in report["devices"][instrument.REFERENCE_DEVICE]["cases"].values())

    # ---- Critères de sortie de l'étape (sur le device de référence).
    cases = report["cases"].values()
    criteria = {
        "points lisibles et annotés": all(c["ok"] for case in cases for c in case["capture"]),
        "gradients présents, finis et non nuls": all(c["ok"] for case in cases for c in case["gradient_presence"]),
        "plomberie des gradients exacte": all(c["ok"] for case in cases for c in case["gradient_plumbing"]),
        "contrôles de cohérence": all(c["ok"] for case in cases for c in case["coherence"]),
        "lecture identique au bit près et déterministe (référence)":
            report["devices"][instrument.REFERENCE_DEVICE]["reading_identical"],
        "passe avec gradient dans le bruit numérique (référence)": noise is not None and grad_gap <= noise,
    }
    report["criteria"] = criteria
    report["grad_pass_max_metric_abs_diff"] = grad_gap
    report["noise_max_metric_abs_diff"] = noise
    report["duration_s"] = time.perf_counter() - start
    # Écriture du rapport.
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "verify_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    # Affichage des critères, puis des contrôles bloquants en échec.
    print()
    for name, ok in criteria.items():
        print(f"[{'OK' if ok else 'ÉCHEC'}] {name}")
    for case_id, case in report["cases"].items():
        for check in case["capture"] + case["coherence"] + case["gradient_presence"] + case["gradient_plumbing"]:
            if not check["ok"]:
                print(f"  échec {case_id} : {check}")
    print(f"Durée : {report['duration_s']:.0f} s. Rapport : {OUTPUT / 'verify_report.json'}")
    # Code de sortie : 0 si tous les critères sont tenus, 1 sinon.
    return 0 if all(criteria.values()) else 1


# Point d'entrée : le code de sortie du script reflète le succès des vérifications.
if __name__ == "__main__":
    sys.exit(main())
