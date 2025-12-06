# Frontend-Backend Connection Guide

## ✅ Setup Complete

### Backend API
- **URL**: http://localhost:8000
- **Docs**: http://localhost:8000/docs
- **Health**: http://localhost:8000/api/health

### Frontend
- **URL**: http://localhost:3000
- **Test Page**: http://localhost:3000/test-api

### API Client
Location: `smart-study-hub/frontend/lib/api.ts`

Usage:
```typescript
import { api } from "@/lib/api";

// Check backend health
const health = await api.health();

// Upload document
const result = await api.uploadDocument(file);

// Chat
const response = await api.chat("Your question");
```

## 🚀 Start Services

### Option 1: Batch Script
```bash
START_SERVICES.bat
```

### Option 2: Manual
```bash
# Terminal 1 - Backend
cd ai-hackathon-agent\backend
python -m app.main

# Terminal 2 - Frontend
cd smart-study-hub\frontend
npm run dev
```

## 🧪 Test Connection

### Option 1: Test Script
```bash
TEST_CONNECTION.bat
```

### Option 2: Browser
1. Start both services
2. Visit: http://localhost:3000/test-api
3. Click "Test Backend Connection"

### Option 3: cURL
```bash
curl http://localhost:8000/api/health
```

## 📝 Environment Variables

Frontend `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Backend `.env`:
```
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_LLM=mistral
```

## ✅ Connection Verified

Both services are now connected and ready to use!
