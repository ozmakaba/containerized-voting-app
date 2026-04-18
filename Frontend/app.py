import os
import requests
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

API_URL = os.environ.get("API_URL", "http://backend:5000")

@app.route("/")
def index():
    resp = requests.get(f"{API_URL}/api/results")
    results = resp.json()
    return render_template("index.html", results=results)

@app.route("/vote", methods=["POST"])
def vote():
    option = request.form.get("option")
    requests.post(f"{API_URL}/api/vote", json={"option": option})
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)