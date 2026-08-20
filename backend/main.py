from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import pandas as pd

app = FastAPI()

# Load trained model
model = joblib.load("mobile_price_model.pkl")


class MobileInput(BaseModel):
    brand: str
    ram_gb: float = Field(gt=0)
    storage_gb: float = Field(gt=0)
    battery_mah: float = Field(gt=0)
    screen_inch: float = Field(gt=0)
    os_name: str
    processor: str
    ppi: float = Field(gt=0)


@app.get("/")
def home():
    return {
        "message": "Mobile Price Prediction API is running"
    }


@app.post("/predict")
def predict(data: MobileInput):

    input_data = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_data)

    return {
    "predicted_price": round(float(prediction[0]), 2)
    }