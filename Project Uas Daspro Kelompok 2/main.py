# Modul 8: Menu Utama dan Program Utama
# """
# =====================================================================
#  SISTEM MANAJEMEN NILAI DAN EVALUASI AKADEMIK MAHASISWA  (SDG 4)
#  Kelas : KOM B2
# =====================================================================
# """

import config
from utils import garis, jeda
from perhitungan import muat_data_awal
from tampilan import menu_tampil_semua, menu_cari
from crud import menu_tambah, menu_ubah, menu_hapus
from statistik import menu_ranking, menu_statistik, menu_distribusi
from evaluasi import menu_evaluasi_individu, menu_evaluasi_kelas


# ---------------------------------------------------------------
# 10. MENU UTAMA
# ---------------------------------------------------------------
def tampil_menu():
    garis()
    print("SISTEM MANAJEMEN NILAI & EVALUASI AKADEMIK MAHASISWA".center(96))
    print(f"SDG 4 - Pendidikan Berkualitas | Kelas {config.KELAS}".center(96))
    garis()
    print(" 1. Tampilkan semua data nilai")
    print(" 2. Cari mahasiswa (nama / NIM)")
    print(" 3. Tambah mahasiswa")
    print(" 4. Ubah nilai mahasiswa")
    print(" 5. Hapus mahasiswa")
    print(" 6. Ranking mahasiswa")
    print(" 7. Statistik kelas")
    print(" 8. Distribusi grade")
    print(" 9. Evaluasi akademik individu")
    print("10. Evaluasi akademik kelas")
    print(" 0. Keluar")
    garis(simbol="-")


def main():
    muat_data_awal()
    # Dictionary pemetaan pilihan menu -> fungsi
    aksi = {
        "1": menu_tampil_semua,
        "2": menu_cari,
        "3": menu_tambah,
        "4": menu_ubah,
        "5": menu_hapus,
        "6": menu_ranking,
        "7": menu_statistik,
        "8": menu_distribusi,
        "9": menu_evaluasi_individu,
        "10": menu_evaluasi_kelas,
    }
    while config.aplikasi_aktif:
        tampil_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            config.aplikasi_aktif = False
        elif pilihan in aksi:
            aksi[pilihan]()
            jeda()
        else:
            print("[!] Pilihan tidak valid.")
    print(f"\nTerima kasih! Total perubahan data pada sesi ini: {config.jumlah_perubahan}")


if __name__ == "__main__":
    main()
