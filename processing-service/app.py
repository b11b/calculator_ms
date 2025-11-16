from flask import Flask, jsonify, request
from utils import form_result_list
import uuid
import requests
import json

app = Flask(__name__)

jobs = {}
BASE_URL = "http://127.0.0.1"
HEADER = {"Content-type": "application/json"}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service":"processing"})

@app.route('/calculate', methods=['POST'])
def prepare():
    try:
        answer = {}
        data = request.get_json()

        if not data:
            return jsonify({"error": "Enter the valid expression"}), 400
        
        expression = form_result_list(data["expression"])
        print(expression)
        job_id = str(uuid.uuid4())

        jobs[job_id] = {"status": "processing", "result": None}

        temp = expression[0][-1]
        if temp == "/":
            address = "/divide"
            port = ":5002"
        elif temp == "*":
            address = "/multiplication"
            port = ":5003"
        elif temp == "+":
            address = "/add"
            port = ":5001"
        elif temp == "-":
            address = "/substraction"
            port = ":5005"
        
        url = BASE_URL+port+address

        answer['job_id']=job_id
        answer['expression_order']=expression

        json_answer = json.dumps(answer)
        try:
            requests.post(url=url, headers=HEADER, data=json_answer)
        except:
            miss = f'Service unavailable: {address[1:]}'
            return jsonify({"error": miss}), 503
        return jsonify({
            "job_id": job_id,
            "status": "accept",
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/job_result', methods=['POST'])
def job_result():
    data = request.get_json()
    job_id = data["job_id"]
    result = data["result"]

    jobs[job_id] = {"status": "done", "result": result}
    return jsonify({"status": "receive"})

@app.route('/job/<job_id>', methods=['GET'])
def get_job(job_id):
    return jsonify(jobs.get(job_id, {"error": "not found"}))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004, debug=True)