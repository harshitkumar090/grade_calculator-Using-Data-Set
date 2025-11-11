# Step 1: Import pandas
import pandas as pd

# Step 2: Read student marks CSV
df = pd.read_csv("students_marks.csv")  # Make sure the file is in the same folder  

# Step 3: Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"

# Step 4: Calculate total, percentage, and grade
df['Total'] = df[['Math','Science','English']].sum(axis=1)
df['Percentage'] = df['Total'] / 3
df['Grade'] = df['Percentage'].apply(calculate_grade)

# Step 5: Display result
print(df)
