# 🚀 Smart Study Hub + AI Backend

> **New User?** Start here: [QUICK_START.md](QUICK_START.md) | Detailed guide: [SETUP_GUIDE.md](SETUP_GUIDE.md)

## Quick Start (All Services)

### Option 1: One-Click Start (Windows)
```bash
start_all.bat
```

This will:
1. Start Ollama (if not running)
2. Start Backend (port 8000)
3. Start Frontend (port 3000)
4. Open browser automatically

### Option 2: Manual Start

#### 1. Start Ollama
```bash
ollama serve
```

#### 2. Start Backend
```bash
start_backend.bat
# OR manually:
cd ai-hackathon-agent\backend
python -m app.main
```

#### 3. Start Frontend
```bash
start_frontend.bat
# OR manually:
cd smart-study-hub\frontend
npm run dev
```

## 🌐 Access Points

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Ollama**: http://localhost:11434

## 📋 Prerequisites

### Backend
```bash
cd ai-hackathon-agent\backend
pip install -r requirements.txt
```

### Frontend
```bash
cd smart-study-hub\frontend
npm install
```

### Ollama
1. Download: https://ollama.ai
2. Install and run: `ollama serve`
3. Pull model: `ollama pull mistral`

## 🔧 Individual Scripts

- `start_all.bat` - Start everything
- `start_backend.bat` - Backend only
- `start_frontend.bat` - Frontend only

## 🐛 Troubleshooting

### Backend won't start
```bash
cd ai-hackathon-agent\backend
python test_backend.py
```

### Frontend won't start
```bash
cd smart-study-hub\frontend
npm install
npm run dev
```

### Ollama not responding
```bash
# Check if running
curl http://localhost:11434/api/tags

# Restart
taskkill /F /IM ollama.exe
ollama serve
```

## 📁 Project Structure

```
project/
├── smart-study-hub/
│   └── frontend/          # Next.js frontend (port 3000)
├── ai-hackathon-agent/
│   └── backend/           # FastAPI backend (port 8000)
├── start_all.bat          # Start everything
├── start_backend.bat      # Backend only
└── start_frontend.bat     # Frontend only
```

## 🔗 API Integration

The frontend connects to backend at `http://localhost:8000`

Example API calls:
```javascript
// Health check
fetch('http://localhost:8000/api/health')

// Upload document
const formData = new FormData();
formData.append('file', file);
fetch('http://localhost:8000/api/upload', { 
  method: 'POST', 
  body: formData 
})

// Chat
fetch('http://localhost:8000/api/chat?question=Hello')
```
