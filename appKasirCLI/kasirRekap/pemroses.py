from typing import Any

def bersihkan_dan_deduplikasi(
    data_mentah: list[dict[str, str]],
) -> tuple[list[dict[str, Any]], list[str]]:

    id_terlihat: set[str] = set()
    transaksi_valid: list[dict[str, Any]] = []
    catatan_ditolak: list[str] = []

    for idx, item in enumerate(data_mentah, start=2):
        trx_id = item.get("id_transaksi", "").strip()
        tanggal = item.get("tanggal", "").strip()
        kasir = item.get("kasir", "").strip()
        metode = item.get("metode", "").strip().upper()
        status = item.get("status", "").strip().upper()
        nominal_raw = item.get("nominal", "").strip()

        if not trx_id:
            catatan_ditolak.append(f"Baris {idx}: id_transaksi kosong.")
            continue

        if trx_id in id_terlihat:
            catatan_ditolak.append(f"Baris {idx}: duplikat id_transaksi '{trx_id}'.")
            continue

        if status != "LUNAS":
            catatan_ditolak.append(f"Baris {idx} ({trx_id}): status '{status}' bukan LUNAS.")
            continue

        if not metode:
            catatan_ditolak.append(f"Baris {idx} ({trx_id}): metode pembayaran kosong.")
            continue

        try:
            nominal_val = float(nominal_raw)
        except ValueError:
            catatan_ditolak.append(
                f"Baris {idx} ({trx_id}): nominal '{nominal_raw}' bukan angka valid."
            )
            continue

        if nominal_val <= 0:
            catatan_ditolak.append(
                f"Baris {idx} ({trx_id}): nominal {nominal_val} harus lebih dari 0."
            )
            continue

        id_terlihat.add(trx_id)
        nominal_final = int(nominal_val) if nominal_val.is_integer() else nominal_val
        transaksi_valid.append(
            {
                "id_transaksi": trx_id,
                "tanggal": tanggal,
                "kasir": kasir if kasir else "Tidak Diketahui",
                "metode": metode,
                "nominal": nominal_final,
                "status": status,
            }
        )

    return transaksi_valid, catatan_ditolak


def hitung_rekapitulasi(transaksi_valid: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    metode_unik: set[str] = {trx["metode"] for trx in transaksi_valid}
    rekap: dict[str, dict[str, Any]] = {
        metode: {"jumlah_transaksi": 0, "total_nominal": 0} for metode in sorted(metode_unik)
    }

    for trx in transaksi_valid:
        metode = trx["metode"]
        rekap[metode]["jumlah_transaksi"] += 1
        rekap[metode]["total_nominal"] += trx["nominal"]

    return rekap


def ringkasan_rata_rata_metode(
    rekap: dict[str, dict[str, Any]],
) -> dict[str, float]:
    return {
        metode: round(info["total_nominal"] / info["jumlah_transaksi"], 2)
        for metode, info in rekap.items()
        if info["jumlah_transaksi"] > 0
    }


def filter_transaksi_minimal(
    transaksi_valid: list[dict[str, Any]],
    minimal_nominal: float,
    metode_filter: str | None = None,
) -> list[dict[str, Any]]:
    metode_norm = metode_filter.strip().upper() if metode_filter else None
    return [
        trx
        for trx in transaksi_valid
        if trx["nominal"] >= minimal_nominal
        and (metode_norm is None or trx["metode"] == metode_norm)
    ]

def cari_transaksi(
    transaksi_valid: list[dict[str, Any]],
    kata_kunci: str,
) -> list[dict[str, Any]]:
    key_lower = kata_kunci.strip().lower()
    if not key_lower:
        return []
    return [
        trx
        for trx in transaksi_valid
        if key_lower in trx["id_transaksi"].lower() or key_lower in trx["kasir"].lower()
    ]