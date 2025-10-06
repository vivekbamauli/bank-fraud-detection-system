# train_fraud_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Example dataset (use Kaggle creditcard.csv or synthetic data)
df = pd.read_csv("creditcard.csv")

X = df.drop("Class", axis=1)   # features
y = df["Class"]                # target: 0=normal, 1=fraud

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("✅ Model Accuracy:", model.score(X_test, y_test))

joblib.dump(model, "fraud_model.pkl")
#viveek kumar bamauli