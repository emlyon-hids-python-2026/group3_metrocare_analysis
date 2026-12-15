# Import streamlit (web page) and pandas (data)
import streamlit as st
import pandas as pd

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
