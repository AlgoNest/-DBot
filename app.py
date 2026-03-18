from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

def generate_ad_copy(name, url, description):
    model = genai.GenerativeModel("gemini-2.5-flash")
    prompt = f"""
You are a direct-response copywriter. Write a high-converting LinkedIn ad post.

Rules:
- Line 1: Strong hook — address a pain point or create curiosity
- Line 2-3: Core benefit in plain simple language
- Line 4: ONE specific proof point or bold claim
- Line 5: Clear CTA with this URL: {url}
- No filler words. No adjectives like amazing, powerful, revolutionary.
- Max 120 words.
- Use short lines. Add line breaks for readability.

Product name: {name}
URL: {url}
Description: {description}
"""
    response = model.generate_content(prompt)
    return response.text

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    name = data.get("name", "").strip()
    url = data.get("url", "").strip()
    description = data.get("description", "").strip()

    if not all([name, url, description]):
        return jsonify({"error": "All fields required"}), 400

    try:
        copy = generate_ad_copy(name, url, description)
        return jsonify({"copy": copy})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
