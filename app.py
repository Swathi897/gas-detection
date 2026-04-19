from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Gas Detection API Running"

@app.route('/gas-data', methods=['POST'])
def gas_data():
    data = request.json
    gas_level = data.get('gas_level')

    if gas_level > 300:
        return jsonify({"status": "ALERT"})
    return jsonify({"status": "SAFE"})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)