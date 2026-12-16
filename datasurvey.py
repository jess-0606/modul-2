data_survei = {
    "Survey_Alpha": {
        "seismik": [
            {"trace_id": 1, "offset": 120, "QC_flag": "OK"},
            {"trace_id": 2, "offset": 300, "QC_flag": "BAD"}
        ],
        "gravitasi": [
            {"point_id": "G1", "nilai": 9.81},
            {"point_id": "G2", "nilai": 9.75}
        ],
        "magnetik": [
            {"point_id": "M1", "nilai": 48.5},
            {"point_id": "M2", "nilai": 49.0}
        ]
    },
    "Survey_Beta": {
        "seismik": [
            {"trace_id": 3, "offset": 200, "QC_flag": "OK"},
            {"trace_id": 4, "offset": 250, "QC_flag": "OK"}
        ],
        "gravitasi": [
            {"point_id": "G3", "nilai": 9.70},
            {"point_id": "G4", "nilai": 9.65}
        ],
        "magnetik": [
            {"point_id": "M3", "nilai": 50.2},
            {"point_id": "M4", "nilai": 49.8}
        ]
    }
}

# 1. QC Data Seismik
def qc_seismik(data, ambang_offset):
    laporan = {}
    for nama_survei, kategori in data.items():
        total_ok = 0
        total_bad = 0
        for trace in kategori["seismik"]:
            # Tandai BAD bila offset > ambang_offset
            if trace["offset"] > ambang_offset:
                trace["QC_flag"] = "BAD"
            
            # Hitung total OK dan BAD per survey
            if trace["QC_flag"] == "OK":
                total_ok += 1
            elif trace["QC_flag"] == "BAD":
                total_bad += 1
                
        laporan[nama_survei] = {"OK": total_ok, "BAD": total_bad}
    return laporan

# 2. Statistik Gravitasi
def statistik_gravitasi(data):
    rata_rata_survei = {}
    semua_nilai_grav = []
    
    for nama_survei, kategori in data.items():
        nilai_list = [titik["nilai"] for titik in kategori["gravitasi"]]
        rata_rata_survei[nama_survei] = sum(nilai_list) / len(nilai_list)
        semua_nilai_grav.extend(nilai_list)
        
    return {
        "rata_rata_per_survey": rata_rata_survei,
        "gravitasi_terendah": min(semua_nilai_grav),
        "gravitasi_tertinggi": max(semua_nilai_grav)
    }

# 3. Analisis Magnetik
def analisis_magnetik(data):
    # Gabungkan semua nilai magnetik dari seluruh survey ke dalam satu list
    semua_magnetik = []
    for kategori in data.values():
        for titik in kategori["magnetik"]:
            semua_magnetik.append(titik["nilai"])
            
    # Gunakan set untuk mencari nilai unik, lalu urutkan
    nilai_unik = set(semua_magnetik)
    nilai_unik_terurut = sorted(nilai_unik)
    return nilai_unik_terurut

# Eksekusi dan tampilkan hasil seluruh fungsi
print("1. Laporan QC Seismik (ambang offset = 220):")
print(qc_seismik(data_survei, 220))

print("\n2. Statistik Gravitasi:")
print(statistik_gravitasi(data_survei))

print("\n3. Nilai Unik Magnetik Terurut:")
print(analisis_magnetik(data_survei))