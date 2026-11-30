"""Logique LLM partagée par l'application (app.py) et le script de test (eval.py)."""
import json
import os
import re

import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
HISTORY_TURNS = 4  # nombre de messages récents transmis au modèle

SYSTEM = """Tu es un assistant FAQ. Réponds UNIQUEMENT à partir des extraits fournis.
Si l'information n'y figure pas, réponds exactement : "Je ne trouve pas cette information dans la base documentaire." et renvoie une liste de sources vide.
L'historique de conversation sert seulement à comprendre la question, jamais de source d'information.
Réponds dans la langue de la question, de façon concise.
Cite les extraits utilisés dans le texte avec [1], [2]...
Réponds en JSON strict, sans texte autour :
{"answer": "<réponse avec citations [n]>", "sources": [<numéros des extraits réellement utilisés>]}"""


def chat(messages, json_mode=False):
    payload = {"model": MODEL, "stream": False, "options": {"temperature": 0}, "messages": messages}
    if json_mode:
        payload["format"] = "json"
    resp = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=300)
    resp.raise_for_status()
    return resp.json()["message"]["content"]


def transcript(history):
    lines = []
    for t in history[-HISTORY_TURNS:]:
        who = "Utilisateur" if t["role"] == "user" else "Assistant"
        lines.append(f"{who} : {t['content'][:300]}")
    return "\n".join(lines)


def standalone_question(question, history):
    """Réécrit une question de suivi en question autonome (pour la recherche)."""
    if not history:
        return question
    prompt = (
        f"Historique :\n{transcript(history)}\n\nNouvelle question : {question}\n\n"
        "Reformule la nouvelle question en une question complète et autonome, dans la même langue, "
        "en reprenant le contexte de l'historique si nécessaire. Si elle est déjà autonome, recopie-la. "
        "Réponds uniquement avec la question."
    )
    try:
        out = chat([{"role": "user", "content": prompt}]).strip().strip('"')
        return out if 0 < len(out) < 300 else question
    except Exception:
        return question


def ask(question, chunks, history):
    context = "\n\n".join(
        f"[{i}] (source : {c['meta']['source']}, page {c['meta']['page']})\n{c['text']}"
        for i, c in enumerate(chunks, start=1)
    )
    hist = f"Historique récent :\n{transcript(history)}\n\n" if history else ""
    try:
        raw = chat(
            [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": f"{hist}Extraits :\n{context}\n\nQuestion : {question}"},
            ],
            json_mode=True,
        )
    except requests.exceptions.ConnectionError:
        return "Ollama ne répond pas. Vérifiez qu'il est installé et lancé.", []
    except requests.exceptions.HTTPError:
        return f"Erreur Ollama : le modèle « {MODEL} » est-il téléchargé ? (ollama pull {MODEL})", []

    try:
        data = json.loads(re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.M).strip())
        return data["answer"], [int(n) for n in data.get("sources", [])]
    except Exception:
        return raw, []
