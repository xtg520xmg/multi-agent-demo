
from flask import Flask, request, jsonify
from core.pipeline import run_pipeline

app = Flask(__name__)

@app.route("/run", methods=["POST"])
def run():
    req = request.json.get("requirement")
    result = run_pipeline(req)
    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5000)
