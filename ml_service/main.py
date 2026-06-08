from fastapi import FastAPI
import pickle

app = FastAPI()
@app.get("/")
def home():
    return {
        "message": "FastAPI ML Service Running"
    }
with open("customer_model.pkl", "rb") as file:
    model = pickle.load(file)

@app.post("/predict")
def predict(data: dict):

    features = [[
        data["age"],
        data["income"],
        data["purchase_count"]
    ]]

    prediction = model.predict(features)

    return {
        "prediction": int(prediction[0])
    }