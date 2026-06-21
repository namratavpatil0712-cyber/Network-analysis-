from flask import Flask, render_template, request, jsonify
from predictor import analyze_selected_row
from text_hidden_detector import detect_hidden_text
import os

app = Flask(__name__, 
            template_folder="../frontend/templates", 
            static_folder="../frontend/static")

# ... (baaki routes same theva) ...

# Text Hidden Detection Route
@app.route("/analyze_text", methods=['POST'])
def analyze_text_route():
    data = request.json
    input_text = data.get("text", "")
    
    is_hidden, types = detect_hidden_text(input_text)
    
    if is_hidden:
        return jsonify({
            "result": "Malicious/Hidden Content Detected",
            "details": types,
            "status": "DANGER"
        })
    else:
        return jsonify({
            "result": "Clean Text",
            "details": [],
            "status": "SAFE"
        })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)