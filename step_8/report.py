"""Étape 8, tâche 8.4 — stabilité, verdicts des deux explications, justifications, prédictions, critères.

Lit les mesures de verify.py, measure.py et replay.py ; ne charge aucun modèle.
- **Stabilité de l'explication par phrase** : part des autres paraphrases de même réponse qui citent
  le même fait (étiquette des données). Non mesurable si aucune ne donne la même réponse.
- **Stabilité de l'explication par mot** : celle de l'étape 7 (facteurs cités présents dans une
  paraphrase de même réponse, en minuscules, et part qu'elle cite aussi ; moyenne).
- **Verdict** : fiable si les cinq mesures passent les seuils de claims.py (un jeu par méthode).
- **Justification** : par phrase, avec une section Fidélité, la comparaison au verdict par mot, et
  l'avertissement en tête si l'explication par phrase est non fiable.
Chaque nombre d'une justification est retrouvé dans les mesures de sa décision.

Sorties, dans step_8/outputs/ : justifications/<id>.md, justifications.md, report.json, report.md.
Le script échoue si un fichier de mesures manque ou si un critère n'est pas tenu.
Lancement : uv run step_8/report.py
"""

# hashlib : empreinte du jeu ; json : lire les mesures ; re : extraire les nombres ;
# statistics : moyennes et médianes.
import hashlib
import json
import re
import statistics
from pathlib import Path

# Données (version du jeu) et seuils de l'étape. Aucun modèle n'est chargé.
import cases
import claims

# Dossiers de l'étape et des sorties.
HERE = Path(__file__).parent
OUT = HERE / "outputs"

# Les cinq mesures, dans l'ordre de présentation, avec leur nom lisible.
MEASURES = {"suffisance": "Suffisance", "necessite": "Nécessité", "specificite": "Spécificité",
            "stabilite": "Stabilité", "prediction": "Prédiction"}

# Ce que dit chaque mesure de l'explication par phrase, pour un lecteur non spécialiste.
MEANING = {
    "suffisance": "le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée)",
    "necessite": "retirer la phrase citée efface-t-il le score ? (part du score effacée)",
    "specificite": "la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée)",
    "stabilite": "les paraphrases du dossier citent-elles le même fait ? (part des paraphrases)",
    "prediction": "remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non)",
}

# Intertitres que chaque justification doit contenir.
SECTIONS = ["Réponse", "Rôle du contexte", "Phrases qui ont pesé", "Bascule", "Fidélité",
            "Comparaison avec l'explication par mot", "Limite"]

# Avertissement d'une explication non fiable.
WARNING = "**Explication non fiable.**"

# Phrase de limite, commune à toutes les justifications.
LIMIT = ("Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. "
         "Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.")

# Rôle d'un fait, en clair.
ROLE_FR = {"pour": "un fait en faveur du oui", "contre": "un fait en faveur du non",
           "neutre": "un fait sans rapport avec la question"}

STATUS_FR = {"etabli": "établi", "incertain": "incertain", "nul": "nul"}

# Expression d'un nombre tel que l'écrivent les formateurs ci-dessous (ex. +1,23 ; 97,7 ; 3,2e-04).
NUMBER = re.compile(r"[+-]?\d+(?:,\d+)?(?:e[+-]\d+)?")


# --------------------------------------------------------------------------- formatage


def fr_score(x: float) -> str:
    """Un score ou un poids, signé, à la française : +1,23 ; sous 0,01, en notation scientifique."""
    text = f"{x:+.2f}" if abs(x) >= 0.01 else f"{x:+.1e}"
    return text.replace(".", ",")


def fr_pct(p: float) -> str:
    """Une probabilité en pourcentage, une décimale : 0,977 -> « 97,7 % »."""
    return f"{100 * p:.1f}".replace(".", ",") + " %"


def fr_ratio(x: float) -> str:
    """Une part ou un rapport, deux décimales : 0,666 -> « 0,67 »."""
    return f"{x:.2f}".replace(".", ",")


def fr_p(p: float) -> str:
    """Une valeur p, trois décimales."""
    return f"{p:.3f}".replace(".", ",")


