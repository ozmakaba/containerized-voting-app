import os
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS votes (
            id SERIAL PRIMARY KEY,
            option VARCHAR(50) NOT NULL
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

@app.route("/api/vote", methods=["POST"])
def vote():
    data = request.get_json()
    option = data.get("option")

    if option not in ("cats", "dogs"):
        return jsonify({"error": "Invalid option"}), 400

    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO votes (option) VALUES (%s)", (option,))
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"status": "ok"})

@app.route("/api/results")
def results():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT option, COUNT(*) FROM votes GROUP BY option")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return jsonify({row[0]: row[1] for row in rows})

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)