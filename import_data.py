import os
import django
import pandas as pd

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "healthcare.settings")
django.setup()

from core.models import HealthcareRecord

df = pd.read_csv("healthcare_dataset.csv")

# Convert dates properly
df['Date of Admission'] = pd.to_datetime(df['Date of Admission']).dt.date
df['Discharge Date'] = pd.to_datetime(df['Discharge Date']).dt.date

for _, row in df.iterrows():
    HealthcareRecord.objects.create(
        name=row['Name'],
        age=row['Age'],
        gender=row['Gender'],
        blood_type=row['Blood Type'],
        medical_condition=row['Medical Condition'],
        admission_date=row['Date of Admission'],
        doctor=row['Doctor'],
        hospital=row['Hospital'],
        insurance_provider=row['Insurance Provider'],
        billing_amount=row['Billing Amount'],
        room_number=row['Room Number'],
        admission_type=row['Admission Type'],
        discharge_date=row['Discharge Date'],
        medication=row['Medication'],
        test_results=row['Test Results']
    )

print("✅ Data Imported Successfully!")
