from flask import Flask, render_template
from analysis import (
    get_summary_stats,
    device_distribution,
    gender_distribution,
    productivity_vs_phone
)

app = Flask(__name__, template_folder="DASHBOARD", static_folder="static")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():

    summary = get_summary_stats()
    devices = device_distribution()
    gender = gender_distribution()
    productivity = productivity_vs_phone()

    return render_template(
        "dashboard.html",
        summary=summary,
        devices=devices,
        gender=gender,
        productivity=productivity
    )


if __name__ == "__main__":
    app.run(debug=True)