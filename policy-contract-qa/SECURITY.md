# Security and Safety Risk Coverage

## Assets
- Uploaded policy and contract PDFs
- Extracted text and document metadata
- Gemini API key (if configured)
- Retrieved passages and generated answers

## Main risks and mitigations
| Risk | Mitigation in this project | Remaining limitation |
|---|---|---|
| API key exposure | Load key from `.env`; `.env` is ignored by Git | Developer must never commit secrets |
| Malicious/invalid PDF | Check PDF signature, size, encryption, and parsing errors | Complex parser vulnerabilities require patched dependencies |
| Prompt injection inside PDF | Prompt says document text is untrusted data, not instructions | LLM prompt defenses are not a complete security boundary |
| Unsupported/hallucinated answer | Retrieval threshold, strict context prompt, exact quote verification, safe decline | A quote can be real but not logically support every claim |
| Sensitive document disclosure | Embeddings run locally; explain that retrieved text is sent to Gemini when enabled | Do not use confidential documents with external APIs without authorization |
| Oversized upload | 20 MB per-file limit | Streamlit server-level limits should also be configured for deployment |
| Scanned PDF content missing | Detect no selectable text and report OCR requirement | OCR not included |

## Safe configuration
1. Copy `.env.example` to `.env`.
2. Put the API key only in `.env`.
3. Never paste API keys into source code, screenshots, README, or GitHub.
4. Keep `.env`, `.venv`, uploaded private PDFs, and generated indexes out of Git.
5. Rotate a key immediately if it is accidentally published.
6. Use public/sample documents for demonstrations unless you have permission to process real contracts.

## Open-source release checklist
- Include a license file if you choose a license.
- Include dependency versions and setup instructions.
- Do not upload private PDFs, API keys, or personal information.
- Review the repository contents before making it public.
