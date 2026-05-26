from flask import Flask, render_template, request, jsonify
from predict import predict_all

app = Flask(__name__)

# =========================
# HOME PAGE
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# HTML FORM PREDICTION
# =========================
@app.route("/predict", methods=["POST"])
def predict():
    try:
        input_data = {
            "Amount": float(request.form["Amount"]),
            "Payment_type": request.form["Payment_type"],
            "Sender_bank_location": request.form["Sender_bank_location"],
            "Receiver_bank_location": request.form["Receiver_bank_location"]
        }

        result = predict_all(input_data)

        return render_template(
            "index.html",
            prediction_text=f"Fraud Prediction: {result['fraud_prediction']} | Risk Score: {result['risk_score_prediction']}"
        )

    except Exception as e:
        return render_template("index.html", prediction_text=f"Error: {str(e)}")


# =========================
# POSTMAN / JSON API
# =========================
@app.route("/predict_api", methods=["POST"])
def predict_api():
    try:
        data = request.get_json()

        input_data = {
            "Amount": float(data["Amount"]),
            "Payment_type": data["Payment_type"],
            "Sender_bank_location": data["Sender_bank_location"],
            "Receiver_bank_location": data["Receiver_bank_location"]
        }

        result = predict_all(input_data)

        return jsonify({
            "status": "success",
            "fraud_prediction": result["fraud_prediction"],
            "risk_score_prediction": result["risk_score_prediction"]
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })


if __name__ == "__main__":
    app.run(debug=True)