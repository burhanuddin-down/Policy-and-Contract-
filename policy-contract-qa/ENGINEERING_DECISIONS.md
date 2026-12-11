# Engineering Decisions and Justification

## Programming language: Python
Python was selected because the project is an NLP/RAG application. It has mature libraries for PDF processing, sentence embeddings, vector search, and rapid prototyping. It also keeps the code accessible to a second-year ISE student.

## Frontend: Streamlit
Streamlit was selected because the assignment needs a PDF uploader, chat box, and expandable source panel. It allows a functional UI using Python without maintaining a separate JavaScript frontend.

## PDF extraction: PyMuPDF
PyMuPDF extracts selectable text page by page and provides page metadata. Keeping page numbers during extraction makes source citations possible. Scanned PDFs are detected and reported because OCR is outside this version's scope.

## Chunking: overlapping word windows
The system uses a target of 380 words with 60 words of overlap. This approximates the assignment's roughly 500-token chunk requirement while keeping adjacent context from being lost at boundaries. It is word-based rather than a tokenizer-exact 500-token split; this is a documented engineering trade-off.

## Embeddings: all-MiniLM-L6-v2
The sentence-transformer model runs locally on CPU, avoids per-request embedding charges, and is compact enough for a student laptop. Its normalized vectors support cosine similarity using inner-product search.

## Vector search: FAISS IndexFlatIP
FAISS provides a simple local exact-search index. For a small college demonstration corpus, exact search is easier to explain and validate than a distributed vector database.

## Answer generation: optional Gemini
The retrieval and embedding pipeline is local. An optional Gemini model turns retrieved passages into concise answers. The prompt treats document text as untrusted data and prohibits outside knowledge. If no API key is configured, the app safely shows the retrieved passage rather than pretending to generate a natural-language answer.

## Citation validation
The model must return exact quotations and source numbers. The application checks that each quotation occurs verbatim in the cited retrieved passage. If validation fails, it declines to answer. This improves traceability but does not mathematically prove that every generated claim is entailed by the quote; evaluation remains necessary.

## Limitations
- Retrieval threshold must be tuned on the chosen PDFs.
- Semantic retrieval can miss relevant passages or retrieve similar but insufficient passages.
- A valid quotation can still be insufficient evidence for a generated claim.
- Scanned PDFs require OCR.
- This version keeps the index in Streamlit session memory and does not persist it across restarts.
