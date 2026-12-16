# Contoh Implementasi Topik List
angka = [1, 2, 3, 4, 5] 
angka.append(6)      # tambah elemen
angka.remove(3)      # hapus elemen
print(angka[1:4])      # slicing

#Latihan Topik List
# 1. Buat list berisi 10 bilangan, tambah, hapus, dan cari min/max
bilangan = [14, 7, 23, 42, 8, 19, 31, 4, 27, 11]

# Tambahkan satu bilangan baru
bilangan.append(35)

# Hapus bilangan tertentu (misal: 8)
bilangan.remove(8)

# Tampilkan bilangan terbesar dan terkecil
print("List bilangan terbaru:", bilangan)
print("Bilangan terbesar:", max(bilangan))
print("Bilangan terkecil:", min(bilangan))

print("-" * 40)

# 2. Buat list berisi nama-nama mahasiswa dan urutkan secara alfabetis
mahasiswa = ["Rizky", "Aulia", "Dimas", "Citra", "Budi"]
mahasiswa.sort()

print("Urutan nama mahasiswa (alfabetis):", mahasiswa)

# Contoh Implementasi Topik Tuple
koordinat = (10, 20, 30)
x, y, z = koordinat
print("y =", y)

#Latihan Topik Tuple
import math

# 1. Tuple koordinat 3D titik A(10, 20, 30) dan jarak Euclidean ke titik asal (0, 0, 0)
titik_A = (10, 20, 30)
x, y, z = titik_A  # tuple unpacking

# Rumus jarak Euclidean ke (0,0,0): sqrt(x^2 + y^2 + z^2)
jarak = math.sqrt(x**2 + y**2 + z**2)
print(f"Koordinat titik A: {titik_A}")
print(f"Jarak Euclidean ke titik asal (0,0,0): {jarak:.2f}")

print("-" * 40)

# 2. Tuple data tanggal lahir (hari, bulan, tahun) dan fungsi format "DD/MM/YYYY"
tanggal_lahir = (5, 8, 2004)

def cetak_tanggal(tgl):
    hari, bulan, tahun = tgl
    print(f"Tanggal Lahir: {hari:02d}/{bulan:02d}/{tahun}")

cetak_tanggal(tanggal_lahir)

# Contoh Implementasi Topik Set
A = {1, 2, 3}
B = {3, 4, 5}
print("Union:", A | B)
print("Intersection:", A & B)

#Latihan Topik Set
# 1. Dua set daftar mata kuliah semester ganjil dan genap
mk_ganjil = {"Fisika Dasar", "Kalkulus I", "Geologi Dasar", "Pemrograman Dasar"}
mk_genap = {"Kalkulus II", "Fisika Dasar", "Geofisika Umum", "Pemrograman Dasar"}

# Mata kuliah yang hanya ada di semester ganjil (Difference)
hanya_ganjil = mk_ganjil - mk_genap
print("Mata kuliah hanya di semester ganjil:", hanya_ganjil)

# Irisan mata kuliah keduanya (Intersection)
irisan_mk = mk_ganjil & mk_genap
print("Irisan mata kuliah ganjil & genap:", irisan_mk)

print("-" * 40)

# 2. Mengubah list dengan elemen duplikat menjadi set untuk menghapus duplikasi
data_duplikat = [10, 20, 20, 30, 40, 10, 50, 30]
data_unik = set(data_duplikat)

print("List awal:", data_duplikat)
print("Set tanpa duplikasi:", data_unik)

# Contoh Implementasi Topik Dictionary
mhs = {"nama": "Andi", "nim": "12345"}
mhs["angkatan"] = 2023
for k, v in mhs.items():
    print(k, ":", v)

#Latihan Topik Dictionary
# 1. Dictionary data mahasiswa (minimal 3 mahasiswa) dan cari IPK tertinggi
data_mahasiswa = {
    "2315011": {"nama": "Andi", "ipk": 3.65},
    "2315012": {"nama": "Siti", "ipk": 3.88},
    "2315013": {"nama": "Budi", "ipk": 3.50}
}

nim_tertinggi = ""
ipk_tertinggi = 0.0

for nim, info in data_mahasiswa.items():
    if info["ipk"] > ipk_tertinggi:
        ipk_tertinggi = info["ipk"]
        nim_tertinggi = nim

mhs_top = data_mahasiswa[nim_tertinggi]
print(f"Mahasiswa IPK tertinggi: {mhs_top['nama']} (NIM: {nim_tertinggi}) dengan IPK {mhs_top['ipk']}")

print("-" * 40)

# 2. Dictionary nilai ujian mahasiswa (nama: [nilai1, nilai2, ...]) dan rata-rata tiap mahasiswa
nilai_ujian = {
    "Andi": [80, 85, 90],
    "Siti": [92, 88, 95],
    "Budi": [75, 80, 78]
}

