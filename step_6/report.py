"""Étape 6, tâche 6.3 — justifications en français, prédictions P1 à P4, critères de sortie.

Lit les mesures de verify.py et weights.py ; ne charge aucun modèle. Pour chaque décision, écrit
une justification par gabarit : chaque phrase est remplie avec des nombres lus dans les mesures,
et aucun nombre n'est écrit à la main. Le script vérifie ensuite que chaque nombre d'une
justification se retrouve dans les mesures de cette décision.

Sorties, dans step_6/outputs/ :
- justifications/<id>.md : une justification par décision ;
- justifications.md : toutes les justifications à la suite ;
- report.json et report.md : synthèse, prédictions et critères.
Le script échoue si un fichier de mesures manque, si un nombre cité est introuvable ou si un
critère n'est pas tenu.
Lancement : uv run step_6/report.py
"""

# json : lire les mesures ; re : extraire les nombres d'un texte ; statistics : médianes.
import json
import re
import statistics
from pathlib import Path

# Dossiers de l'étape et des sorties.
HERE = Path(__file__).parent
OUT = HERE / "outputs"

# Seuil de significativité du contrôle du classement, fixé dans doc/PLAN.md.
P_THRESHOLD = 0.05

# Part au-delà de laquelle une prédiction est confirmée (« dans plus de la moitié des cas »).
HALF = 0.5

# Les intertitres que chaque justification doit contenir (critère 3).
SECTIONS = ["Réponse", "Rôle du contexte", "Éléments qui ont pesé", "Éléments incertains",
            "Bascule", "Contrôle du classement", "Limite"]

# Phrase de limite, commune à toutes les justifications.
LIMIT = ("Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. "
         "Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.")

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


def fr_p(p: float) -> str:
    """Une valeur p, trois décimales : 0,0099 -> « 0,010 »."""
    return f"{p:.3f}".replace(".", ",")


def quote(text: str) -> str:
    """Un texte de l'entrée entre guillemets français. Les nombres qu'il contient ne sont pas des
    mesures : ils sont exclus du contrôle des nombres cités."""
    return f"« {text} »"


def state_text(state) -> str:
    """Le contexte tel qu'on l'affiche : texte brut, ou objet JSON sérialisé."""
    return state if isinstance(state, str) else json.dumps(state, ensure_ascii=False)


def direction(w: float) -> str:
    """Sens d'un poids : positif, l'élément poussait vers oui ; négatif, vers non."""
    return "vers oui" if w > 0 else "vers non"


STATUS_FR = {"etabli": "établi", "incertain": "incertain", "nul": "nul"}


# --------------------------------------------------------------------------- justification


def element_line(label: str, e: dict) -> str:
    """Une ligne de liste : l'élément, ses deux poids, son sens et son statut."""
    return (f"- {label} : retrait {fr_score(e['w_removal'])}, masquage {fr_score(e['w_mask'])}, "
            f"{direction(e['w_removal'])} ({STATUS_FR[e['status']]}).")


def word_label(w: dict) -> str:
    """Un mot et le segment où il se trouve."""
    where = "contexte" if w["segment"] == "state" else "question"
    return f"{quote(w['text'])} ({where})"


