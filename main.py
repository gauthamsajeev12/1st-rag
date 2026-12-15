from flask import Flask, render_template, request, jsonify
from chatbot import generate_answer

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}

        question = data.get("message", "").strip()

        if not question:
            return jsonify({
                "error": "Please enter a question."
            }), 400

        answer = generate_answer(question)

        return jsonify({
            "answer": answer
        })

    except Exception as error:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": "Unable to generate an answer. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)