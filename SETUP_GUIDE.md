# 🚀 Smart Study Hub - Complete Setup Guide

## 📋 Prerequisites

Before you begin, ensure you have:
- **Python 3.8+** installed
- **Node.js 16+** and npm installed
- **Git** installed
- **Windows OS** (scripts are for Windows)

## 🎯 Quick Start (5 Minutes)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd project
```

### Step 2: Install Ollama
1. Download Ollama from: https://ollama.ai
2. Install and run:
   ```bash
   ollama serve
   ```
3. Pull the AI model:
   ```bash
   ollama pull mistral
   ```

### Step 3: Setup Backend
```bash
cd ai-hackathon-agent\backend
pip install -r requirements.txt
pip install tf-keras
```

### Step 4: Setup Frontend
```bash
cd smart-study-hub\frontend
npm install
```

### Step 5: Start Everything
```bash
# From project root
START_SERVICES.bat
```

This will:
- ✅ Start Ollama
- ✅ Start Backend (port 8000)
- ✅ Start Frontend (port 3000)
- ✅ Open browser automatically

## 🌐 Access the Application

- **Frontend**: http://localhost:3000
- **Demo Page**: http://localhost:3000/demo
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 📖 Detailed Setup

### Backend Setup (Python)

1. **Navigate to backend**
   ```bash
   cd ai-hackathon-agent\backend
   ```

2. **Create virtual environment (optional)**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install tf-keras
   ```

4. **Test backend**
   ```bash
   python -m app.main
   ```

5. **Verify**
   - Visit: http://localhost:8000
   - Should see: API status and endpoints

### Frontend Setup (Next.js)

1. **Navigate to frontend**
   ```bash
   cd smart-study-hub\frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

4. **Verify**
   - Visit: http://localhost:3000
   - Should redirect to signup page

### Ollama Setup

1. **Download & Install**
   - Visit: https://ollama.ai
   - Download for Windows
   - Run installer

2. **Start Ollama**
   ```bash
   ollama serve
   ```

3. **Download AI Model**
   ```bash
   ollama pull mistral
   ```

4. **Verify**
   ```bash
   curl http://localhost:11434/api/tags
   ```

## 🧪 Testing the Setup

### Test 1: Backend Health
```bash
curl http://localhost:8000/api/health
```
Expected: `{"status":"healthy","ollama":"running","message":"Ready!"}`

### Test 2: Upload Document
1. Visit: http://localhost:3000/demo
2. Click "Upload"
3. Select a text file
4. Should see: "✓ Document uploaded"

### Test 3: Chat
1. After uploading, type: "What is this document about?"
2. Click Send
3. Should see: AI response with sources

## 🛠️ Manual Start (Alternative)

If batch script doesn't work:

**Terminal 1 - Ollama:**
```bash
ollama serve
```

**Terminal 2 - Backend:**
```bash
cd ai-hackathon-agent\backend
python -m app.main
```

**Terminal 3 - Frontend:**
```bash
cd smart-study-hub\frontend
npm run dev
```

## 📁 Project Structure

```
project/
├── ai-hackathon-agent/
│   └── backend/              # FastAPI Backend
│       ├── app/
│       │   ├── api/         # API endpoints
│       │   ├── core/        # Configuration
│       │   └── services/    # Business logic
│       └── requirements.txt
│
├── smart-study-hub/
│   └── frontend/            # Next.js Frontend
│       ├── app/            # Pages
│       ├── components/     # UI components
│       └── lib/           # Utilities & API client
│
├── START_SERVICES.bat      # One-click start
└── README.md
```

## 🔧 Troubleshooting

### Backend won't start
```bash
cd ai-hackathon-agent\backend
python test_backend.py
```

### Frontend won't start
```bash
cd smart-study-hub\frontend
rm -rf .next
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

### Port already in use
```bash
# Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Upload fails
- Ensure Ollama is running
- Check backend logs
- Verify tf-keras is installed: `pip install tf-keras`

## 🎓 Usage Guide

### 1. Upload Documents
- Go to http://localhost:3000/demo
- Click upload area
- Select PDF, TXT, or DOCX files
- Wait for processing (first upload takes longer)

### 2. Ask Questions
- Type your question in the chat box
- Press Enter or click Send
- AI will respond with context from your documents

### 3. View Sources
- Responses include source citations
- Shows which document the answer came from

## 🚀 Features

- ✅ Document upload (PDF, TXT, DOCX)
- ✅ AI-powered Q&A with RAG
- ✅ Source citations
- ✅ Real-time chat
- ✅ Multiple document support
- ✅ Local AI (Ollama)
- ✅ No API keys needed

## 📊 API Endpoints

### Health Check
```bash
GET http://localhost:8000/api/health
```

### Upload Document
```bash
POST http://localhost:8000/api/upload
Content-Type: multipart/form-data
Body: file=<your-file>
```

### Chat
```bash
POST http://localhost:8000/api/chat?question=<your-question>
```

### Get Models
```bash
GET http://localhost:8000/api/models
```

## 🔐 Environment Variables

### Backend (.env)
```env
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_LLM=mistral
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 📝 Notes

- First document upload takes 30-60 seconds (downloads embedding model)
- Subsequent uploads are faster
- Ollama must be running for AI responses
- Backend stores documents in `ai-hackathon-agent/backend/data`

## 🆘 Support

If you encounter issues:
1. Check all services are running
2. Review logs in terminal windows
3. Run `TEST_CONNECTION.bat` to verify setup
4. Visit http://localhost:3000/test-api for diagnostics

## 🎉 Success!

If you see:
- ✅ Backend: "Backend is working!"
- ✅ Frontend: Demo page loads
- ✅ Ollama: Health check shows "running"

You're ready to use Smart Study Hub! 🚀
