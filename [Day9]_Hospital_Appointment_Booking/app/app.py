from datetime import date
import re
from flask import Flask, jsonify, request

app = Flask(__name__)
DEPARTMENTS = {"Cardiology", "Dermatology", "General Medicine", "Pediatrics"}
NAME_RE = re.compile(r"^[A-Za-z][A-Za-z .'-]{1,79}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "hospital-appointment-demo"}), 200


@app.post("/appointments")
def create_appointment():
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 400
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a valid JSON object"}), 400

    name, email = payload.get("name"), payload.get("email")
    appointment_date, department = payload.get("date"), payload.get("department")
    errors = {}

    if not isinstance(name, str) or not NAME_RE.fullmatch(name.strip()):
        errors["name"] = "Use 2–80 letters and basic name punctuation."
    if not isinstance(email, str) or not EMAIL_RE.fullmatch(email):
        errors["email"] = "Enter a valid email address."
    try:
        parsed = date.fromisoformat(appointment_date) if isinstance(appointment_date, str) else None
        if parsed is None or parsed < date.today():
            errors["date"] = "Enter today or a future date in YYYY-MM-DD format."
    except ValueError:
        errors["date"] = "Enter a valid date in YYYY-MM-DD format."
    if department not in DEPARTMENTS:
        errors["department"] = "Choose a supported department."

    if errors:
        return jsonify({"error": "Validation failed", "fields": errors}), 400

    return jsonify({
        "message": "Demo appointment request accepted",
        "appointment": {"name": name.strip(), "department": department, "date": appointment_date}
    }), 201


@app.errorhandler(404)
def not_found(_error):
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(405)
def method_not_allowed(_error):
    return jsonify({"error": "Method not allowed"}), 405


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
