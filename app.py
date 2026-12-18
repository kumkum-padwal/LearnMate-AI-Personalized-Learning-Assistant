from flask import Flask, render_template, request, jsonify
from assistant_engine import get_answer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.json.get("question", "").strip()
    if not question:
        return jsonify({"answer": "Please type a question first."})
    return jsonify({"answer": get_answer(question)})

if __name__ == "__main__":
    app.run(debug=True)
