
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>DevSecOps CI/CD Project</h1>
    <h2>Application Version 1.0</h2>
    <p>Developed by Gaurav Singh</p>
    <p>Application is running successfully!</p>
    """

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
