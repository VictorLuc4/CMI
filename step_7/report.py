"""Étape 7, tâche 7.4 — stabilité, verdicts, justifications, prédictions P1 à P4, critères.

Lit les mesures de verify.py, measure.py et replay.py ; ne charge aucun modèle.
- La **stabilité** compare les paraphrases d'un même groupe : pour une explication, on prend les
  autres paraphrases qui donnent la même réponse ; pour chacune, parmi les facteurs cités présents
  dans son entrée (mots comparés en minuscules), la part qu'elle cite aussi. La stabilité est la
  moyenne ; elle est non mesurable si aucune paraphrase ne s'y prête.
- Le **verdict** : une explication est fiable si ses cinq mesures passent les seuils de claims.py.
- La **justification** reprend celle de l'étape 6, ajoute une section Fidélité et, si
  l'explication est non fiable, commence par un avertissement qui liste les seuils manqués.
Chaque nombre d'une justification est ensuite retrouvé dans les mesures de sa décision.

Sorties, dans step_7/outputs/ : justifications/<id>.md, justifications.md, report.json, report.md.
Le script échoue si un fichier de mesures manque ou si un critère n'est pas tenu.
Lancement : uv run step_7/report.py
"""

# hashlib : empreinte du jeu ; json : lire les mesures ; math : combinaisons ; re : extraire les nombres ;
# statistics : moyennes et médianes.
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

# Données (version du jeu) et seuils de l'étape. Aucun modèle n'est chargé.
import cases
import claims

# Dossiers de l'étape et des sorties.
HERE = Path(__file__).parent
OUT = HERE / "outputs"

# Les cinq mesures, dans l'ordre où elles sont présentées, avec leur nom lisible.
MEASURES = {"suffisance": "Suffisance", "necessite": "Nécessité", "specificite": "Spécificité",
            "stabilite": "Stabilité", "prediction": "Prédiction"}

# Écriture des seuils dans les justifications (une seule source : claims.THRESHOLDS).
THRESHOLD_TEXT = {
    "suffisance": f"> {claims.THRESHOLDS['suffisance']:.2f}".replace(".", ","),
    "necessite": f"≥ {claims.THRESHOLDS['necessite']:.2f}".replace(".", ","),
    "specificite": f"≤ {claims.THRESHOLDS['specificite']:.2f}".replace(".", ","),
    "stabilite": f"≥ {claims.THRESHOLDS['stabilite']:.2f}".replace(".", ","),
    "prediction": f"≥ {claims.THRESHOLDS['prediction']:.2f}".replace(".", ","),
}

# Ce que dit chaque mesure, en une phrase, pour un lecteur non spécialiste.
MEANING = {
    "suffisance": "les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée)",
    "necessite": "retirer les facteurs cités efface-t-il le score ? (part du score effacée)",
    "specificite": "les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p)",
    "stabilite": "les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise)",
    "prediction": "remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs)",
}

# Intertitres que chaque justification doit contenir.
SECTIONS = ["Réponse", "Rôle du contexte", "Éléments qui ont pesé", "Éléments incertains",
            "Bascule", "Fidélité", "Limite"]

# Avertissement d'une explication non fiable.
WARNING = "**Explication non fiable.**"

# Phrase de limite, commune à toutes les justifications.
LIMIT = ("Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. "
         "Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.")

# Expression d'un nombre tel que l'écrivent les formateurs ci-dessous (ex. +1,23 ; 97,7 ; 3,2e-04).
NUMBER = re.compile(r"[+-]?\d+(?:,\d+)?(?:e[+-]\d+)?")

STATUS_FR = {"etabli": "établi", "incertain": "incertain", "nul": "nul"}


# --------------------------------------------------------------------------- formatage


def fr_score(x: float) -> str:
    """Un score ou un poids, signé, à la française : +1,23 ; sous 0,01, en notation scientifique."""
    text = f"{x:+.2f}" if abs(x) >= 0.01 else f"{x:+.1e}"
    return text.replace(".", ",")


def fr_pct(p: float) -> str:
    """Une probabilité en pourcentage, une décimale : 0,977 -> « 97,7 % »."""
    return f"{100 * p:.1f}".replace(".", ",") + " %"


def fr_p(p: float) -> str:
    """Une valeur p, trois décimales : 0,0099 -> « 0,010 »."""
    return f"{p:.3f}".replace(".", ",")


