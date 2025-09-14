from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def check_password_strength(password):
    length = len(password)
    lower = re.search(r"[a-z]", password)
    upper = re.search("[A-Z]", password)
    digit = re.search(r"\d", password)
    special = re.search(r"[!@#$%^&*()_+=-]", password)

    score = 0
    if length >= 8:
        score += 1
    if lower and upper:
        score += 1
    if digit:
        score += 1
    if special:
        score += 1

    if score <= 1:
        return "weak"
    elif score == 2 or score == 3:
        return "medium"
    else:
        return "strong"


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.get_json()
    password = data.get('password', '')
    strength = check_password_strength(password)
    return jsonify({'strength': strength})

if __name__ == '__main__':
    app.run(debug=True)

