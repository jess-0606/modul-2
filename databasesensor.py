sensor_data = {
    "Sensor_A": [(1, 0.12), (2, 0.15), (3, 0.30)],
    "Sensor_B": [(1, 0.20), (2, 0.18), (3, 0.25)],
    "Sensor_C": [(1, 0.11), (2, 0.10), (3, 0.40)]
}

#1. Fungsi cari_amplitudo_maks(sensor_data) -> dictionary {sensor: amplitudo_maks}
def cari_amplitudo_maks(data):
    hasil_maks = {}
    for sensor, rekaman in data.items():
        # Ambil elemen indeks ke-1 (amplitudo) dari setiap tuple
        amplitudo_maks = max(amp for waktu, amp in rekaman)
        hasil_maks[sensor] = amplitudo_maks
    return hasil_maks

# 2. Fungsi untuk mencari waktu di mana amplitudo maksimum terjadi
def cari_waktu_amplitudo_maks(data):
    hasil_waktu = {}
    for sensor, rekaman in data.items():
        # Cari tuple dengan amplitudo maksimum
        waktu_terbaik, _ = max(rekaman, key=lambda item: item[1])
        hasil_waktu[sensor] = waktu_terbaik
    return hasil_waktu

# 3. Gabungkan hasilnya dan tampilkan laporan dalam bentuk list of dictionary
def buat_laporan_sensor(data):
    dict_amp = cari_amplitudo_maks(data)
    dict_waktu = cari_waktu_amplitudo_maks(data)
    
    laporan = []
    for sensor in data.keys():
        laporan.append({
            "sensor": sensor,
            "amplitudo_maks": dict_amp[sensor],
            "waktu_terjadi": dict_waktu[sensor]
        })
    return laporan

laporan_akhir = buat_laporan_sensor(sensor_data)
print("Laporan Database Sensor:")
for item in laporan_akhir:
    print(item)