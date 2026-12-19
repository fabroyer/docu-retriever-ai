# DocuRetriever AI

## Overview

DocuRetriever AI is a document question-answering application built with Python.
It uses Retrieval-Augmented Generation (RAG) to answer questions based only on indexed documents, their metadata, and conversation history.

The project uses LangChain to build the RAG pipeline, LangGraph to manage question classification and workflow routing, and ChromaDB to store document embeddings.

## Features

- Generate answers using an OpenAI language model
- Retrieve relevant content using hybrid search (MMR and BM25)
- Classify user questions using LangGraph
- Use conversation history as context
- Manage documents through a Django REST Framework API

## Tech Stack

- Python
- Django REST Framework
- LangChain
- LangGraph
- ChromaDB
- OpenAI API

## Installation

### Clone the Repository

```bash
git clone https://github.com/fabroyer/docu-retriever-ai.git
cd docu-retriever-ai
```

### Create and Activate Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Mac/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root and add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key
```

## Usage

### Run the Django Development Server

```bash
python manage.py runserver
```

### Upload Documents

1. Start the Django development server.
2. Open `http://127.0.0.1:8000/api/documents/` in your browser.
3. Select a PDF file and submit it with 'POST'.
4. The application extracts the text, splits it into chunks, and indexes it in ChromaDB.

Once indexed, the document is available for questions through the chatbot.

### Run the Chatbot

```bash
python cli.py
```

### API Endpoints

- `/api/check/`: Check if the application is running.
- `/api/documents/`: Upload and view documents.

The API is available locally at:

```text
http://127.0.0.1:8000/
```

## Database

ChromaDB stores document embeddings and text chunks locally in the `chroma_db/` directory.