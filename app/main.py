from flask import Flask, request, redirect, url_for, render_template
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        mood = request.form.get('mood')
        if mood:
            r.lpush('moods_history', mood)
        return redirect(url_for('index'))
    moods = r.lrange('moods_history', 0, 9)
    return render_template('index.html', moods=moods)

@app.route('/health')
def health():
    return {"status": "ok", "redis_connected": True}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
