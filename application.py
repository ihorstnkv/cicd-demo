from flask import Flask, render_template

app = Flask(__name__)

TITLE = "AUTOMATION IS KEY"


@app.route("/")
def index():
    return render_template("index.html", title=TITLE)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
