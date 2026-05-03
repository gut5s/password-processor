from flask import Flask, request, jsonify, render_template
import math
import re

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    pw = data.get("password", "")

    score = 0
    if len(pw) >= 8: score += 1
    if len(pw) >= 12: score += 1
    if re.search(r"[A-Z]", pw): score += 1
    if re.search(r"[a-z]", pw): score += 1
    if re.search(r"[0-9]", pw): score += 1
    if re.search(r"[^A-Za-z0-9]", pw): score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"


    charset_size = 0
    if re.search(r"[a-z]", pw): charset_size += 26
    if re.search(r"[A-Z]", pw): charset_size += 26
    if re.search(r"[0-9]", pw): charset_size += 10
    if re.search(r"[^A-Za-z0-9]", pw): charset_size += 32

    if charset_size == 0 or len(pw) == 0:
        crack_time = "instantly"
    else:
        entropy_bits = len(pw) * math.log2(charset_size)
        guesses = 2 ** entropy_bits

        guesses_per_second = 1_000_000_000  # 1 billion (fast offline attack)
        seconds = guesses / guesses_per_second

        if seconds < 1:
            crack_time = "less than 1 second"
        elif seconds < 60:
            crack_time = f"{int(seconds)} seconds"
        elif seconds < 3600:
            crack_time = f"{int(seconds // 60)} minutes"
        elif seconds < 86400:
            crack_time = f"{int(seconds // 3600)} hours"
        elif seconds < 31536000:
            crack_time = f"{int(seconds // 86400)} days"
        elif seconds < 31536000 * 100:
            crack_time = f"{int(seconds // 31536000)} years"
        else:
            crack_time = "centuries"

    suggestions = []
    if len(pw) < 12: suggestions.append("Increase length to at least 12 characters.")
    if not re.search(r"[A-Z]", pw): suggestions.append("Add uppercase letters.")
    if not re.search(r"[a-z]", pw): suggestions.append("Add lowercase letters.")
    if not re.search(r"[0-9]", pw): suggestions.append("Add numbers.")
    if not re.search(r"[^A-Za-z0-9]", pw): suggestions.append("Add special characters.")

    if re.search(r"123|abc|password|000|111|qwerty", pw, re.IGNORECASE):
        pattern = "Your password contains a common pattern. Attackers guess these first."
    else:
        pattern = "No predictable patterns detected."

    return jsonify({
        "strength": strength,
        "score": score,
        "crack_time": crack_time,
        "suggestions": suggestions,
        "pattern": pattern
    })

if __name__ == "__main__":
    app.run(debug=True)