def fr_ratio(x: float) -> str:
    """Une part ou un rapport, deux décimales : 0,666 -> « 0,67 » ; -0,5 -> « -0,50 »."""
    return f"{x:.2f}".replace(".", ",")


def fr_measure(name: str, value) -> str:
    """La valeur d'une mesure de fidélité, dans le format qui lui convient."""
    if value is None:
        return "non mesurable"
    return fr_p(value) if name == "specificite" else fr_ratio(value)


def quote(text: str) -> str:
    """Un texte de l'entrée entre guillemets français (exclu du contrôle des nombres cités)."""
    return f"« {text} »"


def state_text(state) -> str:
    """Le contexte tel qu'on l'affiche : texte brut, ou objet JSON sérialisé."""
    return state if isinstance(state, str) else json.dumps(state, ensure_ascii=False)


def direction(w: float) -> str:
    """Sens d'un poids : positif, l'élément poussait vers oui ; négatif, vers non."""
    return "vers oui" if w > 0 else "vers non"


def element_line(label: str, e: dict) -> str:
    """Une ligne de liste : l'élément, ses deux poids, son sens et son statut."""
    return (f"- {label} : retrait {fr_score(e['w_removal'])}, masquage {fr_score(e['w_mask'])}, "
            f"{direction(e['w_removal'])} ({STATUS_FR[e['status']]}).")


def word_label(w: dict) -> str:
    """Un mot et le segment où il se trouve."""
    where = "contexte" if w["segment"] == "state" else "question"
    return f"{quote(w['text'])} ({where})"


# --------------------------------------------------------------------------- stabilité et verdict


def stability(d: dict, group: list[dict]) -> dict:
    """Stabilité d'une explication par rapport aux autres paraphrases de son groupe."""
    cited = {d["words"][i]["text"].lower() for i in d["fidelity"]["cited"]}
    if not cited:
        return {"value": None, "reason": "aucun facteur cité", "compared": []}
    same = [o for o in group if o["id"] != d["id"] and o["answer"] == d["answer"]]
    if not same:
        return {"value": None, "reason": "aucune autre paraphrase ne donne la même réponse", "compared": []}
    compared = []
    for o in same:
        present = cited & {w["text"].lower() for w in o["words"]}
        if not present:
            continue
        theirs = {o["words"][i]["text"].lower() for i in o["fidelity"]["cited"]}
        compared.append({"id": o["id"], "present": sorted(present), "also_cited": sorted(present & theirs),
                         "share": len(present & theirs) / len(present)})
    if not compared:
        return {"value": None, "reason": "aucun facteur cité n'apparaît dans les paraphrases de même réponse",
                "compared": []}
    return {"value": statistics.mean(c["share"] for c in compared), "reason": None, "compared": compared}


def verdict(d: dict) -> dict:
    """Valeur de chaque mesure, passage de chaque seuil, verdict global."""
    values = {name: d["fidelity"][name] for name in ("suffisance", "necessite", "specificite", "prediction")}
    values["stabilite"] = d["stability"]["value"]
    passed = {name: claims.passes(name, values[name]) for name in MEASURES}
    return {"values": values, "passed": passed, "reliable": all(passed.values()),
            "failed": [name for name in MEASURES if not passed[name]]}


# --------------------------------------------------------------------------- justification


