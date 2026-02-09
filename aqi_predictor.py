import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
try:
    data = pd.read_csv("air_quality.csv")  # Make sure this file exists in the same folder
except FileNotFoundError:
    print("Error: 'air_quality.csv' file not found in the current directory.")
    exit()

# Prepare features and target
X = data[['pm25', 'pm10', 'co']]
y = data['category']

# Train the model
model = DecisionTreeClassifier()
model.fit(X, y)

# --- User Input ---
try:
    pm25 = float(input("Enter PM2.5 value: "))
    pm10 = float(input("Enter PM10 value: "))
    co = float(input("Enter CO value: "))
except ValueError:
    print("Invalid input. Please enter numerical values.")
    exit()

# Create DataFrame for prediction
sample = pd.DataFrame([[pm25, pm10, co]], columns=['pm25', 'pm10', 'co'])

# Predict and print
prediction = model.predict(sample)
print("Predicted AQI Category:", prediction[0])



