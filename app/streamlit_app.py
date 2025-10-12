import streamlit as st
import os
import sys

# Add project root to sys.path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.pipeline import tokenize_document, process_document_for_embeddings

# Folder to save uploaded PDFs
UPLOAD_DIR = "uploaded_docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def main():
    st.title("📄 CiteBot - Document Embedding Demo")
    st.write("Upload or select PDFs to ingest, tokenize, and generate embeddings.")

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
            st.success(f"✅ Saved uploaded file: {f.name}")
            selected_files.append(f.name)  # Add uploaded file to selection

    # 3️⃣ Process selected files
    if selected_files:
        st.subheader("Processing Selected PDFs...")
        for fname in selected_files:
            path = os.path.join(UPLOAD_DIR, fname)
            st.write(f"📘 Generating embeddings for {fname}...")

            try:
                emb_path = process_document_for_embeddings(path, fname)
                if emb_path and os.path.exists(emb_path):
                    st.success(f"✅ Embeddings Generated Successfully for {fname}")
                else:
                    st.error(f"❌ Oops! Something went wrong while generating embeddings for {fname}")
            except Exception as e:
                st.error(f"⚠️ Error processing {fname}: {e}")

    else:
        st.info("No files selected or uploaded.")


if __name__ == "__main__":
    main()
