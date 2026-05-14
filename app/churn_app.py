import streamlit as st
import pandas as pd
import joblib

# Load model and columns
model = joblib.load("churn_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide"
)

# ---------- Header ----------
st.title("📊 Customer Churn Prediction App")
st.markdown("""
This app predicts the probability of a customer leaving the company using a trained machine learning model.

**Project Goal:** Help businesses identify high-risk customers early and take retention actions.
""")

st.divider()

# ---------- Sidebar ----------
st.sidebar.header("ℹ️ About This App")
st.sidebar.write("""
This app is part of an end-to-end data analytics portfolio project.

It includes:
- Data cleaning
- Exploratory data analysis
- Machine learning
- Threshold tuning
- Power BI dashboard
- Streamlit prediction app
""")

st.sidebar.info("Model used: Random Forest Classifier")
st.sidebar.success("AUC Score: 0.85")
st.sidebar.warning("Prediction threshold: 0.30")

# ---------- Layout ----------
left_col, right_col = st.columns([1, 1])

with left_col:
    st.subheader("👤 Customer Information")

    tenure = st.number_input("Tenure (months)", 0, 100, 12)

    monthly_charges = st.number_input(
        "Monthly Charges",
        0.0,
        500.0,
        70.0
    )

    total_charges = st.number_input(
        "Total Charges",
        0.0,
        10000.0,
        1000.0
    )

    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month", "One year", "Two year"]
    )

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

with right_col:
    st.subheader("📌 Business Context")

    st.markdown("""
    Customer churn means a customer stops using a company’s service.

    Predicting churn helps businesses:
    - reduce customer loss
    - improve retention campaigns
    - protect revenue
    - understand risky customer segments
    """)

    st.markdown("""
    **Important factors usually affecting churn:**
    - Month-to-month contracts
    - Low tenure
    - High monthly charges
    - Internet service type
    """)

st.divider()

# ---------- Prediction ----------
input_data = pd.DataFrame({
    "tenure": [tenure],
    "MonthlyCharges": [monthly_charges],
    "TotalCharges": [total_charges],
    "Contract": [contract],
    "InternetService": [internet_service]
})

input_encoded = pd.get_dummies(input_data)
input_encoded = input_encoded.reindex(columns=model_columns, fill_value=0)

if st.button("🔍 Predict Churn", use_container_width=True):

    probability = model.predict_proba(input_encoded)[0][1]
    prediction = 1 if probability > 0.3 else 0

    st.subheader("📈 Prediction Result")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Churn Probability", f"{probability:.2%}")

    with col2:
        st.metric("Threshold", "30%")

    with col3:
        if prediction == 1:
            st.metric("Risk Level", "High Risk")
        else:
            st.metric("Risk Level", "Low Risk")

    st.progress(probability)

    if probability >= 0.70:
        st.error("🚨 High Risk Customer — immediate retention action recommended.")
        st.markdown("""
        **Recommended Actions:**
        - Offer loyalty discount
        - Contact customer support team
        - Review pricing plan
        - Provide contract upgrade offer
        """)

    elif probability >= 0.30:
        st.warning("⚠️ Medium Risk Customer — monitor and engage proactively.")
        st.markdown("""
        **Recommended Actions:**
        - Send personalized offer
        - Monitor usage behaviour
        - Improve customer engagement
        """)

    else:
        st.success("✅ Low Risk Customer — customer is unlikely to churn.")
        st.markdown("""
        **Recommended Actions:**
        - Maintain current service quality
        - Continue normal engagement
        """)

st.divider()

# ---------- Footer ----------
st.markdown("""
### 📁 Project Summary

This application is part of the **Customer Churn Prediction & Analytics Platform**.

**Tools used:** Python, Pandas, Scikit-learn, Streamlit, Power BI  
**Model performance:** AUC = 0.85  
**Business focus:** Customer retention and churn risk identification
""")