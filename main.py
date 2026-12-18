from flask import Flask, render_template, request, jsonify, send_file
import whisper
from gtts import gTTS
import os
import uuid
import subprocess

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

model = whisper.load_model("large")


@app.route('/')
def home():
    return render_template('frontend.html')


@app.route('/speech_to_text', methods=['POST'])
def speech_to_text():

    audio = request.files['audio']

    file_id = str(uuid.uuid4())

    webm_path = os.path.join(UPLOAD_FOLDER, f"{file_id}.webm")
    wav_path = os.path.join(UPLOAD_FOLDER, f"{file_id}.wav")

    audio.save(webm_path)

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i",
        webm_path,
        wav_path
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    result = model.transcribe(wav_path)

    return jsonify({
        "text": result["text"]
    })


@app.route('/text_to_speech', methods=['POST'])
def text_to_speech():

    text = request.form['text']
    lang = request.form['lang']

    tts = gTTS(text=text, lang=lang)

    output = os.path.join(UPLOAD_FOLDER, "output.mp3")

    tts.save(output)

    return send_file(output, as_attachment=False)


if __name__ == "__main__":
    app.run(debug=True)