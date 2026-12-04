# Modul 2: Fungsi Bantuan Tampilan, Manipulasi String, dan Validasi Input

# ---------------------------------------------------------------
# 2. FUNGSI BANTUAN TAMPILAN (parameter default & return value)
# ---------------------------------------------------------------
from config import NILAI_MAKS, daftar_mhs


def garis(panjang=96, simbol="="):
    """Mencetak garis pemisah."""
    print(simbol * panjang)


def judul(teks):
    """Mencetak judul bagian yang rapi (String: center, upper)."""
    print()
    garis()
    print(teks.upper().center(96))
    garis()


def jeda():
    input("\nTekan ENTER untuk kembali ke menu...")


# ---------------------------------------------------------------
# 4. STRING MANIPULATION
# ---------------------------------------------------------------
def info_nim(nim):
    """Slicing & indexing pada string NIM."""
    angkatan = "20" + nim[0:2]          # slicing  -> 2026
    nomor_urut = nim[-3:]               # slicing negatif -> 069
    digit_awal = nim[0]                 # indexing
    return angkatan, nomor_urut, digit_awal


def inisial(nama):
    """Mengambil inisial nama (split, indexing, join)."""
    kata = nama.split()
    return "".join(k[0].upper() for k in kata)


def potong_nama(nama, maks=29):
    """Memotong nama panjang supaya tabel tetap rapi (slicing + concatenation)."""
    if len(nama) > maks:
        return nama[:maks - 2] + ".."
    return nama


def cari_nama(kata_kunci):
    """Pencarian nama (lower, strip, find) -> mengembalikan list hasil."""
    kata_kunci = kata_kunci.strip().lower()
    hasil = []
    for m in daftar_mhs:
        if m["nama"].lower().find(kata_kunci) != -1 or m["nim"].startswith(kata_kunci):
            hasil.append(m)
    return hasil


# ---------------------------------------------------------------
# 5. INPUT DENGAN VALIDASI (loop while, try-except)
# ---------------------------------------------------------------
def input_nilai(label):
    """Meminta nilai 0-100 sampai input valid (loop while)."""
    while True:
        teks = input(f"  {label} (0-100): ").strip()
        if teks.replace(".", "", 1).isdigit():
            angka = float(teks)
            if 0 <= angka <= NILAI_MAKS:
                return int(angka) if angka.is_integer() else angka
            print("  [!] Nilai harus antara 0 sampai 100.")
        else:
            print("  [!] Masukkan angka yang benar.")


def input_nim_baru():
    from config import set_nim
    while True:
        nim = input("  NIM: ").strip()
        if not nim.isdigit() or len(nim) != 9:
            print("  [!] NIM harus 9 digit angka.")
        elif nim in set_nim:
            print("  [!] NIM sudah terdaftar.")
        else:
            return nim
