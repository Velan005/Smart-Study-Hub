from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from app.services.rag_service import RAGService
from app.services.llm_service import LLMService

router = APIRouter()
rag_service = None
llm_service = None

def get_rag_service():
    global rag_service
    if rag_service is None:
        rag_service = RAGService()
    return rag_service

def get_llm_service():
    global llm_service
    if llm_service is None:
        llm_service = LLMService()
    return llm_service

@router.get("/health")
async def health():
    """Health check endpoint"""
    try:
        ollama_running = await get_llm_service().check_ollama()
        return {
            "status": "healthy" if ollama_running else "warning",
            "ollama": "running" if ollama_running else "not running",
            "message": "Install Ollama from https://ollama.ai" if not ollama_running else "Ready!"
        }
    except Exception as e:
        return {
            "status": "error",
            "ollama": "error",
            "message": str(e)
        }

@router.get("/models")
async def get_models():
    """Get available models"""
    try:
        models = await get_llm_service().get_models()
        return {
            "success": True,
            "models": models,
            "default": "mistral",
            "message": f"Found {len(models)} models"
        }
    except Exception as e:
        return {
            "success": False,
            "models": [],
            "message": str(e)
        }

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload and process a document"""
    try:
        # Read file content
        content_bytes = await file.read()
        # Try UTF-8 first, fallback to latin-1
        try:
            content = content_bytes.decode('utf-8')
        except Exception:
            content = content_bytes.decode('latin-1', errors='ignore')

        # Process document
        chunks = await get_rag_service().load_document(file.filename, content)

        return {
            "success": True,
            "filename": file.filename,
            "chunks": chunks,
            "message": f"✅ Document '{file.filename}' processed ({chunks} chunks)"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.post("/chat")
async def chat(question: str, model: str = None):
    """Chat with AI (non-streaming)"""
    if not question or question.strip() == "":
        raise HTTPException(status_code=400, detail="Question is required")
    try:
        response = await get_rag_service().query(question, model)
        return {
            "success": True,
            **response
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")

@router.get("/chat/stream")
async def chat_stream(question: str, model: str = None):
    """Stream chat response (SSE)"""
    if not question or question.strip() == "":
        raise HTTPException(status_code=400, detail="Question is required")

    async def generate():
        try:
            async for chunk in get_rag_service().stream_query(question, model):
                yield f"data: {chunk}\n\n"
        except Exception as e:
            yield f"data: ❌ Error: {str(e)}\n\n"
        finally:
            yield "data: [DONE]\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
        }
    )

@router.get("/test")
async def test_api():
    """Test endpoint"""
    return {"message": "API is working!"}
