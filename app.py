from flask import Flask, render_template, request, jsonify
from googletrans import Translator, LANGUAGES
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
translator = Translator()

@app.route('/')
def index():
    # Build language list for dropdown
    languages = {code: name.title() for code, name in LANGUAGES.items()}
    return render_template('index.html', languages=languages)

@app.route('/translate', methods=['POST'])
def translate():
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        src  = data.get('src', 'auto')
        dest = data.get('dest', 'en')

        if not text:
            return jsonify({'error': 'Please enter some text.'}), 400

        result = translator.translate(text, src=src, dest=dest)

        return jsonify({
            'translated':        result.text,
            'detected_language': result.src,
            'pronunciation':     result.pronunciation or ''
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
