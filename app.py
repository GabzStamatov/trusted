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
        return render_template(
            "results.html",
            url=url,
            error="Invalid URL.",
        ), 400

    if not validate_url(normalised_url):
        return render_template(
            "results.html",
            url=normalised_url,
            error="Invalid URL. Please enter a valid website address.",
        ), 400

    if not is_public_destination(normalised_url):
        return render_template(
            "results.html",
            url=normalised_url,
            error="Destination is not permitted or could not be resolved.",
        ), 400

    return render_template(
        "results.html",
        url=normalised_url,
        error=None,
    )


if __name__ == "__main__":
    app.run(debug=True)
