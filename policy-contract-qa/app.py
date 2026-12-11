import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from src.pdf_processor import extract_pages
from src.chunker import chunk_pages
from src.embeddings import EmbeddingModel
from src.vector_store import LocalVectorStore
from src.answer_generator import answer_question

st.set_page_config(page_title="Policy Q&A", page_icon="📄", layout="wide")
st.title("📄 Policy and Contract Q&A")
st.caption("Citation-grounded PDF question answering with local embeddings and evidence checks.")

@st.cache_resource
def load_embedder():
    return EmbeddingModel()

if "store" not in st.session_state:
    st.session_state.store = LocalVectorStore()
if "documents" not in st.session_state:
    st.session_state.documents = []
if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.header("1. Upload documents")
    uploads = st.file_uploader("Upload one or more PDF files (max 20 MB each)", type=["pdf"], accept_multiple_files=True)
    if st.button("Index uploaded PDFs", type="primary", disabled=not uploads):
        all_chunks = []
        errors = []
        for upload in uploads:
            try:
                pages = extract_pages(upload.getvalue(), upload.name)
                chunks = chunk_pages(pages)
                all_chunks.extend(chunks)
                st.session_state.documents.append({"name": upload.name, "pages": len(pages), "chunks": len(chunks)})
            except Exception as exc:
                errors.append(f"{upload.name}: {exc}")
        if all_chunks:
            with st.spinner("Creating local embeddings and indexing passages..."):
                model = load_embedder()
                vectors = model.encode([c["text"] for c in all_chunks])
                st.session_state.store.add(all_chunks, vectors)
            st.success(f"Indexed {len(all_chunks)} passages.")
        for error in errors:
            st.error(error)

    st.divider()
    st.subheader("Indexed documents")
    if st.session_state.documents:
        for doc in st.session_state.documents:
            st.write(f"**{doc['name']}**")
            st.caption(f"{doc['pages']} pages · {doc['chunks']} chunks")
    else:
        st.info("No documents indexed in this session.")
    if st.button("Clear session index"):
        st.session_state.store = LocalVectorStore()
        st.session_state.documents = []
        st.session_state.history = []
        st.rerun()

left, right = st.columns([1.35, 1])
with left:
    st.subheader("2. Ask a question")
    question = st.text_input("Your question", placeholder="e.g., How many days of paid leave do new hires get?")
    ask = st.button("Ask", type="primary", disabled=not question.strip())
    if ask:
        if len(st.session_state.store) == 0:
            st.warning("Upload and index a PDF before asking a question.")
        else:
            with st.spinner("Searching documents and preparing an answer..."):
                model = load_embedder()
                q_vector = model.encode([question])[0]
                retrieved = st.session_state.store.search(q_vector, top_k=5)
                result = answer_question(question, retrieved)
                st.session_state.history.insert(0, {"question": question, **result})

    if st.session_state.history:
        for item in st.session_state.history:
            st.markdown(f"**Q: {item['question']}**")
            if item["found"]:
                st.success(item["answer"])
                for source in item["sources"]:
                    with st.expander(f"Source: {source['document']} · Page {source['page']}"):
                        st.write(source["quote"])
            else:
                st.warning("Not found in document.")
                st.caption(item.get("reason", "No sufficiently relevant supporting passage was retrieved."))
            st.divider()

with right:
    st.subheader("3. How it works")
    st.markdown("""
    1. PDF text is extracted page by page.
    2. Text is split into overlapping chunks.
    3. A local Sentence Transformer creates embeddings.
    4. FAISS retrieves semantically similar passages.
    5. The answer is generated only from retrieved context.
    6. Supporting quotations and page numbers are displayed.
    """)
    st.info("Security: embeddings run locally. If Gemini is enabled, the question and retrieved passages are sent to Google for generation. Never upload confidential documents unless permitted.")
    st.caption("For scanned/image-only PDFs, OCR is required before indexing.")
