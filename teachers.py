"""teachers.py — Daftar guru beserta mata pelajaran dan kelas yang diajar.

Saat guru dipilih di sidebar, pilihan Mata Pelajaran dan Kelas otomatis
dibatasi ke yang tercantum di sini (pilihan pertama langsung terpilih).

Cara mengisi (satu entri per guru):
    "Nama Lengkap, Gelar": {
        "subjects": ["Mathematics", "Advanced Mathematics"],   # harus sama persis dengan SUBJECTS di ai_modul.py
        "classes":  ["J3", "S1", "S2"],                        # J1, J2, J3, S1, S2, S3
    },

Nama mata pelajaran yang tersedia:
    Advanced Bahasa Indonesia, Advanced English, Advanced Mathematics, Arts and Crafts,
    Bahasa Indonesia, Biology, Chemistry, Computer Science, Economics, English, Geography,
    Health and Physical Education, History, Japanese, Mathematics, Music, Pancasila Education,
    Physics, Science, Social Studies, Sociology
"""

# Sumber nama: daftar guru sekolah (Guru_1.pdf). Hanya guru wali kelas J/S dan guru mapel ("Guru");
# wali kelas SD (P1–P6) dan guru Soroban tidak dimasukkan.
# "subjects"/"classes" kosong = semua mapel/kelas tetap bisa dipilih, sampai diisi dari jadwal.
TEACHERS = {
    "Aldi Sembiring":                     {"subjects": ["Mathematics", "Advanced Mathematics"], "classes": ["J3", "S1", "S2"]},
    "Frederick Liko, S.Kom.":             {"subjects": ["Computer Science", "Health and Physical Education"], "classes": []},  # TEBAKAN: cek jadwal
    "Seiichiro Aoki":                     {"subjects": ["Japanese"], "classes": []},          # TEBAKAN: cek jadwal
    "Atsuko Aoki":                        {"subjects": ["Japanese"], "classes": []},          # TEBAKAN: cek jadwal
    "Sarah Marina Napitupulu":            {"subjects": [], "classes": []},  # wali kelas J1A
    "Jenny Tambunan":                     {"subjects": [], "classes": []},  # wali kelas J1B
    "Yusri Wiaty Bernadetta Simamora":    {"subjects": [], "classes": []},  # wali kelas J2
    "Febry Maria Limbong":                {"subjects": [], "classes": []},  # wali kelas S1
    "Nasrani Lumban Gaol":                {"subjects": [], "classes": []},  # wali kelas S2 Sos
    "Rifki Yusup B. Sianturi":            {"subjects": [], "classes": []},  # wali kelas S2 Science
    "Marsahala Jimmy RS":                 {"subjects": [], "classes": []},
    "Robinhot Gulo":                      {"subjects": ["Music"], "classes": []},
    "Bryan Noah":                         {"subjects": [], "classes": []},
    "Sebastian":                          {"subjects": [], "classes": []},
    "Sisca Simanjuntak":                  {"subjects": [], "classes": []},
    "Dearti Sirait":                      {"subjects": [], "classes": []},
    "Molina":                             {"subjects": [], "classes": []},
}

MANUAL_TEACHER = "Lainnya (ketik manual)"
