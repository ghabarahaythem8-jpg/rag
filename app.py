import streamlit as st

from ingest import DATA_DIR, index_file
from llm import MODEL, ask, standalone_question
from rag import list_sources, retrieve

def show_sources(sources):
    for s in sources:
        m = s["meta"]
        label = f"[{s['n']}] {m['source']}" + (f" — page {m['page']}" if m["page"] else "")
        label += f" — similarité {s['score']:.2f}"
        with st.expander(label):
            st.write(s["text"])
            if m.get("url"):
                st.markdown(f"[Ouvrir le lien]({m['url']})")


st.set_page_config(page_title="Assistant FAQ", page_icon="💬")
st.title("💬 Assistant FAQ")

st.session_state.setdefault("history", [])
st.session_state.setdefault("up_key", 0)

with st.sidebar:
    st.header("Documents")
    if "flash" in st.session_state:
        st.success(st.session_state.pop("flash"))

    uploads = st.file_uploader(
        "Ajouter des documents", type=["pdf", "csv", "json", "md", "txt"],
        accept_multiple_files=True, key=f"up{st.session_state.up_key}",
    )
    if uploads and st.button("Indexer ces documents"):
        DATA_DIR.mkdir(exist_ok=True)
        done, errors = [], []
        with st.spinner("Indexation en cours..."):
            for f in uploads:
                path = DATA_DIR / f.name
                path.write_bytes(f.getvalue())
                try:
                    n = index_file(path)
                    done.append(f"{f.name} ({n} extraits)") if n else errors.append(f"{f.name} : vide")
                except Exception as e:
                    errors.append(f"{f.name} : {e}")
        for e in errors:
            st.error(e)
        if done and not errors:
            st.session_state.up_key += 1
            st.session_state.flash = "Indexé : " + ", ".join(done)
            st.rerun()
        elif done:
            st.success("Indexé : " + ", ".join(done))

    sources_idx = list_sources()
    if sources_idx:
        for name, n in sources_idx.items():
            st.caption(f"• {name} — {n} extraits")
    else:
        st.caption("Aucun document indexé.")

    st.header("Réglages")
    k = st.slider("Extraits récupérés", 2, 10, 4)
    min_score = st.slider("Seuil de similarité minimal", 0.0, 1.0, 0.0, 0.05,
                          help="En dessous, l'extrait est ignoré. Avec ce modèle, essayez 0,78 à 0,85.")
    st.caption(f"Modèle : {MODEL} (Ollama, local)")
    if st.button("Nouvelle conversation"):
        st.session_state.history = []
        st.rerun()

for turn in st.session_state.history:
    with st.chat_message(turn["role"]):
        st.write(turn["content"])
        if turn.get("rewritten"):
            st.caption(f"Question interprétée : {turn['rewritten']}")
        if turn.get("sources"):
            show_sources(turn["sources"])

if question := st.chat_input("Posez votre question"):
    prior = list(st.session_state.history)
    st.session_state.history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Recherche..."):
            query = standalone_question(question, prior)
            chunks = [c for c in retrieve(query, k) if c["score"] >= min_score]
            if not chunks:
                answer, used = "Je ne trouve pas cette information dans la base documentaire.", []
            else:
                answer, used = ask(query, chunks, prior)
        sources = [{**chunks[n - 1], "n": n} for n in dict.fromkeys(used) if 1 <= n <= len(chunks)]
        rewritten = query if query != question else ""
        st.write(answer)
        if rewritten:
            st.caption(f"Question interprétée : {rewritten}")
        show_sources(sources)
    st.session_state.history.append(
        {"role": "assistant", "content": answer, "sources": sources, "rewritten": rewritten}
    )
