from flask import Flask, request, jsonify
import speech_recognition as sr
import logging

app = Flask(__name__)

# Set up logging
logging.basicConfig(level=logging.DEBUG, filename='speech_server.log', format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@app.route('/recognize_speech', methods=['POST'])
def recognize_speech():
    try:
        logger.debug("Received speech recognition request")
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            logger.debug("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            logger.debug("Listening for audio...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        logger.debug("Recognizing audio...")
        try:
            text = recognizer.recognize_sphinx(audio)
            logger.info(f"Recognized text: '{text}'")
            return jsonify({"text": text})
        except sr.UnknownValueError:
            logger.error("Could not understand audio")
            return jsonify({"error": "Could not understand audio. Speak clearly and try again."}), 400
        except sr.RequestError as e:
            logger.error(f"Speech recognition error: {e}")
            return jsonify({"error": f"Speech recognition error: {e}"}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({"error": f"Unexpected error: {e}. Check microphone and try again."}), 500

if __name__ == '__main__':
    try:
        app.run(host='127.0.0.1', port=5000, debug=False)
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
        print(f"Error: Failed to start server. Check speech_server.log for details.")