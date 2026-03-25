import os
import json
import uuid
import base64
import numpy as np
from datetime import datetime
from io import BytesIO
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from PIL import Image
import tensorflow as tf

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

# ─── Model Loading ────────────────────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'mulberry_disease_model.keras')
model = None

def load_model():
    global model
    try:
        model = tf.keras.models.load_model(MODEL_PATH)
        print("✅ Model loaded successfully.")
    except Exception as e:
        print(f"❌ Model load error: {e}")

# Class info
CLASS_NAMES  = ['Healthy', 'Leaf Rust', 'Leaf Spot']
QUALITY_MAP  = {'Healthy': 'Good', 'Leaf Rust': 'Poor', 'Leaf Spot': 'Moderate'}
STATUS_MAP   = {'Healthy': 'Healthy', 'Leaf Rust': 'Critical', 'Leaf Spot': 'Warning'}
RECOMMEND_MAP = {
    'Healthy':   'Suitable for silkworm feeding. Leaves are in excellent condition.',
    'Leaf Rust': 'Not recommended for feeding. Treat with appropriate fungicide immediately.',
    'Leaf Spot': 'Use with caution. Monitor spread and consider treatment before feeding.'
}

# ─── History File ─────────────────────────────────────────────────────────────
HISTORY_FILE = os.path.join(os.path.dirname(__file__), 'predictions_history.json')

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('frontend', path)

@app.route('/api/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400

    allowed = {'jpg', 'jpeg', 'png', 'webp'}
    ext = file.filename.rsplit('.', 1)[-1].lower()
    if ext not in allowed:
        return jsonify({'error': 'Invalid file type. Use JPG, JPEG, or PNG.'}), 400

    try:
        img_bytes = file.read()
        img = Image.open(BytesIO(img_bytes)).convert('RGB')
        img_resized = img.resize((224, 224))
        img_array  = np.array(img_resized) / 255.0
        img_array  = np.expand_dims(img_array, axis=0)

        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500

        predictions = model.predict(img_array, verbose=0)
        class_idx   = int(np.argmax(predictions[0]))
        confidence  = float(np.max(predictions[0])) * 100

        predicted_class = CLASS_NAMES[class_idx]
        quality         = QUALITY_MAP[predicted_class]
        status          = STATUS_MAP[predicted_class]
        recommendation  = RECOMMEND_MAP[predicted_class]
        timestamp       = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        pred_id         = str(uuid.uuid4())[:8].upper()

        # Encode thumbnail
        buf = BytesIO()
        img.resize((120, 120)).save(buf, format='JPEG', quality=75)
        thumbnail = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

        result = {
            'id':             pred_id,
            'class':          predicted_class,
            'confidence':     round(confidence, 2),
            'quality':        quality,
            'status':         status,
            'recommendation': recommendation,
            'timestamp':      timestamp,
            'thumbnail':      thumbnail,
            'all_scores': {
                CLASS_NAMES[i]: round(float(predictions[0][i]) * 100, 2)
                for i in range(len(CLASS_NAMES))
            }
        }

        # Save to history
        history = load_history()
        history.insert(0, result)
        save_history(history)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    return jsonify(load_history())


@app.route('/api/history/clear', methods=['DELETE'])
def clear_history():
    save_history([])
    return jsonify({'message': 'History cleared'})


@app.route('/api/stats', methods=['GET'])
def get_stats():
    history = load_history()
    total   = len(history)
    healthy = sum(1 for h in history if h['class'] == 'Healthy')
    rust    = sum(1 for h in history if h['class'] == 'Leaf Rust')
    spot    = sum(1 for h in history if h['class'] == 'Leaf Spot')
    avg_conf = round(sum(h['confidence'] for h in history) / total, 2) if total else 0
    return jsonify({
        'total':          total,
        'healthy':        healthy,
        'leaf_rust':      rust,
        'leaf_spot':      spot,
        'avg_confidence': avg_conf,
        'accuracy':       94.55
    })


@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email    = data.get('email', '')
    password = data.get('password', '')
    # Demo credentials
    if (email == 'demo@mld.ai' and password == 'demo123') or \
       (email == 'admin@mld.ai' and password == 'admin123'):
        return jsonify({'token': 'demo-token-2024', 'user': email.split('@')[0], 'email': email})
    return jsonify({'error': 'Invalid credentials'}), 401


if __name__ == '__main__':
    load_model()
    app.run(debug=True, port=5000)
