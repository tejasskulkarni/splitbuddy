import speech_recognition as sr
import subprocess

def speech_to_text(ogg_path: str) -> str:
    wav_path = "voice.wav"

    # Convert OGG (Telegram voice) → WAV
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            ogg_path,
            "-ac",
            "1",
            "-ar",
            "16000",
            wav_path,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True,
    )

    recognizer = sr.Recognizer()
    with sr.AudioFile(wav_path) as source:
        audio = recognizer.record(source)

    text = recognizer.recognize_google(audio)
    return text


