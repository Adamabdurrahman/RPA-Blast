import urllib.parse
import webbrowser
import time
import pyautogui

# --- DATA DUMMY ---
no_urut = 1
nama_bapak = "Fulan (Dummy)"
nama_anak = "Ahmad Dummy"
no_wa_asli = "085811810018"
status_peserta = "Peserta"

print("Memulai uji coba blast WA...")

# Format nomor WA ke standar internasional (62)
no_wa_kirim = no_wa_asli
if no_wa_kirim.startswith('0'):
    no_wa_kirim = '62' + no_wa_kirim[1:]

# --- TEMPLATE PESAN ---
pesan = f"""Assalamu’alaikum Warahmatullahi Wabarakatuh 

Bapak/Ibu, terima kasih sudah mendaftarkan putra/putrinya di Lomba Adzan 🙏

📌 Informasi Registrasi
▪️ Nomor Registrasi : {no_urut}
▪️ Status : {status_peserta} 

(Peserta dibatasi maksimal 10 orang. Jika nomor di atas 10, maka masuk waiting list dan berkesempatan menggantikan jika ada peserta yang berhalangan hadir / diskualifikasi.)

📋 Data Peserta
▪️ Nama Anak : {nama_anak}
▪️ Nama Wali : {nama_bapak}
▪️ No. WA : {no_wa_asli}

Jika ada data yang kurang sesuai, Silahkan hubungi nomor ini 

🕘 Informasi Acara
▪️ Waktu : 07.30 WIB
▪️ Diharapkan hadir tepat waktu
▪️ Berpakaian sopan dan rapi

Berikut kriteria penilaiannya:

📖 Makhraj & Tajwid (45%)
🎶 Irama & Suara (30%)
🕊️ Kelancaran (10%)
🕌 Adab & Penampilan (10%)
⭐ Bonus Doa Setelah Adzan (5%)

Semoga latihannya lancar dan siap tampil maksimal 💪

Wassalamu’alaikum Warahmatullahi Wabarakatuh
— Panitia Halal Bihalal 2026 —"""

# Ubah format pesan untuk URL
pesan_encoded = urllib.parse.quote(pesan)

# URL Scheme WhatsApp Desktop
link = f"whatsapp://send?phone={no_wa_kirim}&text={pesan_encoded}"

print(f"Membuka WA Desktop untuk mengirim pesan ke {no_wa_asli}...")

try:
    # Buka WhatsApp Desktop
    webbrowser.open(link)
    
    # WAKTU TUNGGU: Beri waktu 12 detik agar WA Desktop terbuka dan chat termuat
    # Jika saat dicoba pesan belum sempat terketik tapi keburu ke-Enter, naikkan angka ini (misal 15)
    time.sleep(12)
    
    # Tekan Enter untuk mengirim
    pyautogui.press('enter')
    
    print("Uji coba berhasil dikirim! Silakan cek WhatsApp Anda.")
    
except Exception as e:
    print(f"Terjadi kesalahan: {e}")