from flask import Flask, jsonify
import redis

app = Flask(__name__)

cache = redis.Redis(host='redis', port=6379)

@app.route('/')
def home():
    visits = cache.incr('visits')
    return jsonify({
        "message": "Hello from Backend!",
        "visit_count": visits
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)