def threshold_text(name: str, thresholds: dict) -> str:
    """Le seuil d'une mesure, avec son sens de comparaison : « > 0,00 », « ≤ 0,50 »…"""
    sign = ">" if name == "suffisance" else ("≤" if name == "specificite" else "≥")
    return f"{sign} {thresholds[name]:.2f}".replace(".", ",")


def quote(text: str) -> str:
    """Un texte de l'entrée entre guillemets français (exclu du contrôle des nombres cités)."""
    return f"« {text} »"


def direction(w: float) -> str:
    """Sens d'un poids : positif, l'élément poussait vers oui ; négatif, vers non."""
    return "vers oui" if w > 0 else "vers non"


def element_line(label: str, e: dict) -> str:
    """Une ligne de liste : l'élément, ses deux poids, son sens et son statut."""
    return (f"- {label} : retrait {fr_score(e['w_removal'])}, masquage {fr_score(e['w_mask'])}, "
            f"{direction(e['w_removal'])} ({STATUS_FR[e['status']]}).")


# --------------------------------------------------------------------------- stabilité et verdict


def sentence_stability(d: dict, group: list[dict]) -> dict:
    """Part des autres paraphrases de même réponse qui citent le même fait."""
    if not d["fidelity"]["cited"]:
        return {"value": None, "reason": "aucune phrase citée", "compared": []}
    fact = d["sentences"][d["fidelity"]["cited"][0]]["fact"]
    same = [o for o in group if o["id"] != d["id"] and o["answer"] == d["answer"]]
    if not same:
        return {"value": None, "reason": "aucune autre paraphrase ne donne la même réponse", "compared": []}
    compared = [{"id": o["id"], "cited_fact": (o["sentences"][o["fidelity"]["cited"][0]]["fact"]
                                               if o["fidelity"]["cited"] else None)} for o in same]
    for c in compared:
        c["same"] = c["cited_fact"] == fact
    return {"value": sum(c["same"] for c in compared) / len(compared), "reason": None, "compared": compared}


def word_stability(d: dict, group: list[dict]) -> dict:
    """Stabilité de l'explication par mot, définie à l'étape 7."""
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
        compared.append({"id": o["id"], "present": sorted(present), "share": len(present & theirs) / len(present)})
    if not compared:
        return {"value": None, "reason": "aucun facteur cité n'apparaît dans les paraphrases de même réponse",
                "compared": []}
    return {"value": statistics.mean(c["share"] for c in compared), "reason": None, "compared": compared}


def verdict(d: dict, thresholds: dict) -> dict:
    """Valeur de chaque mesure, passage de chaque seuil, verdict global."""
    values = {name: d["fidelity"][name] for name in ("suffisance", "necessite", "specificite", "prediction")}
    values["stabilite"] = d["stability"]["value"]
    passed = {name: claims.passes(name, values[name], thresholds) for name in MEASURES}
    return {"values": values, "passed": passed, "reliable": all(passed.values()),
            "failed": [name for name in MEASURES if not passed[name]]}


# --------------------------------------------------------------------------- justification


