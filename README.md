
# Nasi Kampus AI API

REST API untuk klasifikasi prioritas pesanan UMKM Nasi Kampus Samarinda menggunakan Random Forest dan FastAPI.

## Teknologi
- Python
- FastAPI
- Scikit-learn
- Joblib
- Pandas

## Instalasi

1. Clone repository.
2. Buat virtual environment:
   python -m venv venv

3. Aktifkan environment (Windows):
   .\venv\Scripts\Activate.ps1

4. Install dependency:
   pip install -r requirements.txt

## Menjalankan API

uvicorn app.main:app --reload

## Dokumentasi API

Buka:
http://127.0.0.1:8000/docs

## Endpoint Prediksi

POST /predict

Request:
{
  "total_porsi": 100,
  "lead_time_hari": 1
}

Response:
{
  "total_porsi": 100,
  "lead_time_hari": 1,
  "prioritas": "Tinggi"
}

## Kategori Prediksi
- Normal
- Sedang
- Tinggi