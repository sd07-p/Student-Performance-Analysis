import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load data
df = pd.read_csv("data/student_data.csv")

df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Average"] = df["Total"] / 3

# Grade logic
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

# Features & Target
X = df[["Attendance", "StudyHours"]]
y = df["Grade"]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Predict Grade for new student
predicted_grade = model.predict([[85, 4]])
print("Predicted Grade:", predicted_grade[0])