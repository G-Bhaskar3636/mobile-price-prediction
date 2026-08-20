# 📱 Mobile Price Prediction

A machine learning application that predicts the estimated price of a mobile phone based on its specifications such as brand, RAM, storage, battery capacity, screen size, operating system, processor, and PPI.

This project demonstrates an end-to-end machine learning workflow, from data analysis and model training to deploying the model through a FastAPI backend and Streamlit frontend.

---

## 🚀 Project Overview

The goal of this project is to build a complete machine learning application for mobile price prediction.

The project covers:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Analysis
- Data Preprocessing
- Multiple Regression Models
- Model Evaluation
- Hyperparameter Tuning
- Cross-Validation
- Model Serialization
- FastAPI Backend
- Streamlit Frontend

---

## 🏗️ Project Architecture

```text
User
  │
  ▼
Streamlit Frontend
  │
  │ HTTP POST Request
  ▼
FastAPI Backend
  │
  ▼
Preprocessing Pipeline
  │
  ▼
Gradient Boosting Regressor
  │
  ▼
Predicted Mobile Price
  │
  ▼
Streamlit UI

mobile-price-prediction/
│
├── dataset/
│   └── mobile_data.csv
│
├── notebooks/
│   └── mobile_price_prediction.ipynb
│
├── backend/
│   ├── main.py
│   ├── mobile_price_model.pkl
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── README.md
└── .gitignore


👨‍💻 Author

Bhaskar

This project was developed as a machine learning practice project to understand the complete workflow from data analysis and model training to building and deploying a machine learning application.

### One important correction

In your version, this part:

```text
FastAPI Backend
  │
  ▼
Preprocessing Pipeline
  │
  ▼
Gradient Boosting Regressor