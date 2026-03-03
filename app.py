from flask import Flask, render_template, request, jsonify, session
from strength_checker import check_password_strength
import secrets
import json
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Store password history (in production, use a proper database)
password_history = []

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/analyzer", methods=["GET", "POST"])
def analyzer():
    result = None

    if request.method == "POST":
        password = request.form.get("password")

        if password:
            score, strength, feedback, entropy, crack_time, salt, hashed = check_password_strength(password)

            result = {
                "score": score,
                "strength": strength,
                "entropy": entropy,
                "crack_time": crack_time,
                "salt": salt,
                "hash": hashed,
                "feedback": feedback
            }

            # Store in history (without actual password for security)
            password_history.append({
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "strength": strength,
                "score": score,
                "entropy": entropy
            })

    return render_template("analyzer.html", result=result)

@app.route("/generator")
def generator():
    return render_template("generator.html")

@app.route("/api/generate-password", methods=["POST"])
def generate_password():
    data = request.get_json()
    length = data.get('length', 12)
    include_uppercase = data.get('uppercase', True)
    include_lowercase = data.get('lowercase', True)
    include_numbers = data.get('numbers', True)
    include_symbols = data.get('symbols', True)
    exclude_ambiguous = data.get('exclude_ambiguous', False)
    
    import string
    import random
    
    chars = ""
    if include_lowercase:
        chars += string.ascii_lowercase
    if include_uppercase:
        chars += string.ascii_uppercase
    if include_numbers:
        chars += string.digits
    if include_symbols:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    if exclude_ambiguous:
        ambiguous = "0O1lI"
        chars = ''.join(c for c in chars if c not in ambiguous)
    
    if not chars:
        return jsonify({"error": "No character types selected"}), 400
    
    password = ''.join(random.choice(chars) for _ in range(length))
    
    # Check strength of generated password
    score, strength, feedback, entropy, crack_time, salt, hashed = check_password_strength(password)
    
    return jsonify({
        "password": password,
        "strength": strength,
        "score": score,
        "entropy": entropy,
        "crack_time": crack_time
    })

@app.route("/education")
def education():
    return render_template("education.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", history=password_history[-10:])  # Last 10 entries

@app.route("/api/password-check", methods=["POST"])
def api_password_check():
    data = request.get_json()
    password = data.get('password')
    
    if not password:
        return jsonify({"error": "Password is required"}), 400
    
    score, strength, feedback, entropy, crack_time, salt, hashed = check_password_strength(password)
    
    return jsonify({
        "score": score,
        "strength": strength,
        "entropy": entropy,
        "crack_time": crack_time,
        "feedback": feedback
    })

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

# Vercel serverless function handler
app = app

if __name__ == "__main__":
    app.run(debug=True)
