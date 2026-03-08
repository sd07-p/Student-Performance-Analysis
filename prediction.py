import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/student_data.csv")

df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Average"] = df["Total"] / 3

X = df[["Attendance", "StudyHours"]]
y = df["Average"]

model = LinearRegression()
model.fit(X, y)

# Predict
predicted = model.predict([[85, 4]])
print("Predicted Average Marks:", predicted[0])