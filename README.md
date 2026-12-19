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

Pesanan dengan jumlah porsi besar atau waktu persiapan yang singkat membutuhkan penanganan lebih awal. Namun, penentuan prioritas secara manual berpotensi menyebabkan pesanan yang membutuhkan perhatian lebih tidak teridentifikasi dengan baik.

Oleh karena itu, dikembangkan model Machine Learning untuk mengklasifikasikan prioritas pesanan ke dalam tiga kategori, yaitu **Normal, Sedang, dan Tinggi**.

Model menggunakan informasi total porsi dan lead time pesanan sebagai fitur untuk membantu proses identifikasi prioritas pesanan.

## Dataset dan Sumber Data

Dataset yang digunakan merupakan dataset pesanan UMKM Nasi Kampus Samarinda yang disiapkan dan diolah oleh tim Data Science dalam proyek Capstone ASAH 2026.

Karakteristik dataset:
- Jumlah data awal: 997 baris data item pesanan.
- Jumlah pesanan unik: 500 pesanan.
- Data dikelompokkan berdasarkan ID pesanan untuk memperoleh informasi pada tingkat pesanan.
- Target klasifikasi terdiri dari tiga kategori: Normal, Sedang, dan Tinggi.

Dataset digunakan untuk pengembangan dan evaluasi model klasifikasi prioritas pesanan.

## Data Preprocessing

Sebelum digunakan dalam proses pelatihan model, dilakukan beberapa tahapan preprocessing sebagai berikut:

1. **Pemeriksaan Dataset**  
   Memeriksa struktur data, tipe data, nilai kosong, dan duplikasi pada dataset.

2. **Agregasi Data Pesanan**  
   Mengelompokkan data berdasarkan `id_pesanan` untuk memperoleh total porsi pada setiap pesanan.

3. **Validasi Label**  
   Memastikan setiap pesanan memiliki satu kategori prioritas yang konsisten.

4. **Pemilihan Fitur**  
   Menggunakan dua fitur utama, yaitu:
   - `total_porsi`: jumlah keseluruhan porsi dalam satu pesanan.
   - `lead_time_hari`: jarak waktu antara tanggal pemesanan dan tanggal pesanan dibutuhkan.

5. **Pembagian Dataset**  
   Dataset dibagi menjadi 80% data training dan 20% data testing menggunakan stratified train-test split dengan `random_state=42` untuk mempertahankan proporsi kelas.

## Pengembangan dan Evaluasi Model

Pada tahap pengembangan, dilakukan perbandingan terhadap dua algoritma Machine Learning, yaitu **Logistic Regression** dan **Random Forest Classifier**.

Kedua algoritma dipilih untuk mengetahui pendekatan yang lebih sesuai dalam melakukan klasifikasi prioritas pesanan berdasarkan fitur `total_porsi` dan `lead_time_hari`.

- **Logistic Regression** digunakan sebagai model pembanding dengan pendekatan klasifikasi linear. Model ini menjadi baseline untuk mengetahui kemampuan pemisahan kelas berdasarkan hubungan linear antarfitur.
- **Random Forest Classifier** digunakan sebagai model pembanding berbasis ensemble learning yang menggabungkan beberapa decision tree. Model ini mampu mempelajari pola dan hubungan non-linear antara fitur masukan dengan kategori prioritas pesanan.

Kedua model dilatih dan dievaluasi menggunakan pembagian dataset yang sama, yaitu 80% data training dan 20% data testing dengan stratifikasi serta `random_state=42`.

### Hasil Perbandingan Model

| Model | Accuracy | Macro F1-Score |
|---|---:|---:|
| Logistic Regression | 90% | 0.83 |
| Random Forest | 100% | 1.00 |

### Alasan Pemilihan Model Terbaik

Berdasarkan hasil evaluasi, **Random Forest Classifier dipilih sebagai model terbaik** untuk digunakan dalam REST API klasifikasi prioritas pesanan.

Beberapa pertimbangan pemilihannya adalah:

1. Memperoleh accuracy sebesar 100% pada data pengujian, lebih tinggi dibandingkan Logistic Regression sebesar 90%.
2. Memperoleh macro F1-score sebesar 1.00, menunjukkan hasil evaluasi yang lebih baik dalam mengklasifikasikan ketiga kategori prioritas pada data pengujian.
3. Memiliki kemampuan mempelajari pola hubungan non-linear antara jumlah porsi dan lead time yang dapat digunakan dalam proses klasifikasi.
4. Memberikan hasil evaluasi terbaik dibandingkan model pembanding berdasarkan metrik yang digunakan.

Dengan pertimbangan tersebut, Random Forest dipilih dan disimpan menggunakan Joblib dalam format `.pkl` untuk digunakan pada REST API.

### Catatan Evaluasi

Label prioritas pada dataset dibentuk menggunakan aturan berdasarkan jumlah porsi dan lead time. Oleh karena itu, hasil evaluasi menunjukkan kemampuan model dalam mempelajari aturan pelabelan pada dataset yang digunakan.

Hasil tersebut belum dapat dianggap sebagai jaminan akurasi pada data operasional nyata. Pengujian lebih lanjut menggunakan label prioritas berdasarkan kondisi aktual dan validasi dari pihak UMKM diperlukan untuk mengukur kemampuan generalisasi model.
### Fitur Model

| Fitur | Keterangan |
|---|---|
| `total_porsi` | Jumlah total porsi dalam pesanan |
| `lead_time_hari` | Jarak hari antara pemesanan dan tanggal dibutuhkan |

### Catatan Evaluasi

Label prioritas pada dataset dibentuk menggunakan aturan berdasarkan jumlah porsi dan lead time. Oleh karena itu, hasil evaluasi menunjukkan kemampuan model dalam mempelajari aturan pelabelan pada dataset yang digunakan.

Hasil tersebut belum dapat dianggap sebagai jaminan akurasi pada data operasional nyata. Pengujian lebih lanjut menggunakan label prioritas berdasarkan kondisi aktual dan validasi dari pihak UMKM diperlukan untuk mengukur kemampuan generalisasi model.

## Deployment API

Saat ini, REST API dapat dijalankan secara lokal menggunakan FastAPI dan Uvicorn.

Untuk mengakses API dari aplikasi web melalui internet, API perlu di-deploy ke layanan hosting yang mendukung aplikasi Python.

Setelah proses deployment selesai, bagian ini dapat diperbarui dengan informasi berikut:

- **Production Base URL:** URL API hasil deployment.
- **Dokumentasi API:** URL dokumentasi Swagger UI (`/docs`).
- **Status API:** Aktif dan dapat diakses oleh backend aplikasi web.

Sebelum deployment selesai, API hanya dapat diakses melalui alamat lokal yang digunakan saat menjalankan server.

**Nasi Kampus Samarinda — Capstone Project ASAH 2026 (A26-CS079)**
