# 📄 Chat With PDF Using RAG

A Retrieval-Augmented Generation (RAG) application built using LangChain, Hugging Face Embeddings, Chroma Vector Database, Google Gemini, and Streamlit.

Users can upload a PDF document and ask questions based on its content. The application retrieves relevant chunks from the document and generates accurate answers using Gemini.



## 🚀 Features

* Upload PDF files
* Extract text from PDF
* Split text into chunks
* Generate embeddings using Hugging Face
* Store embeddings in Chroma Vector Database
* Retrieve relevant content
* Answer questions using Google Gemini
* Simple Streamlit UI



## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* Google Gemini
* Hugging Face Embeddings
* ChromaDB
* PyMuPDF



## 📂 Project Structure


CHAT_WITH_RAG_PDF/
│
├── app.py
├── requirements.txt
├── .env
│
├── data/
│
├── chroma_db/
│
└── src/
    ├── pdf_loader.py
    ├── text_splitter.py
    ├── embeddings.py
    ├── vector_store.py
    ├── retriever.py
    ├── llm.py
    └── rag_chain.py



## ⚙️ Installation

### 1. Clone Repository


git clone https://github.com/vaibhav07772/chat-with-rag-pdf.git

cd chat-with-rag-pdf


### 2. Create Virtual Environment


conda create -n rag_env python=3.10

conda activate rag_env


### 3. Install Dependencies


pip install -r requirements.txt




## 🔑 Environment Variables

Create a `.env` file in the root directory.


GOOGLE_API_KEY=your_google_api_key


Get your Gemini API Key from:

https://aistudio.google.com/



## ▶️ Run Application


streamlit run app.py


Application will open in your browser.



## 🧠 RAG Workflow

1. Upload PDF
2. Extract text from PDF
3. Split text into chunks
4. Create embeddings
5. Store embeddings in ChromaDB
6. Retrieve relevant chunks
7. Send context + query to Gemini
8. Generate final answer



## Example Questions

* Summarize this PDF
* What is the main topic?
* Explain chapter 2
* List key points from the document
* What conclusions are mentioned?



## Future Improvements

* Chat History
* Multiple PDF Support
* Conversational Memory
* FAISS Support
* Source Citation
* PDF Download Support



## Author

Vaibhav Singh

Built with ❤️ using LangChain and Gemini.
