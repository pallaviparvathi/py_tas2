from flask import Flask, render_template, request, jsonify
import random
import string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_password():

    data = request.json

    length = int(data.get("length", 8))
    use_letters = data.get("letters", True)
    use_numbers = data.get("numbers", True)
    use_symbols = data.get("symbols", True)
    exclude = data.get("exclude", "")

    if length < 4:
        return jsonify({"error": "Password length must be at least 4"})

    characters = ""

    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    # Remove excluded characters
    for ch in exclude:
        characters = characters.replace(ch, "")

    if not characters:
        return jsonify({"error": "No character set selected"})

    password = "".join(random.choice(characters) for _ in range(length))

    return jsonify({"password": password})


if __name__ == "__main__":
    app.run(debug=True)