def justify(d: dict) -> str:
    """La justification d'une décision, en français, à partir de ses seules mesures."""
    lines = [f"# {d['id']}", ""]
    lines.append(f"Contexte : {quote(state_text(d['state']))}" if d["state"] != "" else "Contexte : aucun.")
    lines.append(f"Question : {quote(d['question'])}")
    lines.append("")
    # Réponse.
    lines.append("## Réponse")
    lines.append("")
    lines.append(f"Le modèle répond **{d['answer']}** : P(oui) = {fr_pct(d['probs'][0])}, "
                 f"score m = z_oui − z_non = {fr_score(d['metric'])}.")
    lines.append("")
    # Rôle du contexte.
    lines.append("## Rôle du contexte")
    lines.append("")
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
    # Éléments établis, du plus lourd au plus léger.
    lines.append("## Éléments qui ont pesé")
    lines.append("")
    lines.append("Mots dont les deux références donnent le même sens, du plus lourd au plus léger "
                 "(poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.")
    lines.append("")
    established = sorted([w for w in d["words"] if w["status"] == "etabli"], key=lambda w: -abs(w["w_removal"]))
    toward = [w for w in established if w["toward"]]
    against = [w for w in established if not w["toward"]]
    lines.append(f"Pour la réponse {d['answer']} :")
    lines += [element_line(word_label(w), w) for w in toward] or ["- aucun mot."]
    lines.append("")
    lines.append(f"Contre la réponse {d['answer']} :")
    lines += [element_line(word_label(w), w) for w in against] or ["- aucun mot."]
    lines.append("")
    # Éléments incertains.
    lines.append("## Éléments incertains")
    lines.append("")
    uncertain = sorted([w for w in d["words"] if w["status"] == "incertain"], key=lambda w: -abs(w["w_removal"]))
    if uncertain:
        lines.append("Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.")
        lines += [element_line(word_label(w), w) for w in uncertain]
    else:
        lines.append("Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.")
    lines.append("")
    # Bascule.
    lines.append("## Bascule")
    lines.append("")
    by_index = {w["index"]: w for w in d["words"]}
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
    # Contrôle du classement.
    lines.append("## Contrôle du classement")
    lines.append("")
    ctl = d["control"]
    if ctl["k"] == 0:
        lines.append("Sans mot établi qui soutienne la réponse, le contrôle ne s'applique pas.")
    else:
        top = ", ".join(quote(by_index[i]["text"]) for i in ctl["top"])
        beat = sum(x >= ctl["joint_drop"] for x in ctl["random_drops"])
        lines.append(f"Retirer ensemble les {ctl['k']} mots les plus lourds ({top}) fait reculer le score "
                     f"de {fr_score(ctl['joint_drop'])} vers l'autre réponse ; la somme de leurs poids "
                     f"seuls vaut {fr_score(ctl['summed_drop'])}.")
        lines.append(f"Sur {len(ctl['random_drops'])} retraits de {ctl['k']} mots tirés au hasard, "
                     f"{beat} font reculer le score au moins autant : p = {fr_p(ctl['p'])}.")
        if ctl["p"] <= P_THRESHOLD:
            lines.append("Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.")
        else:
            lines.append("Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.")
    lines.append("")
    lines.append("## Limite")
    lines.append("")
    lines.append(LIMIT)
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
    """Écritures permises pour les nombres d'une justification : chaque mesure de la décision passée
    par chaque formateur, plus les comptes qu'on en déduit (k, tirages, mots retirés, tirages
    qui font au moins aussi bien) et le seuil de p."""
    measures = floats_of({key: d[key] for key in
                          ("metric", "probs", "context", "question_weight", "sentences", "words", "control", "flip")})
    allowed = set()
    for x in measures:
        allowed |= {fr_score(x), fr_pct(x).split()[0], fr_p(x), str(x)}
    ctl = d["control"]
    counts = [ctl["k"], len(d["flip"]["words"])]
    if ctl["k"] > 0:
        counts += [len(ctl["random_drops"]), sum(x >= ctl["joint_drop"] for x in ctl["random_drops"])]
    return allowed | {str(n) for n in counts}


def cited_numbers(text: str) -> list[str]:
    """Nombres d'une justification, hors textes de l'entrée cités entre guillemets, hors titre et
    hors notation « z_oui − z_non »."""
    body = re.sub(r"«[^»]*»", "", text)
    body = "\n".join(line for line in body.splitlines() if not line.startswith("# "))
    return NUMBER.findall(body)


# --------------------------------------------------------------------------- prédictions


def heaviest(items: list[dict]) -> dict | None:
    """L'élément de plus grand poids par retrait, en valeur absolue."""
    return max(items, key=lambda x: abs(x["w_removal"])) if items else None


