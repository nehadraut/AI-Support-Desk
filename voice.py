import io
import speech_recognition as sr
from gtts import gTTS

def speech_to_text(audio):
    recognizer = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
        data = recognizer.record(source)
    try:
        return recognizer.recognize_google(data, language="en-IN")
    except sr.UnknownValueError:
        raise RuntimeError("I couldn't understand that. Please speak clearly and try again.")

def text_to_speech(text):
    out = io.BytesIO()
    gTTS(text).write_to_fp(out)
    return out.getvalue()