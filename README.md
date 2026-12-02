# Sistem Manajemen Stok (Flask, SQLite, Docker)

## Identitas Mahasiswa
- **Nama:** Alifatur Rossidah
- **NPM:** [2371020051]
- **Kelas:** [7E]

## Tautan Pengumpulan
- **Repositori GitHub:** https://github.com/Alipcantik/sistem-manajemen-stok-flask.git
- **Video Tutorial (Google Drive):** [Tempel Link Video Google Drive]

## Cara Menjalankan dengan Docker
```bash
docker build -t stok-barang-api:latest .
docker run -d --name stok-barang-container -p 5000:5000 stok-barang-api:latest