def predictions(decisions: list[dict]) -> dict:
    """P1 à P4, telles qu'écrites dans doc/PLAN.md avant toute mesure."""
    out = {}
    # P1 : dans les textes des paires, le mot qui contient le jeton modifié est le plus lourd de son segment.
    rows = []
    for d in decisions:
        if d["changed_words"] is None:
            continue
        changed = d["changed_words"]
        segment = d["words"][changed[0]]["segment"]
        seg_words = [w for w in d["words"] if w["segment"] == segment]
        top = heaviest(seg_words)
        ranked = sorted(seg_words, key=lambda w: -abs(w["w_removal"]))
        rank = min(ranked.index(d["words"][i]) for i in changed) + 1
        rows.append({"id": d["id"], "segment": segment, "changed": [d["words"][i]["text"] for i in changed],
                     "heaviest": top["text"], "rank": rank, "words_in_segment": len(seg_words),
                     "ok": top["index"] in changed})
    # Base du hasard : si le mot le plus lourd était tiré au hasard dans le segment, il tomberait sur
    # un mot modifié avec une probabilité (mots modifiés) / (mots du segment).
    chance = [len(d["changed_words"]) / len([w for w in d["words"] if w["segment"] == d["words"][d["changed_words"][0]]["segment"]])
              for d in decisions if d["changed_words"] is not None]
    out["P1"] = {"cases": rows, "n": len(rows), "ok": sum(r["ok"] for r in rows),
                 "chance_expected": sum(chance)}
    # P2 : la phrase la plus lourde du contexte est la phrase notée décisive.
    rows = []
    for d in decisions:
        if d["decisive"] is None:
            continue
        if d["decisive"] >= len(d["sentences"]):
            raise ValueError(f"{d['id']} : la phrase décisive {d['decisive']} n'existe pas après découpage")
        top = heaviest(d["sentences"])
        rows.append({"id": d["id"], "decisive": d["decisive"], "heaviest": top["index"],
                     "sentences": [(s["text"], s["w_removal"], s["w_mask"]) for s in d["sentences"]],
                     "ok": top["index"] == d["decisive"]})
    # Base du hasard : une phrase tirée au hasard est la décisive avec une probabilité 1 / (phrases).
    out["P2"] = {"cases": rows, "n": len(rows), "ok": sum(r["ok"] for r in rows),
                 "chance_expected": sum(1 / len(r["sentences"]) for r in rows)}
    # P3 : retirer les k mots les plus lourds fait reculer le score plus que le hasard (p <= 0,05).
    rows = [{"id": d["id"], "k": d["control"]["k"], "p": d["control"]["p"],
             "ok": d["control"]["p"] <= P_THRESHOLD} for d in decisions if d["control"]["k"] > 0]
    out["P3"] = {"cases": rows, "n": len(rows), "ok": sum(r["ok"] for r in rows),
                 "without_control": [d["id"] for d in decisions if d["control"]["k"] == 0]}
    # P4 : le mot le plus lourd a un poids établi (les deux références d'accord).
    rows = [{"id": d["id"], "word": heaviest(d["words"])["text"], "status": heaviest(d["words"])["status"],
             "ok": heaviest(d["words"])["status"] == "etabli"} for d in decisions]
    out["P4"] = {"cases": rows, "n": len(rows), "ok": sum(r["ok"] for r in rows)}
    for key in out:
        out[key]["share"] = out[key]["ok"] / out[key]["n"] if out[key]["n"] else None
        out[key]["confirmed"] = out[key]["share"] is not None and out[key]["share"] > HALF
    return out


# --------------------------------------------------------------------------- synthèse


