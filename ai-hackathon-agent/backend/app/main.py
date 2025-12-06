from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.chat import router as chat_router
from app.core.config import config
import os

# Create directories on startup
os.makedirs(str(config.DATA_DIR), exist_ok=True)

# Create FastAPI app
app = FastAPI(
    title=config.APP_NAME,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS - Allow all origins for hackathon
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Include router
app.include_router(chat_router, prefix="/api")

@app.get("/")
async def root():
    return {
        "message": "🚀 AI Hackathon Agent API",
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "health": "GET /api/health",
            "models": "GET /api/models",
            "upload": "POST /api/upload",
            "chat": "POST /api/chat?question=YOUR_QUESTION",
            "stream": "GET /api/chat/stream?question=YOUR_QUESTION"
        }
    }

@app.get("/test")
async def test():
    return {"message": "Backend is working!"}

def start_server():
    """Start the FastAPI server"""
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    start_server()
