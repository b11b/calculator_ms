from flask import Flask, jsonify, request
import requests
import json
from logic import calculate_result, search_adress, place_result
import os

app = Flask(__name__)

BASE_URL = "http://127.0.0.1"
HEADER = {"Content-type": "application/json"}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service":"divide"})

@app.route('/divide', methods=['POST'])
def divide_numbers():
    try:
        answer = {}
        data = request.get_json()

        if not data:
            return jsonify({"error": "Enter the valid expression"}), 400
        
        expression = data['expression_order']
        mark = expression[0][-1]

        temp_exp = expression.pop(0)
        if "0" in temp_exp[1:]:
            return jsonify({"error": "Divide 0 is prohibited"}), 400
        
        result = calculate_result(temp_exp, "/")

        if expression == []:
            url = f'http://{os.getenv("PROC_SERVICE")}:5004/job_result'
            answer['job_id']=data['job_id']
            answer['result']=result
            json_answer = json.dumps(answer)
            requests.post(url=url, headers=HEADER, data=json_answer)
            return jsonify({"status": "end calculation"})
        
        new_expression = place_result(expression, result, mark)

        url = search_adress(new_expression[0][-2])
        
        answer['job_id']=data['job_id']
        answer['expression_order']=new_expression
        json_answer = json.dumps(answer)

        try:
            requests.post(url=url, headers=HEADER, data=json_answer)
        except:
            miss = f'Service unavailable: {url.split("/")[-1]}'
            return jsonify({"error": miss}), 503
        
        return jsonify({
            "operation":"divide",
            "status": "accept"
        }), 200
    
    except Exception as e:
        print(str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)