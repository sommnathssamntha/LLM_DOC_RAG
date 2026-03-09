# LLM Document RAG System

A **Retrieval-Augmented Generation (RAG)** system built with LangChain, LangGraph, and OpenAI that enables semantic document search and question-answering capabilities.

## 🎯 Project Overview

This system implements a sophisticated RAG pipeline that:

- Loads documents from multiple sources (URLs, PDFs, text files)
- Splits documents into manageable chunks
- Creates vector embeddings for semantic search
- Uses LangGraph to orchestrate a multi-node RAG workflow
- Leverages ReAct agent pattern for intelligent reasoning

## ✨ Features

- **Multi-source Document Loading**: Support for URLs, PDFs, and text files
- **Semantic Search**: Uses OpenAI embeddings for intelligent document retrieval
- **LangGraph Workflow**: Orchestrated RAG pipeline with multiple processing nodes
- **ReAct Pattern**: Reasoning and acting based on retrieved context
- **Streamlit UI**: Interactive web interface for document search and Q&A
- **Vector Store**: FAISS-based vector database for efficient retrieval

## 🏗️ System Architecture

### LLM Graph Flow

```mermaid
graph TD
    A["📥 User Question"] --> B["🔍 Document Retrieval Node"]
    B --> C["📚 Vector Store<br/>FAISS + OpenAI Embeddings"]
    C --> D["📄 Retrieved Documents"]
    D --> E["🤖 Answer Generation Node"]
    E --> F["🧠 LLM<br/>GPT-4o"]
    F --> G["✅ Generated Answer"]
    G --> H["📤 Response to User"]

    style A fill:#e1f5ff
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#e8f5e9
    style E fill:#fff3e0
    style F fill:#f3e5f5
    style G fill:#e8f5e9
    style H fill:#e1f5ff
```

### Component Architecture

```
LLM_Doc_RAG/
├── Document Ingestion Pipeline
│   ├── DocumentProcessor (Load & Split)
│   └── Support for URLs, PDFs, Text files
│
├── Vector Store Management
│   ├── FAISS Vector Store
│   └── OpenAI Embeddings
│
├── LangGraph RAG Workflow
│   ├── Retriever Node
│   ├── Responder Node
│   └── State Management (RAGState)
│
├── ReAct Agent Pattern
│   └── Reasoning → Acting → Observing
│
└── Streamlit Interface
    └── Interactive Q&A UI
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API Key

### Installation

1. Clone the repository

```bash
cd LLM_Doc_Rag
```

2. Create a virtual environment

```bash
python -m venv llm_doc_venv
source llm_doc_venv/Scripts/activate  # Windows
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Set up environment variables

```bash
# Create .env file
echo OPENAI_API_KEY=your_api_key_here > .env
```

5. Run the Streamlit application

```bash
streamlit run streamlit_app.py
```

The application will open at `http://localhost:8501`

### ✅ Verification Steps

Once the Streamlit app is running:

1. **Check System Initialization**: Look for "✅ System ready! (X document chunks loaded)" message
2. **Test Query**: Enter a question like "how to create tool"
3. **Click Search**: Click the "🔍 Search" button
4. **Verify Answer**: Confirm that an intelligent answer is generated based on retrieved documents
5. **Check History**: View the query history with execution time

**Expected Behavior:**

- Page loads without errors
- Documents are loaded and processed automatically
- Query returns a relevant answer within a few seconds
- Answer includes context from the ingested documents

## 📊 Working System Evidence

### ✅ System Verification

The system has been successfully tested and verified working:

**Live Application Screenshot:**

![RAG Document Search Application](rag_screenshot.png)

**Working Features:**

- ✅ System successfully initialized with all components
- ✅ Documents loaded and processed from URLs
- ✅ Vector embeddings created and stored in FAISS
- ✅ Query processing: "how to create tool"
- ✅ Intelligent answer generated from retrieved documents using GPT-4o
- ✅ Real-time search with spinner feedback in Streamlit UI
- ✅ Complete RAG pipeline with ReAct pattern workflow

