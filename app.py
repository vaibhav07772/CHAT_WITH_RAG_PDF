import streamlit as st
import os

from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.retriever import get_retriever
from src.llm import load_llm
from src.rag_chain import create_qa_chain

st.set_page_config(page_title="Chat with PDF")

st.title("📄 Chat with PDF using RAG")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if uploaded_file:

    pdf_path = os.path.join("data", uploaded_file.name)

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("PDF Uploaded Successfully")

    with st.spinner("Processing PDF..."):

        documents = load_pdf(pdf_path)

        chunks = split_documents(documents)

        embeddings = get_embedding_model()

        vector_store = create_vector_store(
            chunks,
            embeddings
        )

        retriever = get_retriever(vector_store)

        llm = load_llm()

        qa_chain = create_qa_chain(
            llm,
            retriever
        )

    st.success("PDF Ready for Chat")

    user_question = st.text_input(
        "Ask Question from PDF"
    )

    if user_question:

        response = qa_chain.run(user_question)

        st.write("### Answer:")
        st.write(response)