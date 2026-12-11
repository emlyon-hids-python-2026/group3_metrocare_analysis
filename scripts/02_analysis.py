import pandas as pd

# Load the consolidated hospital data.
df_hospital = pd.read_excel("data/hospital_consolidated.xlsx")

# Technical question 1: How many rows and columns are in each dataset?
df_part1 = pd.read_csv("data/HospitalER-Part1.csv", sep=";")
df_part2 = pd.read_csv("data/HospitalER-Part2.csv", sep=";")
df_mapping = pd.read_excel("data/Mapping_Table_Hospital.xlsx")

df_dimensions = pd.DataFrame([
    ["Hospital ER Part 1", *df_part1.shape],
    ["Hospital ER Part 2", *df_part2.shape],
    ["Gender mapping", *df_mapping.shape],
    ["Consolidated dataset", *df_hospital.shape],
], columns=["File", "Number of rows", "Number of columns"])
print(df_dimensions)

# Technical question 2: What are the column names in the final dataset?
df_columns = pd.DataFrame(df_hospital.columns, columns=["Field"])
print(df_columns)

# Technical question 3: What are the first five rows?
first_rows = df_hospital.head(5)
print(first_rows)

# Technical question 4: What are the last five rows?
last_rows = df_hospital.tail(5)
print(last_rows)

# Technical question 5: What are the general statistics for the dataset?
statistics = df_hospital.describe(include="all")
print(statistics)

# Business question 1: How many visits were there at the hospital?
total_visits = df_hospital.shape[0]
print("Total visits:", total_visits)

# Business question 2: How many visits were there for each gender?
visits_by_gender = df_hospital["patient_gender"].value_counts()
print(visits_by_gender)

# Business question 3: Which three departments received the most referrals?
top_departments = df_hospital["department_referral"].value_counts().head(3)
print(top_departments)

# Business question 4: What is the average patient satisfaction?
average_satisfaction = df_hospital["patient_sat_score_on_20"].mean()
print(f"Average satisfaction out of 20: {average_satisfaction:.2f}")

# Business question 5: What is the average patient wait time?
average_wait_time = df_hospital["patient_waittime"].mean()
print(f"Average wait time: {average_wait_time:.2f}")

# Excel export
df_results = pd.DataFrame([
    ["Total visits", total_visits],
    ["Average satisfaction out of 20", average_satisfaction],
    ["Average wait time (assumed minutes)", average_wait_time],
    ["Visits with a satisfaction score", df_hospital["patient_sat_score_on_20"].count()],
], columns=["Question", "Answer"])

with pd.ExcelWriter("data/hospital_analysis.xlsx") as fichier:
    df_results.to_excel(fichier, sheet_name="Business results", index=False)
    visits_by_gender.to_excel(fichier, sheet_name="Visits by gender")
    top_departments.to_excel(fichier, sheet_name="Top 3 departments")
    df_dimensions.to_excel(fichier, sheet_name="Dimensions", index=False)
    df_columns.to_excel(fichier, sheet_name="Column names", index=False)
    first_rows.to_excel(fichier, sheet_name="First 5 rows", index=False)
    last_rows.to_excel(fichier, sheet_name="Last 5 rows", index=False)
    statistics.to_excel(fichier, sheet_name="Statistics")
