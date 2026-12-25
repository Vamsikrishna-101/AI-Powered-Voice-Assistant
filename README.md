# Leo, AI Voice Assistant

![Python](https://img.shields.io/badge/Python-3.10--3.12-blue) ![Django](https://img.shields.io/badge/Django-4.2-092E20) ![LangGraph](https://img.shields.io/badge/LangGraph-agent-orange)

A Django web app that takes voice or typed commands and replies on screen and aloud.

![Screenshot](docs/screenshot.png)

## How it works
```mermaid
flowchart LR
  A[Voice or text] --> B[Faster Whisper for voice] --> C{Known command?}
  C -->|Yes| D[Run it]
  C -->|No| E[LangGraph agent with Gemini]
  E <--> F[Tools: Wikipedia, weather, directions]
```

## Features
- Voice and text input, with the wake word "Leo"
- Speech recognition with Faster Whisper
- Current weather (OpenWeather API)
- Wikipedia summaries
- WhatsApp messages
- Notes, jokes and opening desktop apps
- LangGraph agent with tool calling and per-session memory (needs a Gemini API key)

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
set GOOGLE_API_KEY=your_gemini_key
python manage.py runserver
```

## Quick start on Windows
Double-click `run.bat`.
