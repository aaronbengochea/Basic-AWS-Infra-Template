from flask import Flask, request, jsonify
import boto3, os
from datetime import datetime

app = Flask(__name__)

dynamodb = boto3.resource("dynamodb", region_name=os.getenv("AWS_REGION", "us-east-1"))
table_name = os.getenv("TABLE_NAME", "local-test-table")
bucket_name = os.getenv("IMAGE_BUCKET", "local-test-bucket")

@app.route("/helloECS", methods=["GET"])
def hello():
    return jsonify({"message": "Hello from ECS Flask!"})

@app.route("/insertECS", methods=["POST"])
def insert():
    try:
        body = request.get_json()
        user_id = body.get("userId", "anonymous")

        # simulate a DDB put
        print(f"Simulated write for user: {user_id}")
        return jsonify({"message": f"Inserted user {user_id}"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)