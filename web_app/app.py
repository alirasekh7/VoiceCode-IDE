from flask import Flask, render_template, request, jsonify
from transformers import WhisperProcessor, WhisperForConditionalGeneration
import librosa
import os
import subprocess
import sys
from data_generation import speech_map

app = Flask(__name__)

print(">>> Loading AI Model (This takes a few seconds on CPU)...")
MODEL_PATH = "./whisper-trained-demo" 
processor = WhisperProcessor.from_pretrained(MODEL_PATH)
model = WhisperForConditionalGeneration.from_pretrained(MODEL_PATH)
print(">>> Model Loaded Successfully!")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/transcribe', methods=['POST'])
def transcribe():
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file provided'}), 400

    audio_file = request.files['audio']
    temp_path = "temp_audio.webm"
    audio_file.save(temp_path)

    try:
        audio_array, _ = librosa.load(temp_path, sr=16000)
        input_features = processor(audio_array, sampling_rate=16000, return_tensors="pt").input_features
        predicted_ids = model.generate(input_features, max_length=225)
        transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]
        return jsonify({'text': transcription})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


@app.route('/run', methods=['POST'])
def run_code():
    data = request.json
    code = data.get('code', '')
    
    try:
        # Run the python code locally and capture the output
        result = subprocess.run(
            [sys.executable, "-c", code], 
            capture_output=True, 
            text=True, 
            timeout=5 # Stop it if it gets stuck in an infinite loop
        )
        
        # Return standard output, or errors if it failed
        final_output = result.stdout if result.returncode == 0 else result.stderr
        
        if not final_output.strip():
            final_output = "[Process completed with no output]"
            
        return jsonify({"output": final_output})
        
    except subprocess.TimeoutExpired:
        return jsonify({"output": "Execution Error: Code timed out (Infinite loop?)."})
    except Exception as e:
        return jsonify({"output": f"Server Error: {str(e)}"})



if __name__ == '__main__':
    app.run(debug=True, port=5000)