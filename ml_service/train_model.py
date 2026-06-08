import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("customer_data.csv")

X = data[["age", "income", "purchase_count"]]
y = data["target"]

model = RandomForestClassifier()

model.fit(X, y)

with open("customer_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model Trained Successfully")