# Modul 4: Tampilan Data Mahasiswa

# ---------------------------------------------------------------
# 6. TAMPILAN DATA
# ---------------------------------------------------------------
from config import KELAS, daftar_mhs
from utils import garis, judul, potong_nama, cari_nama, info_nim, inisial


def tampil_tabel(data):
    # """Menampilkan tabel nilai (for loop + f-string)."""
    kepala = (f"{'No':<3} {'NIM':<10} {'Nama Mahasiswa':<30} {'Tgs':>4} {'UTS':>4} "
              f"{'UAS':>4} {'Akhir':>6} {'Grd':<3} {'Status':<9} {'Mutu':>5} {'IPK':>4}")
    garis()
    print(kepala)
    garis(simbol="-")
    for no, m in enumerate(data, start=1):
        print(f"{no:<3} {m['nim']:<10} {potong_nama(m['nama']):<30} "
              f"{m['tugas']:>4} {m['uts']:>4} {m['uas']:>4} "
              f"{m['nilai_akhir']:>6.2f} {m['grade']:<3} {m['status']:<9} "
              f"{m['mutu']:>5.1f} {m['ipk']:>4.2f}")
    garis()
    print(f"Total data: {len(data)} mahasiswa")


def menu_tampil_semua():
    judul(f"Data Nilai Mahasiswa {KELAS}")
    tampil_tabel(daftar_mhs)


def menu_cari():
    judul("Cari Mahasiswa")
    kunci = input("Masukkan nama / NIM: ")
    hasil = cari_nama(kunci)
    if len(hasil) == 0:
        print("Data tidak ditemukan.")
    else:
        tampil_tabel(hasil)
        for m in hasil:
            angkatan, urut, _ = info_nim(m["nim"])
            print(f"- {m['nama']} | Inisial: {inisial(m['nama'])} | "
                  f"Angkatan: {angkatan} | No. urut: {urut}")
