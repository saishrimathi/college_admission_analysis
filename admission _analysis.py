import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load dataset
df = pd.read_csv("college_admission.csv")

# Display first 5 records
print(df.head())

# Display dataset information
print(df.info())

# Display number of rows and columns
print(df.shape)

# Display column names
print(df.columns)

# Display statistical summary
print(df.describe())
# Check total student records
print("Total Students:", len(df))

# Check available courses
print("Courses:")
print(df["Course"].unique())

# Count students in each course
print("Course-wise Applications:")
print(df["Course"].value_counts())

# Count admission status
print("Admission Status:")
print(df["Application_Status"].value_counts())
print("Missing Values:")
print(df.isnull().sum())
print("Duplicate Records:")
print(df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicates Removed")
print("Column Data Types:")
print(df.dtypes)
print("Column Data Types:")
print(df.dtypes)
print("Total Applications:", len(df))
admitted = df[df["Application_Status"] == "Approved"]

print("Total Admitted Students:", len(admitted))
rejected = df[df["Application_Status"] == "Rejected"]

print("Total Rejected Students:", len(rejected))
pending = df[df["Application_Status"] == "Pending"]

print("Pending Applications:", len(pending))
admission_percentage = (len(admitted) / len(df)) * 100

print("Admission Percentage:", round(admission_percentage, 2), "%")
print("Course-wise Applications:")

course_count = df["Course"].value_counts()

print(course_count)
popular_course = course_count.idxmax()

print("Most Popular Course:", popular_course)
least_course = course_count.idxmin()

print("Least Popular Course:", least_course)
print("Course-wise Admitted Students:")

admission_by_course = admitted["Course"].value_counts()

print(admission_by_course)
course_admission = df.groupby("Course").agg(
    Total_Applications=("Student_ID", "count"),
    Admitted_Students=("Application_Status",
                       lambda x: (x == "Approved").sum())
)

course_admission["Admission_Percentage"] = (
    course_admission["Admitted_Students"] /
    course_admission["Total_Applications"] * 100
)

print(course_admission)
print("Gender-wise Applications:")

gender_count = df["Gender"].value_counts()

print(gender_count)
print("Gender-wise Admitted Students:")

gender_admission = admitted["Gender"].value_counts()

print(gender_admission)
gender_analysis = df.groupby("Gender").agg(
    Total_Applications=("Student_ID", "count"),
    Admitted_Students=("Application_Status",
                       lambda x: (x == "Approved").sum())
)

gender_analysis["Admission_Percentage"] = (
    gender_analysis["Admitted_Students"] /
    gender_analysis["Total_Applications"] * 100
)

print(gender_analysis)
print("Year-wise Applications:")

year_count = df["Admission_Year"].value_counts().sort_index()

print(year_count)
print("Year-wise Admitted Students:")

year_admission = admitted.groupby("Admission_Year").size()

print(year_admission)
highest_year = year_count.idxmax()

print("Year with Highest Applications:", highest_year)
lowest_year = year_count.idxmin()

print("Year with Lowest Applications:", lowest_year)
average_marks = df["12th_Marks"].mean()

print("Average 12th Marks:", round(average_marks, 2))
highest_marks = df["12th_Marks"].max()
lowest_marks = df["12th_Marks"].min()

print("Highest 12th Marks:", highest_marks)
print("Lowest 12th Marks:", lowest_marks)
# Course-wise Applications Bar Chart

course_count = df["Course"].value_counts()

plt.figure(figsize=(10, 5))

sns.barplot(x=course_count.index, y=course_count.values)

plt.title("Course-wise Student Applications")
plt.xlabel("Courses")
plt.ylabel("Number of Students")

plt.xticks(rotation=20)

plt.show()
# Gender Distribution Pie Chart

gender_count = df["Gender"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    gender_count.values,
    labels=gender_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Gender Distribution of Students")

plt.show()
# Year-wise Admission Trend

year_count = df.groupby("Admission_Year").size()

plt.figure(figsize=(9, 5))

plt.plot(
    year_count.index,
    year_count.values,
    marker="o",
    linewidth=2
)

plt.title("Year-wise Student Applications")
plt.xlabel("Admission Year")
plt.ylabel("Number of Applications")

plt.xticks(year_count.index)

plt.grid(True)

plt.show()
# 12th Marks Distribution Histogram

plt.figure(figsize=(9, 5))

plt.hist(
    df["12th_Marks"],
    bins=10,
    edgecolor="black"
)

plt.title("Distribution of 12th Marks")
plt.xlabel("12th Marks")
plt.ylabel("Number of Students")

plt.show()
# Final Data Analysis Insights

print("\n========== FINAL PROJECT INSIGHTS ==========")

# Total applications
print("1. Total Applications:", len(df))

# Total admissions
print("2. Total Admitted Students:", len(admitted))

# Most popular course
print("3. Most Popular Course:", course_count.idxmax())

# Least popular course
print("4. Least Popular Course:", course_count.idxmin())

# Gender with highest applications
print("5. Gender-wise Applications:")
print(gender_count)

# Year with highest applications
print("6. Highest Application Year:", year_count.idxmax())

# Average student marks
print("7. Average 12th Marks:", round(df["12th_Marks"].mean(), 2))

print("============================================")
# Export Analysis Results to Excel

with pd.ExcelWriter("College_Admission_Analysis_Results.xlsx") as writer:

    df.to_excel(writer, sheet_name="Student_Data", index=False)

    course_admission.to_excel(writer, sheet_name="Course_Analysis")

    gender_analysis.to_excel(writer, sheet_name="Gender_Analysis")

    year_count.to_frame("Total_Applications").to_excel(
        writer, sheet_name="Year_Analysis"
    )

print("Excel Report Created Successfully!")