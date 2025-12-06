#!/usr/bin/env python3
"""Quick test script for backend"""

import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

def test_imports():
    """Test if all imports work"""
    try:
        print("Testing imports...")
        from app.main import app
        from app.core.config import config
        from app.services.llm_service import LLMService
        from app.services.rag_service import RAGService
        print("✅ All imports successful!")
        print(f"📁 Data directory: {config.DATA_DIR}")
        print(f"🤖 Default LLM: {config.DEFAULT_LLM}")
        print(f"🔗 Ollama URL: {config.OLLAMA_BASE_URL}")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

if __name__ == "__main__":
    if test_imports():
        print("\n✅ Backend is ready!")
        print("\nNext steps:")
        print("1. cd backend")
        print("2. python -m app.main")
        print("3. Open http://localhost:8000/docs")
    else:
        print("\n❌ Fix the errors above first")
        sys.exit(1)
