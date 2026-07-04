import streamlit as st
import pandas as pd
import joblib

model = joblib.load("employee_attrition_random_forest.pkl")

st.title("IBM HR Employee Attrition Prediction")

Age = st.number_input("Age", 18, 60, 30)
MonthlyIncome = st.number_input("Monthly Income", 1000, 50000, 10000)
DistanceFromHome = st.number_input("Distance From Home", 1, 50, 5)
TotalWorkingYears = st.number_input("Total Working Years", 0, 40, 5)
YearsAtCompany = st.number_input("Years At Company", 0, 40, 3)
OverTime = st.selectbox("OverTime",[0,1])

if st.button("Predict"):

    data = pd.DataFrame({
        'Age':[Age],
        'BusinessTravel':[0],
        'DailyRate':[800],
        'Department':[0],
        'DistanceFromHome':[DistanceFromHome],
        'Education':[3],
        'EducationField':[0],
        'EnvironmentSatisfaction':[3],
        'Gender':[1],
        'HourlyRate':[70],
        'JobInvolvement':[3],
        'JobLevel':[2],
        'JobRole':[0],
        'JobSatisfaction':[3],
        'MaritalStatus':[1],
        'MonthlyIncome':[MonthlyIncome],
        'MonthlyRate':[15000],
        'NumCompaniesWorked':[2],
        'OverTime':[OverTime],
        'PercentSalaryHike':[15],
        'PerformanceRating':[3],
        'RelationshipSatisfaction':[3],
        'StockOptionLevel':[1],
        'TotalWorkingYears':[TotalWorkingYears],
        'TrainingTimesLastYear':[2],
        'WorkLifeBalance':[3],
        'YearsAtCompany':[YearsAtCompany],
        'YearsInCurrentRole':[2],
        'YearsSinceLastPromotion':[1],
        'YearsWithCurrManager':[2]
    })

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Employee likely to leave")
    else:
        st.success("Employee likely to stay")