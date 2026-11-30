"""Mesure la qualité de l'assistant avec un jeu de questions (eval_questions.json).

Usage :
    python eval.py --retrieval-only      # rapide (quelques secondes), sans modèle de langage
    python eval.py                       # complet (lent : une réponse du modèle par question)
    python eval.py --k 6 --min-score 0.8

Mesures :
  - Recherche : les bons mots-clés sont-ils dans les k extraits retrouvés (du bon fichier/page) ?
  - Réponse   : la réponse contient-elle les mots-clés attendus et cite-t-elle une source ?
  - Refus     : les questions hors sujet sont-elles refusées, les valides jamais refusées ?
"""
import argparse
import csv
import json
import sys
import time
import unicodedata
from datetime import datetime
from pathlib import Path

from llm import MODEL, ask, standalone_question
from rag import retrieve


def norm(text):
    text = text.replace("’", "'").replace("‘", "'")
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def has_all(text, keywords):
    t = norm(text)
    return all(norm(k) in t for k in keywords)


def is_refusal(answer):
    return "je ne trouve pas" in norm(answer)


def run_one(q, k, min_score, use_llm):
    history = q.get("history", [])
    query = standalone_question(q["question"], history) if (use_llm and history) else q["question"]
    chunks = retrieve(query, k)
    top = chunks[0]["score"] if chunks else 0.0
    kept = [c for c in chunks if c["score"] >= min_score]

    # Recherche : mots-clés présents dans les extraits du bon fichier (et de la bonne page)
    hit, rank = None, None
    if q["type"] == "answer":
        pool = [c for c in chunks
                if c["meta"]["source"] == q.get("source")
                and (not q.get("page") or c["meta"]["page"] == q["page"])]
        hit = has_all(" ".join(c["text"] for c in pool), q["keywords"])
        for i, c in enumerate(chunks, 1):
            if any(norm(kw) in norm(c["text"]) for kw in q["keywords"]):
                rank = i
                break

    answer, used = None, []
    if use_llm:
        if not kept:
            answer = "Je ne trouve pas cette information dans la base documentaire."
        else:
            answer, used = ask(query, kept, history)
    return {"query": query, "top": top, "kept": len(kept), "hit": hit, "rank": rank,
            "answer": answer, "cited": bool(used)}


def pct(a, b):
    return f"{a}/{b}" + (f" ({100 * a / b:.0f} %)" if b else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="eval_questions.json")
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--min-score", type=float, default=0.0)
    ap.add_argument("--retrieval-only", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(errors="replace")

    use_llm = not args.retrieval_only
    questions = json.loads(Path(args.file).read_text(encoding="utf-8"))
    rows, skipped = [], 0
    print(f"Modèle : {MODEL if use_llm else '(aucun, recherche seule)'} | k={args.k} | seuil={args.min_score}\n")

    for n, q in enumerate(questions, 1):
        if not use_llm and q.get("history"):
            skipped += 1
            print(f"{n:>2}. [ignorée : question de suivi, demande le modèle] {q['question']}")
            continue
        t0 = time.time()
        r = run_one(q, args.k, args.min_score, use_llm)
        r.update(q=q, n=n)
        rows.append(r)

        if q["type"] == "answer":
            ok_search = r["hit"]
            ok_answer = (has_all(r["answer"], q["keywords"]) and not is_refusal(r["answer"])) if use_llm else None
            status = "OK" if ok_search and (ok_answer is None or ok_answer) else "ÉCHEC"
            detail = f"recherche={'ok' if ok_search else 'RATÉE'}"
            if use_llm:
                detail += f" réponse={'ok' if ok_answer else 'FAUSSE/INCOMPLÈTE'} source citée={'oui' if r['cited'] else 'non'}"
            r["ok_search"], r["ok_answer"] = ok_search, ok_answer
        else:
            refused = (r["kept"] == 0) if not use_llm else is_refusal(r["answer"])
            status = "OK" if refused else "ÉCHEC"
            detail = "refusé" if refused else "A RÉPONDU alors qu'il fallait refuser"
            r["refused"] = refused
        print(f"{n:>2}. {status:<5} sim={r['top']:.2f} {q['question']}  -> {detail}"
              + (f" [{time.time() - t0:.0f}s]" if use_llm else ""))
        r["status"] = status

    # ---- Résumé ----
    ans = [r for r in rows if r["q"]["type"] == "answer"]
    ref = [r for r in rows if r["q"]["type"] == "refuse"]
    search_ok = sum(1 for r in ans if r["ok_search"])
    print("\n=== RÉSUMÉ ===")
    print(f"Recherche (bons extraits dans le top {args.k}) : {pct(search_ok, len(ans))}")
    ranks = [r["rank"] for r in ans if r["rank"]]
    if ranks:
        print(f"  rang moyen du premier bon extrait : {sum(ranks) / len(ranks):.1f}")
    summary = {"search": search_ok / len(ans) if ans else 0}
    if use_llm:
        ans_ok = sum(1 for r in ans if r["ok_answer"])
        cited = sum(1 for r in ans if r["cited"])
        false_refusals = sum(1 for r in ans if is_refusal(r["answer"]))
        print(f"Réponses contenant les mots-clés attendus : {pct(ans_ok, len(ans))}")
        print(f"Réponses avec source citée : {pct(cited, len(ans))}")
        print(f"Faux refus (question valide refusée) : {pct(false_refusals, len(ans))}")
        summary.update(answers=ans_ok / len(ans) if ans else 0)
    ref_ok = sum(1 for r in ref if r["refused"])
    print(f"Refus corrects (hors sujet) : {pct(ref_ok, len(ref))}")
    summary["refusals"] = ref_ok / len(ref) if ref else 0
    if not use_llm and args.min_score == 0:
        print("  (en mode rapide avec un seuil à 0, rien ne peut être refusé : essayez --min-score 0.8)")
    if skipped:
        print(f"({skipped} question(s) de suivi ignorée(s) en mode --retrieval-only)")

    # ---- Aide au réglage du seuil ----
    if ans and ref:
        lo = min(r["top"] for r in ans)
        hi = max(r["top"] for r in ref)
        print("\n=== SEUIL DE SIMILARITÉ ===")
        print(f"Plus bas score d'une question valide : {lo:.2f}")
        print(f"Plus haut score d'une question hors sujet : {hi:.2f}")
        if lo > hi:
            print(f"Les deux groupes sont séparables : seuil conseillé ≈ {(lo + hi) / 2:.2f}")
        else:
            print("Les groupes se chevauchent : un seuil seul ne suffit pas ; "
                  "le refus repose alors sur le modèle (ou ajoutez des questions de test).")

    # ---- Sauvegarde ----
    with open("eval_results.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["n", "type", "question", "statut", "similarite", "recherche_ok", "reponse"])
        for r in rows:
            w.writerow([r["n"], r["q"]["type"], r["q"]["question"], r["status"], f"{r['top']:.3f}",
                        r.get("ok_search", ""), (r["answer"] or "").replace("\n", " ")])
    hist = Path("eval_history.csv")
    new = not hist.exists()
    with open(hist, "a", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        if new:
            w.writerow(["date", "modele", "k", "seuil", "recherche", "reponses", "refus"])
        w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), MODEL if use_llm else "-", args.k,
                    args.min_score, f"{summary['search']:.2f}",
                    f"{summary['answers']:.2f}" if use_llm else "-", f"{summary['refusals']:.2f}"])
    print("\nDétail : eval_results.csv | historique des essais : eval_history.csv")


if __name__ == "__main__":
    main()