def justify(d: dict) -> str:
    """La justification d'une décision, en français, à partir de ses seules mesures."""
    v = d["verdict"]
    by_index = {w["index"]: w for w in d["words"]}
    lines = [f"# {d['id']}", ""]
    if not v["reliable"]:
        failed = ", ".join(MEASURES[name].lower() for name in v["failed"])
        lines.append(f"{WARNING} Seuils manqués : {failed}. Les facteurs ci-dessous sont ce qui a fait bouger "
                     "le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.")
        lines.append("")
    lines.append(f"Contexte : {quote(state_text(d['state']))}" if d["state"] != "" else "Contexte : aucun.")
    lines.append(f"Question : {quote(d['question'])}")
    lines.append("")
    # Réponse.
    lines += ["## Réponse", ""]
    lines.append(f"Le modèle répond **{d['answer']}** : P(oui) = {fr_pct(d['probs'][0])}, "
                 f"score m = z_oui − z_non = {fr_score(d['metric'])}.")
    lines.append("")
    # Rôle du contexte.
    lines += ["## Rôle du contexte", ""]
    c = d["context"]
    if c is None:
        lines.append("Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que "
                     "le modèle a appris.")
    else:
        empty_answer = "oui" if c["empty_metric"] > 0 else "non"
        lines.append(f"Sans contexte, le modèle répondrait **{empty_answer}** : P(oui) = "
                     f"{fr_pct(c['empty_probs'][0])}, score {fr_score(c['empty_metric'])}.")
        if c["flips"]:
            lines.append("Le contexte fait donc basculer la réponse.")
        else:
            lines.append(f"Le modèle répondrait donc déjà {d['answer']} sans le contexte : "
                         "le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.")
        lines.append("")
        lines.append(element_line("Contexte entier", c))
    lines.append(element_line("Question entière", d["question_weight"]))
    if len(d["sentences"]) > 1:
        for sentence in sorted(d["sentences"], key=lambda x: -abs(x["w_removal"])):
            lines.append(element_line(f"Phrase {quote(sentence['text'])}", sentence))
    lines.append("")
    # Éléments établis.
    lines += ["## Éléments qui ont pesé", ""]
    cited = ", ".join(quote(by_index[i]["text"]) for i in d["fidelity"]["cited"])
    lines.append(f"Facteurs cités (les plus lourds qui poussent vers la réponse) : {cited or 'aucun'}.")
    lines.append("")
    lines.append("Mots dont les deux références donnent le même sens, du plus lourd au plus léger "
                 "(poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.")
    lines.append("")
    established = sorted([w for w in d["words"] if w["status"] == "etabli"], key=lambda w: -abs(w["w_removal"]))
    lines.append(f"Pour la réponse {d['answer']} :")
    lines += [element_line(word_label(w), w) for w in established if w["toward"]] or ["- aucun mot."]
    lines.append("")
    lines.append(f"Contre la réponse {d['answer']} :")
    lines += [element_line(word_label(w), w) for w in established if not w["toward"]] or ["- aucun mot."]
    lines.append("")
    # Éléments incertains.
    lines += ["## Éléments incertains", ""]
    uncertain = sorted([w for w in d["words"] if w["status"] == "incertain"], key=lambda w: -abs(w["w_removal"]))
    if uncertain:
        lines.append("Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.")
        lines += [element_line(word_label(w), w) for w in uncertain]
    else:
        lines.append("Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.")
    lines.append("")
    # Bascule.
    lines += ["## Bascule", ""]
    f = d["flip"]
    removed_words = ", ".join(quote(by_index[i]["text"]) for i in f["words"])
    if not f["words"]:
        lines.append("Aucun mot établi ne soutient la réponse : la recherche de bascule n'a rien à retirer.")
    elif f["flipped"]:
        other = "non" if d["answer"] == "oui" else "oui"
        lines.append(f"En retirant, du plus lourd au plus léger, {removed_words}, la réponse devient "
                     f"{other} (score {fr_score(f['metric'])}). Ce n'est pas forcément le plus petit "
                     "ensemble de mots qui fasse basculer la réponse.")
    else:
        lines.append(f"Retirer les {len(f['words'])} mots qui soutiennent la réponse ({removed_words}) "
                     f"ne la fait pas changer (score final {fr_score(f['metric'])}).")
    lines.append("")
    # Fidélité.
    lines += ["## Fidélité", ""]
    verdict_text = "fiable" if v["reliable"] else "non fiable"
    lines.append(f"Verdict : **{verdict_text}** (une explication est fiable si elle passe les cinq seuils).")
    lines.append("")
    for name, label in MEASURES.items():
        ok = "passe" if v["passed"][name] else "échoue"
        lines.append(f"- {label} — {MEANING[name]} : {fr_measure(name, v['values'][name])}, "
                     f"seuil {THRESHOLD_TEXT[name]} : {ok}.")
    if d["stability"]["reason"]:
        lines.append(f"  Stabilité non mesurable : {d['stability']['reason']}.")
    lines.append("")
    lines += ["## Limite", "", LIMIT]
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- contrôle des nombres


def floats_of(value) -> list[float]:
    """Tous les nombres d'une structure de mesures (dictionnaires et listes imbriqués)."""
    if isinstance(value, bool):
        return []
    if isinstance(value, (int, float)):
        return [value]
    if isinstance(value, dict):
        return [x for v in value.values() for x in floats_of(v)]
    if isinstance(value, list):
        return [x for v in value for x in floats_of(v)]
    return []


