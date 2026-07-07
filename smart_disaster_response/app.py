from flask import Flask, render_template, request
from modules.prediction import predict_disaster
from modules.alert_system import get_alert
from database.db import init_db, insert_record
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        temperature = float(request.form['temperature'])
        rainfall = float(request.form['rainfall'])
        earthquake = float(request.form['earthquake'])

        # ✅ Use dictionary (IMPORTANT FIX)
        data = {
            "temperature": temperature,
            "rainfall": rainfall,
            "earthquake": earthquake
        }

        result = predict_disaster(data)
        alert = get_alert(result)

        insert_record(data, result)

        return render_template("result.html", result=result, alert=alert)

    except Exception as e:
        return render_template("index.html", error=f"An error occurred: {str(e)}. Please check your inputs.")


# Dashboard route
@app.route('/dashboard')
def dashboard():
    conn = sqlite3.connect("disaster.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records")
    records = cursor.fetchall()

    total = len(records)
    high = sum(1 for r in records if r[4] == "HIGH")
    medium = sum(1 for r in records if r[4] == "MEDIUM")
    low = sum(1 for r in records if r[4] == "LOW")

    conn.close()

    return render_template(
        "dashboard.html",
        records=records,
        total=total,
        high=high,
        medium=medium,
        low=low
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)