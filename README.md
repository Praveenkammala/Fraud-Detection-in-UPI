# 🚨 UPI Fraud Detection System using Machine Learning

## 📌 Project Overview
The rapid growth of Unified Payments Interface (UPI) transactions has led to an increase in fraudulent activities. Traditional rule-based fraud detection systems are no longer sufficient to handle evolving fraud patterns.  

This project implements a Machine Learning–based UPI Fraud Detection System with a web-based interface that predicts whether a transaction is fraudulent or legitimate. The system also provides analytical dashboards and model training evaluation graphs.

---

## 🎯 Objectives
- Detect fraudulent UPI transactions accurately
- Provide real-time prediction using a web application
- Visualize transaction analytics and fraud trends
- Display model training and evaluation performance
- Build a scalable and user-friendly system

---

## 📂 Dataset Description

### Data Source
- Dataset stored in CSV format:
  data/datasets.csv

### Data Collection
The dataset consists of historical UPI transaction records collected from simulated or real financial transaction logs.

### Key Attributes (Example)
- Transaction amount
- Transaction time / step
- Encoded sender and receiver features
- Behavioral and device-based features
- Fraud label

### Target Variable
- 0 → Legitimate Transaction
- 1 → Fraudulent Transaction

---

## 🧠 Data Categorization & Preprocessing

### Data Categorization
- Legitimate Transactions
- Fraudulent Transactions

### Preprocessing Steps
- Handling missing values
- Feature scaling using StandardScaler
- Encoding categorical features (if applicable)
- Train–test split
- Input validation for user-provided data

---

## 🤖 Machine Learning Algorithms Used

### Classification Model
- Supervised Machine Learning model (Scikit-learn based)
- Suitable for binary classification (Fraud / Legit)

### Model Storage
- Trained model and scaler are saved using Joblib:
  model/fraud_model.pkl  
  model/scaler.pkl

---

## 📊 Model Evaluation Metrics
The model performance is evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- ROC–AUC Curve
- Confusion Matrix

These metrics ensure effective fraud detection even on imbalanced datasets.

---

## 🖥️ System Architecture

### Architecture Type
Three-Tier Architecture

1. Presentation Layer  
   - HTML, CSS, Chart.js  
   - Input Form  
   - Result Page  
   - Analytics Dashboard  
   - Training Dashboard  

2. Application Layer  
   - Flask Backend (app.py)  
   - Input Validation  
   - Data Preprocessing  
   - Model Inference  
   - Route Handling  

3. Data & ML Layer  
   - CSV Dataset  
   - Trained ML Model  
   - Scaler  
   - Evaluation Scripts  

---

## 🔁 Existing System vs Proposed System

### Existing System
- Rule-based fraud detection
- Static thresholds
- High false positives
- No learning capability
- No visualization support

### Proposed System
- Machine Learning–based detection
- Learns from historical data
- Adaptive to new fraud patterns
- Real-time prediction
- Interactive dashboards
- Training and evaluation visualization

---

## 🧪 Training Methodology
1. Load and preprocess dataset
2. Split dataset into training and testing sets
3. Train classification model
4. Evaluate model using standard metrics
5. Save trained model and scaler
6. Generate evaluation and training graphs

---

## 📈 Visualization & Dashboards

### Analytics Dashboard (/dashboard)
- Fraud vs Legitimate transaction comparison
- Transaction amount distribution
- Fraud trend over transactions

### Training Dashboard (/training)
- Accuracy vs Epoch graph
- Model performance metrics bar chart
- Confusion matrix
- ROC–AUC curve

---

## 🛠️ Technologies Used

### Programming Language
- Python 3.10

### Backend
- Flask

### Frontend
- HTML
- CSS
- Chart.js

### Machine Learning & Data Science
- NumPy
- Pandas
- Scikit-learn
- Joblib

### Visualization
- Matplotlib
- Seaborn

### Deep Learning (Optional / Extension)
- TensorFlow
- Keras

---

## 🧰 Required Tools & Software
- Python 3.10+
- pip
- Windows OS
- Web Browser (Chrome / Edge)
- Code Editor (VS Code / Notepad++)
- Git (optional)

---

## 📁 Project Structure

Fraud Detection/
├── app.py
├── train_model.py
├── plot_graphs.py
├── run_project.bat
├── data/
│   └── datasets.csv
├── model/
│   ├── fraud_model.pkl
│   └── scaler.pkl
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   └── training_dashboard.html
└── static/
    ├── accuracy_vs_epoch.png
    ├── metrics.png
    ├── confusion_matrix.png
    └── roc_curve.png

---

## ▶️ How to Run the Project

### Automated Execution
Double-click:
run_project.bat

### Manual Execution
pip install -r requirements.txt  
python train_model.py  
python plot_graphs.py  
python app.py  

Open browser:
http://127.0.0.1:5000

---

## 🔐 Security Considerations
- Input validation prevents malformed values
- No sensitive personal data is stored
- Model operates only on numerical features

---

## 🚀 Future Enhancements
- Real-time UPI API integration
- Deep Learning models (LSTM, CNN)
- SMS / Email fraud alerts
- Mobile application
- Cloud deployment
- Explainable AI techniques (SHAP, LIME)

---

## 🎓 Conclusion
The proposed UPI Fraud Detection System demonstrates the effectiveness of machine learning in detecting fraudulent financial transactions. By integrating predictive modeling, analytics dashboards, and training evaluation visualizations, the system provides a robust and scalable solution for modern digital payment security.

---

