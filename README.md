# Sistem Manajemen Stok (Flask, SQLite, Docker)

## Identitas Mahasiswa
- **Nama:** [Isi Nama Lengkap]
- **NIM:** [Isi NIM]
- **Kelas:** [Isi Kelas]

## Tautan Pengumpulan
- **Repositori GitHub:** [Tempel Link Repositori GitHub]
- **Video Tutorial (Google Drive):** [Tempel Link Video Google Drive]

## Cara Menjalankan dengan Docker
```bash
docker build -t stok-barang-api:latest .
docker run -d --name stok-barang-container -p 5000:5000 stok-barang-api:latest