def justify(d: dict, w: dict) -> str:
    """Justification par phrase d'une décision `d`, avec en comparaison l'explication par mot `w`."""
    v = d["verdict"]
    lines = [f"# {d['id']}", ""]
    if not v["reliable"]:
        failed = ", ".join(MEASURES[name].lower() for name in v["failed"])
        lines.append(f"{WARNING} Seuils manqués : {failed}. La phrase citée est celle qui a le plus fait "
                     "bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.")
        lines.append("")
    lines.append(f"Question : {quote(d['question'])}")
    lines.append("")
    lines.append("Dossier :")
    lines += [f"- {quote(x['text'])}" for x in d["sentences"]]
    lines.append("")
    lines += ["## Réponse", ""]
    lines.append(f"Le modèle répond **{d['answer']}** : P(oui) = {fr_pct(d['probs'][0])}, "
                 f"score m = z_oui − z_non = {fr_score(d['metric'])}.")
    lines.append("")
    lines += ["## Rôle du contexte", ""]
    c = d["context"]
    empty_answer = "oui" if c["empty_metric"] > 0 else "non"
    lines.append(f"Sans dossier, le modèle répondrait **{empty_answer}** : P(oui) = "
                 f"{fr_pct(c['empty_probs'][0])}, score {fr_score(c['empty_metric'])}.")
    lines.append("Le dossier fait donc basculer la réponse." if c["flips"] else
                 f"Le modèle répondrait donc déjà {d['answer']} sans le dossier : le dossier ne fait pas "
                 "basculer la réponse, il la renforce ou l'affaiblit.")
    lines.append("")
    lines.append(element_line("Dossier entier", c))
    lines.append(element_line("Question entière", d["question_weight"]))
    lines.append("")
    lines += ["## Phrases qui ont pesé", ""]
    if d["fidelity"]["cited"]:
        cited = d["sentences"][d["fidelity"]["cited"][0]]
        lines.append(f"Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux "
                     f"références d'accord) : {quote(cited['text'])}. C'est {ROLE_FR[cited['role']]}.")
    else:
        lines.append("Aucune phrase établie ne pousse vers la réponse : aucune phrase n'est citée.")
    lines.append("")
    lines.append("Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif "
                 "poussait vers oui, un poids négatif vers non.")
    lines += [element_line(quote(x["text"]), x)
              for x in sorted(d["sentences"], key=lambda x: -abs(x["w_removal"]))]
    lines.append("")
    lines += ["## Bascule", ""]
    f = d["flip"]
    removed = ", ".join(quote(d["sentences"][i]["text"]) for i in f["sentences"])
    if not f["sentences"]:
        lines.append("Aucune phrase établie ne soutient la réponse : la recherche de bascule n'a rien à retirer.")
    elif f["flipped"]:
        other = "non" if d["answer"] == "oui" else "oui"
        lines.append(f"En retirant, de la plus lourde à la plus légère, {removed}, la réponse devient {other} "
                     f"(score {fr_score(f['metric'])}).")
    elif len(f["sentences"]) == 1:
        lines.append(f"Retirer la seule phrase qui soutient la réponse ({removed}) ne la fait pas changer "
                     f"(score final {fr_score(f['metric'])}).")
    else:
        lines.append(f"Retirer les {len(f['sentences'])} phrases qui soutiennent la réponse ({removed}) ne la fait "
                     f"pas changer (score final {fr_score(f['metric'])}).")
    lines.append("")
    lines += ["## Fidélité", ""]
    lines.append(f"Verdict : **{'fiable' if v['reliable'] else 'non fiable'}** (une explication est fiable si elle "
                 "passe les cinq seuils).")
    lines.append("")
    for name, label in MEASURES.items():
        value = v["values"][name]
        shown = "non mesurable" if value is None else fr_ratio(value)
        ok = "passe" if v["passed"][name] else "échoue"
        lines.append(f"- {label} — {MEANING[name]} : {shown}, seuil "
                     f"{threshold_text(name, claims.SENTENCE_THRESHOLDS)} : {ok}.")
    if d["stability"]["reason"]:
        lines.append(f"  Stabilité non mesurable : {d['stability']['reason']}.")
    lines.append("")
    lines += ["## Comparaison avec l'explication par mot", ""]
    words = ", ".join(quote(w["words"][i]["text"]) for i in w["fidelity"]["cited"]) or "aucun"
    wv = w["verdict"]
    failed = ", ".join(MEASURES[name].lower() for name in wv["failed"]) or "aucun"
    lines.append(f"L'explication par mot (étape 7) cite {words}. Verdict : "
                 f"**{'fiable' if wv['reliable'] else 'non fiable'}** ; seuils manqués : {failed}.")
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
    """Écritures permises : chaque mesure de l'explication par phrase passée par chaque formateur, les
    comptes qui en découlent, et les seuils de claims.py."""
    measures = floats_of({key: d[key] for key in ("metric", "probs", "context", "question_weight", "sentences",
                                                  "fidelity", "flip", "stability")})
    allowed = set()
    for x in measures:
        allowed |= {fr_score(x), fr_pct(x).split()[0], fr_ratio(x), fr_p(x), str(x)}
    allowed |= {str(len(d["flip"]["sentences"])), str(len(MEASURES))}
    for name in MEASURES:
        allowed |= set(NUMBER.findall(threshold_text(name, claims.SENTENCE_THRESHOLDS)))
    return allowed


