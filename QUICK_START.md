# ⚡ Quick Start - 5 Minutes

## 1️⃣ Install Prerequisites (2 min)

### Install Ollama
```bash
# Download from: https://ollama.ai
# After install, run:
ollama serve
ollama pull mistral
```

## 2️⃣ Install Dependencies (2 min)

### Backend
```bash
cd ai-hackathon-agent\backend
pip install -r requirements.txt
pip install tf-keras
```

### Frontend
```bash
cd smart-study-hub\frontend
npm install
```

## 3️⃣ Start Everything (1 min)

```bash
# From project root
START_SERVICES.bat
```

## 4️⃣ Open Browser

Visit: **http://localhost:3000/demo**

## 5️⃣ Test It

1. Upload a document
2. Ask: "What is this about?"
3. Get AI response!

---

## ✅ Verification Checklist

- [ ] Ollama running (http://localhost:11434)
- [ ] Backend running (http://localhost:8000)
- [ ] Frontend running (http://localhost:3000)
- [ ] Can upload files
- [ ] Can chat with AI

## 🆘 Problems?

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed troubleshooting.
