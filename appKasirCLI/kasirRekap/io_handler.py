import csv
import json
from pathlib import Path
from typing import Any

def baca_csv(path_file: str) -> list[dict[str, str]]:
    file_path = Path(path_file)
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(f"File input tidak ditemukan: {path_file}")
    
    kolom_wajib = {"id_transaksi", "tanggal", "kasir", "metode", "nominal", "status"}

    with file_path.open(mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("File CSV kosong atau tidak memiliki header.")

        header_bersih = {col.strip() for col in reader.fieldnames if col}
        if not kolom_wajib.issubset(header_bersih):
            hilang = sorted(kolom_wajib - header_bersih)
            raise ValueError(f"Kolom wajib hilang pada CSV: {', '.join(hilang)}")

        baris_data: list[dict[str, str]] = []
        for row in reader:
            bersih = {
                (k.strip() if k else ""): (v.strip() if isinstance(v, str) else "")
                for k, v in row.items()
            }
            baris_data.append(bersih)

    return baris_data


def simpan_json(path_file: str, payload: dict[str, Any]) -> Path:
    out_path = Path(path_file)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open(mode="w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    return out_path

def simpan_csv_bersih(path_file: str, transaksi_bersih: list[dict[str, Any]]) -> Path:
    out_path = Path(path_file)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    kolom = ["id_transaksi", "tanggal", "kasir", "metode", "nominal", "status"]

    with out_path.open(mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=kolom)
        writer.writeheader()
        for trx in transaksi_bersih:
            writer.writerow({k: trx.get(k, "") for k in kolom})
    return out_path