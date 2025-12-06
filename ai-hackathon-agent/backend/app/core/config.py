import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    APP_NAME = os.getenv("APP_NAME", "AI Hackathon Agent")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    
    # Paths - Use absolute paths
    BASE_DIR = Path(__file__).parent.parent.parent.absolute()
    DATA_DIR = BASE_DIR / "data"
    
    # Models
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    DEFAULT_LLM = os.getenv("DEFAULT_LLM", "mistral")
    
    # Ollama
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    
    # ChromaDB
    CHROMA_PERSIST_PATH = str(DATA_DIR / "chroma_db")

config = Config()

if config.DEBUG:
    print(f"[DATA_DIR] {config.DATA_DIR}")
    print(f"[CHROMA_PATH] {config.CHROMA_PERSIST_PATH}")
    print(f"[DEFAULT_LLM] {config.DEFAULT_LLM}")