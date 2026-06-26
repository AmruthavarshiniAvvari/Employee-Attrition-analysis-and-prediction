# 📊 Employee Attrition Prediction System

An end-to-end **Employee Attrition Prediction System** built using **Machine Learning** and **Streamlit**. This project analyzes employee data, identifies key factors influencing employee attrition, and predicts whether an employee is likely to leave the company.

The application also includes interactive visualizations, employee analytics, and a prediction interface to support HR professionals in making data-driven decisions.

---


## 📌 Features

- 📊 Interactive Employee Attrition Dashboard
- 📈 Exploratory Data Analysis (EDA)
- 📉 Interactive Visualizations using Plotly
- 🤖 Employee Attrition Prediction using Logistic Regression
- 📋 Employee Profile Summary
- 📊 Attrition & Retention Probability
- 🚦 Employee Risk Level Indicator
- ⚡ User-Friendly Streamlit Interface

---

## 📂 Project Structure

```text
Employee-Attrition-Prediction/
│
├── app/
│   └── app.py
│
├── data/
│   └── employeeAttrition.csv
│
├── models/
│   ├── employee_attrition_model.pkl
│   ├── scaler.pkl
│   └── feature_names.pkl
│
├── notebook/
│   └── Employee_Attrition_Analysis.ipynb
│
└── README.md
```

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Pickle
- Matplotlib
- Seaborn

---

## 📊 Dataset

This project uses the **IBM HR Analytics Employee Attrition Dataset**.

### Dataset Information

- Total Employees: **1470**
- Original Features: **35**
- Features After Encoding: **49**
- Target Variable: **Attrition**

---

## 📈 Exploratory Data Analysis

The following analyses were performed:

- Employee Attrition Distribution
- Gender-wise Attrition Analysis
- Department-wise Attrition
- Overtime vs Attrition
- Age Distribution
- Monthly Income Distribution
- Job Satisfaction Analysis
- Work-Life Balance Analysis
- Correlation Heatmap

---

## 🤖 Machine Learning Models

The following machine learning models were trained and evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

After comparing model performance, **Logistic Regression** was selected as the final model due to its strong performance and interpretability.

---

## 📊 Model Performance

### Logistic Regression

| Metric | Score |
|---------|-------|
| Accuracy | **89%** |
| Precision | **64%** |
| Recall | **46%** |
| F1 Score | **54%** |

---

## 🖥 Streamlit Application

The Streamlit application includes three main sections:

### 🏠 Overview

- Dataset Summary
- Employee Statistics
- Sample Dataset Preview

### 📊 Visualizations

Interactive charts including:

- Attrition Distribution
- Department-wise Attrition
- Gender-wise Attrition
- Overtime Analysis
- Age Distribution
- Job Satisfaction
- Work-Life Balance
- Monthly Income Distribution

### 🤖 Prediction

The prediction module allows users to enter employee details and predict:

- Employee Likely to Stay
- Employee Likely to Leave
- Attrition Probability
- Retention Probability
- Employee Risk Level

---

## 📷 Application Screenshots

Add screenshots here after completing your Streamlit application.

Example:

```
Home Dashboard

Visualizations

Prediction Page
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Employee-Attrition-Prediction.git
```

Navigate to the project folder:

```bash
cd Employee-Attrition-Prediction
```

Install dependencies:

Install all required dependencies

Run the Streamlit application:

```bash
streamlit run app/app.py
```

---

## 📌 Future Enhancements

- SHAP Explainability
- Feature Importance Visualization
- Employee Risk Dashboard
- Model Comparison Dashboard
- Advanced HR Analytics
- Streamlit Cloud Deployment
- Employee Recommendation System

---

## 📚 Key Skills Demonstrated

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Data Visualization
- Machine Learning
- Logistic Regression
- Model Evaluation
- Streamlit Application Development
- HR Analytics
- Predictive Analytics

---

## 👩‍💻 Author

**Amrutha varshini Avvari**

Aspiring Data Scientist passionate about Machine Learning, Data Analytics, and building real-world AI applications.

---

## ⭐ If you found this project helpful, don't forget to star the repository!
