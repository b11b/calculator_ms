from flask import Flask, jsonify, request
import requests
import json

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

        temp_exp = expression.pop(0)
        if "0" in temp_exp[1:]:
            return jsonify({"error": "Divide 0 is prohibited"}), 500
        
        i = 1
        result = float(temp_exp[0])
        while i < (len(temp_exp)-1):
            result /= float(temp_exp[i])
            i += 1
        result = str(result)

        if expression == []:
            url = BASE_URL+":5004"+"/job_result"
            answer['job_id']=data['job_id']
            answer['result']=result
            json_answer = json.dumps(answer)
            requests.post(url=url, headers=HEADER, data=json_answer)
            return jsonify({"status": "end calculation"})
        print(expression)
        i, j = 0, 0
        while i < len(expression)-1:
            if "x" in expression[i]:
                break
            else:
                i+=1
        while j < len(expression[i])-1:
            if expression[i][j] == "x":
                expression[i][j] = result
                break
            else:
                j+=1
        print(expression)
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
        
        answer['job_id']=data['job_id']
        answer['expression_order']=expression

        json_answer = json.dumps(answer)

        try:
            requests.post(url=url, headers=HEADER, data=json_answer)
        except:
            miss = f'Service unavailable: {address[1:]}'
            return jsonify({"error": miss}), 503
        
        return jsonify({
            "operation":"divide",
            "status": "accept"
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)