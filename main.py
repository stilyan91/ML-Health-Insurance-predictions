import streamlit as st

from prediction_helper import predict, preprocess_input

st.set_page_config(page_title="Health Insurance Premium")
st.title("Health Insurance Premium")
st.write("Enter your details to estimate your annual premium.")

with st.form("insurance_details"):
    personal, health = st.columns(2)

    with personal:
        st.subheader("Personal details")
        age = st.number_input("Age", min_value=18, max_value=100, step=1)
        number_of_dependants = st.number_input(
            "Number of dependants", min_value=0, step=1, value=None
        )
        gender = st.selectbox("Gender", ["Male", "Female"], index=None)
        region = st.selectbox(
            "Region", ["Northwest", "Southeast", "Northeast", "Southwest"], index=None
        )
        marital_status = st.selectbox(
            "Marital status", ["Unmarried", "Married"], index=None
        )
        employment_status = st.selectbox(
            "Employment status", ["Salaried", "Self-Employed", "Freelancer"], index=None
        )
        income_level = st.selectbox(
            "Income level", ["<10L", "10L - 25L", "> 40L", "25L - 40L"], index=None
        )
        income_lakhs = st.number_input(
            "Income in lakhs", min_value=0.0, step=0.01, value=None
        )

    with health:
        st.subheader("Health and coverage")
        bmi_category = st.selectbox(
            "BMI category", ["Normal", "Obesity", "Overweight", "Underweight"], index=None
        )
        smoking_status = st.selectbox(
            "Smoking status",
            ["No Smoking", "Regular", "Occasional", "Does Not Smoke", "Not Smoking", "Smoking=0"],
            index=None,
        )
        medical_history = st.selectbox(
            "Medical history",
            [
                "Diabetes",
                "High blood pressure",
                "No Disease",
                "Diabetes & High blood pressure",
                "Thyroid",
                "Heart disease",
                "High blood pressure & Heart disease",
                "Diabetes & Thyroid",
                "Diabetes & Heart disease",
            ],
            index=None,
        )
        genetical_risk = st.number_input(
            "Genetic risk score", min_value=0, max_value=5, step=1, value=None
        )
        insurance_plan = st.selectbox(
            "Insurance plan", ["Bronze", "Silver", "Gold"], index=None
        )

    submitted = st.form_submit_button("Predict", type="primary")

if submitted:
    inputs = {
        "age": age,
        "number_of_dependants": number_of_dependants,
        "gender": gender,
        "region": region,
        "marital_status": marital_status,
        "bmi_category": bmi_category,
        "smoking_status": smoking_status,
        "employment_status": employment_status,
        "income_level": income_level,
        "income_lakhs": income_lakhs,
        "medical_history": medical_history,
        "genetical_risk": genetical_risk,
        "insurance_plan": insurance_plan,
    }

    if any(value is None for value in inputs.values()):
        st.warning("Complete every field before running the prediction.")
    else:
        premium = predict(inputs)
        st.metric("Estimated annual premium", f"{premium:,}")

