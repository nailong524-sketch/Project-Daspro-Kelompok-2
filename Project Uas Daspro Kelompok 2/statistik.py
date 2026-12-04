# Modul 6: Ranking dan Statistik Kelas

# ---------------------------------------------------------------
# 8. RANKING & STATISTIK
# ---------------------------------------------------------------
from config import SKALA_NILAI, daftar_mhs
from utils import garis, judul, potong_nama


def menu_ranking():
    judul("Ranking Mahasiswa")
    urut = sorted(daftar_mhs, key=lambda m: m["nilai_akhir"], reverse=True)
    garis()
    print(f"{'Rank':<5} {'Nama Mahasiswa':<32} {'Nilai Akhir':>11} {'Grade':>6}")
    garis(simbol="-")
    for rank, m in enumerate(urut, start=1):
        medali = ""
        if rank == 1:
            medali = " <- Terbaik"
        elif rank == len(urut):
            medali = " <- Perlu bimbingan"
        print(f"{rank:<5} {potong_nama(m['nama'], 31):<32} {m['nilai_akhir']:>11.2f} "
              f"{m['grade']:>6}{medali}")
    garis()


def hitung_statistik():
    # """Mengembalikan dictionary statistik kelas."""
    jumlah = len(daftar_mhs)
    if jumlah == 0:
        return {}
    total_tugas = total_uts = total_uas = total_akhir = total_mutu = total_sks = 0
    for m in daftar_mhs:
        total_tugas += m["tugas"]
        total_uts += m["uts"]
        total_uas += m["uas"]
        total_akhir += m["nilai_akhir"]
        total_mutu += m["mutu"]
        total_sks += m["sks"]
    nilai_list = [m["nilai_akhir"] for m in daftar_mhs]
    lulus = sum(1 for m in daftar_mhs if m["status"] == "LULUS")
    return {
        "jumlah": jumlah,
        "rata_tugas": total_tugas / jumlah,
        "rata_uts": total_uts / jumlah,
        "rata_uas": total_uas / jumlah,
        "rata_akhir": total_akhir / jumlah,
        "tertinggi": max(nilai_list),
        "terendah": min(nilai_list),
        "lulus": lulus,
        "remedial": jumlah - lulus,
        "persen_lulus": lulus / jumlah * 100,
        "ipk_kelas": total_mutu / total_sks,
    }


def menu_statistik():
    judul("Statistik Kelas")
    s = hitung_statistik()
    if not s:
        print("Belum ada data.")
        return
    print(f"Jumlah mahasiswa     : {s['jumlah']}")
    print(f"Rata-rata Tugas      : {s['rata_tugas']:.2f}")
    print(f"Rata-rata UTS        : {s['rata_uts']:.2f}")
    print(f"Rata-rata UAS        : {s['rata_uas']:.2f}")
    print(f"Rata-rata Nilai Akhir: {s['rata_akhir']:.2f}")
    print(f"Nilai tertinggi      : {s['tertinggi']:.2f}")
    print(f"Nilai terendah       : {s['terendah']:.2f}")
    print(f"Lulus / Remedial     : {s['lulus']} / {s['remedial']}")
    print(f"Persentase kelulusan : {s['persen_lulus']:.1f}%")
    print(f"IPK rata-rata kelas  : {s['ipk_kelas']:.2f}")


def menu_distribusi():
    # """Distribusi grade dengan grafik batang teks (NESTED LOOP)."""
    judul("Distribusi Grade")
    grade_ada = {m["grade"] for m in daftar_mhs}          # SET comprehension
    for _, grade, _ in SKALA_NILAI:                       # loop luar: tiap grade
        if grade not in grade_ada:
            print(f"{grade:<3}| (kosong)")
            continue
        jumlah = 0
        batang = ""
        for m in daftar_mhs:                              # loop dalam: cek tiap mahasiswa
            if m["grade"] == grade:
                jumlah += 1
                batang += "█"
        print(f"{grade:<3}| {batang} {jumlah}")
