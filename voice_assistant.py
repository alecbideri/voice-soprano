"""
Gemini + Soprano Voice Assistant (Optimized)
=============================================
Optimized for CPU performance with buffer options.

Usage:
    python voice_assistant.py
"""

import os
from soprano import SopranoTTS
from soprano.utils.streaming import play_stream
import sounddevice as sd
import numpy as np

# Load .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Try to import Gemini
try:
    from google import genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    print("⚠️ google-genai not installed. Install with: pip install google-genai")


class VoiceAssistant:
    def __init__(self, gemini_api_key: str = None, streaming: bool = False):
        """
        Args:
            streaming: If True, plays audio in real-time (may glitch on slow CPUs)
                      If False, generates full audio first then plays (smoother)
        """
        print("🔊 Loading Soprano TTS...")
        self.tts = SopranoTTS()
        self.streaming = streaming
        
        if GEMINI_AVAILABLE:
            api_key = gemini_api_key or os.environ.get("GEMINI_API_KEY")
            if api_key:
                print("🧠 Connecting to Gemini API...")
                self.client = genai.Client(api_key=api_key)
                self.model = "gemini-2.5-flash"
                self.gemini_ready = True
            else:
                print("⚠️ No Gemini API key provided. Text-only mode.")
                self.gemini_ready = False
        else:
            self.gemini_ready = False
        
        mode = "streaming" if streaming else "buffered (smoother)"
        print(f"✅ Voice Assistant ready! Mode: {mode}\n")
    
    def think(self, user_input: str) -> str:
        """Get response from Gemini"""
        if not self.gemini_ready:
            return f"Echo: {user_input}"
        
        from google.genai import types
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=user_input,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful voice assistant. Give complete, natural responses of 2-4 sentences that will be spoken aloud.",
                max_output_tokens=500,
                temperature=0.7,
            )
        )
        return response.text
    
    def speak_buffered(self, text: str):
        """Generate full audio then play (smoother, no glitches)"""
        print("🔄 Generating audio...")
        audio = self.tts.infer(text)
        audio_np = audio.numpy()
        
        # Add small silence padding at the end to prevent cutoff
        padding = np.zeros(int(32000 * 0.3), dtype=audio_np.dtype)  # 0.3 seconds
        audio_with_padding = np.concatenate([audio_np, padding])
        
        print("🔊 Playing...")
        # Play using sounddevice with blocking
        sd.play(audio_with_padding, samplerate=32000, blocking=True)
    
    def speak_stream(self, text: str):
        """Stream audio in real-time (may glitch on slow hardware)"""
        print("🔊 Streaming...")
        # Larger chunk_size = smoother but higher latency
        stream = self.tts.infer_stream(text, chunk_size=4)  # Increased from 1 to 4
        play_stream(stream)
    
    def speak(self, text: str):
        """Speak using configured mode"""
        if self.streaming:
            self.speak_stream(text)
        else:
            self.speak_buffered(text)
    
    def chat(self, user_input: str) -> str:
        """Full conversation: think + speak"""
        print(f"👤 You: {user_input}")
        
        # Get AI response
        response = self.think(user_input)
        print(f"🤖 AI: {response}")
        
        # Play audio
        self.speak(response)
        
        return response


def main():
    print("=" * 50)
    print("🎙️  Voice Assistant Setup")
    print("=" * 50)
    print("\nChoose audio mode:")
    print("  1. Buffered (recommended for your CPU - no glitches)")
    print("  2. Streaming (real-time, may glitch)")
    
    choice = input("\nEnter 1 or 2 [default: 1]: ").strip()
    streaming = (choice == "2")
    
    assistant = VoiceAssistant(streaming=streaming)
    
    print("=" * 50)
    print("Type your message and press Enter.")
    print("Type 'quit' to exit.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            if not user_input:
                continue
            
            assistant.chat(user_input)
            print()
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
