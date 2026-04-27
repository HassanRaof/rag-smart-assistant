from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import config
import tempfile
import os

class PDFProcessor:
    @staticmethod
    def load_and_split(pdf_path):
        # تحميل ملف PDF
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()
        
        # تقسيم النص إلى أجزاء صغيرة
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        return chunks, documents
    
    @staticmethod
    def save_temp_pdf(uploaded_file):
        # حفظ الملف المرفوع مؤقتًا
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
            content = uploaded_file.file.read()
            tmp.write(content)
            return tmp.name