"""Flask server for Emotion Detection Application."""

from flask import Flask, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def home():
    """Home route."""
    return "Emotion Detection Application is Running!"


@app.route("/emotionDetector")
def detect_emotion():
    """Detect emotion route."""
    text_to_analyze = request.args.get("textToAnalyze")

    if text_to_analyze is None or text_to_analyze.strip() == "":
        return "Invalid text! Please try again."

    result = emotion_detector(text_to_analyze)

    if result is None:
        return "Invalid text! Please try again."

    return str(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
