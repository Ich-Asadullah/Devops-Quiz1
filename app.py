from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Replace this with your actual registration number
MY_REG_NO = "FA23-BCS-021"

@app.route('/solve', methods=['GET'])
def solve():
    # Allow overriding via query parameter if needed
    reg_no = request.args.get('reg', MY_REG_NO)
    
    # Extract the last two digits of the registration number
    # Assuming format like XX23-XXX-021 where the last two digits are "21"
    try:
        last_two_digits = int(reg_no[-2:])
    except ValueError:
        return jsonify({"error": "Invalid registration number format. Cannot extract last two digits."}), 400

    # 1. Call the challenge API
    challenge_url = f"http://13.239.16.24:8000/challenge?reg={reg_no}"
    try:
        response = requests.get(challenge_url)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        return jsonify({"error": f"Failed to fetch challenge: {str(e)}"}), 500

    # 2. Extract numbers and multiplier
    numbers = data.get("numbers", [])
    multiplier = data.get("multiplier", 0)

    # 3. Solve the challenge
    # result = (sum of numbers) * multiplier + last_two_digits_of_reg
    calculated_result = sum(numbers) * multiplier + last_two_digits

    # 4. Return the result
    return jsonify({
        "registration_number": reg_no.upper(),
        "result": calculated_result
    })

if __name__ == '__main__':
    # Run on all public IPs so it can be accessed externally
    app.run(host='0.0.0.0', port=5000)
