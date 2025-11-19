from flask import Flask, jsonify, request
from utils import sql_connect, sql_insert, sql_select, make_dict
import os

app = Flask(__name__)

BASE_URL = "http://127.0.0.1"
HEADER = {"Content-type": "application/json"}
FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://127.0.0.1:8080")

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', FRONTEND_ORIGIN)
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route("/storeOperation", methods=["POST"])
def store():
    try:
        data = request.get_json()

        expression_to_save = data['expression']
        
        cursor, connect = sql_connect()

        sql_insert(cursor, connect, expression_to_save)
        
        return jsonify({"status": "asccept"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@app.route('/get_history', methods=['GET'])
def get_history():
    try:
        cursor, connect = sql_connect()
        query = sql_select(cursor, connect, 1)
        if query == []:
            return jsonify({"status": "empty"}), 200
        else:
            return jsonify(make_dict(query)), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5006, debug=True)