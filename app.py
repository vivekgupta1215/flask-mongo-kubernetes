from flask import Flask, request, jsonify
from pymongo import MongoClient # pyright: ignore[reportMissingImports]
from datetime import datetime
import os

app = Flask(__name__)


def get_mongo_client():
    # If a full URI is provided (for local dev), use it
    uri = os.environ.get("MONGODB_URI")
    if uri:
        return MongoClient(uri)

    # Otherwise, build URI from Kubernetes environment variables
    host = os.environ.get("MONGODB_HOST", "localhost")
    port = int(os.environ.get("MONGODB_PORT", 27017))
    user = os.environ.get("MONGODB_USERNAME")
    password = os.environ.get("MONGODB_PASSWORD")  # <-- FIXED HERE
    auth_db = os.environ.get("MONGODB_AUTH_DB", "admin")
    db_name = os.environ.get("MONGODB_DB", "flask_db")

    # Build URI based on whether auth is enabled
    if user and password:
        uri = f"mongodb://{user}:{password}@{host}:{port}/{db_name}?authSource={auth_db}"
    else:
        uri = f"mongodb://{host}:{port}/"

    return MongoClient(uri)


# MongoDB setup
client = get_mongo_client()
db_name = os.environ.get("MONGODB_DB", "flask_db")
db = client[db_name]
collection = db.data


@app.route("/")
def index():
    return f"Welcome to the Flask app! The current time is: {datetime.now()}"


@app.route("/data", methods=["GET", "POST"])
def data():
    if request.method == "POST":
        data = request.get_json()
        if not isinstance(data, dict):
            return jsonify({"error": "Request body must be a JSON object"}), 400

        collection.insert_one(data)
        return jsonify({"status": "Data inserted"}), 201

    # GET request → return all documents (without _id)
    docs = list(collection.find({}, {"_id": 0}))
    return jsonify(docs), 200


if __name__ == "__main__":
    # Run on port 5000 for compatibility with Docker & Kubernetes
    app.run(host="0.0.0.0", port=5000)
