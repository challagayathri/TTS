from flask import Flask, request, jsonify, send_file
from flask_cors import CORS

from tts_engine import text_to_speech

app = Flask(__name__)

CORS(app)


@app.route('/speak', methods=['POST'])
def speak():

    data = request.json

    text = data.get("text")

    language = data.get("language", "en")

    if not text:
        return jsonify({
            "error": "No text provided"
        }), 400

    text_to_speech(text, language)

    return jsonify({
        "message": "Speech generated successfully"
    })


@app.route('/audio')
def get_audio():

    return send_file(
        "../audio/output.mp3",
        mimetype="audio/mpeg"
    )


if __name__ == '__main__':
    app.run(debug=True)