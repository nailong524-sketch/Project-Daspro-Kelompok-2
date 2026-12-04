# Modul 3: Fungsi Perhitungan Nilai Mahasiswa

# ---------------------------------------------------------------
# 3. FUNGSI PERHITUNGAN (operator aritmatika, return value)
# ---------------------------------------------------------------
from config import (BOBOT_TUGAS, BOBOT_UTS, BOBOT_UAS, SKALA_NILAI,
                    SKS_DEFAULT, DATA_AWAL, daftar_mhs, set_nim)


def hitung_nilai_akhir(tugas, uts, uas):
    """Nilai akhir = 30% Tugas + 35% UTS + 35% UAS."""
    nilai = (tugas * BOBOT_TUGAS) + (uts * BOBOT_UTS) + (uas * BOBOT_UAS)
    return round(nilai, 2)


def tentukan_grade(nilai_akhir):
    """Mengembalikan (grade, bobot mutu). Return lebih dari satu nilai."""
    for batas, grade, bobot in SKALA_NILAI:      # loop for + unpacking tuple
        if nilai_akhir >= batas:                 # operator relasional
            return grade, bobot
    return "E", 0.0


def buat_mahasiswa(nim, nama, tugas, uts, uas, sks=SKS_DEFAULT):
    """Membuat dictionary mahasiswa lengkap dengan hasil perhitungannya."""
    nilai_akhir = hitung_nilai_akhir(tugas, uts, uas)
    grade, bobot = tentukan_grade(nilai_akhir)
    status = "LULUS" if grade != "D" else "REMEDIAL"
    mutu = sks * bobot
    return {
        "nim": nim,
        "nama": nama,
        "tugas": tugas,
        "uts": uts,
        "uas": uas,
        "nilai_akhir": nilai_akhir,
        "grade": grade,
        "status": status,
        "sks": sks,
        "bobot": bobot,
        "mutu": mutu,
        "ipk": mutu / sks,        # IPK = total mutu / total SKS
    }


def hitung_ulang(mhs):
    """Menghitung ulang semua nilai satu mahasiswa setelah datanya diubah."""
    baru = buat_mahasiswa(mhs["nim"], mhs["nama"], mhs["tugas"],
                          mhs["uts"], mhs["uas"], mhs["sks"])
    mhs.update(baru)              # method dictionary


def muat_data_awal():
    """Memasukkan DATA_AWAL (tuple) ke list daftar_mhs."""
    for nim, nama, tugas, uts, uas in DATA_AWAL:
        daftar_mhs.append(buat_mahasiswa(nim, nama, tugas, uts, uas))
        set_nim.add(nim)
