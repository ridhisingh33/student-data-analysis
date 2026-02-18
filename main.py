import pandas as pd
import matplotlib.pyplot as plt

# load data
df = pd.read_csv("students.csv")

print("Data loaded:\n")
print(df)

# average marks
df["average"] = df[["maths","science","english"]].mean(axis=1)

print("\nAverage marks:\n")
print(df[["name","average"]])

# topper
topper = df.sort_values(by="average", ascending=False).iloc[0]
print("\nTopper:", topper["name"])

# graph
df.plot(x="name", y=["maths","science","english"], kind="bar")
plt.title("Student Marks Comparison")
plt.show()