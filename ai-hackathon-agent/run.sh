#!/bin/bash

echo "🚀 AI Hackathon Agent - One-Click Start"
echo "========================================"

# Create directories
mkdir -p backend/data

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama not found. Installing..."
    curl -fsSL https://ollama.ai/install.sh | sh
fi

# Start Ollama in background
echo "🤖 Starting Ollama..."
ollama serve &
sleep 5

# Pull default model if not exists
if ! ollama list | grep -q "mistral"; then
    echo "📥 Downloading Mistral model (this will take a few minutes)..."
    ollama pull mistral
fi

# Setup Python environment
echo "🐍 Setting up Python environment..."
cd backend
python3 -m venv venv 2>/dev/null || echo "Using existing venv"
source venv/bin/activate
pip install -r requirements.txt

# Start backend
echo "🌐 Starting AI backend on http://localhost:8000"
echo "📚 API docs: http://localhost:8000/docs"
echo "💻 Frontend: Open frontend/index.html in browser"
echo ""
echo "Press Ctrl+C to stop"
echo "========================================"

python -m app.main