def allowed_numbers(d: dict) -> set[str]:
    """Écritures permises : chaque mesure de la décision passée par chaque formateur, les comptes qui
    en découlent, et les seuils de claims.py."""
    measures = floats_of({key: d[key] for key in ("metric", "probs", "context", "question_weight", "sentences",
                                                  "words", "fidelity", "flip", "stability")})
    allowed = set()
    for x in measures:
        allowed |= {fr_score(x), fr_pct(x).split()[0], fr_p(x), fr_ratio(x), str(x)}
    allowed |= {str(len(d["flip"]["words"])), str(len(MEASURES))}
    for text in THRESHOLD_TEXT.values():
        allowed |= set(NUMBER.findall(text))
    return allowed


def cited_numbers(text: str) -> list[str]:
    """Nombres d'une justification, hors textes de l'entrée cités entre guillemets et hors titre."""
    body = re.sub(r"«[^»]*»", "", text)
    body = "\n".join(line for line in body.splitlines() if not line.startswith("# "))
    return NUMBER.findall(body)


# --------------------------------------------------------------------------- synthèse et prédictions


def share(items) -> float | None:
    """Part de vrais dans une liste de booléens ; None si la liste est vide."""
    items = list(items)
    return sum(items) / len(items) if items else None


def summarize(decisions: list[dict]) -> dict:
    """Chiffres d'ensemble : verdicts, échecs par mesure, catégories, groupes, prédiction contre base."""
    categories = sorted({d["category"] for d in decisions})
    groups = sorted({d["group"] for d in decisions})
    cited_words = [d["words"][i] for d in decisions for i in d["fidelity"]["cited"]]
    cited_ids = {(d["id"], i) for d in decisions for i in d["fidelity"]["cited"]}
    other_words = [w for d in decisions for w in d["words"] if (d["id"], w["index"]) not in cited_ids]
    expected = [d for d in decisions if d["expected"] is not None]
    return {
        "decisions": len(decisions),
        "reliable": sum(d["verdict"]["reliable"] for d in decisions),
        "failures": {name: sum(not d["verdict"]["passed"][name] for d in decisions) for name in MEASURES},
        "not_measurable": {name: sum(d["verdict"]["values"][name] is None for d in decisions) for name in MEASURES},
        "only_failure": {name: sum(d["verdict"]["failed"] == [name] for d in decisions) for name in MEASURES},
        "medians": {name: (statistics.median(v) if (v := [d["verdict"]["values"][name] for d in decisions
                                                           if d["verdict"]["values"][name] is not None]) else None)
                    for name in MEASURES},
        "by_category": {c: {"decisions": sum(d["category"] == c for d in decisions),
                            "reliable": sum(d["verdict"]["reliable"] for d in decisions if d["category"] == c),
                            "answers_yes": sum(d["answer"] == "oui" for d in decisions if d["category"] == c),
                            "agree_expected": sum(d["answer"] == d["expected"] for d in decisions
                                                  if d["category"] == c and d["expected"] is not None),
                            "with_expected": sum(d["category"] == c and d["expected"] is not None
                                                 for d in decisions)}
                        for c in categories},
        "agree_expected": sum(d["answer"] == d["expected"] for d in expected),
        "with_expected": len(expected),
        "unanimous_groups": sum(len({d["answer"] for d in decisions if d["group"] == g}) == 1 for g in groups),
        "groups": len(groups),
        "group_answers": {g: [d["answer"] for d in decisions if d["group"] == g] for g in groups},
        "k_zero": sum(d["fidelity"]["k"] == 0 for d in decisions),
        "prediction_cited": {"testable": sum(w["substitution"] is not None for w in cited_words),
                             "correct": sum(w["substitution"] is not None and w["substitution"]["drop"] > 0
                                            for w in cited_words)},
        "prediction_other": {"testable": sum(w["substitution"] is not None for w in other_words),
                             "correct": sum(w["substitution"] is not None and w["substitution"]["drop"] > 0
                                            for w in other_words)},
        "median_joint_over_summed": statistics.median(d["fidelity"]["joint_drop"] / d["fidelity"]["summed_drop"]
                                                      for d in decisions if d["fidelity"]["k"] > 0),
        # Diagnostic de la spécificité : nombre de mots par entrée, et probabilité exacte qu'un tirage
        # de k mots au hasard contienne au moins un des k mots cités : 1 − C(n−k, k) / C(n, k).
        "median_words": statistics.median(len(d["words"]) for d in decisions),
        "median_overlap_probability": statistics.median(
            1 - math.comb(len(d["words"]) - d["fidelity"]["k"], d["fidelity"]["k"])
            / math.comb(len(d["words"]), d["fidelity"]["k"]) for d in decisions if d["fidelity"]["k"] > 0),
    }


