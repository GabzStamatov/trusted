from flask import Flask, render_template, request

from utils.url_validator import (
    is_public_destination,
    normalise_url,
    validate_url,
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    url = request.form.get("url", "")

    try:
        normalised_url = normalise_url(url)
    except ValueError:
        return "Invalid URL.", 400

    if not validate_url(normalised_url):
        return "Invalid URL.", 400

    if not is_public_destination(normalised_url):
        return "Destination is not permitted or could not be resolved.", 400

    return (
        f"URL accepted: {normalised_url}",
        200,
        {"Content-Type": "text/plain; charset=utf-8"},
    )


if __name__ == "__main__":
    app.run(debug=True)
