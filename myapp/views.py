from django.shortcuts import render
from django.http import HttpResponse
import speech_recognition as sr
import pyttsx3
import os
import subprocess
import webbrowser
import threading
import random
from googletrans import Translator, LANGUAGES
import sys  # To stop the process on stop command

# Initialize components
recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()
translator = Translator()

# Global variable to manage music or media states
is_music_playing = False


# Function to speak a response
def speak(text):
    """
    Converts text to speech and speaks it aloud.
    """
    tts_engine.say(text)
    tts_engine.runAndWait()


# Function to translate text
def translate_text(text, target_language):
    """
    Translates text into the specified target language.
    """
    try:
        translated = translator.translate(text, dest=target_language).text
        return translated
    except Exception as e:
        print(f"Translation error: {e}")
        return text


# Function to detect the language of the user's command
def detect_language(command):
    """
    Detects the language of the given text.
    """
    try:
        detected_lang = translator.detect(command).lang
        return detected_lang
    except Exception as e:
        print(f"Language detection error: {e}")
        return "en"  # Default to English


# Function to handle flirt response
def flirt_response(language):
    """
    Responds playfully to the flirt command in the user's language.
    """
    flirt_lines = {
        "en": [
            "Are you a magician? Because whenever I look at you, everyone else disappears!",
            "Your smile is brighter than the sun. Let me bask in its glow!",
            "Are you made of copper and tellurium? Because you're Cu-Te!",
        ],
        "te": [
            "మీ నవ్వు నా హృదయాన్ని నిండిస్తుంది!",
            "నువ్వు ఓ మాయగాడు తప్ప నమ్మలేను.",
            "నువ్వు వెన్నెల కాంతిలా మెరుస్తున్నావు!",
        ],
        "hi": [
            "आपकी मुस्कान चांदनी की तरह चमकती है!",
            "क्या आप जादूगर हैं? क्योंकि मुझे लगता है आप जादू कर रहे हैं!",
            "आप बहुत प्यारे हैं!",
        ],
    }
    lines = flirt_lines.get(language, flirt_lines["en"])  # Default to English if language not supported
    return random.choice(lines)


# Function to execute voice commands
def execute_command(command):
    """
    Executes a given voice command.
    """
    global is_music_playing
    detected_lang = detect_language(command)
    print(f"Detected language: {detected_lang}")
    print(f"Executing command: {command}")

    if "play" in command and "song" in command:
        song_name = command.replace("play", "").replace("song", "").strip()
        if song_name:
            return play_music(song_name)
        else:
            return "No song name detected. Please specify a song to play."

    elif "stop" in command:
        return stop_music()

    elif "open" in command and "whatsapp" in command:
        open_whatsapp()
        return "Opening WhatsApp."

    elif "flirt" in command or "flirt chey" in command:
        return flirt_response(detected_lang)

    elif "exit" in command or "quit" in command:
        return "Exiting the assistant. Have a great day!"

    elif "shutdown" in command.lower():
        os.system("shutdown /s /t 1")
        return "Shutting down the system."

    elif "restart" in command.lower():
        os.system("shutdown /r /t 1")
        return "Restarting the system."

    else:
        return f"Command '{command}' not recognized. Please try again."


# Function to play music
def play_music(song_name):
    """
    Simulates playing music by opening YouTube for the given song.
    """
    global is_music_playing
    search_url = f"https://www.youtube.com/results?search_query={song_name.replace(' ', '+')}"
    webbrowser.open(search_url)
    is_music_playing = True
    return f"Playing '{song_name}' on YouTube."


# Function to stop music or media
def stop_music():
    """
    Stops music by setting the global flag and providing feedback.
    """
    global is_music_playing
    if is_music_playing:
        is_music_playing = False
        return "Music has been stopped."
    else:
        return "No music is currently playing."


# Function to open WhatsApp desktop app
def open_whatsapp():
    """
    Opens WhatsApp desktop app or WhatsApp Web if the desktop app is not available.
    """
    try:
        app_path = "shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App"
        subprocess.Popen(["explorer", app_path])
        print("WhatsApp desktop app opened.")
    except Exception as e:
        print(f"Failed to open WhatsApp desktop app: {e}. Opening WhatsApp Web.")
        webbrowser.open("https://web.whatsapp.com")


# Main view function
def index(request):
    """
    Home page view function.
    Greets the user and starts listening for a command.
    """
    greeting = "Hello! How can I assist you today?"
    speak(greeting)

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Listening for your command...")
            speak("Please say your command.")

            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Processing your command...")
            command = recognizer.recognize_google(audio)
            print(f"Command detected: {command}")

            response = execute_command(command.lower())
            threading.Thread(target=speak, args=(response,)).start()
            return HttpResponse(response)

    except sr.UnknownValueError:
        error_message = "Sorry, I could not understand the audio."
        speak(error_message)
        return HttpResponse(error_message)

    except sr.RequestError as e:
        error_message = f"Error with the speech recognition service: {e}"
        speak(error_message)
        return HttpResponse(error_message)

    except sr.WaitTimeoutError:
        timeout_message = "No command detected within the time limit. Please try again."
        speak(timeout_message)
        return HttpResponse(timeout_message)

