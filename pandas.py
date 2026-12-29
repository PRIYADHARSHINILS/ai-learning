
import pandas as pd

marks = pd.Series([85, 90, 75, 88])

print(marks)


data = {
    "Name": ["Priya", "Rahul", "Anu", "John"],
    "Age": [25, 27, 24, 26],
    "Marks": [85, 90, 75, 88]
}

df = pd.DataFrame(data)

print(df)

print(df.shape)

print(df.columns)

print(df.head())

print(df.loc[0])

print(df.iloc[0])

print("Displaying only Age coloums\n", (df["Age"]))
print("Displaying only Name and Marks coloums\n", (df[["Name", "Marks"]]))
print("Dispalying first rows\n", df.iloc[0:2])

print("students whose marks are greater than 85\n", df[df["Marks"] > 85])
print("Find students whose age is less than 26\n", df[df["Age"] < 26])
print("students whose marks are greater than 80 AND age is greater than 24 \n", df[(df["Marks"]>80) & (df["Age"]>24)])


print("Average:", df["Marks"].mean())

print("Total:", df["Marks"].sum())

print("Highest:", df["Marks"].max())

print("Lowest:", df["Marks"].min())

print("Count:", df["Marks"].count())

employees = {
    "Name": ["Priya", "Rahul", "Anu", "John"],
    "Department": ["IT", "HR", "IT", "HR"],
    "Salary": [50000, 40000, 60000, 45000]
}

emp_df = pd.DataFrame(employees)
result = emp_df.groupby("Department")["Salary"].mean()

print(result)

data = {
    "Name": ["Priya", "Rahul", "Anu", "John"],
    "Age": [25, None, 24, 26],
    "Marks": [85, 90, None, 88]
}

df_clean = pd.DataFrame(data)

print(df_clean)
print(df_clean.isnull())
print(df_clean.isnull().sum())
df_clean.dropna()
df_clean["Age"] = df_clean["Age"].fillna(df_clean["Age"].mean())
df_clean["Marks"] = df_clean["Marks"].fillna(df_clean["Marks"].mean())
duplicate_data = {
    "Name": ["Priya", "Rahul", "Priya", "Anu"],
    "Age": [25, 27, 25, 24],
    "Marks": [85, 90, 85, 75]
}

duplicate_df = pd.DataFrame(duplicate_data)
duplicate_df = duplicate_df.drop_duplicates()

print(duplicate_df)
print(df.dtypes)
print(df.info())