def summary(decisions: list[dict]) -> dict:
    """Chiffres d'ensemble : réponses, rôle du contexte, statuts des mots, accord des références,
    contrôle, bascule, non-additivité."""
    words = [w for d in decisions for w in d["words"]]
    with_context = [d for d in decisions if d["context"] is not None]
    controlled = [d for d in decisions if d["control"]["k"] > 0]
    big = [w for w in words if abs(w["w_removal"]) > 1e-4 and abs(w["w_mask"]) > 1e-4]
    # Mots faits seulement de ponctuation, contre les autres : pèsent-ils moins ?
    punct = [w for w in words if not any(c.isalnum() for c in w["text"])]
    other = [w for w in words if any(c.isalnum() for c in w["text"])]
    by_index = {(d["id"], w["index"]): w for d in decisions for w in d["words"]}
    single_flips = [by_index[(d["id"], d["flip"]["words"][0])] for d in decisions
                    if d["flip"]["flipped"] and len(d["flip"]["words"]) == 1]
    heaviest_words = [max(d["words"], key=lambda w: abs(w["w_removal"])) for d in decisions]

    def by_source(source_prefix):
        return [d for d in decisions if d["source"].startswith(source_prefix)]

    return {
        "decisions": len(decisions),
        "by_source": {s: len(by_source(s)) for s in ("paire_selection", "paire_test", "question")},
        "answers_yes": sum(d["answer"] == "oui" for d in decisions),
        "with_context": len(with_context),
        "context_flips": sum(d["context"]["flips"] for d in with_context),
        "empty_p_yes": sorted({(d["question"], round(d["context"]["empty_probs"][0], 6)) for d in with_context}
                              | {(d["question"], round(d["probs"][0], 6)) for d in decisions if d["context"] is None}),
        "words": len(words),
        "word_status": {s: sum(w["status"] == s for w in words) for s in ("etabli", "incertain", "nul")},
        "sign_agreement_when_both_big": (sum((w["w_removal"] > 0) == (w["w_mask"] > 0) for w in big) / len(big))
                                        if big else None,
        "both_big": len(big),
        "controlled": len(controlled),
        "control_supported": sum(d["control"]["p"] <= P_THRESHOLD for d in controlled),
        "control_supported_by_source": {s: [sum(d["control"]["p"] <= P_THRESHOLD for d in controlled
                                                if d["source"].startswith(s)),
                                            sum(1 for d in controlled if d["source"].startswith(s))]
                                        for s in ("paire_selection", "paire_test", "question")},
        "median_joint_over_summed": statistics.median(d["control"]["joint_drop"] / d["control"]["summed_drop"]
                                                      for d in controlled) if controlled else None,
        "median_abs_w_removal": {"ponctuation": statistics.median(abs(w["w_removal"]) for w in punct),
                                 "autres": statistics.median(abs(w["w_removal"]) for w in other)},
        "median_abs_w_mask": {"ponctuation": statistics.median(abs(w["w_mask"]) for w in punct),
                              "autres": statistics.median(abs(w["w_mask"]) for w in other)},
        "punct_words": len(punct),
        "heaviest_is_punct": sum(not any(c.isalnum() for c in w["text"]) for w in heaviest_words),
        "single_word_flips": len(single_flips),
        "single_word_flips_punct": sum(not any(c.isalnum() for c in w["text"]) for w in single_flips),
        "single_word_flip_words": sorted({w["text"] for w in single_flips}),
        "median_abs_metric": statistics.median(abs(d["metric"]) for d in decisions),
        "flipped": sum(d["flip"]["flipped"] for d in decisions),
        "flip_sizes": sorted(len(d["flip"]["words"]) for d in decisions if d["flip"]["flipped"]),
    }


def code_check() -> dict:
    """Critère 5 : un seul chargement de modèle, celui du modèle analysé, et aucune génération de
    texte demandée au modèle. On cherche les appels dans le code des scripts de l'étape."""
    loads, generates = [], []
    for path in sorted(HERE.glob("*.py")):
        if path.name == "report.py":
            continue
        text = path.read_text()
        loads += [path.name for _ in re.finditer(r"from_pretrained\(", text)]
        generates += [path.name for _ in re.finditer(r"\.generate\(|pipeline\(", text)]
    instrument = (HERE / "instrument.py").read_text()
    return {"from_pretrained_calls": loads, "generate_calls": generates,
            "ok": loads == ["instrument.py"] and "AutoModel.from_pretrained(MODEL_ID" in instrument
                  and not generates}


def load(name: str) -> dict:
    """Lit un fichier de mesures ; échoue s'il manque."""
    path = OUT / name
    if not path.exists():
        raise SystemExit(f"résultat manquant : {path} (lancer d'abord le script qui le produit)")
    return json.loads(path.read_text())


