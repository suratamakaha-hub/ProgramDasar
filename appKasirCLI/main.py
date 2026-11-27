from typing import Any

from kasirRekap import (
    baca_csv,
    bersihkan_dan_deduplikasi,
    cari_transaksi,
    filter_transaksi_minimal,
    hitung_rekapitulasi,
    minta_angka_positif,
    ringkasan_rata_rata_metode,
    simpan_csv_bersih,
    simpan_json,
    tampilkan_menu,
    tampilkan_rekap,
    tampilkan_transaksi,
)

def jalankan_aplikasi() -> None:
    path_csv_default = "data/transaksi_harian.csv"
    transaksi_valid: list[dict[str, Any]] = []
    catatan_ditolak: list[str] = []
    rekap: dict[str, dict[str, Any]] = {}
    rata_rata: dict[str, float] = {}

    while True:
        pilihan = tampilkan_menu()

        if pilihan == "1":
            lokasi = input(f"Path file CSV [{path_csv_default}]: ").strip()
            target_path = lokasi if lokasi else path_csv_default
            try:
                data_mentah = baca_csv(target_path)
                transaksi_valid, catatan_ditolak = bersihkan_dan_deduplikasi(data_mentah)
                rekap = hitung_rekapitulasi(transaksi_valid)
                rata_rata = ringkasan_rata_rata_metode(rekap)
                path_csv_default = target_path
                print(f"[OK] Berhasil memproses {len(transaksi_valid)} transaksi valid.")
                tampilkan_rekap(rekap, rata_rata, catatan_ditolak)
            except (FileNotFoundError, ValueError, OSError) as exc:
                print(f"[GAGAL MEMUAT DATA] {exc}")

        elif pilihan == "2":
            if not transaksi_valid and not rekap:
                print("[INFO] Data belum dimuat. Pilih menu 1 terlebih dahulu.")
                continue
            tampilkan_rekap(rekap, rata_rata, catatan_ditolak)

        elif pilihan == "3":
            if not transaksi_valid:
                print("[INFO] Belum ada transaksi valid untuk dicari.")
                continue
            kata_kunci = input("Masukkan ID transaksi atau nama kasir: ").strip()
            hasil_cari = cari_transaksi(transaksi_valid, kata_kunci)
            tampilkan_transaksi(hasil_cari, f"Hasil Pencarian '{kata_kunci}'")

        elif pilihan == "4":
            if not transaksi_valid:
                print("[INFO] Belum ada transaksi valid untuk difilter.")
                continue
            batas = minta_angka_positif("Masukkan batas minimal nominal (misal 25000): ")
            metode_input = input("Filter metode tertentu (QRIS/TUNAI/TRANSFER atau kosongkan): ").strip()
            metode_opt = metode_input if metode_input else None
            hasil_filter = filter_transaksi_minimal(transaksi_valid, batas, metode_opt)
            tampilkan_transaksi(hasil_filter, f"Transaksi >= Rp{batas:,.0f}")

        elif pilihan == "5":
            if not transaksi_valid:
                print("[INFO] Tidak ada data valid untuk disimpan.")
                continue
            try:
                total_omzet = sum(item["nominal"] for item in transaksi_valid)
                payload = {
                    "total_transaksi_valid": len(transaksi_valid),
                    "total_omzet": total_omzet,
                    "rekap_per_metode": rekap,
                    "rata_rata_per_metode": rata_rata,
                    "transaksi_valid": transaksi_valid,
                }
                file_json = simpan_json("output/rekap_transaksi.json", payload)
                file_csv = simpan_csv_bersih("output/transaksi_bersih.csv", transaksi_valid)
                print(f"[OK] Tersimpan ke '{file_json}' dan '{file_csv}'.")
            except OSError as exc:
                print(f"[GAGAL MENYIMPAN FILE] {exc}")

        elif pilihan == "6":
            print("Program selesai. Sampai jumpa.")
            break

        else:
            print("[ERROR] Pilihan menu tidak valid. Masukkan angka 1 sampai 6.")

if __name__ == "__main__":
    jalankan_aplikasi()