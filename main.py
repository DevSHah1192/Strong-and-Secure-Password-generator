from flask import Flask, request, jsonify, render_template
import random
import string

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Password Generator API
@app.route("/generate", methods=["POST"])
def generate_password():

    data = request.get_json()

    length = int(data.get("length", 12))
    upper = data.get("upper", False)
    lower = data.get("lower", False)
    digits = data.get("digits", False)
    special = data.get("special", False)

    if length < 8 or length > 30:
        return jsonify({"error": "Length must be 8–30"})

    pool = ""
    password_chars = []

    if upper:
        pool += string.ascii_uppercase
        password_chars.append(random.choice(string.ascii_uppercase))
    if lower:
        pool += string.ascii_lowercase
        password_chars.append(random.choice(string.ascii_lowercase))
    if digits:
        pool += string.digits
        password_chars.append(random.choice(string.digits))
    if special:
        pool += string.punctuation
        password_chars.append(random.choice(string.punctuation))

    if pool == "":
        return jsonify({"error": "Select at least one option"})

    password_chars += random.choices(pool, k=length - len(password_chars))
    random.shuffle(password_chars)

    password = "".join(password_chars)

    # 🔥 Strength Logic
    strength = "Weak"
    if length >= 12 and (upper + lower + digits + special) >= 3:
        strength = "Medium"
    if length >= 16 and upper and lower and digits and special:
        strength = "Strong"

    # 🔥 Crack Time (rough estimate)
    combinations = len(pool) ** length
    seconds = combinations / 1e9   # 1 billion guesses/sec

    if seconds < 60:
        crack_time = "Seconds"
    elif seconds < 3600:
        crack_time = "Minutes"
    elif seconds < 86400:
        crack_time = "Hours"
    elif seconds < 31536000:
        crack_time = "Days"
    else:
        crack_time = "Years"

    return jsonify({
        "password": password,
        "strength": strength,
        "crack_time": crack_time
    })



if __name__ == "__main__":
    app.run(debug=True)
