from flask import Blueprint, request, jsonify
from services.resume_service import process_resume

api = Blueprint("api", __name__)

@api.route("/upload", methods=["POST"])
def upload_resume():
    file = request.files.get("file")

    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    result = process_resume(file)
    return jsonify(result)