# Sistem Manajemen Stok (Flask, SQLite, Docker)

## Identitas Mahasiswa

* **Nama:** Alifatur Rossidah
* **NPM:** 2371020051
* **Kelas:** 7E

## Tautan Pengumpulan

* **Repositori GitHub:** https://github.com/Alipcantik/sistem-manajemen-stok-flask.git
* **Video Tutorial (Google Drive):** https://drive.google.com/drive/folders/15J9oHMnP0wGIo9AebDUNe9MTvjBK9OA9?usp=drive_link

## Cara Menjalankan dengan Docker

```bash
docker build -t stok-barang-api:latest .
docker run -d --name stok-barang-container -p 5000:5000 stok-barang-api:latest