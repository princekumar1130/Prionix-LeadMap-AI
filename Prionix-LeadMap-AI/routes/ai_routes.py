from flask import Blueprint, jsonify

ai_bp = Blueprint(
    "ai",
    __name__
)


@ai_bp.route("/ai/health")
def ai_health():

    return jsonify({
        "status": "AI Service Running"
    })