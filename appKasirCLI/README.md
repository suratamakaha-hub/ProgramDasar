# Aplikasi Rekap Transaksi Kasir CLI

Aplikasi berbasis Command Line Interface (CLI) menggunakan Python untuk membersihkan,
memvalidasi, mencari, memfilter, dan merekap data transaksi kasir harian dari file CSV
ke format JSON dan CSV bersih.

## Struktur Program
- `main.py`: Entry point dan alur menu interaktif CLI.
- `kasir_rekap/__init__.py`: Inisialisasi package dan ekspos fungsi utama.
- `kasir_rekap/io_handler.py`: Pembacaan CSV serta penyimpanan JSON dan CSV bersih.
- `kasir_rekap/pemroses.py`: Validasi data, deduplikasi, pencarian, filter, dan rekapitulasi.
- `kasir_rekap/tampilan.py`: Tampilan terminal dan validasi input interaktif.
- `data/transaksi_harian.csv`: Contoh data transaksi input.
- `output/`: Folder hasil ekspor (`rekap_transaksi.json` dan `transaksi_bersih.csv`).
- `requirements.txt`: Daftar dependensi proyek.

## Package dan Dependency
- **Package buatan sendiri:** `kasir_rekap` (berisi modul `io_handler`, `pemroses`, dan `tampilan`).
- **Dependency:** Menggunakan Python Standard Library (`csv`, `json`, `pathlib`, `typing`). `pytest` bersifat opsional untuk pengujian.

## Cara Menjalankan Aplikasi
1. Buka terminal di folder `aplikasi_kasir_cli`.
2. (Opsional) Buat dan aktifkan virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # Linux/macOS/Git Bash