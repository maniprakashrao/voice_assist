import os
import asyncio
import io
import base64
from flask import Flask, render_template, request, jsonify
from groq import Groq
import edge_tts

app = Flask(__name__)

# Reads GROQ_API_KEY from your cloud host's Environment Variables
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = (
    "You are J.A.R.V.I.S., a highly advanced, witty, and loyal AI tactical assistant. "
    "Address the user respectfully (occasionally as 'Sir' or 'Boss'), keep responses sharp, "
    "intelligent, and concise (2-3 sentences max unless asked for detail), and never use "
    "markdown formatting, bullet points, or asterisks since your output is spoken aloud."
)

conversation_history = [{"role": "system", "content": SYSTEM_PROMPT}]

async def generate_neural_speech(text):
    communicate = edge_tts.Communicate(text, voice="en-GB-RyanNeural", rate="+5%")
    audio_stream = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_stream.write(chunk["data"])
    audio_stream.seek(0)
    return base64.b64encode(audio_stream.read()).decode("utf-8")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    user_text = data.get("text", "").strip()
    if not user_text:
        return jsonify({"error": "Empty input"}), 400

    conversation_history.append({"role": "user", "content": user_text})

    # Fast cloud inference using Llama 3.3 70B on Groq's free tier
    chat_completion = client.chat.completions.create(
        messages=conversation_history,
        model="llama-3.3-70b-versatile",
    )
    ai_reply = chat_completion.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": ai_reply})

    audio_b64 = asyncio.run(generate_neural_speech(ai_reply))

    return jsonify({
        "reply": ai_reply,
        "audio": audio_b64
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)