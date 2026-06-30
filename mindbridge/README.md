# 🧠 MindBridge — Mental Health Support Platform

> Safe. Anonymous. Always Here.

A full-stack mental health support platform demo with AI companion, mood tracking, peer community, emergency SOS, and awareness hub.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install flask
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
mindbridge/
├── app.py              ← Flask backend (all API routes)
└── templates/
    └── index.html      ← Full frontend (HTML + CSS + JS)
```

---

## 🔌 API Endpoints

| Method | Endpoint                    | Description              |
|--------|-----------------------------|--------------------------|
| GET    | `/`                         | Main SPA                 |
| POST   | `/api/chat`                 | AI chatbot response      |
| POST   | `/api/mood`                 | Log mood entry           |
| GET    | `/api/mood/history`         | Get 7-day mood history   |
| GET    | `/api/community/posts`      | Fetch community posts    |
| POST   | `/api/community/post`       | Create anonymous post    |
| POST   | `/api/community/heart/<id>` | Heart a post             |
| POST   | `/api/sos`                  | Trigger SOS alert        |
| GET    | `/api/stats`                | Platform statistics      |

---

## ✨ Features

| Feature              | Description                                              |
|----------------------|----------------------------------------------------------|
| 💬 AI Companion       | Emotion-detecting chatbot with contextual responses      |
| 📊 Mood Tracker       | Daily check-ins, streak tracking, 7-day chart            |
| 🤝 Peer Community     | Anonymous posts with hearts, tags, moderation guidelines |
| 🆘 Emergency SOS      | One-tap crisis alert + helpline directory                |
| 🌟 Awareness Hub      | Stats, myth-busting, active campaigns                    |
| 🔒 Full Anonymity     | No login, no data stored, no tracking                    |

---

## 🏗️ Production Upgrades

To move from demo → production:
- Replace in-memory stores with **PostgreSQL / MongoDB**
- Add **JWT auth** (anonymous tokens) for session persistence
- Integrate **real AI** (Claude / OpenAI API) for the chatbot
- Add **WebSockets** for live community chat
- Deploy on **Render / Railway / AWS**
- Add **Twilio** for SMS SOS alerts
