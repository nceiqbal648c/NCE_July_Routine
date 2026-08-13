import os
import json
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
DATA_FILE = os.path.join(DATA_DIR, 'routine.json')
ADMIN_PIN = "2026"

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

DEFAULT_DATA = {
    "room209": [
        {"day": "Saturday", "slots": [
            {"time": "09:00-09:50", "text": "HUM 395"},
            {"time": "10:00-10:50", "text": "NCE 301"},
            {"time": "11:00-11:50", "text": "NCE 305 (RS)\nNCE 305 (WS)"},
            {"time": "12:00-12:50", "text": "NCE 303 (MT)"}
        ]},
        {"day": "Sunday", "slots": [
            {"time": "08:00-08:50", "text": "NCE 203 (RS)"},
            {"time": "09:00-09:50", "text": "HUM 395"},
            {"time": "10:00-10:50", "text": "NCE 303 (WS)"},
            {"time": "11:00-11:50", "text": "PHY 307"},
            {"time": "12:00-12:50", "text": "NCE 305 (WS)"},
            {"time": "02:00-04:50", "text": "NCE 214 (Lab)"}
        ]},
        {"day": "Monday", "slots": [
            {"time": "08:00-08:50", "text": "NCE 305 (RS)"},
            {"time": "09:00-09:50", "text": "NCE 303 (MT)\nNCE 303 (WS)"},
            {"time": "10:00-10:50", "text": "NCE 301"},
            {"time": "11:00-11:50", "text": "PHY 307"},
            {"time": "12:00-12:50", "text": "MATH 217"},
            {"time": "02:00-04:50", "text": "NCE 310 (Lab) \u2014 SI/MH"}
        ]},
        {"day": "Tuesday", "slots": [
            {"time": "09:00-09:50", "text": "PHY 307"},
            {"time": "10:00-10:50", "text": "NCE 303 (MT)\nNCE 303 (WS)"},
            {"time": "02:00-04:50", "text": "NCE 208 (Lab)"}
        ]},
        {"day": "Wednesday", "slots": [
            {"time": "08:00-08:50", "text": "HUM 395"},
            {"time": "09:00-09:50", "text": "NCE 305 (WS)"},
            {"time": "10:00-10:50", "text": "NCE 301"},
            {"time": "11:00-11:50", "text": "NCE 305 (RS)"},
            {"time": "02:00-04:50", "text": "NCE 302 (Lab) \u2014 SAA/MAK"}
        ]}
    ],
    "room210": [
        {"day": "Saturday", "slots": [
            {"time": "09:00-09:50", "text": "EEE 155"},
            {"time": "10:00-10:50", "text": "NCE 101 (SI)"},
            {"time": "12:00-12:50", "text": "NCE 205 (SI)\nNCE 205 (MH)"}
        ]},
        {"day": "Sunday", "slots": [
            {"time": "09:00-09:50", "text": "NCE 201 (SI)\nNCE 201 (AY)"},
            {"time": "11:00-11:50", "text": "NCE 205 (MH)"}
        ]},
        {"day": "Monday", "slots": [
            {"time": "08:00-08:50", "text": "NCE 205 (SI)"}
        ]},
        {"day": "Tuesday", "slots": [
            {"time": "08:00-08:50", "text": "NCE 205 (SI)"},
            {"time": "09:00-09:50", "text": "MATH 217"},
            {"time": "11:00-11:50", "text": "NCE 201 (AY)"},
            {"time": "12:00-12:50", "text": "NCE 201 (SI)\nNCE 205 (MH)"}
        ]},
        {"day": "Wednesday", "slots": [
            {"time": "10:00-10:50", "text": "NCE 201 (AY)"}
        ]}
    ]
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('routine.html')

@app.route('/api/routine', methods=['GET'])
def get_routine():
    return jsonify(load_data())

@app.route('/api/routine', methods=['POST'])
def update_routine():
    body = request.get_json(force=True)
    pin = body.get('pin', '')
    if pin != ADMIN_PIN:
        return jsonify({'status': 'error', 'message': 'Wrong PIN'}), 403
    data = body.get('data')
    if not data:
        return jsonify({'status': 'error', 'message': 'No data'}), 400
    save_data(data)
    return jsonify({'status': 'success'})

@app.route('/api/reset', methods=['POST'])
def reset_routine():
    body = request.get_json(force=True)
    pin = body.get('pin', '')
    if pin != ADMIN_PIN:
        return jsonify({'status': 'error', 'message': 'Wrong PIN'}), 403
    save_data(DEFAULT_DATA)
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5050))
    app.run(host='0.0.0.0', port=port, debug=False)
