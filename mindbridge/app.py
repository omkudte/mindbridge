from flask import Flask, render_template, request, jsonify
from datetime import datetime, timedelta
import random
import json

app = Flask(__name__)

# ── In-memory data stores ──────────────────────────────────────────
mood_logs = []
community_posts = [
    {
        "id": 1, "avatar": "🌿", "alias": "QuietWanderer",
        "time": "2h ago", "tag": "Anxiety",
        "content": "Had a rough week with exams and family pressure. Taking it one breath at a time. Anyone else feel like they're carrying the whole world?",
        "hearts": 24, "replies": 7
    },
    {
        "id": 2, "avatar": "🌙", "alias": "NightOwl42",
        "time": "5h ago", "tag": "Sleep",
        "content": "3 AM thoughts hit different. Trying the 4-7-8 breathing technique tonight. Small wins count 💙",
        "hearts": 41, "replies": 12
    },
    {
        "id": 3, "avatar": "🌸", "alias": "HealingSlowly",
        "time": "1d ago", "tag": "Progress",
        "content": "6 months ago I couldn't leave my room. Today I attended a college event. It's not linear, but it's movement. 🌸",
        "hearts": 98, "replies": 31
    },
    {
        "id": 4, "avatar": "☁️", "alias": "CloudWatcher",
        "time": "2d ago", "tag": "Loneliness",
        "content": "Does anyone else feel alone in a crowd? At a birthday party right now and I've never felt more invisible. Just needed to say it somewhere safe.",
        "hearts": 57, "replies": 19
    },
]

chat_sessions = {}

ai_responses = {
    "sad": [
        "I hear you, and it's okay to feel sad. Your feelings are completely valid. 💙 Would you like to talk about what's been weighing on you?",
        "Sadness can feel so heavy sometimes. You don't have to carry it alone. I'm here with you right now. What's on your mind?",
    ],
    "anxious": [
        "Anxiety can feel overwhelming. Let's try something together — take a slow breath in for 4 counts, hold for 4, out for 4. You're safe here. 🌿",
        "I notice you might be feeling anxious. That's completely understandable. What's been triggering these feelings lately?",
    ],
    "lonely": [
        "Feeling lonely is one of the hardest emotions. But reaching out like this takes courage — and I'm genuinely glad you did. 🤝",
        "Loneliness doesn't mean you're alone forever. It means you're craving connection, which is beautifully human. Tell me more about how you're feeling.",
    ],
    "stressed": [
        "Stress can pile up so fast, especially with academic and social pressures. What's the biggest thing on your plate right now?",
        "You're dealing with a lot. Let's break it down together — sometimes naming it out loud helps it feel smaller. What's stressing you most?",
    ],
    "happy": [
        "It's wonderful that you're feeling good! 🌟 Cherish this feeling. What's been bringing you joy today?",
        "That's amazing to hear! Positive moments are worth celebrating. What happened that made you feel this way?",
    ],
    "default": [
        "Thank you for sharing that with me. I want you to know this is a safe, judgment-free space. Can you tell me more about what you're going through?",
        "I'm here and I'm listening — fully and without judgment. What would feel most helpful for you right now?",
        "It takes real courage to open up. Whatever you're feeling is valid. Would you like to explore coping strategies, or just talk?",
    ]
}