**Example Query Result:**

```
Question: "how to create tool"

Answer: To create a tool, whether physical or digital, involves several steps
that include design, development, and testing. Here's a general outline for
creating a tool:

1. Identify the Purpose: Determine the specific problem or need that your tool
   will address. Understanding the purpose will guide the design and functionality.

2. Research and Conceptualization: Research existing solutions to gather insights
   and inspiration. Conceptualize your tool's design, considering the features
   and functionalities it should have.
```

## 🔄 Workflow Details

### 1. **Document Ingestion Phase**

```
DocumentProcessor
├── load_from_url(url) → Load web content
├── load_from_pdf(path) → Load PDF files
├── load_from_text(path) → Load text files
└── split_document_to_chunks() → Create chunks
```

### 2. **Vector Store Creation**

```
VectorStore
├── create_retriever(documents) → Create embeddings
├── get_retriever() → Get retriever instance
└── retrieve(query) → Semantic search
```

### 3. **LangGraph RAG Workflow** (ReAct Pattern)

The system uses **ReAct (Reasoning + Acting)** pattern with two main nodes:

#### **Retriever Node** 🔍

- Reason: Understands user query semantics
- Act: Searches vector store for relevant documents
- Observe: Gets list of relevant documents

#### **Responder Node** 🤖

- Reason: Analyzes retrieved context
- Act: Creates prompt with context + question
- Observe: Generates answer using LLM

### 4. **Graph Execution**

```
User Input
    ↓
[Retriever Node] → Fetch relevant docs
    ↓
[Responder Node] → Generate answer with context
    ↓
Return Result
```

## 🛠️ Key Components

### DocumentProcessor (`src/document_ingestion/document_processor.py`)

Handles loading and chunking documents from various sources.

### VectorStore (`src/vectorstore/vectorstore.py`)

Manages embeddings and semantic retrieval using FAISS.

### RAGNodes (`src/nodes/nodes.py`)

Implements the ReAct workflow nodes:

- `retriever_docs()` - Retrieves relevant documents
- `generate_answer()` - Generates answers from context

### GraphBuilder (`src/graph_builder/graph_builder.py`)

Orchestrates the LangGraph workflow and executes the RAG pipeline.

## 🔌 Technologies Used

- **LangChain**: Document loading, text splitting, embeddings
- **LangGraph**: Workflow orchestration and state management
- **FAISS**: Efficient vector similarity search
- **OpenAI**: GPT-4o for answer generation and embeddings
- **Streamlit**: Interactive web interface
- **Pydantic**: Data validation and state management

## ⚙️ Configuration

Edit `src/config/config.py` to customize:

```python
# Model Configuration
LLM_MODEL = "openai:gpt-4o"

# Document Processing
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Default URLs
DEFAULT_URLS = [
    "https://lilianweng.github.io/posts/2023-06-23-agent/",
    "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/"
]
```

## 📈 Performance Notes

- Uses FAISS for O(1) approximate nearest neighbor search
- Chunking (500 chars with 50 char overlap) balances context and efficiency
- Asynchronous Streamlit processing with spinner feedback
- Stateful session management to avoid reprocessing

## 🐛 Troubleshooting

If you encounter initialization errors:

1. Verify OpenAI API key is set in `.env`
2. Check internet connection for URL-based documents
3. Ensure all dependencies are installed: `pip install -r requirements.txt`
4. Clear Streamlit cache: `streamlit cache clear`

## 📝 License

This project demonstrates a production-ready RAG system architecture.

## 🤝 Contributing

Feel free to extend this system with:

- Additional document loaders (Excel, Word, etc.)
- Different vector stores (Pinecone, Weaviate)
- Advanced ReAct patterns and tool use
- Custom prompt templates
- Multi-document summarization
