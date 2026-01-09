from flask import Flask, render_template, request
import numpy as np
import joblib
import pandas as pd
import re

app = Flask(__name__)

# Load model and scaler
model = joblib.load("model/fraud_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# ================= HOME =================
@app.route("/")
def home():
    return render_template("index.html")

# ================= PREDICT =================
@app.route("/predict", methods=["POST"])
def predict():
    values = []

    for i in range(30):
        raw = request.form.get(f"f{i}", "").strip()
        raw = re.sub(r"[^0-9\.\-]", "", raw)
        raw = raw.replace("--", "-")

        try:
            values.append(float(raw))
        except:
            return "Invalid input detected", 400

    data = scaler.transform(np.array(values).reshape(1, -1))
    prediction = model.predict(data)[0]
    fraud_prob = round(model.predict_proba(data)[0][1] * 100, 2)

    return render_template(
        "result.html",
        prediction=prediction,
        fraud_prob=fraud_prob
    )

# ================= MAIN DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    df = pd.read_csv("data/datasets.csv")

    fraud_col = next(c for c in df.columns if c.lower() in ["class","label","fraud","isfraud","is_fraud"])
    amount_col = next(c for c in df.columns if "amount" in c.lower())

    legit_count = len(df[df[fraud_col] == 0])
    fraud_count = len(df[df[fraud_col] == 1])

    amounts = df[amount_col].head(50).tolist()

    fraud_only = df[df[fraud_col] == 1].head(20)
    trend_labels = list(range(1, len(fraud_only) + 1))
    trend_values = [1] * len(fraud_only)

    return render_template(
        "dashboard.html",
        legit_count=legit_count,
        fraud_count=fraud_count,
        amounts=amounts,
        trend_labels=trend_labels,
        trend_values=trend_values
    )

# ================= TRAINING DASHBOARD =================
@app.route("/training")
def training_dashboard():
    return render_template("training_dashboard.html")

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
