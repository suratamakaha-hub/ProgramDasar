from typing import Any

def tampilkan_menu() -> str:
    """Menampilkan menu utama CLI dan mengembalikan pilihan pengguna."""
    print("\n=== APLIKASI REKAP TRANSAKSI KASIR CLI ===")
    print("1. Muat & Proses File CSV")
    print("2. Tampilkan Rekapitulasi per Metode")
    print("3. Cari Transaksi (ID / Kasir)")
    print("4. Filter Transaksi Berdasarkan Nominal Minimal")
    print("5. Simpan Hasil ke JSON & CSV Bersih")
    print("6. Keluar")
    return input("Pilih menu (1-6): ").strip()


def minta_angka_positif(prompt_teks: str) -> float:
    while True:
        raw = input(prompt_teks).strip().replace(",", ".")
        try:
            nilai = float(raw)
            if nilai < 0:
                print("[ERROR] Nilai tidak boleh negatif. Coba lagi.")
                continue
            return nilai
        except ValueError:
            print("[ERROR] Input harus berupa angka (contoh: 50000). Coba lagi.")


def tampilkan_transaksi(daftar_trx: list[dict[str, Any]], judul: str = "Daftar Transaksi") -> None:
    print(f"\n--- {judul} ({len(daftar_trx)} data) ---")
    if not daftar_trx:
        print("Tidak ada transaksi yang sesuai.")
        return

    for trx in daftar_trx:
        print(
            f"[{trx['id_transaksi']}] {trx['tanggal']} | Kasir: {trx['kasir']} | "
            f"Metode: {trx['metode']} | Nominal: Rp{trx['nominal']:,}"
        )


def tampilkan_rekap(
    rekap: dict[str, dict[str, Any]],
    rata_rata: dict[str, float],
    catatan_ditolak: list[str],
) -> None:
    print("\n--- REKAPITULASI PER METODE PEMBAYARAN ---")
    if not rekap:
        print("Belum ada transaksi valid untuk direkap.")
    else:
        total_semua = 0
        for metode, info in rekap.items():
            total_semua += info["total_nominal"]
            avg_val = rata_rata.get(metode, 0.0)
            print(
                f"- {metode:<10}: {info['jumlah_transaksi']} trx | "
                f"Total: Rp{info['total_nominal']:,} | Rata-rata: Rp{avg_val:,.2f}"
            )
        print(f"Total Keseluruhan Transaksi Valid: Rp{total_semua:,}")

    if catatan_ditolak:
        print(f"\nCatatan Baris Diabaikan/Ditolak ({len(catatan_ditolak)}):")
        for catatan in catatan_ditolak:
            print(f"  * {catatan}")