import joblib

encoders = joblib.load("models/label_encoders.pkl")

for col, encoder in encoders.items():
    print(f"\n{col}")
    print(list(encoder.classes_))