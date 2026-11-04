# 🤖 AI Voice Assistant

An intelligent, interactive **AI-powered Voice Assistant** built using Python and Django that enables users to communicate through both voice and text. The application processes user queries, understands commands, generates relevant responses, and performs various real-world tasks through third-party APIs and Python libraries.

Leo is designed to provide a seamless conversational experience by combining speech recognition, natural language processing, API integrations, and computer vision capabilities into a single web-based application.

## ✨ Key Features

- **🎙️ Voice & Text Interaction:** Interact with the assistant using voice commands or text input through an intuitive web interface.
- **🧠 Intelligent Query Processing:** Processes user queries and generates contextually relevant responses.
- **🌦️ Weather Information:** Retrieves real-time weather information for specified locations using the OpenWeather API.
- **💬 WhatsApp Integration:** Enables WhatsApp messaging and automation using PyWhatKit.
- **😊 Emotion Detection:** Detects facial emotions from images using the FER emotion recognition library.
- **🗺️ Navigation Assistance:** Integrates Google Maps API to retrieve location and navigation-related information.
- **📚 Wikipedia Search:** Fetches informative summaries and knowledge from Wikipedia.
- **😂 Joke Generation:** Generates random jokes to make interactions more engaging.
- **👁️ Computer Vision:** Uses OpenCV for image processing and computer vision operations.
- **🌐 Interactive Web Interface:** Provides a user-friendly interface developed with HTML, CSS, and JavaScript.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Core application logic and backend development |
| Django | Web application framework and request handling |
| SpeechRecognition | Converts spoken input into text |
| OpenWeather API | Weather information retrieval |
| PyWhatKit | WhatsApp messaging and task automation |
| FER | Facial emotion detection |
| Google Maps API | Navigation and location-related services |
| Wikipedia API | Information retrieval and summaries |
| OpenCV (CV2) | Image processing and computer vision |
| PyJokes | Random joke generation |
| HTML, CSS, JavaScript | Frontend development |

## ⚙️ How It Works

1. **User Input:** The user provides a query through voice input or the text interface.
2. **Speech Recognition:** For voice interactions, the SpeechRecognition library processes audio and converts speech into text.
3. **Query Processing:** The Django backend receives the input and processes the user's request.
4. **Task Identification:** Based on the query, the application identifies the required functionality and invokes the appropriate library or external API.
5. **Response Generation:** The application retrieves relevant information or executes the requested task.
6. **User Response:** The processed result is presented to the user through the web interface.

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Vamsikrishna-101/Voice-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Voice-Assistant
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Configure the required API credentials in your project settings or environment variables, including:

- OpenWeather API Key
- Google Maps API Key
- Other required third-party API credentials

### 6. Run Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Access the Application

Open your browser and navigate to:

```text
http://127.0.0.1:8000/
```

## 💻 How to Use

1. Launch the application in your browser.
2. Use the microphone icon to provide voice input or enter a query in the text field.
3. Click the **Enter** button or press the Enter key to submit your query.
4. Leo processes your request and identifies the appropriate action.
5. View the response or task result directly in the web interface.

## 📂 Project Highlights

- Combines voice recognition and text-based conversational interaction.
- Integrates multiple external APIs and Python libraries.
- Demonstrates backend development using Django.
- Implements real-world automation and information retrieval functionalities.
- Brings together speech processing, computer vision, and web technologies.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

If you identify a bug or have an idea for a new feature, feel free to open an issue or submit a pull request.

## 👨‍💻 Author

**Vamsi Krishna Macharla**

- GitHub: [Vamsikrishna-101](https://github.com/Vamsikrishna-101)

---

⭐ If you find this project interesting, consider giving the repository a star!
