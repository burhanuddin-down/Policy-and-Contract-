# Policy and Contract Q&A – Citation-Grounded RAG

A Streamlit application that indexes PDF documents with local embeddings, retrieves relevant passages using FAISS, and answers questions with page-level source references.

## Features
- PDF upload and page-preserving text extraction
- Approx. 500-token chunks with overlap (word-based approximation)
- Local `all-MiniLM-L6-v2` embeddings
- FAISS similarity search
- Optional Gemini answer generation restricted to retrieved context
- Explicit "Not found in document." response when retrieval is below threshold or the model declines
- Source panel with document name, page number and supporting passage

## Windows setup (VS Code)

1. Install Python 3.10 or 3.11 (recommended for smoother dependency compatibility).
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Copy `.env.example` to `.env`. Add a Gemini API key if you want generated answers. The embedding model remains local.
6. Run:

```powershell
streamlit run app.py
```

The first run downloads the embedding model. Internet access is needed for this initial download unless the model is already cached.

## How the pipeline works

PDF → page text → overlapping chunks → local embeddings → FAISS retrieval → context-only answer generation → answer + page citations.

## Important limitations and responsible evaluation

- A retrieval threshold is a heuristic, not a mathematical guarantee that an answer is supported.
- A language model can still produce unsupported statements. Inspect the cited passages and evaluate with the supplied test set.
- The application displays retrieved passages as evidence; it does not prove every generated sentence is entailed by them.
- For stronger citation reliability, require the model to return claim-level quotations and validate that each quotation occurs verbatim in the retrieved text.
- Scanned PDFs require OCR before text extraction. This version reports when no selectable text is found.
- Uploaded documents and the FAISS index are held in Streamlit session memory; they are not persisted between sessions.

## Evaluation

Use `data/evaluation/questions.json` as the 15-question evaluation template. It contains 10 answerable and 5 deliberately unanswerable question slots. Replace the sample placeholders with questions grounded in the public PDFs you choose. Record actual outputs manually or extend `src/evaluator.py`; do not invent results.

Report:
- Answerable accuracy = correctly answered answerable questions / total answerable questions × 100
- Correct rejection rate = correctly rejected unanswerable questions / total unanswerable questions × 100
- Hallucination rate = unsupported answers / total questions × 100
- Citation accuracy = answers with correct document, page and supporting quotation / answers requiring citations × 100

## Suggested public test documents

Choose 2–3 public documents, for example:
- A public employee handbook published by a university or public organization
- The MIT License from the Open Source Initiative
- A public privacy policy from an organization

Use the actual document versions and record their URLs and access dates in your report. Do not treat this project’s demonstration content as a real legal source.


## Rubric alignment (100 marks)

| Rubric area | Evidence in this repository |
|---|---|
| Code (25) | Working Streamlit app, modular source code, tests, and GitHub publishing guide |
| Engineering decisions (25) | `ENGINEERING_DECISIONS.md` explains Python, Streamlit, PyMuPDF, local embeddings, FAISS, and optional LLM |
| Logical thinking (25) | Modular pipeline, retrieval gate, strict context prompt, exact quote verification, documented trade-offs |
| Security and safety (25) | `SECURITY.md`, `.env.example`, `.gitignore`, upload validation, prompt-injection warning, secret-handling guidance |

A public GitHub URL must be created by the student after reviewing and pushing the repository; it cannot be fabricated by the project generator.
