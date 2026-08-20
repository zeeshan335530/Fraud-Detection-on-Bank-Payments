## 🚀 Live Demo

👉 [**Open Live Fraud Detection Application**](https://fraud-detection-on-bank-payments-1.onrender.com)

# 💳 Fraud Detection on Bank Payments

A Machine Learning based web application designed to detect fraudulent bank payment transactions. The project uses a **Random Forest Classifier** for fraud detection and **Flask** to provide an interactive web interface.

## 📌 Project Overview

Fraudulent financial transactions are a major concern in digital payment systems. This project demonstrates how Machine Learning can be used to classify bank payment transactions as either **Fraudulent** or **Genuine**.

The trained machine learning model is integrated with a Flask web application that allows users to upload transaction datasets, preview transaction information, analyze fraud statistics, and perform fraud predictions.

## 🚀 Features

* Machine Learning based fraud detection
* Random Forest Classifier
* Flask-based web application
* Individual transaction prediction
* CSV dataset upload
* Transaction data preview
* Fraud and genuine transaction analysis
* Fraud percentage calculation
* Performance visualization
* Interactive charts
* Simple web-based user interface

## 🤖 Machine Learning Model

**Algorithm Used:** Random Forest Classifier

### Model Performance

| Metric            | Score |
| ----------------- | ----: |
| Training Accuracy |   99% |
| Testing Accuracy  |   99% |

The trained model is stored as:

```text
fraud.pkl
```

and loaded into the Flask application for making predictions.

## 🛠️ Technologies Used

* Python
* Flask
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* HTML
* CSS
* JavaScript
* Machine Learning

## 📂 Project Structure

```text
Fraud-Detection-on-Bank-Payments/
│
├── model/
├── static/
├── templates/
├── test_data/
│
├── app.py
├── fraud.pkl
├── requirements.txt
├── Accuracy.txt
├── upload.csv
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/zeeshan335530/Fraud-Detection-on-Bank-Payments.git
```

### 2. Navigate to the Project Directory

```bash
cd Fraud-Detection-on-Bank-Payments
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Flask Application

```bash
python app.py
```

### 7. Open the Application

After starting the Flask server, open the local address displayed in the terminal, typically:

```text
http://127.0.0.1:5000/
```

## 📊 Application Workflow

```text
Bank Transaction Data
        ↓
CSV Dataset / Transaction Input
        ↓
Data Processing
        ↓
Trained Machine Learning Model
        ↓
Fraud Prediction
        ↓
Fraudulent / Genuine Transaction
```

## 📈 Dataset Analysis

When a CSV dataset is uploaded, the application calculates:

* Total number of transactions
* Number of fraudulent transactions
* Number of genuine transactions
* Fraud percentage

This provides a quick overview of fraudulent activity in the uploaded transaction data.

## 🔍 Prediction

The trained model analyzes transaction information entered through the web application.

The final prediction is displayed as either:

```text
Transaction Fraudulent
```

or:

```text
Genuine Transaction
```

## 📦 Requirements

The main Python dependencies include:

```text
Flask
pandas
numpy
scikit-learn
matplotlib
```

Install them automatically using:

```bash
pip install -r requirements.txt
```

## 🎯 Project Objective

The objective of this project is to demonstrate the practical application of Machine Learning in financial fraud detection by building an end-to-end system that combines a trained classification model with an interactive Flask web application.

## 🔮 Future Improvements

* Real-time transaction monitoring
* Additional machine learning model comparison
* Improved authentication system
* Database integration
* REST API integration
* Cloud deployment
* Advanced fraud analytics dashboard

## 👨‍💻 Author

**Zeeshan Ansari**

GitHub: `zeeshan335530`

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐.