# ── Routes ──────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    message = data.get("message", "").lower()
    session_id = data.get("session_id", "default")

    keywords = {
        "sad": ["sad", "depressed", "down", "cry", "hopeless", "empty", "grief"],
        "anxious": ["anxious", "anxiety", "panic", "worry", "nervous", "scared", "fear"],
        "lonely": ["lonely", "alone", "isolated", "no one", "nobody", "abandoned"],
        "stressed": ["stress", "overwhelmed", "pressure", "exhausted", "burnout", "tired"],
        "happy": ["happy", "good", "great", "amazing", "wonderful", "joy", "excited"],
    }

    detected = "default"
    for emotion, words in keywords.items():
        if any(w in message for w in words):
            detected = emotion
            break

    response = random.choice(ai_responses[detected])

    # Add gentle resource suggestion occasionally
    resource_tip = ""
    if random.random() > 0.6:
        tips = [
            "\n\n💡 *Quick tip:* The **5-4-3-2-1 grounding technique** can help — name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste.",
            "\n\n📞 *Remember:* iCall helpline (9152987821) is available if you'd like to speak with a trained counselor.",
            "\n\n🌿 *Reminder:* Even 5 minutes of mindful breathing can shift your nervous system. You deserve that care.",
        ]
        resource_tip = random.choice(tips)

    return jsonify({
        "response": response + resource_tip,
        "emotion_detected": detected,
        "timestamp": datetime.now().strftime("%I:%M %p")
    })


@app.route("/api/mood", methods=["POST"])
def log_mood():
    data = request.json
    entry = {
        "id": len(mood_logs) + 1,
        "mood": data.get("mood"),
        "score": data.get("score"),
        "note": data.get("note", ""),
        "date": datetime.now().strftime("%b %d"),
        "time": datetime.now().strftime("%I:%M %p"),
        "timestamp": datetime.now().isoformat()
    }
    mood_logs.append(entry)
    return jsonify({"success": True, "entry": entry, "streak": len(mood_logs)})


@app.route("/api/mood/history", methods=["GET"])
def mood_history():
    # Return last 7 entries or generate sample data
    if len(mood_logs) >= 3:
        return jsonify({"history": mood_logs[-7:]})
    
    sample = []
    moods = ["😊", "😐", "😔", "😤", "😰", "😌", "🤩"]
    scores = [7, 5, 4, 6, 3, 8, 9]
    labels = ["Good", "Okay", "Low", "Okay", "Anxious", "Calm", "Great"]
    for i in range(7):
        d = datetime.now() - timedelta(days=6 - i)
        sample.append({
            "date": d.strftime("%b %d"),
            "mood": moods[i], "score": scores[i], "label": labels[i]
        })
    return jsonify({"history": sample})


@app.route("/api/community/posts", methods=["GET"])
def get_posts():
    return jsonify({"posts": community_posts})


@app.route("/api/community/post", methods=["POST"])
def add_post():
    data = request.json
    avatars = ["🌿", "🌙", "🌸", "☁️", "🍃", "🌊", "⭐", "🔮", "🌻", "🎋"]
    new_post = {
        "id": len(community_posts) + 1,
        "avatar": random.choice(avatars),
        "alias": data.get("alias", "Anonymous"),
        "time": "Just now",
        "tag": data.get("tag", "General"),
        "content": data.get("content"),
        "hearts": 0,
        "replies": 0
    }
    community_posts.insert(0, new_post)
    return jsonify({"success": True, "post": new_post})


@app.route("/api/community/heart/<int:post_id>", methods=["POST"])
def heart_post(post_id):
    for post in community_posts:
        if post["id"] == post_id:
            post["hearts"] += 1
            return jsonify({"success": True, "hearts": post["hearts"]})
    return jsonify({"success": False}), 404


@app.route("/api/sos", methods=["POST"])
def sos():
    data = request.json
    return jsonify({
        "success": True,
        "message": "Alert sent. A support volunteer will reach out within 5 minutes.",
        "case_id": f"SOS-{random.randint(10000, 99999)}",
        "resources": [
            {"name": "iCall (India)", "number": "9152987821"},
            {"name": "Vandrevala Foundation", "number": "1860-2662-345"},
            {"name": "NIMHANS", "number": "080-46110007"},
        ]
    })


@app.route("/api/stats", methods=["GET"])
def stats():
    return jsonify({
        "users_helped": "12,847",
        "chats_today": random.randint(340, 520),
        "community_members": "4,231",
        "counselors_online": random.randint(8, 15),
        "avg_response": "< 2 min",
        "mood_streak": len(mood_logs)
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