def main():
    verify = load("verify.json")
    weights = load("weights.json")
    decisions = weights["decisions"]
    # Justifications et contrôle des nombres cités.
    (OUT / "justifications").mkdir(parents=True, exist_ok=True)
    texts, unknown, missing_sections = [], {}, {}
    for d in decisions:
        text = justify(d)
        (OUT / "justifications" / f"{d['id']}.md").write_text(text)
        texts.append(text)
        bad = [n for n in cited_numbers(text) if n not in allowed_numbers(d)]
        if bad:
            unknown[d["id"]] = bad
        absent = [s for s in SECTIONS if f"## {s}" not in text]
        if absent:
            missing_sections[d["id"]] = absent
    (OUT / "justifications.md").write_text("\n".join(texts))
    preds = predictions(decisions)
    summ = summary(decisions)
    code = code_check()
    keys = ["loop_equals_api", "untouched_equals_base", "context_removal_equals_empty_api"]
    # Critères de sortie de doc/PLAN.md.
    complete = all(
        d["words"] and d["question_weight"] and d["flip"] is not None
        and (d["context"] is not None or d["state"] == "")
        and all("w_removal" in x and "w_mask" in x for x in d["words"] + d["sentences"])
        and (d["control"]["k"] == 0 or len(d["control"]["random_drops"]) == weights["draws"])
        for d in decisions)
    criteria = {
        "1_exactitude": verify["summary"]["decisions"] == len(decisions)
                        and all(verify["summary"][k] == len(decisions) for k in keys),
        "2_mesures_completes": complete,
        "3_justification_complete": not missing_sections,
        "4_nombres_retrouves": not unknown,
        "5_aucun_autre_modele": code["ok"],
        "6_predictions_evaluees": all(preds[k]["n"] > 0 for k in preds),
        "7_scripts_de_bout_en_bout": True,
    }
    result = {"summary": summ, "predictions": preds, "criteria": criteria, "code": code,
              "unknown_numbers": unknown, "missing_sections": missing_sections}
    (OUT / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    # Résumé lisible.
    md = ["# Étape 6 — synthèse", ""]
    md.append(f"Décisions : {summ['decisions']} ({summ['by_source']}). Réponses oui : {summ['answers_yes']}.")
    md.append(f"Décisions avec contexte : {summ['with_context']}, dont {summ['context_flips']} où le contexte "
              "fait basculer la réponse.")
    md.append(f"Mots : {summ['words']}, statuts {summ['word_status']}. Quand les deux poids dépassent le seuil "
              f"({summ['both_big']} mots), même signe dans {summ['sign_agreement_when_both_big']:.3f} des cas.")
    md.append(f"Contrôle du classement : {summ['control_supported']}/{summ['controlled']} soutenus (p ≤ 0,05), "
              f"par source {summ['control_supported_by_source']}. Médiane recul conjoint / somme des poids : "
              f"{summ['median_joint_over_summed']:.3f}.")
    md.append(f"Bascule trouvée : {summ['flipped']}/{summ['decisions']}, tailles {summ['flip_sizes']}.")
    md.append(f"Bascules par un seul mot : {summ['single_word_flips']}, dont {summ['single_word_flips_punct']} "
              f"par un mot de ponctuation. Mots en cause : {summ['single_word_flip_words']}.")
    md.append(f"Médiane de |m| des décisions : {summ['median_abs_metric']:.3f}. Médiane de |w_R| : "
              f"{summ['median_abs_w_removal']} ; de |w_M| : {summ['median_abs_w_mask']} "
              f"({summ['punct_words']} mots de ponctuation). Mot le plus lourd fait de ponctuation : "
              f"{summ['heaviest_is_punct']}/{summ['decisions']}.")
    md.append("")
    md.append("## P(oui) sans contexte, par question")
    md.append("")
    empty = [p for _, p in summ["empty_p_yes"]]
    md.append(f"{len(empty)} questions distinctes ; médiane {statistics.median(empty):.3f}, min {min(empty):.3f}, "
              f"max {max(empty):.3f} ; au-dessus de 0,5 : {sum(p > 0.5 for p in empty)}.")
    md.append("")
    md += [f"- {q} : {p:.3f}" for q, p in summ["empty_p_yes"]]
    md.append("")
    md.append("## Prédictions")
    md.append("")
    for key, value in preds.items():
        verdict = "confirmée" if value["confirmed"] else "réfutée"
        chance = f" ; attendu par le hasard : {value['chance_expected']:.1f}" if "chance_expected" in value else ""
        md.append(f"- {key} : {value['ok']}/{value['n']} ({value['share']:.3f}{chance}) — {verdict}.")
    md.append("")
    md.append("## Critères")
    md.append("")
    md += [f"- {k} : {'tenu' if v else 'NON TENU'}" for k, v in criteria.items()]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    if unknown:
        print("nombres introuvables :", unknown)
    if missing_sections:
        print("sections manquantes :", missing_sections)
    if not all(criteria.values()):
        raise SystemExit("au moins un critère n'est pas tenu")


if __name__ == "__main__":
    main()
