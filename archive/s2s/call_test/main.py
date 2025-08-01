# voice_ai_demo.py
import streamlit as st
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import asyncio
from faster_whisper import WhisperModel
import subprocess
import os
from openai import OpenAI

# Cấu hình OpenAI
# openai.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Record voice
def record_voice(duration=5, fs=16000):
    st.info("🎙 Đang ghi âm...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    temp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    write(temp_wav.name, fs, recording)
    return temp_wav.name

# Whisper transcribe
def transcribe(audio_path):
    model = WhisperModel("base", compute_type="int8")
    segments, _ = model.transcribe(audio_path)
    full_text = " ".join([seg.text for seg in segments])
    return full_text

# Call GPT
def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Bạn là trợ lý AI thân thiện, nói tiếng Việt."},
            {"role": "user", "content": prompt},
        ]
    )
    return response.choices[0].message.content.strip()

# Convert text to speech using edge-tts
async def speak_text(text):
    temp_mp3 = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    cmd = f'edge-tts --text "{text}" --voice vi-VN-HoaiMyNeural --write-media {temp_mp3.name}'
    subprocess.call(cmd, shell=True)
    st.audio(temp_mp3.name, format="audio/mp3")

# UI
st.title("🎤 Trợ lý AI bằng giọng nói")

if st.button("Bấm để nói"):
    audio = record_voice()
    text = transcribe(audio)
    st.write(f"🗣 Bạn nói: {text}")
    
    reply = chat_with_gpt(text)
    st.write(f"🤖 AI: {reply}")
    
    asyncio.run(speak_text(reply))