import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    LLM_MODEL = "llama-3.3-70b-versatile"
    TEMPERATURE = 0
    
config = Config()