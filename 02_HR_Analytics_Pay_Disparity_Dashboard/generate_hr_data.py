"""Generate a realistic HR dataset (multi-role, multi-dept, multi-location)
for the Pay & Experience Disparity Power BI dashboard project."""
import numpy as np
import pandas as pd

np.random.seed(11)
N = 420

departments = ["Engineering", "Sales", "Marketing", "Operations", "Finance", "HR", "Customer Support"]
roles_by_dept = {
    "Engineering": ["Software Engineer", "Senior Engineer", "Engineering Manager", "QA Engineer"],
    "Sales": ["Sales Executive", "Account Manager", "Sales Manager"],
    "Marketing": ["Marketing Executive", "Brand Manager", "Content Specialist"],
    "Operations": ["Ops Analyst", "Ops Manager", "Supply Chain Executive"],
    "Finance": ["Finance Analyst", "Accountant", "Finance Manager"],
    "HR": ["HR Executive", "HR Business Partner", "Talent Acquisition Specialist"],
    "Customer Support": ["Support Executive", "Support Team Lead"],
}
locations = ["Hyderabad", "Bengaluru", "Pune", "Chennai", "Delhi NCR"]
genders = ["Male", "Female", "Non-Binary"]
gender_p = [0.58, 0.40, 0.02]

# base pay bands (annual INR, in lakhs) & base experience assumptions per role level
role_base_pay = {
    "Software Engineer": 8.5, "Senior Engineer": 16, "Engineering Manager": 28, "QA Engineer": 7.5,
    "Sales Executive": 5.5, "Account Manager": 9, "Sales Manager": 16,
    "Marketing Executive": 6, "Brand Manager": 12, "Content Specialist": 5.5,
    "Ops Analyst": 6.5, "Ops Manager": 14, "Supply Chain Executive": 7,
    "Finance Analyst": 7, "Accountant": 5.5, "Finance Manager": 15,
    "HR Executive": 5.5, "HR Business Partner": 11, "Talent Acquisition Specialist": 6.5,
    "Support Executive": 4.2, "Support Team Lead": 7.5,
}

rows = []
for i in range(1, N + 1):
    dept = np.random.choice(departments)
    role = np.random.choice(roles_by_dept[dept])
    gender = np.random.choice(genders, p=gender_p)
    experience = round(np.random.gamma(shape=2.2, scale=2.3), 1)  # years, right-skewed
    experience = min(experience, 22)
    location = np.random.choice(locations)

    base = role_base_pay[role]
    exp_premium = 1 + (experience * 0.028)  # pay grows with experience
    location_factor = {"Hyderabad": 1.0, "Bengaluru": 1.12, "Pune": 0.97,
                        "Chennai": 0.95, "Delhi NCR": 1.08}[location]
    noise = np.random.normal(1, 0.08)

    # Synthetic but realistic gender pay gap for the "disparity" analysis (unexplained + explained mix)
    gender_gap_factor = 1.0
    if gender == "Female":
        gender_gap_factor = np.random.normal(0.93, 0.05)  # ~7% average gap, mirrors widely reported industry gaps
    elif gender == "Non-Binary":
        gender_gap_factor = np.random.normal(0.95, 0.05)

    annual_ctc_lakhs = round(base * exp_premium * location_factor * noise * gender_gap_factor, 2)
    annual_ctc_lakhs = max(annual_ctc_lakhs, 2.5)

    performance_rating = np.random.choice([1, 2, 3, 4, 5], p=[0.03, 0.12, 0.45, 0.30, 0.10])
    tenure_years = round(min(experience, np.random.uniform(0.3, experience if experience > 0.5 else 0.5)), 1)
    promotions = int(np.random.poisson(lam=max(tenure_years / 3, 0.1)))
    attrition_risk = np.random.choice(["Low", "Medium", "High"], p=[0.55, 0.32, 0.13])

    rows.append({
        "Employee_ID": f"EMP{i:04d}", "Department": dept, "Role": role, "Gender": gender,
        "Location": location, "Experience_Years": experience, "Tenure_Years": tenure_years,
        "Annual_CTC_Lakhs": annual_ctc_lakhs, "Performance_Rating": performance_rating,
        "Promotions_Count": promotions, "Attrition_Risk": attrition_risk,
    })

hr_df = pd.DataFrame(rows)
hr_df.to_csv("/home/claude/proj2/data/hr_employee_data.csv", index=False)
print(hr_df.shape)
print(hr_df.groupby("Gender")["Annual_CTC_Lakhs"].mean())
