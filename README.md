# Enterprise RAG Engine - AI PDF Question Answering

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com/)
[![Groq](https://img.shields.io/badge/Groq-LLM-orange.svg)](https://groq.com/)

## What is this project?

RAG Smart Assistant is an AI that reads PDF files and answers questions based ONLY on their content. It uses RAG (Retrieval-Augmented Generation) to ensure accurate answers with sources.

## Features

- Upload PDF files
- Ask questions about the content
- Get answers with page number citations
- Fast API with Swagger UI
- Free LLM via Groq (Llama 3.3)

## Tech Stack

| Tool | Purpose |
|------|---------|
| FastAPI | API Framework |
| LangChain | RAG Framework |
| FAISS | Vector Database |
| Groq | Free LLM |
| HuggingFace | Text Embeddings |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/rag-smart-assistant.git
cd rag-smart-assistant
