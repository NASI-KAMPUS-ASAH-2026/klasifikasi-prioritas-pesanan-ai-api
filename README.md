# Klasifikasi Prioritas Pesanan API

REST API untuk klasifikasi prioritas pesanan UMKM **Nasi Kampus Samarinda** menggunakan algoritma **Random Forest Classifier** yang dikembangkan dengan Python, Scikit-learn, dan FastAPI.

API ini menerima data pesanan berupa total porsi dan lead time, kemudian menghasilkan kategori prioritas pesanan: Normal, Sedang, atau Tinggi.

## Teknologi yang Digunakan

- **Python 3.12** 
- **FastAPI** 
- **Scikit-learn** 
- **Joblib** 
- **Pandas** 

## Struktur Project

```text
nasi-kampus-ai-api/
├── app/
│   ├── main.py
│   └── model.py
├── model/
│   └── random_forest_nasikampus.pkl
├── .gitignore
├── README.md
└── requirements.txt
```

## Instalasi dan Persiapan

Pastikan Python 3.12 dan Git sudah terinstal pada perangkat.

**1. Clone Repository**

```bash
git clone https://github.com/NASI-KAMPUS-ASAH-2026/nasi-kampus-ai-api.git
```

Masuk ke direktori project:

```bash
cd nasi-kampus-ai-api
```

**2. Membuat Virtual Environment**

```bash
python -m venv venv
```

**3. Mengaktifkan Virtual Environment (Windows PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

Jika berhasil, terminal akan menampilkan `(venv)`.

**4. Menginstal Dependencies**

```bash
pip install -r requirements.txt
```

## Menjalankan API

Jalankan server FastAPI menggunakan Uvicorn:

```bash
uvicorn app.main:app --reload
```

Jika berhasil, API dapat diakses melalui alamat berikut:

- **Base URL:** http://127.0.0.1:8000
- **Dokumentasi Interaktif:** http://127.0.0.1:8000/docs

Tekan `Ctrl + C` pada terminal untuk menghentikan server.

## Endpoint Prediksi

### POST `/predict`

Endpoint untuk memprediksi kategori prioritas pesanan berdasarkan data yang dikirimkan.

**Request Body**

```json
{
  "total_porsi": 100,
  "lead_time_hari": 1
}
```

**Parameter Input**

| Parameter | Tipe Data | Keterangan |
|---|---|---|
| `total_porsi` | Integer | Total porsi dalam pesanan, harus lebih dari 0. |
| `lead_time_hari` | Integer | Jarak hari antara pemesanan dan tanggal dibutuhkan, minimal 0. |

**Response (200 OK)**

```json
{
  "total_porsi": 100,
  "lead_time_hari": 1,
  "prioritas": "Tinggi"
}
```

**Kategori Prediksi**

| Kategori | Keterangan |
|---|---|
| Normal | Prioritas normal |
| Sedang | Prioritas menengah |
| Tinggi | Prioritas tinggi |

**Validasi Input**

API menggunakan validasi input untuk memastikan data yang diterima sesuai dengan ketentuan.

Jika input tidak memenuhi validasi, API akan mengembalikan response `422 Unprocessable Entity`.

## Pengujian API

Pengujian dapat dilakukan melalui dokumentasi interaktif FastAPI:

1. Jalankan server API.
2. Buka http://127.0.0.1:8000/docs.
3. Pilih endpoint `POST /predict`.
4. Klik **Try it out**.
5. Masukkan data pada Request Body.
6. Klik **Execute** untuk melihat hasil prediksi.

## Catatan

- Model Machine Learning disimpan dalam format `.pkl` menggunakan Joblib.
- File model harus tersedia di direktori `model/` agar API dapat berjalan.
- URL `127.0.0.1` hanya dapat diakses secara lokal pada perangkat yang menjalankan server.
- Untuk integrasi dengan aplikasi web melalui internet, API perlu di-deploy ke server hosting.

---

## Permasalahan yang Diselesaikan

Proses pengelolaan pesanan pada UMKM Nasi Kampus Samarinda membutuhkan perhatian terhadap jumlah porsi dan waktu pemesanan agar setiap pesanan dapat dipersiapkan sesuai kebutuhan pelanggan.

Pesanan dengan jumlah porsi besar atau waktu persiapan yang singkat membutuhkan perhatian lebih tinggi. Oleh karena itu, dikembangkan model Machine Learning untuk mengklasifikasikan prioritas pesanan ke dalam tiga kategori, yaitu Normal, Sedang, dan Tinggi.

Model ini diharapkan dapat membantu pihak UMKM dalam mengidentifikasi pesanan yang membutuhkan penanganan lebih awal sehingga proses pengelolaan pesanan menjadi lebih terarah.

**Nasi Kampus Samarinda — Capstone Project ASAH 2026 (A26-CS079)**
