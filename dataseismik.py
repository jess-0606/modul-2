survey = {
    "Survey_A": [
        {"trace_id": 1, "receiver": "R1", "offset": 100, "QC_flag": "OK"},
        {"trace_id": 2, "receiver": "R2", "offset": 150, "QC_flag": "OK"},
        {"trace_id": 3, "receiver": "R3", "offset": 200, "QC_flag": "BAD"}
    ],
    "Survey_B": [
        {"trace_id": 4, "receiver": "R1", "offset": 120, "QC_flag": "OK"},
        {"trace_id": 5, "receiver": "R4", "offset": 250, "QC_flag": "OK"},
        {"trace_id": 6, "receiver": "R2", "offset": 300, "QC_flag": "BAD"}
    ]
}

# 1. Tampilkan semua trace_id yang memiliki QC_flag = BAD
bad_traces = []
for nama_survey, traces in survey.items():
    for trace in traces:
        if trace["QC_flag"] == "BAD":
            bad_traces.append(trace["trace_id"])
print("1. Trace ID dengan QC_flag = BAD:", bad_traces)

# 2. Hitung jumlah total trace dari seluruh survey
total_trace = sum(len(traces) for traces in survey.values())
print("2. Total trace dari seluruh survey:", total_trace)

# 3. Cari survey yang memiliki jumlah trace paling banyak
max_jumlah = max(len(traces) for traces in survey.values())
survey_terbanyak = [nama for nama, traces in survey.items() if len(traces) == max_jumlah]
print(f"3. Survey dengan trace paling banyak ({max_jumlah} trace):", survey_terbanyak)

# 4. Buat set berisi semua receiver unik dari seluruh survey
receiver_unik = set()
for traces in survey.values():
    for trace in traces:
        receiver_unik.add(trace["receiver"])
print("4. Set receiver unik:", receiver_unik)

# 5. Buat dictionary baru berisi {"receiver": jumlah_trace} untuk menghitung frekuensi
frekuensi_receiver = {}
for traces in survey.values():
    for trace in traces:
        rec = trace["receiver"]
        frekuensi_receiver[rec] = frekuensi_receiver.get(rec, 0) + 1
print("5. Frekuensi kemunculan receiver:", frekuensi_receiver)