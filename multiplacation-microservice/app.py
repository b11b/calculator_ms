from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service":"multiplication"})

@app.route('/multiplication', methods=['POST'])
def add_numbers():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Enter the valid expression"}), 400
        
        result_temp = None
        for key, value in data.items():
            if isinstance(value, (int, float)):
                if result_temp is None:
                    result_temp = value
                else:
                    result_temp *= value
            else:
                return jsonify({"error": f"Invalid type for key '{key}': {type(value)}"}), 400

        return jsonify({
            "operation":"multiplication",
            "reuslt": result_temp
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)