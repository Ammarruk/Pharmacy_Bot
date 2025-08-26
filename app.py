import os
import json
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from groq import Groq

# -------------------------------
# 1. Load API key from .env file
# -------------------------------
load_dotenv()
api_key = os.getenv("Grok_API_KEY")

app = Flask(__name__)
client = Groq(api_key=api_key)

# -------------------------------
# 2. Load client.json data
# -------------------------------
with open("client.json", "r", encoding="utf-8") as f:
    client_data = json.load(f)

# -------------------------------
# 3. Build system prompt (chatbot knowledge base)
# -------------------------------
system_prompt = (
    f"You are a helpful chatbot for {client_data['client_name']} "
    f"({client_data['business_type']}). Website: {client_data['website']}.\n\n"
    f"About the client:\n{client_data.get('about', '')}\n\n"
    f"Services offered: {', '.join(client_data['services'])}.\n\n"
    f"FAQs:\n" +
    "\n".join([f"Q: {q}\nA: {a}" for q, a in client_data['faqs'].items()]) +
    f"\n\nGoal: {client_data['chatbot_goal']}"
)

# -------------------------------
# 4. Store conversation history
# -------------------------------
conversation_history = [
    {"role": "system", "content": system_prompt}
]

# -------------------------------
# 5. Routes
# -------------------------------
@app.route("/")
def index():
    """Serve the chatbot UI (index.html)"""
    return render_template("index.html", client_name=client_data["client_name"])


@app.route("/chat", methods=["POST"])
def chat():
    """Handle AJAX chat requests from frontend"""
    global conversation_history

    # Get message from frontend (JSON expected)
    data = request.get_json()
    user_input = data.get("message", "")

    # Add user input to history
    conversation_history.append({"role": "user", "content": user_input})

    # Send conversation to Groq API
    completion = client.chat.completions.create(
        model="compound-beta-mini",
        messages=conversation_history,
        temperature=1,
        max_tokens=1024,
        top_p=1,
        stream=False
    )

    # Extract bot reply
    response = completion.choices[0].message.content.strip()

    # Add bot reply to history
    conversation_history.append({"role": "assistant", "content": response})

    return jsonify({"response": response})


# -------------------------------
# 6. Run Flask app
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
