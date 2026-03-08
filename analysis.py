import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("data/student_data.csv")

# Create Total and Average
df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Average"] = df["Total"] / 3

print("Top Performer:")
print(df.sort_values("Average", ascending=False).head(1))

# Grade Classification
def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(assign_grade)

print("\nStudent Grades:")
print(df[["Name", "Average", "Grade"]])

# Weak Students Detection
weak_students = df[df["Average"] < 60]

print("\nWeak Students:")
print(weak_students[["Name", "Average"]])

# Correlation
print("\nCorrelation Matrix:")
print(df.corr(numeric_only=True))
# Visualization
plt.figure()
sns.scatterplot(x="Attendance", y="Average", data=df)
plt.title("Attendance vs Average Marks")
plt.show()