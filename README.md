# Customer Churn Prediction Web App

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-red.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)

A machine learning web application that predicts customer churn for telecom companies with 80.4% accuracy.

## 🎯 Project Overview

This project analyzes customer behavior patterns to predict which customers are likely to churn (cancel their service). The model helps businesses take proactive retention measures.

## 📊 Key Features

- **Interactive Web Interface**: User-friendly Streamlit dashboard
- **Real-time Predictions**: Instant churn risk assessment
- **Visual Analytics**: Probability gauges and risk indicators
- **Business Recommendations**: Actionable insights for customer retention
- **High Accuracy**: 80.4% prediction accuracy with 0.84 ROC-AUC score

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas & NumPy**: Data manipulation
- **Scikit-learn**: Machine learning models
- **Streamlit**: Web application framework
- **Plotly**: Interactive visualizations
- **Jupyter Notebook**: Exploratory data analysis

## 📁 Project Structure

```text
customer-churn-prediction/
│
├── data/
│   └── TelcoCustomerChurn.csv
│
├── notebooks/
│   └── 01_eda_and_modeling.ipynb
│
├── models/
│   ├── churn_model.pkl
│   ├── scaler.pkl
│   └── feature_names.pkl
│
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository

```bash
git clone https://github.com/Emart29/customer-churn-prediction.git
cd customer-churn-prediction
```

1. Install dependencies

```bash
pip install -r requirements.txt
```

1. Run the application

```bash
streamlit run app.py
```

1. Open your browser and navigate to `http://localhost:8501`

## 📈 Model Performance

| Metric | Score |
| -------- | ------- |
| Accuracy | 80.4% |
| ROC-AUC | 0.84 |
| Precision (Churn) | 65% |
| Recall (Churn) | 57% |

## 🔍 Key Insights

1. **Contract Type**: Month-to-month contracts have 42.7% churn rate vs 2.8% for two-year contracts
2. **Tenure**: New customers (0-6 months) are at highest risk
3. **Internet Service**: Fiber optic customers show 41.9% churn rate
4. **Payment Method**: Electronic check users churn more frequently

## 💡 Business Impact

- Identifies high-risk customers for targeted retention campaigns
- Reduces customer acquisition costs by improving retention
- Provides data-driven insights for service improvements
- Enables proactive customer success interventions

## 📊 Dataset

- **Source**: Telco Customer Churn Dataset
- **Size**: 7,043 customers
- **Features**: 20 customer attributes including demographics, services, and account information

## 🎓 Learning Outcomes

- End-to-end ML project development
- Data preprocessing and feature engineering
- Model selection and evaluation
- Web application deployment
- Business insight generation from data

## 🔮 Future Improvements

- [ ] Add more advanced models (XGBoost, Neural Networks)
- [ ] Implement customer segmentation analysis
- [ ] Add batch prediction functionality
- [ ] Create API endpoint for integration
- [ ] Add model retraining pipeline

## 👤 Author

### Emmanuel Nwanguma

- LinkedIn: [Nwanguma Emmanuel](https://www.linkedin.com/in/nwangumaemmanuel)
- GitHub: [Emart29](https://github.com/Emart29)

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Dataset from Kaggle Telco Customer Churn
- Inspired by real-world business challenges in customer retention
