# Leo, AI Voice Assistant

A Django web app that takes voice or typed commands and replies on screen and aloud.

## Features
- Voice and text input, with the wake word "Leo"
- Speech recognition with Faster Whisper
- Current weather (OpenWeather API)
- Wikipedia summaries
- WhatsApp messages
- Notes, jokes and opening desktop apps

## Tech stack
Python, Django, Faster Whisper, Selenium, PyWhatKit, HTML, CSS, JavaScript

## Run it
Built for Windows (desktop app commands depend on it). Use Python 3.10 to 3.12.

```bash
git clone https://github.com/Vamsikrishna-101/AI-Powered-Voice-Assistant.git
cd AI-Powered-Voice-Assistant
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
set OPENWEATHER_API_KEY=your_key
set YOUTUBE_API_KEY=your_key
python manage.py runserver
```