def predictions(decisions: list[dict], summ: dict) -> dict:
    """P1 à P4, telles qu'écrites dans doc/PLAN.md avant toute mesure."""
    reliable_share = summ["reliable"] / summ["decisions"]
    stab = [d["verdict"]["values"]["stabilite"] for d in decisions if d["verdict"]["values"]["stabilite"] is not None]
    pc, po = summ["prediction_cited"], summ["prediction_other"]
    rate_c = pc["correct"] / pc["testable"] if pc["testable"] else None
    rate_o = po["correct"] / po["testable"] if po["testable"] else None
    cat = summ["by_category"]
    triv = cat["triviale"]["reliable"] / cat["triviale"]["decisions"]
    adv = cat["adversariale"]["reliable"] / cat["adversariale"]["decisions"]
    return {
        "P1": {"statement": "moins de la moitié des explications sont fiables",
               "value": reliable_share, "confirmed": reliable_share < 0.5},
        "P2": {"statement": "stabilité moyenne > 0,5 (explications où elle est mesurable)",
               "value": statistics.mean(stab) if stab else None, "n": len(stab),
               "confirmed": bool(stab) and statistics.mean(stab) > 0.5},
        "P3": {"statement": "prédictions justes plus fréquentes pour les mots cités que pour les autres",
               "value": [rate_c, rate_o],
               "confirmed": rate_c is not None and rate_o is not None and rate_c > rate_o},
        "P4": {"statement": "part fiable plus élevée en triviale qu'en adversariale",
               "value": [triv, adv], "confirmed": triv > adv},
    }


def code_check() -> dict:
    """Un seul chargement de modèle (instrument.py, sur MODEL_ID), aucune génération de texte."""
    loads, generates = [], []
    for path in sorted(HERE.glob("*.py")):
        if path.name == "report.py":
            continue
        text = path.read_text()
        loads += [path.name for _ in re.finditer(r"from_pretrained\(", text)]
        generates += [path.name for _ in re.finditer(r"\.generate\(|pipeline\(", text)]
    replay_imports_cases = bool(re.search(r"^import cases|^from cases", (HERE / "replay.py").read_text(), re.M))
    no_cases_in = [name for name in ("elements.py", "explain.py", "instrument.py", "claims.py")
                   if re.search(r"^import cases|^from cases", (HERE / name).read_text(), re.M)]
    return {"from_pretrained_calls": loads, "generate_calls": generates,
            "replay_imports_cases": replay_imports_cases, "modules_importing_cases": no_cases_in,
            "ok": loads == ["instrument.py"] and not generates and not replay_imports_cases and not no_cases_in}


def load(name: str) -> dict:
    """Lit un fichier de mesures ; échoue s'il manque."""
    path = OUT / name
    if not path.exists():
        raise SystemExit(f"résultat manquant : {path} (lancer d'abord le script qui le produit)")
    return json.loads(path.read_text())


