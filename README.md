# VoiceCode: Phonetic Speech-to-Code IDE

This repository contains the complete source code, training notebooks, and web application for **VoiceCode**, an AI-driven Integrated Development Environment that translates natural, phonetic speech into Python syntax.

System Architecture
* Acoustic Inference: Fine-Tuned OpenAI Whisper (Small)
* Backend Routing: Python (Flask)
* Frontend Editor: HTML / CSS / JavaScript (CodeMirror)

#Quick Start Guide (Local Installation)

To run the VoiceCode IDE locally on your machine, please follow these steps:

1. Clone the Repository

git clone [https://github.com/YourUsername/VoiceCode-IDE.git](https://github.com/YourUsername/VoiceCode-IDE.git)
cd VoiceCode-IDE/web_app

2. Download the Fine-Tuned Model
Due to GitHub file size limits, the fine-tuned Whisper model is hosted externally.

Download the model checkpoint here: https://drive.google.com/drive/folders/1o5yAHtzqA8O_lt_vQH2CY0dbEFw6ULnK?usp=drive_link

Extract the folder and place it directly inside the web_app directory.

3. Install Dependencies
It is highly recommended to use a virtual environment.


python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt

4. Launch the Application

python app.py
Once the server starts, open your browser and navigate to http://127.0.0.1:5000.

esting the Commands
Once the web interface is running, hold the microphone button and try speaking the following commands clearly:

Basic Syntax: "print hello world"

Formatting/Logic: "if x is greater than five colon"

Auto-Indentation: (Speak the following after the colon) "print x"

UI Navigation: "delete line"

Manual Whitespace: "outdent outdent return false"

Repository Breakdown
/data_generation: Contains the TTS scripts used to procedurally generate the 5,000-sample synthetic dataset.

/model_training: Contains the Google Colab notebooks utilized for the 3-epoch fine-tuning process.

/web_app: Contains the fully integrated Flask and CodeMirror IDE architecture.