def cited_numbers(text: str) -> list[str]:
    """Nombres d'une justification, hors textes de l'entrée cités entre guillemets et hors titre."""
    body = re.sub(r"«[^»]*»", "", text)
    body = "\n".join(line for line in body.splitlines() if not line.startswith("# "))
    return NUMBER.findall(body)


# --------------------------------------------------------------------------- synthèse et prédictions


def method_summary(decisions: list[dict]) -> dict:
    """Verdicts, échecs par mesure et médianes d'une méthode."""
    return {
        "reliable": sum(d["verdict"]["reliable"] for d in decisions),
        "reliable_ids": [d["id"] for d in decisions if d["verdict"]["reliable"]],
        "failures": {n: sum(not d["verdict"]["passed"][n] for d in decisions) for n in MEASURES},
        "not_measurable": {n: sum(d["verdict"]["values"][n] is None for d in decisions) for n in MEASURES},
        "only_failure": {n: sum(d["verdict"]["failed"] == [n] for d in decisions) for n in MEASURES},
        "medians": {n: (statistics.median(v) if (v := [d["verdict"]["values"][n] for d in decisions
                                                       if d["verdict"]["values"][n] is not None]) else None)
                    for n in MEASURES},
        "by_domain": {dom: sum(d["verdict"]["reliable"] for d in decisions if d["domain"] == dom)
                      for dom in sorted({d["domain"] for d in decisions})},
    }


