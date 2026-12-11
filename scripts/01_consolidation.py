# Objective 1: consolidate the hospital data (part 1 + part 2 + gender mapping) into one table

# Import the pandas library
import pandas as pd

# Load part 1 of the hospital ER data (separator is ;)
df_hospital1 = pd.read_csv("data/HospitalER-Part1.csv", sep=";")

# Load part 2 of the hospital ER data (separator is ;)
df_hospital2 = pd.read_csv("data/HospitalER-Part2.csv", sep=";")

# Load the mapping table (gender code -> gender description)
df_mapping = pd.read_excel("data/Mapping_Table_Hospital.xlsx")

# Concatenate part 1 and part 2 into one table (like a UNION ALL: rows of part 2 go under part 1)
df_hospital = pd.concat([df_hospital1, df_hospital2])

# Merge the hospital data with the mapping table on the gender code, to add the gender description (Female / Male / Not Communicated)
df_hospital_mapping = pd.merge(df_hospital, df_mapping, left_on="patient_gender", right_on="patient_gender")

# Export the consolidated table to Excel so any team member can use it (index=False: no extra column with row numbers)
df_hospital_mapping.to_excel("data/hospital_consolidated.xlsx", index=False)

# Confirm the export worked and show the size of the final table
print("Consolidated table exported:", df_hospital_mapping.shape)
