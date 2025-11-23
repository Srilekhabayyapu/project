import pandas as pd
import numpy as np
from sqlalchemy import create_engine
engine = create_engine("mysql+pymysql://root:Ramya2003%24@localhost:3306/hospital_analysis")
df_full = pd.read_sql(
    """
    SELECT
      a.appointment_id,
      a.date AS appointment_date,
      p.patient_id,
      p.name AS patient_name,
      p.age AS patient_age,
      p.gender AS patient_gender,
      p.address AS patient_address,
      d.doctor_id,
      d.name AS doctor_name,
      d.department AS doctor_department,
      d.experience_years,
      a.diagnosis,
      a.bill_amount
    FROM appointments a
    LEFT JOIN patients p ON a.patient_id = p.patient_id
    LEFT JOIN doctors d ON a.doctor_id = d.doctor_id
    """,
    con=engine
)
df = df_full.copy()
str_cols = ["patient_name", "patient_gender", "patient_address", "doctor_name", "doctor_department", "diagnosis"]
for col in str_cols:
    df[col] = df[col].astype(str).str.strip()

df["patient_name"] = df["patient_name"].str.title()
df["doctor_name"] = df["doctor_name"].str.title()
df["doctor_department"] = df["doctor_department"].str.title()
df["diagnosis"] = df["diagnosis"].str.capitalize()

print("Before dropping duplicates:", df.shape)
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["appointment_id"], keep="first")
print("After dropping duplicates:", df.shape)
df["diagnosis"] = df["diagnosis"].replace({"None": np.nan, "nan": np.nan})
df["diagnosis"] = df["diagnosis"].fillna("Unknown")
df["doctor_department"] = df["doctor_department"].fillna("Unknown")
df["patient_age"] = pd.to_numeric(df["patient_age"], errors="coerce")
median_age = df["patient_age"].median()
df["patient_age"] = df["patient_age"].fillna(median_age)
df["experience_years"] = pd.to_numeric(df["experience_years"], errors="coerce")
median_exp = df["experience_years"].median()
df["experience_years"] = df["experience_years"].fillna(median_exp)
df["patient_gender"] = df["patient_gender"].str.lower().replace({
    "m": "male",
    "male": "male",
    "f": "female",
    "female": "female",
})
df["appointment_date"] = pd.to_datetime(df["appointment_date"], errors="coerce")
df["bill_amount"] = (
    df["bill_amount"]
    .astype(str)
    .str.replace(r"[\$,]", "", regex=True)
)
df["bill_amount"] = pd.to_numeric(df["bill_amount"], errors="coerce")
df.loc[df["bill_amount"] < 0, "bill_amount"] = np.nan
median_bill = df["bill_amount"].median()
df["bill_amount"] = df["bill_amount"].fillna(median_bill)
df = df.reset_index(drop=True)
df_clean = df[[
    "appointment_id",
    "appointment_date",
    "patient_id",
    "patient_name",
    "patient_age",
    "patient_gender",
    "patient_address",
    "doctor_id",
    "doctor_name",
    "doctor_department",
    "experience_years",
    "diagnosis",
    "bill_amount"
]]

print("Cleaned DataFrame:")
print(df_clean.head())
print("\nDtypes after cleaning:")
print(df_clean.dtypes)
df_patients_clean = df_clean[[
    "patient_id", "patient_name", "patient_age", "patient_gender", "patient_address"
]].drop_duplicates(subset=["patient_id"])
df_doctors_clean = df_clean[[
    "doctor_id", "doctor_name", "doctor_department", "experience_years"
]].drop_duplicates(subset=["doctor_id"])
df_appointments_clean = df_clean[[
    "appointment_id", "appointment_date", "patient_id", "doctor_id", "diagnosis", "bill_amount"
]]
df_patients_clean.to_csv("patients_cleaned.csv", index=False)
df_doctors_clean.to_csv("doctors_cleaned.csv", index=False)
df_appointments_clean.to_csv("appointments_cleaned.csv", index=False)


print("\n✅ Patients Cleaned Table:")
print(df_patients_clean.to_string(index=False))

print("\n✅ Doctors Cleaned Table:")
print(df_doctors_clean.to_string(index=False))

print("\n✅ Appointments Cleaned Table:")
print(df_appointments_clean.to_string(index=False))
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)








