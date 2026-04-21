import pandas as pd
import urllib.parse
import webbrowser
import time
import pyautogui
import re

print("Membaca data Excel dan memulai proses blast WA...")

# Membaca file Excel
df = pd.read_excel('Form Penilaian Lomba Adzan.xlsx', header=1)

# Membersihkan nama kolom
df.columns = df.columns.str.strip().str.replace('  ', ' ')

# Ambil data yang memiliki nomor WA saja
df = df.dropna(subset=['No Wali'])

# Looping untuk setiap kontak
for index, row in df.iterrows():
    try:
        no_urut = int(row['No'])
    except (ValueError, TypeError):
        continue  
        
    nama_bapak = str(row['Nama Bapak']).strip()
    nama_anak = str(row['Nama Anak']).strip()
    
    # === PERBAIKAN LOGIKA NOMOR WA ===
    no_wa_mentah = str(row['No Wali']).split('.')[0].strip()
    # Pastikan hanya mengambil karakter angka (membuang spasi/strip jika ada di Excel)
    no_wa_bersih = ''.join(filter(str.isdigit, no_wa_mentah))
    
    # Tambahkan kode negara 62 dengan benar
    if no_wa_bersih.startswith('0'):
        no_wa_kirim = '62' + no_wa_bersih[1:]
    elif no_wa_bersih.startswith('8'): # Jika angka 0 hilang terpotong Excel
        no_wa_kirim = '62' + no_wa_bersih
    else:
        no_wa_kirim = no_wa_bersih # Fallback jika sudah pakai 62
    # =================================
        
    # Logika status
    status_peserta = "Peserta" if no_urut <= 10 else "Waiting List"
        
    # Template Pesan
    pesan = f"""Assalamu’alaikum Warahmatullahi Wabarakatuh 

Bapak/Ibu, terima kasih sudah mendaftarkan putra/putrinya di Lomba Adzan 🙏

📌 Informasi Registrasi
▪️ Nomor Registrasi : {no_urut}
▪️ Status : {status_peserta} 

(Peserta dibatasi maksimal 10 orang. Jika nomor di atas 10, maka masuk waiting list dan berkesempatan menggantikan jika ada peserta yang berhalangan hadir / diskualifikasi.)

📋 Data Peserta
▪️ Nama Anak : {nama_anak}
▪️ Nama Wali : {nama_bapak}
▪️ No. WA : {no_wa_bersih}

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
    
    pesan_encoded = urllib.parse.quote(pesan)
    link = f"whatsapp://send?phone={no_wa_kirim}&text={pesan_encoded}"
    
    print(f"[{no_urut}] Membuka WA Desktop untuk mengirim pesan ke Bapak {nama_bapak} ({no_wa_kirim})...")
    
    try:
        webbrowser.open(link)
        time.sleep(12)
        pyautogui.press('enter')
        
        print(f"Pesan ke {nama_bapak} berhasil diproses.\n")
        time.sleep(5)
        
    except Exception as e:
        print(f"Terjadi kesalahan saat memproses {nama_bapak}: {e}\n")

print("Proses blast WA selesai seluruhnya!")