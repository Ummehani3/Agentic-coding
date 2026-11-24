

from flask import Flask, render_template, request, jsonify
import asyncio
import threading

from agents import Runner
from simple_agent import agent

app = Flask(__name__)

# Create one permanent event loop
loop = asyncio.new_event_loop()

def start_loop():
    asyncio.set_event_loop(loop)
    loop.run_forever()

threading.Thread(target=start_loop, daemon=True).start()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "").strip()

    if not prompt:
        return jsonify({"error": "Please enter a prompt"}), 400

    try:
        future = asyncio.run_coroutine_threadsafe(
            Runner.run(agent, prompt),
            loop
        )

        result = future.result(timeout=120)

        return jsonify({
            "answer": result.final_output
        })

    except Exception as e:
        print("ERROR:", repr(e))
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
