import re

def chunk_pages(pages, chunk_words=380, overlap_words=60):
    """
    Simple word-based chunking (approximately 500 tokens for many documents).
    Each chunk stays within its source page so page citations remain accurate.
    """
    chunks = []
    for page in pages:
        words = re.findall(r"\S+", page["text"])
        if not words:
            continue
        start = 0
        while start < len(words):
            end = min(start + chunk_words, len(words))
            text = " ".join(words[start:end])
            chunks.append({
                "document": page["document"],
                "page": page["page"],
                "chunk_id": f"{page['document']}-p{page['page']}-c{len(chunks)+1}",
                "text": text
            })
            if end == len(words):
                break
            start = max(0, end - overlap_words)
    return chunks
