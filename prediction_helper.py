import pandas as pd 
from joblib import load 

model_rest = load("artifacts/model_rest.joblib")
model_young = load('artifacts/model.joblib')

scaler_rest = load('artifacts/scaler_rest.joblib')
scaler_young = load('artifacts/scaler_with_cols.joblib')

YOUNG_AGE_LIMIT = 25


def handle_scaling(age, df):
    scaler_object = scaler_young if age <= YOUNG_AGE_LIMIT else scaler_rest
    cols_to_scale = scaler_object["cols_to_scale"]
    scaler = scaler_object["scaler"]
    df[cols_to_scale] = scaler.transform(df[cols_to_scale])
    return df


def preprocess_input(input_dict):
    expected_columns = [
        'age',
        'number_of_dependants',
        'income_level',
        'income_lakhs',
        'insurance_plan',
        'genetical_risk',
        'normalized_risk_score',
        'gender_Male',
        'region_Northwest',
        'region_Southeast',
        'region_Southwest',
        'marital_status_Unmarried',
        'bmi_category_Obesity',
        'bmi_category_Overweight',
        'bmi_category_Underweight',
        'smoking_status_Occasional',
        'smoking_status_Regular',
        'employment_status_Salaried',
        'employment_status_Self-Employed'
 ]
    
    one_hot_fields = (
        "region",
        "marital_status",
        "bmi_category",
        "smoking_status",
        "employment_status",
    )
    selected_columns = {f"{field}_{input_dict[field]}" for field in one_hot_fields}
    one_hot_prefixes = tuple(f"{field}_" for field in one_hot_fields)

    insurance_plan_encoding = {"Bronze": 1, "Silver": 2, "Gold": 3}
    income_level_encoding = {"<10L": 1, "10L - 25L": 2, "> 40L": 3, "25L - 40L": 4}
    medical_risk_scores = {
        "diabetes": 6,
        "high blood pressure": 6,
        "heart disease": 8,
        "thyroid": 5,
        "no disease": 0,
    }
    diseases = input_dict["medical_history"].lower().split(" & ")
    total_risk_score = sum(medical_risk_scores[disease] for disease in diseases)

    row = {
        **input_dict,
        "gender_Male": {"Male": 1, "Female": 0}[input_dict["gender"]],
        "income_level": income_level_encoding[input_dict["income_level"]],
        "insurance_plan": insurance_plan_encoding[input_dict["insurance_plan"]],
        # Training normalized medical risk scores over the range 0 to 14.
        "normalized_risk_score": total_risk_score / 14,
    }
    for column in expected_columns:
        if column.startswith(one_hot_prefixes):
            row[column] = int(column in selected_columns)

    return pd.DataFrame([row], columns=expected_columns)


def predict(input_dict):
    age = input_dict["age"]
    input_df = handle_scaling(age, preprocess_input(input_dict))
    model = model_young if age <= YOUNG_AGE_LIMIT else model_rest
    return int(model.predict(input_df)[0])
