from src.chunker import chunk_pages

def test_chunking_preserves_page_metadata():
    pages = [{"document": "sample.pdf", "page": 3, "text": "word " * 900}]
    chunks = chunk_pages(pages, chunk_words=100, overlap_words=20)
    assert len(chunks) > 1
    assert all(c["page"] == 3 for c in chunks)
    assert all(c["document"] == "sample.pdf" for c in chunks)
