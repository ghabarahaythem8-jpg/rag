# Assistant FAQ (RAG)

Assistant de questions-réponses qui répond **uniquement à partir de vos documents** (PDF, FAQ en CSV/JSON, Markdown, texte) et **cite ses sources** (fichier, page, score de similarité). Fonctionne **100 % en local et gratuitement** avec [Ollama](https://ollama.com).

## Fonctionnalités
- Recherche sémantique (embeddings `multilingual-e5-base` + ChromaDB), bon en français
- Réponses avec sources dépliables (extrait, page, similarité)
- Refus de répondre quand l'information est absente des documents
- Mémoire de conversation (les questions de suivi sont réécrites en questions autonomes)
- Envoi de documents depuis l'interface (indexation immédiate)
- Script d'évaluation (`eval.py`) avec jeu de questions de test

## Installation
Prérequis : Python 3.10+ et Ollama.

    python -m venv .venv
    .venv\Scripts\activate          # Windows  (Mac/Linux : source .venv/bin/activate)
    pip install -r requirements.txt
    ollama pull qwen2.5:3b          # modèle léger ; qwen2.5:7b si vous avez 16 Go de RAM

## Utilisation
1. Déposez vos documents dans `data/` (PDF, `.csv`, `.json`, `.md`, `.txt`)
   - FAQ CSV : colonnes `question`, `answer` et, en option, `url`
2. Indexez : `python ingest.py` (à relancer si vous modifiez `data/`)
3. Lancez : `streamlit run app.py`

Modèle modifiable via la variable d'environnement `OLLAMA_MODEL`.

## Évaluation
    python eval.py --retrieval-only   # rapide : vérifie la recherche
    python eval.py --k 6              # complet : réponses, refus, mémoire (lent)

Les questions de test sont dans `eval_questions.json` : adaptez-les à vos propres documents.

## Structure
| Fichier | Rôle |
|---|---|
| `app.py` | Interface Streamlit |
| `llm.py` | Appel au modèle (Ollama), réécriture des questions, prompt |
| `rag.py` | Embeddings, base vectorielle, recherche |
| `ingest.py` | Lecture et découpage des documents (aux fins de phrases) |
| `eval.py` | Mesure de la qualité |

## Limites
- Un petit modèle (3b) peut résumer de façon incomplète : vérifiez toujours avec les sources affichées.
- Le score de similarité ne sépare pas bien les questions valides des questions hors sujet : le refus repose sur le modèle.
- Les PDF scannés (images) demandent un OCR, non inclus.
