from flask import Flask, jsonify, request
import json
from pathlib import Path

app = Flask(__name__)
DATA_FILE = Path(__file__).parent / "applications.json"
REQUIRED_FIELDS = ["application_id", "role", "status", "submitted_date", "reviewer_role"]
ALLOWED_STATUSES = {"pending", "open", "closed"}

def load_records():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_records(records):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

@app.get("/")
def home():
    return jsonify({
        "message": "Synthetic Recruitment Application API",
        "endpoints": {
            "create": "POST /applications",
            "list": "GET /applications",
            "status": "GET /applications/<application_id>/status"
        }
    })

@app.post("/applications")
def create_application():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    missing = [field for field in REQUIRED_FIELDS if field not in data or data[field] in (None, "")]
    if missing:
        return jsonify({"error": "Missing required fields", "fields": missing}), 400

    if data["status"] not in ALLOWED_STATUSES:
        return jsonify({"error": "Invalid status", "allowed": sorted(ALLOWED_STATUSES)}), 400

    records = load_records()
    if any(item["application_id"] == data["application_id"] for item in records):
        return jsonify({"error": "application_id already exists"}), 409

    # Keep only the documented fields to prevent unexpected data being stored.
    record = {field: data[field] for field in REQUIRED_FIELDS}
    records.append(record)
    save_records(records)
    return jsonify({"message": "Application created", "application": record}), 201

@app.get("/applications")
def list_applications():
    records = load_records()
    return jsonify({"count": len(records), "applications": records}), 200

@app.get("/applications/<application_id>/status")
def get_application_status(application_id):
    records = load_records()
    record = next((item for item in records if item["application_id"] == application_id), None)
    if record is None:
        return jsonify({"error": "Application not found", "application_id": application_id}), 404
    return jsonify({
        "application_id": record["application_id"],
        "status": record["status"]
    }), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
