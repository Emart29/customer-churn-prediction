import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide"
)

# Load the model, scaler, and feature names
@st.cache_resource
def load_model():
    with open('models/churn_model.pkl', 'rb') as file:
        model = pickle.load(file)
    with open('models/scaler.pkl', 'rb') as file:
        scaler = pickle.load(file)
    with open('models/feature_names.pkl', 'rb') as file:
        features = pickle.load(file)
    return model, scaler, features

model, scaler, feature_names = load_model()

# Title and description
st.title("🎯 Customer Churn Prediction System")
st.markdown("""
This app predicts whether a telecom customer is likely to churn (leave the service).
Enter customer information below to get a prediction.
""")

# Create two columns for input
col1, col2 = st.columns(2)

with col1:
    st.subheader("📋 Customer Demographics")
    
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior_citizen = st.selectbox("Senior Citizen", ["No", "Yes"])
    partner = st.selectbox("Has Partner?", ["No", "Yes"])
    dependents = st.selectbox("Has Dependents?", ["No", "Yes"])
    
    st.subheader("📱 Service Information")
    
    phone_service = st.selectbox("Phone Service", ["No", "Yes"])
    multiple_lines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
    internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    
    online_security = st.selectbox("Online Security", ["No", "Yes", "No internet service"])
    online_backup = st.selectbox("Online Backup", ["No", "Yes", "No internet service"])
    device_protection = st.selectbox("Device Protection", ["No", "Yes", "No internet service"])

with col2:
    st.subheader("💼 Account Information")
    
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
    paperless_billing = st.selectbox("Paperless Billing", ["No", "Yes"])
    payment_method = st.selectbox("Payment Method", 
                                   ["Electronic check", "Mailed check", 
                                    "Bank transfer (automatic)", "Credit card (automatic)"])
    
    monthly_charges = st.number_input("Monthly Charges ($)", 0.0, 200.0, 70.0)
    total_charges = st.number_input("Total Charges ($)", 0.0, 10000.0, 1000.0)
    
    st.subheader("📺 Additional Services")
    
    tech_support = st.selectbox("Tech Support", ["No", "Yes", "No internet service"])
    streaming_tv = st.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
    streaming_movies = st.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])

# Predict button
if st.button("🔮 Predict Churn", type="primary"):
    
    # Create input dictionary
    input_dict = {
        'SeniorCitizen': 1 if senior_citizen == "Yes" else 0,
        'Partner': 1 if partner == "Yes" else 0,
        'Dependents': 1 if dependents == "Yes" else 0,
        'tenure': tenure,
        'PhoneService': 1 if phone_service == "Yes" else 0,
        'MultipleLines': 1 if multiple_lines == "Yes" else 0,
        'OnlineSecurity': 1 if online_security == "Yes" else 0,
        'OnlineBackup': 1 if online_backup == "Yes" else 0,
        'DeviceProtection': 1 if device_protection == "Yes" else 0,
        'TechSupport': 1 if tech_support == "Yes" else 0,
        'StreamingTV': 1 if streaming_tv == "Yes" else 0,
        'StreamingMovies': 1 if streaming_movies == "Yes" else 0,
        'PaperlessBilling': 1 if paperless_billing == "Yes" else 0,
        'MonthlyCharges': monthly_charges,
        'TotalCharges': total_charges,
        'gender_Male': 1 if gender == "Male" else 0,
        'InternetService_Fiber optic': 1 if internet_service == "Fiber optic" else 0,
        'InternetService_No': 1 if internet_service == "No" else 0,
        'Contract_One year': 1 if contract == "One year" else 0,
        'Contract_Two year': 1 if contract == "Two year" else 0,
        'PaymentMethod_Credit card (automatic)': 1 if payment_method == "Credit card (automatic)" else 0,
        'PaymentMethod_Electronic check': 1 if payment_method == "Electronic check" else 0,
        'PaymentMethod_Mailed check': 1 if payment_method == "Mailed check" else 0,
    }
    
    # Create DataFrame with correct feature order
    input_df = pd.DataFrame([input_dict])
    input_df = input_df[feature_names]  # Ensure correct order
    
    # Scale and predict
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0]
    
    # Display results
    st.markdown("---")
    st.subheader("📊 Prediction Results")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if prediction == 1:
            st.error("⚠️ HIGH RISK")
            st.markdown("**Customer is likely to CHURN**")
        else:
            st.success("✅ LOW RISK")
            st.markdown("**Customer is likely to STAY**")
    
    with col2:
        churn_prob = probability[1] * 100
        st.metric("Churn Probability", f"{churn_prob:.1f}%")
    
    with col3:
        stay_prob = probability[0] * 100
        st.metric("Retention Probability", f"{stay_prob:.1f}%")
    
    # Probability gauge chart
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = churn_prob,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Churn Risk Level"},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkred"},
            'steps': [
                {'range': [0, 30], 'color': "lightgreen"},
                {'range': [30, 60], 'color': "yellow"},
                {'range': [60, 100], 'color': "salmon"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 50
            }
        }
    ))
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Recommendations
    st.subheader("💡 Recommendations")
    
    if prediction == 1:
        st.warning("""
        **Action Items to Retain This Customer:**
        - Offer a contract upgrade (longer contracts reduce churn)
        - Provide loyalty discounts or special offers
        - Check service quality, especially if on Fiber optic
        - Assign dedicated customer success manager
        - Consider payment method optimization
        """)
    else:
        st.info("""
        **Customer Retention Tips:**
        - Continue excellent service
        - Consider upselling additional services
        - Maintain regular engagement
        - Monitor satisfaction levels
        """)

# Sidebar with info
st.sidebar.title("📈 Model Information")
st.sidebar.info("""
**Model Performance:**
- Accuracy: 80.4%
- ROC-AUC: 0.84
- Trained on 7,032 customers

**Key Churn Indicators:**
1. Contract Type (Month-to-month = high risk)
2. Tenure (New customers = high risk)
3. Internet Service Type
4. Monthly Charges
""")

st.sidebar.markdown("---")
st.sidebar.markdown("Built by Emmanuel Nwanguma")
st.sidebar.markdown("Data Science Portfolio Project")