from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/health')
def health():
    return jsonify({"status": "ok", "version": "1.0.1"})

@app.route('/api/users')
def users():
    return jsonify([
        {"id": 1, "name": "Alice", "role": "admin"},
        {"id": 2, "name": "Bob", "role": "user"},
        {"id": 3, "name": "Carol", "role": "user"}
    ])

if __name__ == '__main__':
    app.run(port=5000)
