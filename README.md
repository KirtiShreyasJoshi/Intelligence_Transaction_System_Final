# Intelligent Transaction System

This project is a Flask-based machine learning web application for transaction risk prediction.

It predicts:
- Fraud / Non-Fraud transaction status
- Risk score for the given transaction

The project uses trained machine learning models saved as `.pkl` files and provides:
- Web interface using HTML templates
- API testing through Postman

---

## Project Structure

```bash
Intelligent_Transaction_System/
│
├── app.py
├── predict.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── fraud_model.pkl
│   ├── risk_score_model.pkl
│   └── label_encoders.pkl
│
├── templates/
│   └── index.html
│
├── static/
│
├── notebooks/
│   └── Untitled_flask_ready.ipynb
│
└── venv/

API Testing in Postman
POST
http://127.0.0.1:5000/predict_api
Body
Select:

raw
JSON

{
  "Amount": 25000,
  "Payment_type": "Wire Transfer",
  "Sender_bank_location": "India",
  "Receiver_bank_location": "UAE"
}