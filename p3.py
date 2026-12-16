import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Anu", "Ravi", "Priya", "Kumar", "Divya", "Arun"],
    "Department": ["CSE", "CSE", "IT", "IT", "CSE", "ECE"],
    "Marks": [85, 78, 92, 88, 95, 70]
}

df = pd.DataFrame(data)

print("DATA:")
print(df)

print("\nHEAD:")
print(df.head())

print("\nINFO:")
print(df.info())

print("\nDESCRIBE:")
print(df.describe())

print("\nMISSING VALUES:")
print(df.isnull().sum())

df = df.drop_duplicates()
df = df.dropna()

print("\nFILTER >80:")
print(df[df["Marks"] > 80])

dept_avg = df.groupby("Department")["Marks"].mean()

print("\nGROUPED:")
print(dept_avg)

plt.figure()
dept_avg.plot(kind="bar")
plt.title("Department Average Marks")
plt.show()
