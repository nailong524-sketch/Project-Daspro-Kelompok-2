# Sistem Manajemen Nilai dan Evaluasi Akademik Mahasiswa (SDG 4)
## Mata Kuliah
**Dasar Dasar Pemrograman**

## Penjelasan

Program ini adalah **Sistem Manajemen Nilai dan Evaluasi Akademik Mahasiswa** berbasis Python yang dirancang untuk mendukung **SDG 4 — Pendidikan Berkualitas**. Sistem ini membantu dosen dan pengelola akademik dalam mengelola, memantau, dan mengevaluasi hasil belajar mahasiswa di kelas **KOM B2** secara efisien.

Aplikasi berjalan di terminal (CLI) dan menyediakan menu interaktif untuk melakukan berbagai operasi mulai dari pencatatan nilai, perhitungan otomatis nilai akhir dan IPK, hingga evaluasi akademik individu maupun kelas secara menyeluruh.

Nilai akhir dihitung berdasarkan bobot:
- **Tugas**: 30%
- **UTS**: 35%
- **UAS**: 35%

## Fitur Yang Tersedia

1. **Tampilkan Semua Data Nilai** — Menampilkan seluruh data mahasiswa dalam format tabel lengkap (NIM, Nama, Nilai Tugas/UTS/UAS, Nilai Akhir, Grade, Status, Mutu, dan IPK).
2. **Cari Mahasiswa** — Pencarian berdasarkan nama atau NIM dengan informasi tambahan seperti inisial, angkatan, dan nomor urut.
3. **Tambah Mahasiswa** — Menambahkan data mahasiswa baru dengan validasi NIM unik dan nilai 0–100.
4. **Ubah Nilai Mahasiswa** — Mengubah nilai Tugas, UTS, atau UAS mahasiswa yang sudah terdaftar, dengan perhitungan ulang otomatis.
5. **Hapus Mahasiswa** — Menghapus data mahasiswa berdasarkan NIM dengan konfirmasi sebelum penghapusan.
6. **Ranking Mahasiswa** — Menampilkan peringkat mahasiswa berdasarkan nilai akhir dari yang tertinggi ke terendah.
7. **Statistik Kelas** — Menampilkan rata-rata nilai per komponen, nilai tertinggi/terendah, jumlah lulus/remedial, persentase kelulusan, dan IPK rata-rata kelas.
8. **Distribusi Grade** — Visualisasi distribusi grade dalam bentuk grafik batang teks (bar chart) di terminal.
9. **Evaluasi Akademik Individu** — Evaluasi lengkap per mahasiswa meliputi predikat, komponen terkuat/terlemah, tren nilai, dan rekomendasi.
10. **Evaluasi Akademik Kelas** — Evaluasi menyeluruh kelas: ringkasan, top 3 mahasiswa, mahasiswa yang perlu perhatian, tren penurunan nilai, dan kesimpulan capaian kelas.

## Struktur File (Modularisasi)

```
📁 Project Uas Daspro Kelompok 2/
├── config.py         # Konstanta, variabel global, skala nilai, dan data awal mahasiswa
├── utils.py          # Fungsi tampilan (garis, judul, jeda), manipulasi string, dan validasi input
├── perhitungan.py    # Fungsi perhitungan nilai akhir, grade, pembuatan data mahasiswa
├── tampilan.py       # Fungsi menampilkan tabel dan menu cari
├── crud.py           # Fungsi tambah, ubah, dan hapus data mahasiswa
├── statistik.py      # Fungsi ranking, statistik kelas, dan distribusi grade
├── evaluasi.py       # Fungsi evaluasi akademik individu dan kelas
├── main.py           # Menu utama dan entry point program
└── README.md         # Dokumentasi proyek
```

<<<<<<< HEAD
## Cara Menjalankannya
=======
## Cara Menjalankan
>>>>>>> 2926c92c64905ac09d61e8a35f1bd5ea9c67308b

1. Pastikan **Python 3** sudah terinstal di komputer.
2. Buka terminal / command prompt.
3. Navigasi ke folder proyek:
   ```
   cd "d:\Project Uas Daspro Kelompok 2"
   ```
4. Jalankan program:
   ```
   python main.py
   ```
5. Ikuti menu interaktif yang muncul di layar.

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | Hendrikson Sinaga | 261712070 |
| 2 | Putri Keumalahayati Tanjung | 261712071 |
| 3 | Muhammad Fauzan Al Hafizh | 261712081 |
| 4 | Hany Yuwandira Br Purba | 261712086 |
| 5 | Rizqi Arihtasada Kudadiri | 261712085 |
