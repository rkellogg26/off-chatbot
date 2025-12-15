"""
Flask web application for KFF.org Chatbot
Deployed on Render
"""

from flask import Flask, render_template, request, jsonify
import os
from chatbot import KFFChatbot
from keep_alive import KeepAlive

app = Flask(__name__)

# Initialize chatbot
try:
    chatbot = KFFChatbot()
except Exception as e:
    print(f"Error initializing chatbot: {e}")
    chatbot = None

# Initialize keep-alive service
keep_alive = KeepAlive(interval_minutes=10)
keep_alive.start()


@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    if not chatbot:
        return jsonify({
            'error': 'Chatbot not initialized. Please check ANTHROPIC_API_KEY environment variable.'
        }), 500

    data = request.get_json()
    user_message = data.get('message', '').strip()

    if not user_message:
        return jsonify({'error': 'No message provided'}), 400

    try:
        response = chatbot.chat(user_message)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': f'Error processing request: {str(e)}'}), 500


@app.route('/health')
def health():
    """Health check endpoint for Render"""
    return jsonify({'status': 'healthy', 'chatbot_ready': chatbot is not None})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