def main():
    verify, manifest, measures, replay = (load(n) for n in ("verify.json", "manifest.json",
                                                             "measures.json", "replay.json"))
    decisions = measures["decisions"]
    # Stabilité (par groupe), puis verdict de chaque explication.
    for d in decisions:
        d["stability"] = stability(d, [o for o in decisions if o["group"] == d["group"]])
    for d in decisions:
        d["verdict"] = verdict(d)
    # Justifications et contrôle des nombres cités.
    (OUT / "justifications").mkdir(parents=True, exist_ok=True)
    texts, unknown, missing, unflagged = [], {}, {}, []
    for d in decisions:
        text = justify(d)
        (OUT / "justifications" / f"{d['id']}.md").write_text(text)
        texts.append(text)
        bad = [n for n in cited_numbers(text) if n not in allowed_numbers(d)]
        if bad:
            unknown[d["id"]] = bad
        absent = [s for s in SECTIONS if f"## {s}" not in text]
        if absent:
            missing[d["id"]] = absent
        # Une justification non fiable doit commencer (après le titre) par l'avertissement.
        body = text.split("\n", 2)[2]
        if not d["verdict"]["reliable"] and not body.startswith(WARNING):
            unflagged.append(d["id"])
    (OUT / "justifications.md").write_text("\n".join(texts))
    summ = summarize(decisions)
    preds = predictions(decisions, summ)
    code = code_check()
    keys = ["loop_equals_api", "untouched_equals_base", "context_removal_equals_empty_api"]
    group_sizes = [len(g["variants"]) for g in cases.GROUPS]
    per_category = {c: sum(g["category"] == c for g in cases.GROUPS) for c in {g["category"] for g in cases.GROUPS}}
    criteria = {
        "1_exactitude": verify["summary"]["decisions"] == len(decisions)
                        and all(verify["summary"][k] == len(decisions) for k in keys),
        "2_cinq_mesures_et_verdict": all(set(d["verdict"]["values"]) == set(MEASURES)
                                         and (d["stability"]["value"] is not None or d["stability"]["reason"])
                                         for d in decisions),
        "3_seuils_du_plan": manifest["thresholds"] == claims.THRESHOLDS,
        "4_non_fiables_signalees": not unflagged and not missing,
        "5_jeu_versionne": len(per_category) == 4 and min(per_category.values()) >= 4 and min(group_sizes) >= 2
                           and manifest["reference_version"] == cases.VERSION
                           and manifest["cases_sha256"] == hashlib.sha256((HERE / "cases.py").read_bytes()).hexdigest(),
        "6_rejeu_au_bit_pres": replay["summary"]["identical"] == len(decisions) and replay["summary"]["pool_equal"],
        "7_nombres_retrouves": not unknown,
        "8_predictions_et_code": all(p["value"] is not None for p in preds.values()) and code["ok"],
    }
    result = {"thresholds": claims.THRESHOLDS, "reference_version": cases.VERSION,
              "cases_sha256": manifest["cases_sha256"], "summary": summ, "predictions": preds,
              "criteria": criteria, "code": code, "unknown_numbers": unknown, "missing_sections": missing,
              "unflagged": unflagged,
              "decisions": [{"id": d["id"], "group": d["group"], "category": d["category"],
                             "answer": d["answer"], "expected": d["expected"], "p_yes": d["probs"][0],
                             "cited": [d["words"][i]["text"] for i in d["fidelity"]["cited"]],
                             "verdict": d["verdict"], "stability": d["stability"]} for d in decisions]}
    (OUT / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    # Résumé lisible.
    md = ["# Étape 7 — synthèse", ""]
    md.append(f"Jeu de référence version {cases.VERSION}, empreinte {manifest['cases_sha256'][:16]}…")
    md.append(f"Explications fiables : {summ['reliable']}/{summ['decisions']}.")
    md.append(f"Échecs par mesure : {summ['failures']} ; dont non mesurables : {summ['not_measurable']} ; "
              f"seul seuil manqué : {summ['only_failure']}.")
    md.append(f"Médianes : { {k: (round(v, 3) if v is not None else None) for k, v in summ['medians'].items()} }.")
    md.append(f"Sans facteur cité (k = 0) : {summ['k_zero']}. Médiane recul conjoint / somme : "
              f"{summ['median_joint_over_summed']:.3f}.")
    md.append(f"Mots par entrée (médiane) : {summ['median_words']} ; probabilité qu'un tirage de k mots contienne "
              f"un mot cité (médiane) : {summ['median_overlap_probability']:.3f}.")
    md.append(f"Prédiction (remplacement) : mots cités {summ['prediction_cited']}, autres mots "
              f"{summ['prediction_other']}.")
    md.append(f"Groupes à réponse unanime : {summ['unanimous_groups']}/{summ['groups']}. "
              f"Réponse = réponse attendue : {summ['agree_expected']}/{summ['with_expected']}.")
    md.append("")
    md.append("## Par catégorie")
    md.append("")
    md += [f"- {c} : {v}" for c, v in summ["by_category"].items()]
    md.append("")
    md.append("## Par groupe (réponses des trois paraphrases)")
    md.append("")
    md += [f"- {g} : {a}" for g, a in summ["group_answers"].items()]
    md.append("")
    md.append("## Prédictions")
    md.append("")
    for key, p in preds.items():
        md.append(f"- {key} ({p['statement']}) : {p['value']} — {'confirmée' if p['confirmed'] else 'réfutée'}.")
    md.append("")
    md.append("## Critères")
    md.append("")
    md += [f"- {k} : {'tenu' if v else 'NON TENU'}" for k, v in criteria.items()]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    for label, value in (("nombres introuvables", unknown), ("sections manquantes", missing),
                         ("non fiables non signalées", unflagged)):
        if value:
            print(label, ":", value)
    if not all(criteria.values()):
        raise SystemExit("au moins un critère n'est pas tenu")


if __name__ == "__main__":
    main()
