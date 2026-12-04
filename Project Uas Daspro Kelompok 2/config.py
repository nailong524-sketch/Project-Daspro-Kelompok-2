# Modul 1: Variabel, Konstanta, dan Data Awal Mahasiswa (SDG 4)
# """
# =====================================================================
#  SISTEM MANAJEMEN NILAI DAN EVALUASI AKADEMIK MAHASISWA  (SDG 4)
#  Kelas : KOM B2
# =====================================================================
# """

# ---------------------------------------------------------------
# 1. VARIABEL & TIPE DATA (variabel global / konstanta)
# ---------------------------------------------------------------
KELAS = "KOM B2"                 # str
SKS_DEFAULT = 3                  # int
BOBOT_TUGAS = 0.30               # float
BOBOT_UTS = 0.35                 # float
BOBOT_UAS = 0.35                 # float
NILAI_MAKS = 100                 # int
aplikasi_aktif = True            # bool

# Variabel global yang diubah di dalam fungsi (pakai kata kunci `global`)
jumlah_perubahan = 0

# TUPLE: skala penilaian (batas minimal, grade, bobot mutu) -> tidak boleh berubah
SKALA_NILAI = (
    (85, "A", 4.0),
    (75, "B+", 3.5),
    (70, "B", 3.0),
    (65, "C+", 2.5),
    (55, "C", 2.0),
    (0, "D", 1.0),
)

# TUPLE: data awal mahasiswa (NIM, Nama, Tugas, UTS, UAS)
DATA_AWAL = (
    ("261712069", "Ahmad Fikri Azzufar", 85, 84, 87),
    ("261712070", "Hendrikson Sinaga", 78, 72, 75),
    ("261712071", "Putri Keumalahayati Tanjung", 92, 89, 94),
    ("261712073", "Yossy Viranda Hastuti", 85, 80, 82),
    ("261712074", "Atikah Rahma Yoandra", 80, 75, 78),
    ("261712075", "Siti Keisya Kamila", 90, 88, 86),
    ("261712076", "Farisah Ardani Ritonga", 82, 79, 84),
    ("261712077", "Zefanya Jordan Ginting", 75, 70, 70),
    ("261712078", "Muhammad Fikrie Akbar Siregar", 84, 81, 80),
    ("261712079", "Sheline Mayella Silalahi", 95, 92, 96),
    ("261712080", "Hanna Lashriya Pardosi", 75, 70, 72),
    ("261712081", "Muhammad Fauzan Al-Hafizh", 88, 85, 90),
    ("261712082", "Fabianly Dimarziola", 76, 70, 72),
    ("261712083", "Hesekiel Sihite", 76, 74, 78),
    ("261712084", "Khayara Sifa", 89, 86, 91),
    ("261712085", "Rizqi Arihtasada Kudadiri", 74, 70, 70),
    ("261712086", "Hany Yuwandira Br Purba", 83, 78, 80),
    ("261712087", "Albany Irzaqi Manaf", 77, 73, 76),
    ("261712088", "Iren Agita Br Barus", 86, 82, 85),
    ("261712089", "Christine Miranda Sihombing", 91, 87, 90),
    ("261712090", "M. Fazar Rezky Syah Herman", 73, 70, 70),
)

# LIST: tempat menyimpan semua mahasiswa (tiap mahasiswa berupa DICTIONARY)
daftar_mhs = []

# SET: menyimpan NIM unik supaya tidak ada NIM ganda
set_nim = set()
