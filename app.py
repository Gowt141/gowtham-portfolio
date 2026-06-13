"""
Gowtham Portfolio - Flask Backend
Run: python app.py
Then open: http://localhost:5000
"""

from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_cors import CORS
import sqlite3, json, hashlib, os, base64

app = Flask(__name__, static_folder='static')
CORS(app)

DB_PATH = 'portfolio.db'

# ── Admin Credentials (change these!) ──────────────────
ADMIN_EMAIL    = 'gowtham@admin.com'
ADMIN_PASSWORD = 'gowtham2026'

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS portfolio_data (
                key   TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        # Store photo separately (can be large)
        conn.execute('''
            CREATE TABLE IF NOT EXISTS portfolio_photo (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                data TEXT,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

# ── Auth ────────────────────────────────────────────────
@app.route('/api/login', methods=['POST'])
def login():
    body = request.get_json()
    if body.get('email') == ADMIN_EMAIL and body.get('password') == ADMIN_PASSWORD:
        return jsonify({'ok': True, 'token': 'admin_session_ok'})
    return jsonify({'ok': False}), 401

# ── Save all portfolio content ──────────────────────────
@app.route('/api/save', methods=['POST'])
def save():
    auth = request.headers.get('X-Admin-Token')
    if auth != 'admin_session_ok':
        return jsonify({'ok': False, 'error': 'Unauthorized'}), 401

    body = request.get_json()
    photo = body.pop('profile_photo', None)

    with get_db() as conn:
        # Save all content fields
        for key, value in body.items():
            conn.execute('''
                INSERT INTO portfolio_data (key, value, updated_at)
                VALUES (?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=CURRENT_TIMESTAMP
            ''', (key, json.dumps(value) if not isinstance(value, str) else value))

        # Save photo separately
        if photo is not None:
            conn.execute('''
                INSERT INTO portfolio_photo (id, data, updated_at)
                VALUES (1, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(id) DO UPDATE SET data=excluded.data, updated_at=CURRENT_TIMESTAMP
            ''', (photo,))
        conn.commit()

    return jsonify({'ok': True, 'saved': len(body) + (1 if photo else 0)})

# ── Load all portfolio content ──────────────────────────
@app.route('/api/load', methods=['GET'])
def load():
    with get_db() as conn:
        rows = conn.execute('SELECT key, value FROM portfolio_data').fetchall()
        photo_row = conn.execute('SELECT data FROM portfolio_photo WHERE id=1').fetchone()

    data = {}
    for row in rows:
        try:
            data[row['key']] = json.loads(row['value'])
        except:
            data[row['key']] = row['value']

    if photo_row and photo_row['data']:
        data['profile_photo'] = photo_row['data']

    return jsonify({'ok': True, 'data': data})

# ── Serve portfolio HTML ────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

if __name__ == '__main__':
    init_db()
    print('\nPortfolio Backend Running!')
    print('Open: http://localhost:5000')
    print('Admin: gowtham@admin.com / gowtham2026\n')
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
