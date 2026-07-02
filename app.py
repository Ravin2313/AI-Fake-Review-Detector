from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from predict import ReviewAnalyzer
import config

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend
analyzer = ReviewAnalyzer(use_gemini=True)


def _json_object():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None
    return data


@app.route('/')
def index():
    """Serve frontend"""
    return render_template('index.html')

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'model': 'loaded'})

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze a single review"""
    data = _json_object()

    if data is None:
        return jsonify({'error': 'JSON object required'}), 400

    review_text = data.get('review')
    if not isinstance(review_text, str) or not review_text.strip():
        return jsonify({'error': 'Review text required'}), 400

    category = data.get('category', None)
    
    result = analyzer.analyze_review(review_text, category)
    return jsonify(result)

@app.route('/batch-analyze', methods=['POST'])
def batch_analyze():
    """Analyze multiple reviews"""
    data = _json_object()

    if data is None:
        return jsonify({'error': 'JSON object required'}), 400

    reviews = data.get('reviews')
    if not isinstance(reviews, list):
        return jsonify({'error': 'Reviews array required'}), 400

    import pandas as pd
    df = pd.DataFrame(reviews)
    results = analyzer.analyze_batch(df)
    
    return jsonify(results.to_dict('records'))

@app.route('/chat', methods=['POST'])
def chat():
    """AI Chatbot endpoint"""
    from chatbot_assistant import get_chatbot
    from datetime import datetime
    
    data = _json_object()

    if data is None:
        return jsonify({'error': 'JSON object required'}), 400

    user_message = data.get('message')
    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({'error': 'Message required'}), 400

    context = data.get('context', None)
    
    chatbot = get_chatbot()
    response = chatbot.chat(user_message, context)
    
    return jsonify({
        'response': response,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
