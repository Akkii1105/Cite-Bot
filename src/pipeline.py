from src.ingest import load_pdf
from src.tokenize import tokenize_text

def ingest_document(file_path):
    return load_pdf(file_path)

def tokenize_document(file_path: str, chunk_size: int = 1000, chunk_overlap: int = 200)->list:
    text = ingest_document(file_path)
    chunks = tokenize_text(text, chunk_size, chunk_overlap)
    return chunks