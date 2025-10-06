import streamlit as st
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.pipeline import ingest_document
from src.pipeline import tokenize_document

# Folder to save uploaded PDFs
UPLOAD_DIR = "uploaded_docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def main():
    st.title("📄 CiteBot - Document Ingestion Demo")
    st.write("Select an existing PDF or upload a new one to process.")

    # 1️⃣ Show existing PDFs
    existing_files = [f for f in os.listdir(UPLOAD_DIR) if f.endswith(".pdf")]
    selected_files = st.multiselect(
        "Choose from existing PDFs",
        options=existing_files
    )

    # 2️⃣ Upload new PDFs
    uploaded_files = st.file_uploader(
        "Or upload new PDFs", type=["pdf"], accept_multiple_files=True
    )

    # Save uploaded files permanently
    if uploaded_files:
        for f in uploaded_files:
            save_path = os.path.join(UPLOAD_DIR, f.name)
            with open(save_path, "wb") as file_out:
                file_out.write(f.read())
            st.success(f"Saved uploaded file: {f.name}")
            selected_files.append(f.name)  # Add uploaded file to selection

    # 3️⃣ Process selected files
    if selected_files:
        st.subheader("Processing Selected PDFs...")
        for fname in selected_files:
            path = os.path.join(UPLOAD_DIR, fname)
            extracted_text = tokenize_document(path)
            st.markdown(f"**{fname}** - first 1000 chars:")
            st.text(extracted_text[:1000])
    else:
        st.info("No files selected or uploaded.")


if __name__ == "__main__":
    main()
