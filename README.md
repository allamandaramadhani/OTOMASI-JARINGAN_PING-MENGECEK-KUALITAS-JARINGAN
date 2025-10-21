# OTOMASI-JARINGAN_PING-MENGECEK-KUALITAS-JARINGAN
Script Python untuk automasi monitoring kualitas jaringan via ping. Melakukan pengecekan packet loss dan latency, kompatibel dengan Windows dan Linux, serta memberikan evaluasi status koneksi secara real-time.

# 🔍 Ping Network Quality Checker

Program sederhana berbasis **Python** untuk mengecek **kualitas jaringan** ke alamat IP tertentu menggunakan perintah `ping`.  
Hasilnya menampilkan statistik seperti **persentase paket hilang** dan **waktu respon rata-rata**, serta memberikan **analisis otomatis** apakah koneksi baik, cukup, atau buruk.

---

## ⚙️ Fitur
- Menjalankan perintah `ping` secara otomatis (mendukung Windows dan Linux)
- Menampilkan hasil ping dengan format yang rapi
- Menganalisis:
  - Jumlah paket terkirim & diterima
  - Persentase kehilangan paket
  - Waktu respon rata-rata
- Memberikan penilaian kualitas jaringan (baik, cukup, buruk)
- Tersedia emoji indikator untuk hasil lebih mudah dibaca

---

1. buat file bernama: ping_checker.py
2. simpan lalu jalankan: python3 ping_checker.py

## Outputnya ##
🔍 Mengecek kualitas jaringan ke 172.16.45.35...

=== HASIL PING ===
Pinging 172.16.45.35 with 32 bytes of data:
Reply from 172.16.45.35: bytes=32 time=3ms TTL=128
Reply from 172.16.45.35: bytes=32 time=4ms TTL=128
...

=== ANALISIS ===
📊 Persentase paket hilang: 0%
⏱️ Waktu respon rata-rata: 4 ms
✅ Koneksi sangat baik (stabil dan cepat).


