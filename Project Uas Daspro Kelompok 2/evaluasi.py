# Modul 7: Evaluasi Akademik Individu dan Kelas

# ---------------------------------------------------------------
# 9. EVALUASI AKADEMIK
# ---------------------------------------------------------------
from config import KELAS, daftar_mhs
from utils import judul, inisial
from statistik import hitung_statistik


def predikat(grade):
    """Predikat berdasarkan grade (if - elif - else)."""
    if grade == "A":
        return "Istimewa"
    elif grade == "B+":
        return "Sangat Baik"
    elif grade == "B":
        return "Baik"
    elif grade == "C+":
        return "Cukup Baik"
    elif grade == "C":
        return "Cukup"
    else:
        return "Kurang"


def evaluasi_mahasiswa(m):
    """Evaluasi lengkap satu mahasiswa: komponen, tren, rekomendasi."""
    komponen = {"Tugas": m["tugas"], "UTS": m["uts"], "UAS": m["uas"]}
    terkuat = max(komponen, key=komponen.get)
    terlemah = min(komponen, key=komponen.get)
    selisih = m["uas"] - m["uts"]

    if selisih > 0:
        tren = f"Meningkat (+{selisih} dari UTS ke UAS)"
    elif selisih < 0:
        tren = f"Menurun ({selisih} dari UTS ke UAS)"
    else:
        tren = "Stabil"

    # Nested if untuk rekomendasi
    if m["status"] == "LULUS":
        if m["nilai_akhir"] >= 85:
            saran = "Pertahankan prestasi, ikut asistensi / lomba akademik."
        elif m["nilai_akhir"] >= 70:
            saran = f"Sudah baik. Tingkatkan lagi komponen {terlemah} agar naik grade."
        else:
            saran = f"Lulus tipis. Perbanyak latihan, fokus pada {terlemah}."
    else:
        if m["tugas"] < 60 and m["uas"] < 60:
            saran = "Wajib remedial & bimbingan intensif (tugas dan UAS sama-sama rendah)."
        else:
            saran = "Wajib mengikuti remedial dan konsultasi dengan dosen."

    return {
        "predikat": predikat(m["grade"]),
        "terkuat": terkuat,
        "terlemah": terlemah,
        "tren": tren,
        "saran": saran,
    }


def menu_evaluasi_individu():
    judul("Evaluasi Akademik Individu")
    nim = input("Masukkan NIM: ").strip()
    for m in daftar_mhs:
        if m["nim"] == nim:
            e = evaluasi_mahasiswa(m)
            print(f"Nama          : {m['nama']} ({inisial(m['nama'])})")
            print(f"Nilai Akhir   : {m['nilai_akhir']:.2f}  | Grade {m['grade']}  | {m['status']}")
            print(f"Predikat      : {e['predikat']}")
            print(f"Komponen kuat : {e['terkuat']}")
            print(f"Komponen lemah: {e['terlemah']}")
            print(f"Tren nilai    : {e['tren']}")
            print(f"Rekomendasi   : {e['saran']}")
            return
    print("NIM tidak ditemukan.")


def menu_evaluasi_kelas():
    judul(f"Evaluasi Akademik Kelas {KELAS}")
    s = hitung_statistik()
    if not s:
        print("Belum ada data.")
        return

    # 1. Ringkasan
    print(f"Rata-rata nilai akhir : {s['rata_akhir']:.2f}")
    print(f"IPK rata-rata kelas   : {s['ipk_kelas']:.2f}")
    print(f"Tingkat kelulusan     : {s['persen_lulus']:.1f}% ({s['lulus']}/{s['jumlah']})")

    # 2. Komponen terlemah satu kelas
    rata = {"Tugas": s["rata_tugas"], "UTS": s["rata_uts"], "UAS": s["rata_uas"]}
    lemah = min(rata, key=rata.get)
    print(f"Komponen terlemah     : {lemah} (rata-rata {rata[lemah]:.2f})")

    # 3. Top 3 mahasiswa
    print("\nTOP 3 MAHASISWA:")
    top3 = sorted(daftar_mhs, key=lambda m: m["nilai_akhir"], reverse=True)[:3]  # slicing list
    for i, m in enumerate(top3, start=1):
        print(f"  {i}. {m['nama']} - {m['nilai_akhir']:.2f} ({m['grade']})")

    # 4. Mahasiswa perlu perhatian
    print("\nPERLU PERHATIAN:")
    ada = False
    for m in daftar_mhs:
        if m["status"] == "REMEDIAL":
            print(f"  [REMEDIAL] {m['nama']} - {m['nilai_akhir']:.2f}")
            ada = True
        elif m["nilai_akhir"] < 65:
            print(f"  [WASPADA ] {m['nama']} - {m['nilai_akhir']:.2f} (lulus tipis)")
            ada = True
    if not ada:
        print("  Tidak ada. Semua mahasiswa aman.")

    # 5. Mahasiswa dengan tren menurun (UAS < UTS)
    menurun = [m["nama"] for m in daftar_mhs if m["uas"] < m["uts"]]
    print(f"\nTREN MENURUN (UAS < UTS): {len(menurun)} mahasiswa")
    for nama in menurun:
        print(f"  - {nama}")

    # 6. Kesimpulan
    print("\nKESIMPULAN:")
    if s["rata_akhir"] >= 80 and s["persen_lulus"] >= 90:
        print("  Capaian kelas SANGAT BAIK. Mutu pembelajaran sudah tinggi.")
    elif s["rata_akhir"] >= 70:
        print("  Capaian kelas BAIK, tetap perlu pendampingan mahasiswa berisiko.")
    else:
        print("  Capaian kelas PERLU DITINGKATKAN. Evaluasi metode pengajaran.")
    print("  Evaluasi ini mendukung SDG 4: Pendidikan Berkualitas (monitoring hasil belajar).")