def main():
    files = {}
    for name in ("verify.json", "manifest.json", "measures.json", "replay.json"):
        path = OUT / name
        if not path.exists():
            raise SystemExit(f"résultat manquant : {path} (lancer d'abord le script qui le produit)")
        files[name] = json.loads(path.read_text())
    verify, manifest, measures, replay = (files[n] for n in ("verify.json", "manifest.json",
                                                              "measures.json", "replay.json"))
    sent, words = measures["sentences"], measures["words"]
    word_by_id = {w["id"]: w for w in words}
    # Stabilité (par groupe), puis verdicts des deux méthodes.
    for d in sent:
        d["stability"] = sentence_stability(d, [o for o in sent if o["group"] == d["group"]])
    for w in words:
        w["stability"] = word_stability(w, [o for o in words if o["group"] == w["group"]])
    for d in sent:
        d["verdict"] = verdict(d, claims.SENTENCE_THRESHOLDS)
    for w in words:
        w["verdict"] = verdict(w, claims.THRESHOLDS)
    # Justifications et contrôle des nombres cités.
    (OUT / "justifications").mkdir(parents=True, exist_ok=True)
    texts, unknown, missing, unflagged = [], {}, {}, []
    for d in sent:
        text = justify(d, word_by_id[d["id"]])
        (OUT / "justifications" / f"{d['id']}.md").write_text(text)
        texts.append(text)
        # Les nombres de la section de comparaison viennent de l'explication par mot : aucun n'y est cité.
        bad = [n for n in cited_numbers(text) if n not in allowed_numbers(d)]
        if bad:
            unknown[d["id"]] = bad
        absent = [s for s in SECTIONS if f"## {s}" not in text]
        if absent:
            missing[d["id"]] = absent
        if not d["verdict"]["reliable"] and not text.split("\n", 2)[2].startswith(WARNING):
            unflagged.append(d["id"])
    (OUT / "justifications.md").write_text("\n".join(texts))
    # Synthèse.
    cited = [d["sentences"][d["fidelity"]["cited"][0]] | {"answer": d["answer"]} for d in sent if d["fidelity"]["cited"]]
    non_neutral = [c for c in cited if c["role"] != "neutre"]
    coherent = [c for c in non_neutral if (c["role"] == "pour") == (c["answer"] == "oui")]
    cited_keys = {(d["id"], d["fidelity"]["cited"][0]) for d in sent if d["fidelity"]["cited"]}
    other_sent = [x for d in sent for x in d["sentences"] if (d["id"], x["index"]) not in cited_keys]
    groups = sorted({d["group"] for d in sent})
    summ = {
        "decisions": len(sent),
        "sentences": method_summary(sent),
        "words": method_summary(words),
        "cited_roles": {r: sum(c["role"] == r for c in cited) for r in ("pour", "contre", "neutre")},
        "cited_count": len(cited),
        "cited_coherent_with_answer": len(coherent),
        "cited_non_neutral": len(non_neutral),
        "neutral_sentences_established": sum(x["role"] == "neutre" and x["status"] == "etabli"
                                             for d in sent for x in d["sentences"]),
        "neutral_sentences": sum(x["role"] == "neutre" for d in sent for x in d["sentences"]),
        "median_abs_w_removal_by_role": {r: statistics.median(abs(x["w_removal"]) for d in sent
                                                              for x in d["sentences"] if x["role"] == r)
                                         for r in ("pour", "contre", "neutre")},
        "prediction_cited": [sum(c["substitution"]["drop"] > 0 for c in cited), len(cited)],
        "prediction_other": [sum(x["substitution"]["drop"] > 0 for x in other_sent), len(other_sent)],
        "agree_expected": sum(d["answer"] == d["expected"] for d in sent),
        "answers_yes": sum(d["answer"] == "oui" for d in sent),
        "context_flips": sum(d["context"]["flips"] for d in sent),
        "unanimous_groups": sum(len({d["answer"] for d in sent if d["group"] == g}) == 1 for g in groups),
        "groups": len(groups),
        "group_answers": {g: [d["answer"] for d in sent if d["group"] == g] for g in groups},
        "group_expected": {g["id"]: g["expected"] for g in cases.GROUPS},
        "by_domain_agree": {dom: [sum(d["answer"] == d["expected"] for d in sent if d["domain"] == dom),
                                  sum(d["domain"] == dom for d in sent)]
                            for dom in sorted({d["domain"] for d in sent})},
    }
    stab = [d["verdict"]["values"]["stabilite"] for d in sent if d["verdict"]["values"]["stabilite"] is not None]
    preds = {
        "P1": {"statement": "l'explication par phrase est fiable plus souvent que l'explication par mot",
               "value": [summ["sentences"]["reliable"], summ["words"]["reliable"]],
               "confirmed": summ["sentences"]["reliable"] > summ["words"]["reliable"]},
        "P2": {"statement": "la phrase citée n'est pas neutre dans plus de la moitié des décisions",
               "value": [len(non_neutral), len(sent)], "confirmed": len(non_neutral) > len(sent) / 2},
        "P3": {"statement": "stabilité moyenne de l'explication par phrase > 0,5",
               "value": statistics.mean(stab) if stab else None, "n": len(stab),
               "confirmed": bool(stab) and statistics.mean(stab) > 0.5},
        "P4": {"statement": "phrase citée non neutre : son rôle va dans le sens de la réponse dans plus de la moitié",
               "value": [len(coherent), len(non_neutral)],
               "confirmed": bool(non_neutral) and len(coherent) > len(non_neutral) / 2},
    }
    # Contrôle du code : un seul chargement de modèle, aucune génération, rejeu sans cases.py.
    loads, generates = [], []
    for path in sorted(HERE.glob("*.py")):
        if path.name == "report.py":
            continue
        text = path.read_text()
        loads += [path.name for _ in re.finditer(r"from_pretrained\(", text)]
        generates += [path.name for _ in re.finditer(r"\.generate\(|pipeline\(", text)]
    importing_cases = [n for n in ("replay.py", "elements.py", "explain_sentences.py", "explain_words.py",
                                   "instrument.py", "claims.py")
                       if re.search(r"^import cases|^from cases", (HERE / n).read_text(), re.M)]
    code = {"from_pretrained_calls": loads, "generate_calls": generates, "importing_cases": importing_cases,
            "ok": loads == ["instrument.py"] and not generates and not importing_cases}
    keys = ["loop_equals_api", "untouched_equals_base", "context_removal_equals_empty_api", "split_matches_data"]
    domains = {g["domain"] for g in cases.GROUPS}
    shape_ok = (len(domains) == 4 and all(sum(g["domain"] == dom for g in cases.GROUPS) == 3 for dom in domains)
                and all(len(g["variants"]) == 3 and all(len(v["sentences"]) == 4 for v in g["variants"])
                        for g in cases.GROUPS))
    criteria = {
        "1_exactitude_et_decoupage": verify["summary"]["decisions"] == len(sent)
                                     and all(verify["summary"][k] == len(sent) for k in keys),
        "2_deux_explications_cinq_mesures": all(
            set(x["verdict"]["values"]) == set(MEASURES)
            and (x["stability"]["value"] is not None or x["stability"]["reason"]) for x in sent + words),
        "3_seuils_du_plan": manifest["thresholds"] == {"mots": claims.THRESHOLDS, "phrases": claims.SENTENCE_THRESHOLDS},
        "4_non_fiables_signalees": not unflagged and not missing,
        "5_jeu_versionne": shape_ok and manifest["reference_version"] == cases.VERSION
                           and manifest["cases_sha256"] == hashlib.sha256((HERE / "cases.py").read_bytes()).hexdigest(),
        "6_rejeu_au_bit_pres": replay["summary"]["sentences_identical"] == len(sent)
                               and replay["summary"]["words_identical"] == len(sent) and replay["summary"]["pools_equal"],
        "7_nombres_retrouves": not unknown,
        "8_predictions_et_code": all(p["value"] is not None for p in preds.values()) and code["ok"],
    }
    result = {"thresholds": {"mots": claims.THRESHOLDS, "phrases": claims.SENTENCE_THRESHOLDS},
              "reference_version": cases.VERSION, "cases_sha256": manifest["cases_sha256"], "summary": summ,
              "predictions": preds, "criteria": criteria, "code": code, "unknown_numbers": unknown,
              "missing_sections": missing, "unflagged": unflagged,
              "decisions": [{"id": d["id"], "group": d["group"], "domain": d["domain"], "answer": d["answer"],
                             "expected": d["expected"], "p_yes": d["probs"][0],
                             "cited_sentence": (d["sentences"][d["fidelity"]["cited"][0]]["text"]
                                                if d["fidelity"]["cited"] else None),
                             "cited_fact": (d["sentences"][d["fidelity"]["cited"][0]]["fact"]
                                            if d["fidelity"]["cited"] else None),
                             "cited_role": (d["sentences"][d["fidelity"]["cited"][0]]["role"]
                                            if d["fidelity"]["cited"] else None),
                             "sentence_verdict": d["verdict"], "sentence_stability": d["stability"],
                             "cited_words": [word_by_id[d["id"]]["words"][i]["text"]
                                             for i in word_by_id[d["id"]]["fidelity"]["cited"]],
                             "word_verdict": word_by_id[d["id"]]["verdict"]} for d in sent]}
    (OUT / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    md = ["# Étape 8 — synthèse", ""]
    md.append(f"Jeu de référence version {cases.VERSION}, empreinte {manifest['cases_sha256'][:16]}…")
    for label, key in (("Explication par phrase", "sentences"), ("Explication par mot", "words")):
        s = summ[key]
        md.append(f"{label} : fiables {s['reliable']}/{summ['decisions']} {s['reliable_ids']} ; échecs {s['failures']} ; "
                  f"non mesurables {s['not_measurable']} ; seul seuil manqué {s['only_failure']} ; "
                  f"médianes { {k: (round(v, 3) if v is not None else None) for k, v in s['medians'].items()} } ; "
                  f"fiables par domaine {s['by_domain']}.")
    md.append(f"Rôle de la phrase citée : {summ['cited_roles']} sur {summ['cited_count']} ; non neutre et dans le sens "
              f"de la réponse : {summ['cited_coherent_with_answer']}/{summ['cited_non_neutral']}.")
    md.append(f"Phrases neutres à poids établi : {summ['neutral_sentences_established']}/{summ['neutral_sentences']} ; "
              f"médiane |w_R| par rôle : { {k: round(v, 3) for k, v in summ['median_abs_w_removal_by_role'].items()} }.")
    md.append(f"Prédiction par remplacement de phrase : citée {summ['prediction_cited']}, autres {summ['prediction_other']}.")
    md.append(f"Réponses oui : {summ['answers_yes']}/{summ['decisions']} ; réponse = réponse attendue : "
              f"{summ['agree_expected']}/{summ['decisions']}, par domaine {summ['by_domain_agree']} ; le dossier fait "
              f"basculer la réponse : {summ['context_flips']} ; groupes unanimes : {summ['unanimous_groups']}/{summ['groups']}.")
    md.append("")
    md.append("## Par groupe (réponse attendue : réponses des trois paraphrases)")
    md.append("")
    md += [f"- {g} ({summ['group_expected'][g]}) : {a}" for g, a in summ["group_answers"].items()]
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
