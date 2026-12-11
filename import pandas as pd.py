import pandas as pd
import random

random.seed(42)

courses = ["BCA", "BBA", "BSc Computer Science", "BCom", "BA English"]
genders = ["Male", "Female"]
cities = ["Coimbatore", "Pollachi", "Chennai", "Udumalpet", "Tiruppur"]
statuses = ["Approved", "Rejected", "Pending"]

data = []

for i in range(1, 501):
    marks = random.randint(40, 100)

    if marks >= 70:
        status = random.choices(
            ["Approved", "Rejected", "Pending"],
            weights=[75, 10, 15]
        )[0]
    else:
        status = random.choices(
            ["Approved", "Rejected", "Pending"],
            weights=[30, 50, 20]
        )[0]

    student = {
        "Student_ID": i,
        "Gender": random.choice(genders),
        "Age": random.randint(17, 23),
        "Course": random.choice(courses),
        "12th_Marks": marks,
        "Application_Status": status,
        "Admission_Year": random.choice([2022, 2023, 2024, 2025, 2026]),
        "Location": random.choice(cities)
    }

    data.append(student)

df = pd.DataFrame(data)

df.to_csv("college_admission.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("Total Records:", len(df))