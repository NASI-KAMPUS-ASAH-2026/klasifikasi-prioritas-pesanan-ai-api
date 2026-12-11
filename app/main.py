from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd

from app.model import model

app = FastAPI(
    title="Nasi Kampus AI API",
    description="REST API untuk klasifikasi prioritas pesanan Nasi Kampus Samarinda",
    version="1.0.0"
)

class PredictionInput(BaseModel):
    total_porsi: int = Field(gt=0, description="Total porsi pesanan")
    lead_time_hari: int = Field(ge=0, description="Jarak hari hingga pesanan dibutuhkan")

@app.get("/")
def home():
    return {
        "message": "Nasi Kampus AI API berhasil dijalankan!",
        "status": "Online"
    }

@app.post("/predict")
def predict_priority(data: PredictionInput):

    input_data = pd.DataFrame([{
        "total_porsi": data.total_porsi,
        "lead_time_hari": data.lead_time_hari
    }])

    prediction = model.predict(input_data)[0]

    return {
        "total_porsi": data.total_porsi,
        "lead_time_hari": data.lead_time_hari,
        "prioritas": str(prediction)
    }