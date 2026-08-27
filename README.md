# Diabetes Dataset ETL Pipeline

Proyek pipeline Data Engineering sederhana berbasis Python dan MySQL untuk meng-ingest data indikator medis dari file Excel ke dalam Database MySQL.

## Tech Stack

- **Language:** Python 3.x
- **Database:** MySQL / phpMyAdmin
- **Libraries:** Pandas, SQLAlchemy, PyMySQL, Python-Dotenv

## Alur Pipeline (ETL)

1. **Extract:** Membaca data dari sheet `2024.2` file `Data_Tugas_3.xlsx`.
2. **Transform:** Membersihkan kolom `Unnamed`, menyesuaikan tipe data (`INT`, `DECIMAL`), dan mapping nama kolom sesuai skema database.
3. **Load:** Memasukkan 100 baris data ke tabel `diabetes_metrics` pada MySQL.

## Cara Menjalankan

1. Import DDL SQL di `sql/create_table.sql` via phpMyAdmin.
2. Setup file `.env` untuk kredensial database.
3. Install dependencies: `pip install -r requirements.txt`
4. Jalankan pipeline: `python main.py`
