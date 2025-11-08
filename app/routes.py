from flask import request, jsonify
from .agent import process_prompt

def configure_routes(app):
    @app.route("/prompt", methods=["POST"])
    def handle_prompt():
        data = request.get_json()
        prompt = data.get("prompt", "")
        result = process_prompt(prompt)
        return jsonify(result)