for nama, daftar_nilai in nilai_ujian.items():
    rata_rata = sum(daftar_nilai) / len(daftar_nilai)
    print(f"Rata-rata nilai {nama}: {rata_rata:.2f}")

# Contoh Implementasi Topik Struktur Data (Nested)
mahasiswa = [
    {"nama": "Andi", "nim": "123"},
    {"nama": "Budi", "nim": "456"}
]
print(mahasiswa[1]["nama"])  # akses nested dict

#Latihan Topik Struktur Data (Nested)
# 1. List of dictionary untuk daftar mahasiswa (nama, nim, jurusan)
daftar_mahasiswa = [
    {"nama": "Andi", "nim": "2315001", "jurusan": "Teknik Geofisika"},
    {"nama": "Budi", "nim": "2315002", "jurusan": "Teknik Geologi"},
    {"nama": "Citra", "nim": "2315003", "jurusan": "Teknik Geofisika"}
]

# Cari mahasiswa berdasarkan NIM
target_nim = "2315002"
for mhs in daftar_mahasiswa:
    if mhs["nim"] == target_nim:
        print(f"Hasil pencarian NIM {target_nim}: {mhs['nama']} - {mhs['jurusan']}")

# Tampilkan semua nama mahasiswa dari jurusan tertentu
target_jurusan = "Teknik Geofisika"
print(f"Daftar mahasiswa jurusan {target_jurusan}:")
for mhs in daftar_mahasiswa:
    if mhs["jurusan"] == target_jurusan:
        print("-", mhs["nama"])

print("-" * 40)

# 2. Dictionary of list untuk nilai ujian tiap mahasiswa
nilai_kelas = {
    "Andi": [82, 90, 88],
    "Budi": [76, 84, 80],
    "Citra": [91, 95, 89]
}

total_semua_nilai = 0
jumlah_seluruh_data = 0

for nama, nilai in nilai_kelas.items():
    print(f"Nilai tertinggi {nama}: {max(nilai)}")
    total_semua_nilai += sum(nilai)
    jumlah_seluruh_data += len(nilai)

rata_rata_keseluruhan = total_semua_nilai / jumlah_seluruh_data
print(f"Rata-rata semua nilai di kelas: {rata_rata_keseluruhan:.2f}")

#Latihan Kombinasi 
# Inisialisasi list of dictionary
daftar_mahasiswa = [
    {"nama": "Andi", "nim": "2315001", "jurusan": "Teknik Geofisika"},
    {"nama": "Budi", "nim": "2315002", "jurusan": "Teknik Geologi"},
    {"nama": "Citra", "nim": "2315003", "jurusan": "Teknik Geofisika"},
    {"nama": "Dina", "nim": "2315004", "jurusan": "Teknik Pertambangan"}
]

# a. Cari mahasiswa berdasarkan NIM
target_nim = "2315002"
ditemukan = False

for mhs in daftar_mahasiswa:
    if mhs["nim"] == target_nim:
        print(f"Mahasiswa ditemukan -> Nama: {mhs['nama']}, Jurusan: {mhs['jurusan']}")
        ditemukan = True
        break

if not ditemukan:
    print(f"Mahasiswa dengan NIM {target_nim} tidak ditemukan.")

print("-" * 40)

# b. Tampilkan semua nama mahasiswa dari jurusan tertentu
target_jurusan = "Teknik Geofisika"
print(f"Daftar mahasiswa jurusan {target_jurusan}:")

for mhs in daftar_mahasiswa:
    if mhs["jurusan"] == target_jurusan:
        print("-", mhs["nama"])
    
# Inisialisasi dictionary of list
nilai_ujian = {
    "Andi": [82, 90, 88],
    "Budi": [76, 84, 80],
    "Citra": [91, 95, 89]
}

total_semua_nilai = 0
jumlah_seluruh_ujian = 0

# a. Tampilkan nilai tertinggi tiap mahasiswa
print("Nilai tertinggi per mahasiswa:")
for nama, daftar_nilai in nilai_ujian.items():
    nilai_tertinggi = max(daftar_nilai)
    print(f"- {nama}: {nilai_tertinggi}")
    
    # Akumulasi untuk menghitung rata-rata keseluruhan
    total_semua_nilai += sum(daftar_nilai)
    jumlah_seluruh_ujian += len(daftar_nilai)

# b. Hitung rata-rata semua nilai
rata_rata_keseluruhan = total_semua_nilai / jumlah_seluruh_ujian
print(f"\nRata-rata dari semua nilai ujian: {rata_rata_keseluruhan:.2f}")