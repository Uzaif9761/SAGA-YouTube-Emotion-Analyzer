🚀 SAGA – YouTube Emotion Analyzer
📌 Overview

SAGA (Sentiment Analysis & Graphical Analyzer) is an AI-powered system that analyzes emotions from YouTube comments using Deep Learning.

It extracts comments via YouTube Data API v3, processes them through an LSTM-based PyTorch model, and visualizes the emotional distribution in real time.

🎯 Problem Statement

Social media platforms generate massive amounts of user feedback. However, understanding emotional trends in comments manually is difficult and time-consuming.

SAGA automates emotion detection to provide meaningful emotional insights from YouTube videos.

🧠 Key Features

🔗 Accepts multiple YouTube URL formats

💬 Fetches real-time comments using YouTube Data API

🧹 Text preprocessing pipeline (Cleaning, Tokenization, Encoding)

🤖 Deep Learning model (LSTM – PyTorch)

📊 Emotion probability visualization

🌐 Web Interface (Flask)

🖥️ Optional Tkinter Desktop Interface

🏗️ System Architecture

User → URL Input → YouTube API → Comment Extraction →
Text Preprocessing → Feature Encoding → LSTM Model →
Softmax Output → Emotion Aggregation → Visualization

🛠️ Tech Stack

Python

Flask

Tkinter

PyTorch

Scikit-learn

YouTube Data API v3

HTML/CSS

Matplotlib

📂 Project Structure
SAGA_self/
│
├── app.py                # Flask Web App
├── saga_app.py           # Tkinter Interface
├── comext.py             # Comment Extraction Module
├── emotion_pipeline.py   # Preprocessing + Model Pipeline
├── saved_model/          # Trained LSTM Model
├── templates/            # Web UI
└── requirements.txt

⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/Uzaif9761/SAGA-YouTube-Emotion-Analyzer.git
cd SAGA-YouTube-Emotion-Analyzer

2️⃣ Install Dependencies
pip install -r SAGA_self/requirements.txt

3️⃣ Add YouTube API Key

Set your API key as an environment variable:

Windows:

set YOUTUBE_API_KEY=your_api_key_here


Mac/Linux:

export YOUTUBE_API_KEY=your_api_key_here

▶️ Run the Project
Web Version:
python SAGA_self/app.py

Desktop Version:
python SAGA_self/saga_app.py

📊 Output

The system displays:

Emotion probability distribution

Aggregated emotional insight

Graphical visualization

🔐 Security

API keys are handled via environment variables and not stored in the repository.

👨‍💻 Author

Mohammad Uzaif
GitHub: https://github.com/Uzaif9761
