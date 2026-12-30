import csv
import random
from datetime import date, timedelta

random.seed(42)  # same "random" data every time you run it

DEPARTMENTS = ["Cardiology", "Family Medicine", "Orthopedics", "Pediatrics"]
AVG_WAIT = {"Cardiology": 35, "Family Medicine": 25, "Orthopedics": 40, "Pediatrics": 20}

rows = []
patient_number = 1001
start = date(2026, 11, 1)

for day in range(30):                      # every day in November
    visit_date = start + timedelta(days=day)
    if visit_date.weekday() >= 5:          # skip Saturday and Sunday
        continue
    for dept in DEPARTMENTS:
        for _ in range(random.randint(8, 15)):   # 8 to 15 patients per department per day
            wait = max(5, round(random.gauss(AVG_WAIT[dept], 10)))
            exam = random.randint(10, 30)
            # longer waits lead to lower satisfaction, with some randomness
            satisfaction = max(0, min(100, round(100 - wait * 0.8 + random.gauss(0, 8))))
            rows.append([f"EP{patient_number}", visit_date.isoformat(), dept, wait, exam, satisfaction])
            patient_number += 1

with open("epic_clinic_data_month.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Patient_ID", "Visit_Date", "Department", "Wait_Time_mins", "Exam_Time_mins", "Satisfaction_Score"])
    writer.writerows(rows)

print(f"Created {len(rows)} visits")