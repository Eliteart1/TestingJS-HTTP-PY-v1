from flask import Flask, jsonify, render_template
from flask_socketio import SocketIO, send
import eventlet 
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecret'

# SocketIO configuration optimized for ngrok
socketio = SocketIO(
    app, 
    cors_allowed_origins="*",  # Allow all origins (ngrok URLs)
    async_mode='eventlet',     # Use eventlet for better performance
    ping_timeout=60,           # Longer timeout for tunnel latency
    ping_interval=25           # Regular pings to keep connection alive
)

PARTS_DIR = "static/img"

@app.route("/api/parts")
def list_all_parts():
    parts = {}
    if os.path.exists(PARTS_DIR):
        for category in os.listdir(PARTS_DIR):
            category_path = os.path.join(PARTS_DIR, category)
            if os.path.isdir(category_path):
                parts[category.lower()] = os.listdir(category_path)
    return jsonify(parts)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chunk1")
def chunk1():
    return render_template("chunk1.html")

@app.route("/chunk2")
def chunk2():
    return render_template("chunk2.html")

@app.route("/chunk3")
def chunk3():
    return render_template("chunk3.html")

@app.route("/chunk4")
def chunk4():
    return render_template("chunk4.html")

@app.route("/theButton")
def theButton():
    return render_template("theButton.html")

@app.route('/Chat')
def Chat():
    return render_template('Chat.html')

# SocketIO event handlers with ngrok-friendly logging
@socketio.on('connect')
def handle_connect():
    print('🔌 Client connected via ngrok')

@socketio.on('disconnect')
def handle_disconnect():
    print('🔌 Client disconnected')

@socketio.on('message')
def handle_message(msg):
    print(f"📨 Received message: {msg}")
    send(f"Echo: {msg}", broadcast=True)

if __name__ == '__main__':
    print("🚀 Starting Flask-SocketIO server for ngrok...")
    print("🌐 Server will be accessible via ngrok tunnel")
    print("📡 Run 'ngrok http 5001' in another terminal")
    print("=" * 50)
    
    socketio.run(
        app, 
        debug=True, 
        host='0.0.0.0',  # Listen on all interfaces for ngrok
        port=5001,
        allow_unsafe_werkzeug=True  # Suppress warnings in development
    )