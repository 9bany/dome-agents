import queue
import sounddevice as sd
import vosk
import json
import openai
import asyncio
import subprocess
import tempfile
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load model
model = vosk.Model("model/vosk-model-small-vn-0.4")
q = queue.Queue()

# Mic callback
def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))

# Text-to-Speech
async def speak(text):
    temp_mp3 = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    cmd = f'edge-tts --text "{text}" --voice vi-VN-HoaiMyNeural --write-media {temp_mp3.name}'
    subprocess.call(cmd, shell=True)
    try:
        from pydub import AudioSegment
        import simpleaudio as sa

        sound = AudioSegment.from_mp3(temp_mp3.name)
        temp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        sound.export(temp_wav.name, format="wav")

        wave_obj = sa.WaveObject.from_wave_file(temp_wav.name)
        play_obj = wave_obj.play()
        play_obj.wait_done()
    except:
        print("💬", text)

# Call GPT
def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Bạn là một trợ lý AI nói tiếng Việt."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()

# Real-time mic + AI loop
def run_assistant():
    print("🎧 Đang lắng nghe... (Ctrl+C để thoát)")
    rec = vosk.KaldiRecognizer(model, 16000)

    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "")
                if text:
                    print(f"🗣 Bạn nói: {text}")
                    reply = chat_with_gpt(text)
                    print(f"🤖 AI: {reply}")
                    asyncio.run(speak(reply))

run_assistant()