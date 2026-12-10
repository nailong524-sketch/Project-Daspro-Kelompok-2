# Modul 5: Tambah, Ubah, dan Hapus Data Mahasiswa

# ---------------------------------------------------------------
# 7. TAMBAH / UBAH / HAPUS DATA
# ---------------------------------------------------------------
import config
from config import NILAI_MAKS, daftar_mhs, set_nim
from utils import judul, input_nilai, input_nim_baru
from perhitungan import buat_mahasiswa, hitung_ulang


def menu_tambah():
    judul("Tambah Mahasiswa")
    nim = input_nim_baru()
    nama = input("  Nama: ").strip().title()
    tugas = input_nilai("Nilai Tugas")
    uts = input_nilai("Nilai UTS")
    uas = input_nilai("Nilai UAS")
    mhs = buat_mahasiswa(nim, nama, tugas, uts, uas)
    daftar_mhs.append(mhs)
    set_nim.add(nim)
    config.jumlah_perubahan += 1
    print(f"\n[OK] {mhs['nama']} ditambahkan. Nilai akhir {mhs['nilai_akhir']} "
          f"(Grade {mhs['grade']}, {mhs['status']}).")


def menu_ubah():
    judul("Ubah Nilai Mahasiswa")
    nim = input("Masukkan NIM: ").strip()
    for m in daftar_mhs:
        if m["nim"] == nim:
            print(f"Mahasiswa: {m['nama']}  (kosongkan = tidak diubah)")
            for kunci, label in (("tugas", "Tugas"), ("uts", "UTS"), ("uas", "UAS")):
                baru = input(f"  {label} [{m[kunci]}]: ").strip()
                if baru != "":
                    if baru.isdigit() and 0 <= int(baru) <= NILAI_MAKS:
                        m[kunci] = int(baru)
                    else:
                        print("  [!] Nilai tidak valid, masukkan ulang.")
                        m[kunci] = input_nilai(label)
            hitung_ulang(m)
            config.jumlah_perubahan += 1
            print(f"[OK] Nilai akhir baru {m['nilai_akhir']} | Grade {m['grade']} | {m['status']}")
            return
    print("NIM tidak ditemukan.")


def menu_hapus():
    judul("Hapus Mahasiswa")
    nim = input("Masukkan NIM: ").strip()
    for m in daftar_mhs:
        if m["nim"] == nim:
            yakin = input(f"Hapus {m['nama']}? (y/n): ").strip().lower()
            if yakin == "y":
                daftar_mhs.remove(m)
                set_nim.discard(nim)
                config.jumlah_perubahan += 1
                print("[OK] Data dihapus.")
            else:
                print("Dibatalkan.")
            return
    print("NIM tidak ditemukan.")
