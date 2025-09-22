# train_fraud_model_synthetic.py
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Generate synthetic dataset
np.random.seed(42)
n_samples = 5000

df = pd.DataFrame({
    "amount": np.random.uniform(10, 5000, n_samples),
    "time": np.random.randint(0, 24, n_samples),
    "location_id": np.random.randint(1, 10, n_samples),
    "device_id": np.random.randint(100, 200, n_samples),
    "Class": np.random.choice([0, 1], n_samples, p=[0.6, 0.4])  # 5% fraud
})

X = df.drop("Class", axis=1)
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("✅ Model Accuracy:", model.score(X_test, y_test))

joblib.dump(model, "fraud_model.pkl")
