from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import uuid

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/synthesize', methods=['POST'])
def synthesize():
    """Convert text to speech using gTTS"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'Please enter some text'}), 400
        
        if len(text) > 500:
            return jsonify({'error': 'Text too long. Please use 500 characters or less.'}), 400
        
        # Import gTTS
        from gtts import gTTS
        
        # Generate unique filename
        filename = f"{uuid.uuid4().hex}.mp3"
        output_path = os.path.join(os.path.dirname(__file__), 'static', 'audio', filename)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Create gTTS object and save
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(output_path)
        
        # Estimate duration (roughly 150 words per minute)
        word_count = len(text.split())
        duration = (word_count / 150) * 60
        
        return jsonify({
            'success': True,
            'audio_url': f'/static/audio/{filename}',
            'duration': f"{duration:.2f}",
            'filename': filename
        })
    
    except Exception as e:
        print(f"Error during synthesis: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/static/audio/<filename>')
def serve_audio(filename):
    """Serve audio files"""
    try:
        return send_file(os.path.join(os.path.dirname(__file__), 'static', 'audio', filename), 
                        mimetype='audio/mpeg')
    except Exception as e:
        return jsonify({'error': 'Audio file not found'}), 404

if __name__ == '__main__':
    print("=" * 60)
    print("Starting Text-to-Speech Web Server")
    print("=" * 60)
    print("Open your browser and go to: http://localhost:8000")
    print("=" * 60)
    app.run(host='0.0.0.0', port=8000, debug=False, threaded=True)