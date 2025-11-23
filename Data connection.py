import pandas as pd
import mysql.connector
from mysql.connector import Error

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ramya2003$",
        database="hospital_analysis"
    )
    if conn.is_connected():
        print("Connected to MySQL database")

    cursor = conn.cursor()
    patients = pd.read_csv("patients_cleaned.csv")
    doctors = pd.read_csv("doctors_cleaned.csv")
    appointments = pd.read_csv("appointments_cleaned.csv")
    sql_pat = """
    INSERT INTO patients (patient_id, name, age, gender, address)
    VALUES (%s, %s, %s, %s, %s)
    """
    data_pat = [
        (
            int(row.patient_id),
            row.patient_name,
            row.patient_age,
            row.patient_gender,
            row.patient_address
        )
        for _, row in patients.iterrows()
    ]
    cursor.executemany(sql_pat, data_pat)
    sql_doc = """
    INSERT INTO doctors (doctor_id, name, department, experience_years)
    VALUES (%s, %s, %s, %s)
    """
    data_doc = [
        (
            int(row.doctor_id),
            row.doctor_name,
            row.doctor_department,
            int(row.experience_years)
        )
        for _, row in doctors.iterrows()
    ]
    cursor.executemany(sql_doc, data_doc)
    sql_app = """
    INSERT INTO appointments (appointment_id, patient_id, doctor_id, date, diagnosis, bill_amount)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    data_app = [
        (
            int(row.appointment_id),
            int(row.patient_id),
            int(row.doctor_id),
            row.appointment_date,
            row.diagnosis,
            float(row.bill_amount)
        )
        for _, row in appointments.iterrows()
    ]
    cursor.executemany(sql_app, data_app)
    conn.commit()
    print(" Data inserted successfully")

except Error as e:
    print("Error while connecting or inserting into MySQL:", e)

finally:
    if conn.is_connected():
        cursor.close()
        conn.close()
       
