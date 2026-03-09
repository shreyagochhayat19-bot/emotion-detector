# Emotion Detector

## 📌 Project Overview
This project is a Flask-based web application that detects emotions from text input using an emotion detection function.

The application:
- Accepts text input
- Returns emotion scores (anger, disgust, fear, joy, sadness)
- Identifies the dominant emotion
- Handles invalid or empty input
- Includes unit testing
- Passes static code analysis (pylint 10/10)

---

## 🏗 Project Structure


emotion-detector/
│
├── EmotionDetection/
│ ├── init.py
│ └── emotion_detection.py
│
├── server.py
├── test_emotion_detection.py
└── README.md


---

## 🚀 How to Run

1. Install dependencies:

pip install flask requests pylint


2. Run the Flask server:

python server.py


3. Open in browser:

http://127.0.0.1:5000


4. Test emotion detection:

/emotionDetector?textToAnalyze=I am happy


---

## ✅ Features

- Emotion analysis function
- Flask web deployment
- Error handling for invalid input
- Unit testing
- Static code analysis (10.00/10 score)

---

## 👤 Author

Created as part of a final project submission.
