from flask import Flask, render_template, request

import re

app = Flask(__name__)

def check_password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[ @!#$%^&*()_+=\-{}\[\]:;\"'<>,.?/~`|\\]", password) is None

    errors = [length_error, digit_error, uppercase_error, lowercase_error, symbol_error]
    error_messages = [
        "Password must be at least 8 characters long.",
        "Password must contain at least one digit.",
        "Password must contain at least one uppercase letter.",
        "Password must contain at least one lowercase letter.",
        "Password must contain at least one special symbol."
    ]

    score = 5 - sum(errors)
    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    suggestions = [msg for err, msg in zip(errors, error_messages) if err]
    return strength, suggestions

@app.route("/", methods=["GET", "POST"])
def index():
    strength = None
    suggestions = []
    password = ""
    if request.method == "POST":
        password = request.form["password"]
        strength, suggestions = check_password_strength(password)
    return render_template("index.html", strength=strength, suggestions=suggestions, password=password)

if __name__ == "__main__":
    app.run(debug=True)