"""
Soprano TTS Demo Script
Run: python demo.py
"""
from soprano import SopranoTTS

print("Loading Soprano TTS model...")
tts = SopranoTTS()

# Test text
text = "Hello! This is a test of the Soprano text to speech system. It sounds pretty natural, right?"

print(f"Generating audio for: '{text}'")
tts.infer(text, out_path="demo_output.wav")

print("\n✅ Success! Audio saved to: demo_output.wav")
print("You can play it with any audio player.")
