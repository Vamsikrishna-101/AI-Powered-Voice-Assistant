import speech_recognition as sr
import numpy as np
import scipy.io.wavfile as wavfile
import webrtcvad
from fuzzywuzzy import fuzz
r = sr.Recognizer()
keywords = [
    ('what is the time', 1.5),
    ('what time is it', 1.4),
    ('time please', 1.3),
    ('what is time', 1.3),
]
vad = webrtcvad.Vad(2)
with sr.Microphone(sample_rate=16000) as source:
    r.adjust_for_ambient_noise(source, duration=3)
    r.dynamic_energy_threshold = True
    r.energy_threshold = 800
    print("Say 'what is the time'...")
    audio = r.listen(source, timeout=5, phrase_time_limit=8)
    audio_data = np.frombuffer(audio.get_raw_data(convert_rate=16000, convert_width=2), dtype=np.int16)
    audio_data = audio_data.astype(np.float32)
    audio_data = audio_data / np.max(np.abs(audio_data))
    audio_data = audio_data * 32767
    frame_duration_ms = 30
    frame_size = int(16000 * frame_duration_ms / 1000)
    audio_frames = [audio_data[i:i+frame_size] for i in range(0, len(audio_data), frame_size)]
    voiced_frames = []
    for frame in audio_frames:
        if len(frame) == frame_size:
            frame_bytes = frame.astype(np.int16).tobytes()
            if vad.is_speech(frame_bytes, 16000):
                voiced_frames.append(frame)
    audio_data = np.concatenate(voiced_frames) if voiced_frames else np.array([], dtype=np.int16)
    audio_data = audio_data.astype(np.int16)
    audio = sr.AudioData(audio_data.tobytes(), 16000, 2)
try:
    text = r.recognize_sphinx(audio, keyword_entries=keywords)
    print(f"Recognized: {text}")
except sr.UnknownValueError:
    try:
        text = r.recognize_sphinx(audio)
        print(f"Fallback: {text}")
        supported_commands = ["what is the time", "what time is it", "time please", "what is time"]
        best_match = None
        best_score = 0
        for cmd in supported_commands:
            score = fuzz.partial_ratio(text.lower(), cmd)
            if score > best_score and score >= 70:
                best_score = score
                best_match = cmd
        if best_match:
            print(f"Mapped to: {best_match} (score: {best_score})")
        else:
            print("No match")
    except sr.UnknownValueError:
        print("Could not understand audio")