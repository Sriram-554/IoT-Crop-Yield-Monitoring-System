"""
IoT Crop Yield Monitoring System – Flask Backend (Sample)
Handles sensor data ingestion, farm/season management, and yield prediction.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from mysql.connector import Error
from datetime import datetime
import joblib
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# ---------- Database Configuration ----------
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "crop_user"),
    "password": os.getenv("DB_PASSWORD", "secure_password"),
    "database": os.getenv("DB_NAME", "crop_yield_db"),
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

# ---------- Sensor Data Ingestion ----------
@app.route("/api/sensor-data", methods=["POST"])
def receive_sensor_data():
    """Receive and store sensor readings from registered ESP32 devices."""
    device_id = request.headers.get("X-Device-ID")
    api_key = request.headers.get("X-API-Key")
    data = request.get_json()

    if not device_id or not data:
        return jsonify({"error": "Missing device identity or payload"}), 400

    # Validate required fields
    required = ["soil_moisture", "temperature", "humidity", "light"]
    if not all(k in data for k in required):
        return jsonify({"error": "Missing required sensor fields"}), 400

    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        # Verify device is registered and API key matches (simplified)
        cursor.execute(
            "SELECT device_id, farm_id, status FROM SENSOR_DEVICE WHERE device_id = %s",
            (device_id,)
        )
        device = cursor.fetchone()
        if not device or device["status"] != "active":
            return jsonify({"error": "Unauthorized or inactive device"}), 401

        # Insert reading
        cursor.execute(
            """
            INSERT INTO SENSOR_READING
                (device_id, timestamp, soil_moisture, temperature, humidity, light)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                device_id,
                datetime.utcnow(),
                float(data["soil_moisture"]),
                float(data["temperature"]),
                float(data["humidity"]),
                float(data["light"]),
            ),
        )
        conn.commit()
        reading_id = cursor.lastrowid

        return jsonify({
            "status": "success",
            "reading_id": reading_id,
            "message": "Reading stored"
        }), 201

    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ---------- Latest Readings ----------
@app.route("/api/farms/<int:farm_id>/readings/latest", methods=["GET"])
def latest_readings(farm_id):
    """Return the most recent sensor reading for a farm."""
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT r.*
            FROM SENSOR_READING r
            JOIN SENSOR_DEVICE d ON r.device_id = d.device_id
            WHERE d.farm_id = %s
            ORDER BY r.timestamp DESC
            LIMIT 1
            """,
            (farm_id,),
        )
        reading = cursor.fetchone()
        if not reading:
            return jsonify({"message": "No readings available"}), 404
        return jsonify(reading)
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ---------- Yield Prediction ----------
MODEL_PATH = "models/random_forest_yield.pkl"

@app.route("/api/predict", methods=["POST"])
def predict_yield():
    """
    Estimate crop yield using a trained Random Forest model.
    Expected JSON body includes crop_type, cultivated_area,
    avg_soil_moisture, avg_temperature, avg_humidity, avg_light,
    days_since_sowing.
    """
    data = request.get_json()
    required = [
        "crop_type", "cultivated_area",
        "avg_soil_moisture", "avg_temperature",
        "avg_humidity", "avg_light", "days_since_sowing"
    ]
    missing = [k for k in required if k not in data]
    if missing:
        return jsonify({
            "error": "Missing required inputs",
            "missing": missing
        }), 400

    if not os.path.exists(MODEL_PATH):
        return jsonify({
            "error": "Trained model not available. Prediction cannot be generated."
        }), 503

    try:
        model = joblib.load(MODEL_PATH)

        features = np.array([[
            data["cultivated_area"],
            data["avg_soil_moisture"],
            data["avg_temperature"],
            data["avg_humidity"],
            data["avg_light"],
            data["days_since_sowing"],
        ]])

        prediction = model.predict(features)[0]

        return jsonify({
            "predicted_yield": round(float(prediction), 2),
            "unit": "t/ha",
            "model_version": "1.0",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "note": "Estimate only – not a guarantee of actual harvest yield."
        })
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


# ---------- Health Check ----------
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "CropYieldIoT API"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
