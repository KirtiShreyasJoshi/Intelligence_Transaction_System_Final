import os
import joblib
import pandas as pd

# =============================
# LOAD MODELS AND ENCODERS
# =============================
base_dir = os.path.dirname(__file__)

fraud_model = joblib.load(os.path.join(base_dir, "models", "fraud_model.pkl"))
risk_model = joblib.load(os.path.join(base_dir, "models", "risk_score_model.pkl"))
label_encoders = joblib.load(os.path.join(base_dir, "models", "label_encoders.pkl"))


# =============================
# MAIN PREDICTION FUNCTION
# =============================
def predict_all(input_data):
    amount = float(input_data["Amount"])
    payment_type = str(input_data["Payment_type"])
    sender_location = str(input_data["Sender_bank_location"])
    receiver_location = str(input_data["Receiver_bank_location"])

    # Create input exactly like training features
    final_input = {
        "Amount": amount,
        "Payment_currency": "USD",
        "Received_currency": "USD",
        "Sender_bank_location": sender_location,
        "Receiver_bank_location": receiver_location,
        "Payment_type": payment_type,
        "is_cross_border": 1 if sender_location != receiver_location else 0,
        "is_currency_mismatch": 0,
        "is_high_amount": 1 if amount > 10000 else 0,
        "location_match": 1 if sender_location == receiver_location else 0,
        "currency_match": 1,
        "year": 2025,
        "month": 1,
        "day": 1
    }

    df = pd.DataFrame([final_input])

    # Encode categorical columns
    categorical_cols = [
        "Payment_currency",
        "Received_currency",
        "Sender_bank_location",
        "Receiver_bank_location",
        "Payment_type"
    ]

    for col in categorical_cols:
        le = label_encoders[col]
        df[col] = le.transform(df[col].astype(str))

    # Fraud model input
    fraud_features = [
        "Amount",
        "Payment_currency",
        "Received_currency",
        "Sender_bank_location",
        "Receiver_bank_location",
        "Payment_type",
        "is_cross_border",
        "is_currency_mismatch",
        "is_high_amount",
        "location_match",
        "currency_match",
        "year",
        "month",
        "day"
    ]

    fraud_df = df[fraud_features]
    fraud_pred = fraud_model.predict(fraud_df)[0]

    # Risk model input
    risk_df = fraud_df.copy()
    risk_df["Is_laundering"] = fraud_pred

    risk_features = [
        "Amount",
        "Payment_currency",
        "Received_currency",
        "Sender_bank_location",
        "Receiver_bank_location",
        "Payment_type",
        "Is_laundering",
        "is_cross_border",
        "is_currency_mismatch",
        "is_high_amount",
        "location_match",
        "currency_match",
        "year",
        "month",
        "day"
    ]

    risk_df = risk_df[risk_features]
    risk_pred = risk_model.predict(risk_df)[0]

    fraud_label = "Fraud" if fraud_pred == 1 else "Non-Fraud"

    return {
        "fraud_prediction": fraud_label,
        "risk_score_prediction": float(round(risk_pred, 2))
    }