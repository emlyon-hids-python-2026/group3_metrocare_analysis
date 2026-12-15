# Import the libraries: io (file in memory), matplotlib (graphs), pandas (data), streamlit (web page)
import io

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Title of the page
st.title("MetroCare - Emergency Room Analysis")

# Explain to the user what the app does
st.write("Upload your hospital data files and get the consolidated table, the key figures and the graphs.")

# Upload part 1 of the hospital data
file_part1 = st.file_uploader("Hospital data - Part 1 (CSV)", type="csv")

# Upload part 2 of the hospital data
file_part2 = st.file_uploader("Hospital data - Part 2 (CSV)", type="csv")

# Upload the gender mapping table
file_mapping = st.file_uploader("Gender mapping (Excel)", type="xlsx")

# Run the analysis only when the 3 files are uploaded
if file_part1 and file_part2 and file_mapping:

    # Read the 3 uploaded files (separator is ; for the CSV files)
    df_hospital1 = pd.read_csv(file_part1, sep=";")
    df_hospital2 = pd.read_csv(file_part2, sep=";")
    df_mapping = pd.read_excel(file_mapping)

    # Concatenate part 1 and part 2 into one table
    df_hospital = pd.concat([df_hospital1, df_hospital2])

    # Merge with the mapping table to add the gender description
    df_hospital_mapping = pd.merge(df_hospital, df_mapping, left_on="patient_gender", right_on="patient_gender")

    # Show the size of the consolidated table
    st.write("Consolidated table:", df_hospital_mapping.shape)

    # Section title for the key figures
    st.header("Key figures")

    # Business question 1: number of visits
    total_visits = df_hospital_mapping.shape[0]
    st.metric("Total visits", total_visits)

    # Business question 4: average patient satisfaction (out of 20)
    average_satisfaction = round(df_hospital_mapping["patient_sat_score_on_20"].mean(), 2)
    st.metric("Average satisfaction (out of 20)", average_satisfaction)

    # Business question 5: average waiting time
    average_wait_time = round(df_hospital_mapping["patient_waittime"].mean(), 2)
    st.metric("Average waiting time", average_wait_time)

    # Business question 2: number of visits per gender
    visits_by_gender = df_hospital_mapping["patient_gender_description"].value_counts()
    st.subheader("Visits per gender")
    st.dataframe(visits_by_gender)

    # Business question 3: top 3 departments with the most visits
    visits_by_department = df_hospital_mapping["department_referral"].value_counts()
    top_departments = visits_by_department.head(3)
    st.subheader("Top 3 departments")
    st.dataframe(top_departments)

    # Tell the user how many visits have missing information
    nb_no_department = df_hospital_mapping["department_referral"].isna().sum()
    nb_no_score = df_hospital_mapping["patient_sat_score_on_20"].isna().sum()
    st.caption(f"{nb_no_department} visits have no department (not counted per department) and {nb_no_score} visits have no satisfaction score (not counted in the average).")

    # Section title for the graphs
    st.header("Graphs")

    # Graph 1: number of visits per gender
    fig_gender, ax_gender = plt.subplots()
    visits_by_gender.plot.bar(ax=ax_gender, title="Number of visits per gender", rot=0)
    st.pyplot(fig_gender)

    # Graph 2: number of visits per department (names are rotated so they do not overlap)
    fig_department, ax_department = plt.subplots()
    visits_by_department.plot.bar(ax=ax_department, title="Number of visits per department", rot=45)
    st.pyplot(fig_department)

    # Section title for the export
    st.header("Download the results")

    # Put the key figures in a table: one question and one answer per line
    df_results = pd.DataFrame([
        ["Total visits", total_visits],
        ["Average satisfaction (out of 20)", average_satisfaction],
        ["Average waiting time", average_wait_time],
    ], columns=["Question", "Answer"])

    # Create the Excel file in memory, with one sheet per table
    excel_file = io.BytesIO()
    with pd.ExcelWriter(excel_file) as writer:
        df_results.to_excel(writer, sheet_name="Key figures", index=False)
        visits_by_gender.to_excel(writer, sheet_name="Visits per gender")
        top_departments.to_excel(writer, sheet_name="Top 3 departments")
        df_hospital_mapping.to_excel(writer, sheet_name="Consolidated data", index=False)

    # Button to download the Excel file
    st.download_button("Download the analysis (Excel)", excel_file.getvalue(), file_name="metrocare_analysis.xlsx")

