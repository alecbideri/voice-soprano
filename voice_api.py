"""
Voice Assistant API Server
===========================
A deployable FastAPI server that combines Gemini AI with Soprano TTS.

Run:
    python voice_api.py

Then open index.html in your browser!
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import uuid
import tempfile

# Load .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from soprano import SopranoTTS

# Try to import Gemini
try:
    from google import genai
    from google.genai import types
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

app = FastAPI(
    title="Voice Assistant API",
    description="Gemini AI + Soprano TTS Voice API",
    version="1.0.0"
)

# CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instances
tts_model = None
gemini_client = None

class ChatRequest(BaseModel):
    message: str
    return_audio: bool = True

class TTSRequest(BaseModel):
    text: str

class ChatResponse(BaseModel):
    response: str
    audio_url: str | None = None


@app.on_event("startup")
async def startup():
    global tts_model, gemini_client
    
    print("🔊 Loading Soprano TTS model...")
    tts_model = SopranoTTS()
    
    if GEMINI_AVAILABLE:
        api_key = os.environ.get("GEMINI_API_KEY")
        if api_key:
            print("🧠 Connecting to Gemini API...")
            gemini_client = genai.Client(api_key=api_key)
    
    print("✅ Server ready!")
    print("📱 Open index.html in your browser to use the Web UI")


@app.get("/")
async def root():
    return FileResponse("index.html")


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "tts_loaded": tts_model is not None,
        "gemini_connected": gemini_client is not None
    }


@app.post("/chat")
async def chat(request: ChatRequest):
    """Get AI response and optionally generate audio"""
    
    # Get AI response
    if gemini_client:
        response = gemini_client.models.generate_content(
            model="gemini-2.5-flash",
            contents=request.message,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful voice assistant. Give complete, natural responses of 2-4 sentences that will be spoken aloud.",
                max_output_tokens=500,
                temperature=0.7,
            )
        )
        ai_text = response.text
    else:
        ai_text = f"Echo: {request.message} (Gemini not configured)"
    
    # Generate audio if requested
    audio_url = None
    if request.return_audio and tts_model:
        audio_id = str(uuid.uuid4())[:8]
        audio_path = os.path.join(tempfile.gettempdir(), f"response_{audio_id}.wav")
        tts_model.infer(ai_text, out_path=audio_path)
        audio_url = f"/audio/{audio_id}"
    
    return ChatResponse(response=ai_text, audio_url=audio_url)


@app.post("/tts")
async def text_to_speech(request: TTSRequest):
    """Convert text to speech"""
    if not tts_model:
        raise HTTPException(status_code=503, detail="TTS model not loaded")
    
    audio_id = str(uuid.uuid4())[:8]
    audio_path = os.path.join(tempfile.gettempdir(), f"tts_{audio_id}.wav")
    tts_model.infer(request.text, out_path=audio_path)
    
    return FileResponse(
        audio_path,
        media_type="audio/wav",
        filename=f"speech_{audio_id}.wav"
    )


@app.get("/audio/{audio_id}")
async def get_audio(audio_id: str):
    """Retrieve generated audio file"""
    audio_path = os.path.join(tempfile.gettempdir(), f"response_{audio_id}.wav")
    if not os.path.exists(audio_path):
        raise HTTPException(status_code=404, detail="Audio not found")
    
    return FileResponse(audio_path, media_type="audio/wav")


if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*50)
    print("🎙️  Voice Assistant API Server")
    print("="*50)
    print("\nStarting server on http://localhost:8000")
    print("Open index.html in browser to use the Web UI\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
