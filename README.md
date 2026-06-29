# 📊 Customer Churn Prediction

An end-to-end machine learning project that predicts customer churn using customer subscription data and provides an interactive web application for estimating churn risk.

The project demonstrates the complete data analytics workflow—from data preprocessing and exploratory data analysis (EDA) to machine learning model development and deployment with Streamlit.

---

## 📖 Project Overview

Customer churn is one of the biggest challenges for subscription-based businesses. Retaining existing customers is often more cost-effective than acquiring new ones.

This project uses historical customer data to predict the likelihood of a customer leaving the company. The trained machine learning model helps identify high-risk customers, enabling businesses to take proactive retention actions.

---

## 🚀 Features

- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Random Forest Machine Learning Model
- Probability-Based Churn Prediction
- Threshold Optimization
- Interactive Streamlit Web Application
- Business-Oriented Customer Retention Recommendations

---

## 🛠️ Technologies Used

| Category | Technologies |
|----------|--------------|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Web Application | Streamlit |
| Development | Jupyter Notebook, VS Code |

---

## 📂 Project Structure

```text
customer-churn-prediction/
│
├── app/
│   ├── churn_app.py
│   ├── churn_model.pkl
│   └── model_columns.pkl
│
├── data/
│   ├── churn.csv
│   └── churn.xlsx
│
├── notebooks/
│   └── 01_data_cleaning.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

### Model Performance

| Metric | Value |
|--------|------:|
| ROC-AUC Score | **0.85** |
| Prediction Threshold | **0.30** |

The decision threshold was tuned from the default **0.50** to **0.30** to improve the model's ability to identify customers at risk of churning.

---

## 💻 Streamlit Web Application

The application enables users to:

- Enter customer information
- Predict customer churn probability
- Classify customers by risk level
- View business recommendations based on prediction results

This interface allows non-technical users to interact with the machine learning model through a simple and intuitive web application.

---

## 📈 Business Value

This solution helps organizations:

- Identify customers with a high risk of churning
- Support customer retention strategies
- Improve targeted marketing campaigns
- Reduce revenue loss from customer attrition
- Enable data-driven decision-making

---

## 📷 Project Screenshots

### Streamlit Application

<img width="1457" height="755" alt="Screenshot 2026-06-29 at 2 28 02 pm" src="https://github.com/user-attachments/assets/a5a61abe-b0eb-4d02-89f4-9878eea57ccf" />

### Prediction Results

<img width="1452" height="714" alt="Screenshot 2026-06-29 at 2 28 40 pm" src="https://github.com/user-attachments/assets/23dd43a1-62bc-44d5-b796-42d10704aa77" />

<img width="1071" height="623" alt="Screenshot 2026-06-29 at 2 28 52 pm" src="https://github.com/user-attachments/assets/3255bb6d-dbf3-4297-814e-2f3188f8d942" />

### Model Evaluation

- ROC Curve

  <img width="568" height="449" alt="Screenshot 2026-06-29 at 2 23 34 pm" src="https://github.com/user-attachments/assets/a76bc411-00c6-447f-b618-ecc60de67df9" />

- Confusion Matrix

  <img width="439" height="200" alt="Screenshot 2026-06-29 at 2 24 45 pm" src="https://github.com/user-attachments/assets/aa6a1fc1-58e4-4bf2-8498-6ee9fbb8e66a" />

- Feature Importance

  <img width="556" height="651" alt="Screenshot 2026-06-29 at 2 24 55 pm" src="https://github.com/user-attachments/assets/2b24c692-1349-43fe-badc-94d6458b3042" />
---

## ▶️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/customer-churn-prediction.git
```

### Navigate to the project

```bash
cd customer-churn-prediction
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit application

```bash
cd app
python -m streamlit run churn_app.py
```

The application will be available at:

```
http://localhost:8501
```

---

## 🔮 Future Improvements

- Deploy the application using Streamlit Community Cloud
- Compare additional machine learning models (XGBoost, LightGBM)
- Add SHAP values for model explainability
- Connect the application to a live customer database
- Build an automated prediction pipeline

---

## 👨‍💻 Author

**Tharindu Dasath**

Master of Data Analytics (Software Engineering)

- GitHub: https://github.com/dasath-yvat
- LinkedIn: https://www.linkedin.com/in/dasath/
