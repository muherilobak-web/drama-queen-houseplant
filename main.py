# Drama Queen Houseplant — entri make.fun (satu baris keluhan tanaman hias).
#
# Program ini menulis tepat satu baris teks ke entry.txt di dalam direktori
# yang ditunjuk oleh variabel lingkungan MAKEFUN_OUTPUT_DIR. Bila variabel
# itu tidak disetel, dipakai folder "output" di samping file ini. Direktori
# output dibuat bila belum ada (rekursif) dan tidak pernah dihapus.
# Tanpa newline di akhir, tanpa keacakan, tanpa jaringan: dua kali jalan,
# hasilnya byte-identik.

import os

LINE = "Laporan dari pot, hari ke-12 tanpa disiram: tiga daun gugur, batang retak, tanah pecah \u2014 dan aku dipajang untuk foto keluarga."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
