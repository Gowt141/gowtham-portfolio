# Gowtham Portfolio — Flask Backend

## 📁 Files
```
portfolio_backend/
├── app.py              ← Flask server
├── portfolio.db        ← SQLite DB (auto-created on first run)
├── requirements.txt
└── static/
    └── index.html      ← Your portfolio (served by Flask)
```

## ⚡ Setup & Run

```bash
# 1. Install dependencies
pip install flask flask-cors

# 2. Run the server
python app.py

# 3. Open browser
http://localhost:5000
```

## 🔐 Admin Login
- Email: `gowtham@admin.com`
- Password: `gowtham2026`

To change: edit `app.py` lines 14-15

## 💾 How it works
1. Open `http://localhost:5000`
2. Click 🔐 Admin → login
3. Edit any text, photo, links
4. Changes **auto-save** to `portfolio.db` (SQLite)
5. Close browser, reopen — everything still there ✅

## 🌐 Deploy to internet (optional)
- **Railway / Render**: push folder to GitHub → connect to Railway
- **VPS**: run `python app.py` on server, use nginx reverse proxy

## ⚠️ Notes
- Photo uploaded as base64 → stored in DB (works for normal photos)
- If photo > 5MB, use URL option instead of upload
