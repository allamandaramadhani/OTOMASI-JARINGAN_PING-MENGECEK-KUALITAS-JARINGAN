import os
import platform
import re
import time

# --- Konfigurasi target IP ---
target_ip = "172.16.45.35"

print(f"🔍 Mengecek kualitas jaringan ke {target_ip}...\n")
print("=== HASIL PING ===")

# Menentukan perintah ping sesuai OS
param = "-n" if platform.system().lower() == "windows" else "-c"
command = f"ping {param} 5 {target_ip}"

# Jalankan ping dan ambil hasilnya
ping_output = os.popen(command).read()
print(ping_output)

# --- Analisis hasil ping ---
# Ambil jumlah paket terkirim dan diterima
sent_match = re.search(r"Sent = (\d+)|(\d+) packets transmitted", ping_output)
recv_match = re.search(r"Received = (\d+)|(\d+) received", ping_output)
time_match = re.search(r"Average = (\d+)ms|= ([0-9.]+)/", ping_output)

# Default nilai
sent = int(sent_match.group(1) or sent_match.group(2) or 0)
recv = int(recv_match.group(1) or recv_match.group(2) or 0)
avg_time = float(time_match.group(1) or time_match.group(2) or 0)

# Hitung statistik
loss = ((sent - recv) / sent) * 100 if sent > 0 else 0

# Tampilkan analisis
print("=== ANALISIS ===")
print(f"📊 Persentase paket hilang: {loss:.0f}%")
print(f"⏱️ Waktu respon rata-rata: {avg_time:.0f} ms")

if loss == 0 and avg_time < 10:
    print("✅ Koneksi sangat baik (stabil dan cepat).")
elif loss < 10:
    print("⚠️ Koneksi cukup baik, ada sedikit kehilangan paket.")
else:
    print("❌ Koneksi buruk, banyak paket hilang.")
