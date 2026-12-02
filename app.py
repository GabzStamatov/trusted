from flask import Flask, render_template, request

from utils.url_validator import normalise_url

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])  # accepts POST requests
def scan():
    url = request.form.get("url", "")
    normalised_url = normalise_url(url)

    return (
        f"Normalised URL: {normalised_url}",
        200,
        {"Content-Type": "text.plain; charset=utf-8"},
    )


if __name__ == "__main__":
    app.run(debug=True)
