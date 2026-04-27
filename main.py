from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import os

from pdf_loader import PDFProcessor
from vector_store import VectorStoreManager
from rag_chain import RAGChain

app = FastAPI(title="RAG Smart Assistant", version="1.0.0")

vector_manager = None
rag_chain = None

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str
    sources: Optional[List[str]] = None
    pages: Optional[List[int]] = None

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global vector_manager, rag_chain
    
    if not file.filename.endswith('.pdf'):
        raise HTTPException(400, "Only PDF files are allowed")
    
    temp_path = PDFProcessor.save_temp_pdf(file)
    
    try:
        chunks, original_docs = PDFProcessor.load_and_split(temp_path)
        vector_manager = VectorStoreManager()
        vector_manager.create_index(chunks)
        rag_chain = RAGChain(vector_manager.vector_store)
        
        return {
            "message": f"Successfully uploaded {file.filename}",
            "pages": len(original_docs),
            "chunks": len(chunks)
        }
        
    except Exception as e:
        raise HTTPException(500, f"Error: {str(e)}")
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)

@app.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    global rag_chain
    
    if not rag_chain:
        raise HTTPException(400, "Please upload a PDF file first")
    
    try:
        result = rag_chain.answer(request.question)
        
        sources = []
        pages = []
        for doc in result["source_documents"]:
            if hasattr(doc, 'metadata'):
                if 'source' in doc.metadata:
                    sources.append(os.path.basename(doc.metadata['source']))
                if 'page' in doc.metadata:
                    pages.append(doc.metadata['page'] + 1)
        
        return AnswerResponse(
            answer=result["answer"],
            sources=list(set(sources)) if sources else None,
            pages=list(set(pages)) if pages else None
        )
        
    except Exception as e:
        raise HTTPException(500, f"Error: {str(e)}")

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "ready": rag_chain is not None,
        "api_version": "1.0.0"
    }

@app.get("/")
async def root():
    return {
        "name": "RAG Smart Assistant",
        "endpoints": {
            "upload": "POST /upload - Upload a PDF file",
            "ask": "POST /ask - Ask a question",
            "docs": "GET /docs - Interactive API documentation"
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*50)
    print("🚀 RAG Smart Assistant is Running!")
    print("="*50)
    print("📚 API Docs: http://127.0.0.1:8000/docs")
    print("💚 Health Check: http://127.0.0.1:8000/health")
    print("="*50 + "\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)