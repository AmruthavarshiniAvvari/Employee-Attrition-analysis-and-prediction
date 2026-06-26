import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px

# Load model files
model = pickle.load(open("../models/employee_attrition_model.pkl", "rb"))
scaler = pickle.load(open("../models/scaler.pkl", "rb"))
feature_names = pickle.load(open("../models/feature_names.pkl", "rb"))

# Load dataset
df = pd.read_csv("../data/employeeAttrition.csv")

st.title("📊 Employee Attrition Dashboard")

# Sidebar
page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Visualizations", "Prediction"]
)

# Overview Page
if page == "Overview":

    st.header("🏠 Overview")

    st.write("Dataset Shape:", df.shape)

    st.dataframe(df.head())

# Visualizations Page
elif page == "Visualizations":

    st.header("📊 Visualizations")

    fig = px.pie(
        df,
        names="Attrition",
        title="Employee Attrition Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# Prediction Page
elif page == "Prediction":

    st.header("🤖 Employee Attrition Prediction")

    col1, col2 = st.columns(2)

    with col1:

        age = st.slider("Age", 18, 60, 30)

        monthly_income = st.number_input(
            "Monthly Income",
            min_value=1000,
            value=5000
        )

        distance_from_home = st.slider(
            "Distance From Home",
            1,
            30,
            5
        )

        total_working_years = st.slider(
            "Total Working Years",
            0,
            40,
            5
        )

        years_at_company = st.slider(
            "Years At Company",
            0,
            40,
            3
        )

        job_satisfaction = st.selectbox(
            "Job Satisfaction",
            [1, 2, 3, 4]
        )

        environment_satisfaction = st.selectbox(
            "Environment Satisfaction",
            [1, 2, 3, 4]
        )

    with col2:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        marital_status = st.selectbox(
            "Marital Status",
            ["Single", "Married", "Divorced"]
        )

        department = st.selectbox(
            "Department",
            [
                "Sales",
                "Research & Development",
                "Human Resources"
            ]
        )

        business_travel = st.selectbox(
            "Business Travel",
            [
                "Travel_Rarely",
                "Travel_Frequently",
                "Non-Travel"
            ]
        )

        overtime = st.selectbox(
            "OverTime",
            ["No", "Yes"]
        )

        work_life_balance = st.selectbox(
            "Work Life Balance",
            [1, 2, 3, 4]
        )

        job_involvement = st.selectbox(
            "Job Involvement",
            [1, 2, 3, 4]
        )

    st.markdown("---")

    st.subheader("Employee Summary")

    st.write(f"Age: {age}")
    st.write(f"Monthly Income: ₹{monthly_income}")
    st.write(f"Department: {department}")
    st.write(f"Business Travel: {business_travel}")
    st.write(f"OverTime: {overtime}")

    if st.button("Predict Attrition"):

    # Create all 49 features with default value 0
        input_data = dict.fromkeys(feature_names, 0)

        # Numerical Features
        input_data["Age"] = age
        input_data["DailyRate"] = 802.48
        input_data["DistanceFromHome"] = distance_from_home
        input_data["Education"] = 3
        input_data["EmployeeNumber"] = 1025
        input_data["EnvironmentSatisfaction"] = environment_satisfaction
        input_data["HourlyRate"] = 66
        input_data["JobInvolvement"] = job_involvement
        input_data["JobLevel"] = 2
        input_data["JobSatisfaction"] = job_satisfaction
        input_data["MonthlyIncome"] = monthly_income
        input_data["MonthlyRate"] = 14313
        input_data["NumCompaniesWorked"] = 3
        input_data["PercentSalaryHike"] = 15
        input_data["PerformanceRating"] = 3
        input_data["RelationshipSatisfaction"] = 3
        input_data["StockOptionLevel"] = 1
        input_data["TotalWorkingYears"] = total_working_years
        input_data["TrainingTimesLastYear"] = 3
        input_data["WorkLifeBalance"] = work_life_balance
        input_data["YearsAtCompany"] = years_at_company
        input_data["YearsInCurrentRole"] = 4
        input_data["YearsSinceLastPromotion"] = 2
        input_data["YearsWithCurrManager"] = 4

        # Gender
        if gender == "Male":
            input_data["Gender_Male"] = 1

        # Marital Status
        if marital_status == "Married":
            input_data["MaritalStatus_Married"] = 1
        elif marital_status == "Single":
            input_data["MaritalStatus_Single"] = 1

        # Overtime
        if overtime == "Yes":
            input_data["OverTime_Yes"] = 1

        # Department
        if department == "Research & Development":
            input_data["Department_Research & Development"] = 1
        elif department == "Sales":
            input_data["Department_Sales"] = 1

        # Business Travel
        if business_travel == "Travel_Frequently":
            input_data["BusinessTravel_Travel_Frequently"] = 1
        elif business_travel == "Travel_Rarely":
            input_data["BusinessTravel_Travel_Rarely"] = 1

        # Age Groups
        if 26 <= age <= 35:
            input_data["AgeGroup_26-35"] = 1
        elif 36 <= age <= 45:
            input_data["AgeGroup_36-45"] = 1
        elif 46 <= age <= 55:
            input_data["AgeGroup_46-55"] = 1
        elif age >= 56:
            input_data["AgeGroup_56-65"] = 1

        # Convert to DataFrame
        input_df = pd.DataFrame([input_data])

        # Scale
        scaled_input = scaler.transform(input_df)

        # Predict
        prediction = model.predict(scaled_input)[0]

        # Probability
        probability = model.predict_proba(scaled_input)[0]

        retention_prob = probability[0] * 100
        attrition_prob = probability[1] * 100

        st.markdown("---")

        st.subheader("Prediction Result")

        if prediction == 1:

            st.error("🔴 Employee is Likely to Leave")

        else:

            st.success("🟢 Employee is Likely to Stay")

        # Metrics
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Retention %",
            f"{retention_prob:.2f}%"
        )

        col2.metric(
            "Attrition %",
            f"{attrition_prob:.2f}%"
        )

        # Risk Level
        if attrition_prob < 30:
            risk = "LOW 🟢"
        elif attrition_prob < 60:
            risk = "MEDIUM 🟡"
        else:
            risk = "HIGH 🔴"

        col3.metric(
            "Risk Level",
            risk
        )

        st.progress(attrition_prob / 100)

        st.subheader("Employee Profile Summary")

        st.write(f"Age: {age}")
        st.write(f"Department: {department}")
        st.write(f"Monthly Income: ₹{monthly_income}")
        st.write(f"OverTime: {overtime}")
        st.write(f"Work-Life Balance: {work_life_balance}")
        st.write(f"Job Satisfaction: {job_satisfaction}")

        st.subheader("Possible Risk Factors")

        if overtime == "Yes":
            st.write("⚠️ Employee works overtime")

        if work_life_balance <= 2:
            st.write("⚠️ Low work-life balance")

        if job_satisfaction <= 2:
            st.write("⚠️ Low job satisfaction")

        if monthly_income < 4000:
            st.write("⚠️ Lower monthly income")

     