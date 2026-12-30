from flask import Flask, request, jsonify, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)
DATABASE = Path(__file__).with_name("users.db")

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/user")
def get_user():
    username = request.args.get("username", "").strip()

    # Validate untrusted input before using it.
    if not username:
        return jsonify({"error": "Username cannot be empty."}), 400
    if len(username) > 50:
        return jsonify({"error": "Username must be 50 characters or fewer."}), 400

    # Parameterized query: user input is treated as data, not SQL code.
    with get_db() as conn:
        user = conn.execute(
            "SELECT id, username FROM users WHERE username = ?",
            (username,)
        ).fetchone()

    if user is None:
        return jsonify({"error": "User not found."}), 404

    return jsonify({"id": user["id"], "username": user["username"]})

@app.route("/profile/<int:user_id>")
def profile(user_id):
    # Demo-only authorization rule: users may view only their own profile.
    # In a real application, obtain the authenticated user ID from a
    # trusted login/session mechanism; never trust a client-supplied ID.
    authenticated_user_id = request.headers.get("X-Demo-User-ID", type=int)

    if authenticated_user_id is None:
        return jsonify({"error": "Authentication is required."}), 401
    if authenticated_user_id != user_id:
        return jsonify({"error": "You are not authorized to view this profile."}), 403

    with get_db() as conn:
        user = conn.execute(
            "SELECT id, username FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

    if user is None:
        return jsonify({"error": "User not found."}), 404

    return jsonify({"id": user["id"], "username": user["username"]})

if __name__ == "__main__":
    # Local development only. Do not expose Flask's development server publicly.
    app.run(host="127.0.0.1", port=5000, debug=False)
