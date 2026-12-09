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

TEACHERS = {
    # TODO: isi dari teacher schedule sekolah.
}

MANUAL_TEACHER = "Lainnya (ketik manual)"
