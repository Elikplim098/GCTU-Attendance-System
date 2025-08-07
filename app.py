from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return 'GCTU Smart Attendance System Backend Running'

@app.route('/register_face', methods=['POST'])
def register_face():
    # Placeholder: Add logic to capture and save face images
    return jsonify({'status': 'success', 'message': 'Face registration endpoint hit'})

@app.route('/train_model', methods=['POST'])
def train_model():
    # Placeholder: Add logic to train face recognition model
    return jsonify({'status': 'success', 'message': 'Model training endpoint hit'})

@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    # Placeholder: Add logic to recognize face and mark attendance
    return jsonify({'status': 'success', 'message': 'Attendance marking endpoint hit'})

if __name__ == '__main__':
    app.run(debug=True)
