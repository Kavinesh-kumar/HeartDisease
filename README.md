# ❤️ Heart Disease Prediction Web App

A Machine Learning–powered **Heart Disease Prediction System** built with **Flask**, designed to predict whether a person is at risk of heart disease based on medical parameters like age, cholesterol, blood pressure, and more.

---

## 🧠 Overview

Heart disease remains one of the leading causes of mortality worldwide.  
This project leverages **Machine Learning** to predict the likelihood of heart disease using user-provided medical data.  
The trained model is deployed using **Flask**, providing a simple and interactive web interface.

---

## 🚀 Features

- 🩺 Predicts **Heart Disease Risk** or **No Heart Disease** instantly.  
- 🧠 Uses a pre-trained ML model and data scaler for predictions.  
- 🌐 Web-based interface built with Flask.  
- 📊 Trained on the **UCI Heart Disease Dataset** for accuracy.  
- 💾 Easy to set up and run locally.

---

## 🧩 Tech Stack

| **Category** | **Technology Used** |
|---------------|----------------------|
| Programming Language | Python |
| Framework | Flask |
| Machine Learning | Scikit-learn |
| Data Handling | Pandas, NumPy |
| Model Serialization | Joblib |
| Frontend | HTML, CSS |
| Dataset | UCI Heart Disease Dataset (`heart.csv`, `cleveland.data`) |

---

## 📊 Dataset Information

The dataset contains various medical attributes used to predict heart disease such as:

- Age  
- Sex  
- Chest Pain Type (cp)  
- Resting Blood Pressure (trestbps)  
- Cholesterol (chol)  
- Fasting Blood Sugar (fbs)  
- Resting ECG Results (restecg)  
- Maximum Heart Rate (thalach)  
- Exercise Induced Angina (exang)  
- ST Depression (oldpeak)  
- Slope, Ca, Thal  

---

## ⚙️ Installation and Setup Guide

Follow the steps below to set up and run the **Heart Disease Prediction Web App** on your local system.

---

<div align="center">

### 🧩 Step 1: Clone the Repository
</div>
venv\Scripts\activate
<div style="border: 2px solid #e1e4e8; border-radius: 8px; padding: 15px; background-color: #f6f8fa;">

```bash
git clone https://github.com/yourusername/heart-disease-prediction.git

cd heart-disease-prediction
---

<div align="center">

### 🧱 Step 2 : Create a Virtual Environment
</div>

<div style="border:2px solid #e1e4e8;border-radius:8px;padding:15px;background-color:#f6f8fa">
🧱 Step 2 : Create a Virtual Environment

For Windows :

python -m venv venv
venv\Scripts\activate


For Mac/Linux :

python3 -m venv venv
source venv/bin/activate

📦 Step 3 : Install Dependencies

Using requirements.txt :

pip install -r requirements.txt


If requirements.txt is missing :

pip install flask joblib scikit-learn pandas numpy
pip freeze > requirements.txt

🧠 Step 4 : Verify Model Files
model/
├── heart_model.pkl
├── scaler.pkl


Ensure both model files exist.
If you trained new ones, update their paths in app.py.

▶️ Step 5 : Run the Flask Application
python app.py


Expected Output :

 * Running on http://127.0.0.1:5000/

🌐 Step 6 : Open the Application

Open your browser and visit:

http://127.0.0.1:5000/


Enter patient details → Click Predict → View the result.

🛑 Step 7 : Stop or Deactivate the Environment

When finished, deactivate the environment:

deactivate
**For Windows :**
```bash
python -m venv venv
venv\Scripts\activate

