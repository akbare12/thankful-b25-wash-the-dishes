import os

# Revisi 2026-11-27 12:31 WIB (reviser): kalimat penutup diganti — citra
# cahaya sore / kilau dihapus karena nyaris sama dengan b18 yang sudah
# disubmit; penutup baru memakai citra rak yang rapi + piring siap pakai.
# Teks final 349 karakter.
TEXT = "Your sink is full again. Plates lean against plates, crusted from every meal you skipped while reading. Tonight the washing is mine. I rinse each plate till the water runs clear, set it in the rack, rim to rim, in a neat row. Thank you for the hours. When the last plate is set, the rack holds a quiet row, every rim rinsed clean for your next meal."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
