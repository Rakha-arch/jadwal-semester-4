from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# [cite_start]Data Semester 4 Terbaru (Sudah termasuk Algoritma Kamis & Kelas A) [cite: 1-19]
JADWAL_DATA = {
    "Monday": [
        {"waktu": "08.50 - 11.30", "matkul": "Pengujian dan Penjaminan Mutu PP", "ruang": "F4.002", "dosen": "-", "kelas": "A"},
        {"waktu": "13.20 - 15.00", "matkul": "Interaksi Manusia Komputer", "ruang": "RK", "dosen": "-", "kelas": "A"}
    ],
    "Tuesday": [
        {"waktu": "08.50 - 11.30", "matkul": "Keamanan Cyber", "ruang": "F6.103", "dosen": "-", "kelas": "A"}
    ],
    "Wednesday": [
        {"waktu": "08.50 - 10.30", "matkul": "Routing & Keamanan Jaringan", "ruang": "F4.002", "dosen": "-", "kelas": "A"},
        {"waktu": "10.40 - 11.30", "matkul": "Routing & Keamanan Jaringan", "ruang": "F4.002", "dosen": "-", "kelas": "A"},
        {"waktu": "13.20 - 15.00", "matkul": "Pengembangan Design Web", "ruang": "F6.102", "dosen": "-", "kelas": "A"}
    ],
    "Thursday": [
        {"waktu": "08.50 - 11.30", "matkul": "Pengembangan Aplikasi Basis Data", "ruang": "F6.004", "dosen": "-", "kelas": "A"},
        {"waktu": "13.00 - Selesai", "matkul": "Algoritma & Praktikum", "ruang": "F4.002", "dosen": "-", "kelas": "A"}
    ],
    "Friday": [], 
    "Saturday": [
        {"waktu": "08.50 - 11.30", "matkul": "Bahasa Inggris", "ruang": "F6.101", "dosen": "-", "kelas": "A"}
    ]
}

def get_hari_indo(day_name):
    hari = {
        "Monday": "Senin", "Tuesday": "Selasa", "Wednesday": "Rabu",
        "Thursday": "Kamis", "Friday": "Jumat", "Saturday": "Sabtu", "Sunday": "Minggu"
    }
    return hari.get(day_name, day_name)

@app.route('/')
def index():
    now = datetime.now()
    hari_en = now.strftime("%A")
    return render_template('index.html', 
                           jadwal_hari_ini=JADWAL_DATA.get(hari_en, []), 
                           hari_ini=get_hari_indo(hari_en),
                           semua_jadwal=JADWAL_DATA,
                           get_hari_indo=get_hari_indo)

if __name__ == '__main__':
    app.run(debug=True)