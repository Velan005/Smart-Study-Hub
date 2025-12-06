# 🚀 Backend Setup Guide

## Quick Start

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Install Ollama
Download from: https://ollama.ai

### 3. Pull Model
```bash
ollama pull mistral
```

### 4. Run Backend
```bash
# From backend directory
python -m app.main
```

### 5. Test
- API Docs: http://localhost:8000/docs
- Health: http://localhost:8000/api/health
- Test: http://localhost:8000/test

## Docker Setup

```bash
# From project root
docker-compose up
```

## API Endpoints

- `GET /api/health` - Check Ollama status
- `GET /api/models` - List available models
- `POST /api/upload` - Upload document
- `POST /api/chat?question=...` - Chat (non-streaming)
- `GET /api/chat/stream?question=...` - Chat (streaming)

## Environment Variables

Create `backend/.env`:
```env
APP_NAME=AI Hackathon Agent
DEBUG=True
DEFAULT_LLM=mistral
OLLAMA_BASE_URL=http://localhost:11434
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

## Troubleshooting

### Import Errors
```bash
# Test imports
python test_backend.py
```

### Ollama Not Running
```bash
# Check Ollama
curl http://localhost:11434/api/tags

# Start Ollama
ollama serve
```

### Port Already in Use
```bash
# Change port in main.py or use:
uvicorn app.main:app --port 8001
```

## Integration with Frontend

The backend is configured with CORS to accept requests from any origin. Your smart-study-hub frontend can connect to:

```javascript
const API_BASE = 'http://localhost:8000';

// Health check
fetch(`${API_BASE}/api/health`)

// Upload document
const formData = new FormData();
formData.append('file', file);
fetch(`${API_BASE}/api/upload`, { method: 'POST', body: formData })

// Chat
fetch(`${API_BASE}/api/chat?question=${encodeURIComponent(question)}`)
```

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── api/
│   │   ├── __init__.py
│   │   └── chat.py          # Chat endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py        # Configuration
│   └── services/
│       ├── __init__.py
│       ├── llm_service.py   # Ollama integration
│       └── rag_service.py   # RAG with ChromaDB
├── data/                    # Document storage
├── requirements.txt
└── Dockerfile
```
