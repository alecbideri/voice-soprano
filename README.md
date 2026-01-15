# Voice Soprano - AI Voice Assistant

A voice-enabled AI assistant combining **Gemini 2.5 Flash** (brain) with **Soprano TTS** (voice) for natural, spoken AI interactions.

## 🎯 What's Included

This fork extends the original Soprano TTS with:

| Component | Description |
|-----------|-------------|
| `voice_assistant.py` | CLI voice assistant with buffered/streaming audio |
| `voice_api.py` | FastAPI server for web integration |
| `index.html` | Modern dark-themed Web UI |
| `.env` | Environment configuration for API keys |

## 🙏 Credits

This project is built on top of **[Soprano TTS](https://github.com/ekwek1/soprano)** by [@ekwek1](https://github.com/ekwek1).

> **Soprano** is an ultra-lightweight, on-device text-to-speech model with:
> - Up to 20x real-time on CPU, 2000x on GPU
> - <1 GB memory usage (80M parameters)
> - Supports CUDA, CPU, and MPS

The native WebUI had compatibility issues on Windows, so this fork includes a custom Web UI and CLI assistant for testing.

---

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/alecbideri/voice-soprano.git
cd voice-soprano
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install soprano-tts google-genai python-dotenv fastapi uvicorn
```

### 2. Configure API Key

Create a `.env` file:
```
GEMINI_API_KEY=your-gemini-api-key
```

Get a free key at [aistudio.google.com](https://aistudio.google.com/)

### 3. Run

**Option A: Web UI**
```bash
python voice_api.py
# Open http://localhost:8000 in browser
```

**Option B: CLI Assistant**
```bash
python voice_assistant.py
```

---

## 📁 Project Structure

```
voice-soprano/
├── index.html           # Web UI (dark theme)
├── voice_api.py         # FastAPI server
├── voice_assistant.py   # CLI assistant
├── demo.py              # Simple TTS test
├── .env                 # API keys (not committed)
├── soprano/             # Original Soprano source
└── venv/                # Virtual environment
```

---

## 🖥️ System Requirements

| Requirement | Minimum |
|-------------|---------|
| Python | 3.10+ |
| RAM | 4 GB (model uses <1 GB) |
| GPU | Optional (CPU works fine) |

**Tested on:** Windows 11, AMD Ryzen with Vega 8 (CPU mode)

---

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/chat` | POST | Get AI response + audio |
| `/tts` | POST | Text-to-speech only |
| `/health` | GET | Server status |
| `/audio/{id}` | GET | Retrieve audio file |

---

## 🔗 Links

- **This Fork:** [github.com/alecbideri/voice-soprano](https://github.com/alecbideri/voice-soprano)
- **Original Soprano:** [github.com/ekwek1/soprano](https://github.com/ekwek1/soprano)
- **Hugging Face Demo:** [huggingface.co/spaces/ekwek/Soprano-TTS](https://huggingface.co/spaces/ekwek/Soprano-TTS)

---

## 📄 License

Apache-2.0 (inherited from original Soprano project)
