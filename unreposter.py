import uiautomator2 as u2
import time
import random
import sys

# ================= KONFIGURASI =================
# Waktu Jeda (Detik)
MIN_JEDA = 1.5
MAX_JEDA = 3.5
# ===============================================

def acak_waktu(extra=0):
    """Memberi jeda waktu acak + extra detik"""
    waktu = random.uniform(MIN_JEDA, MAX_JEDA) + extra
    time.sleep(waktu)

def main():
    print("=== BOT UN-REPOST TIKTOK (METODE TEKAN TAHAN) ===")
    
    # Hubungkan ke HP
    try:
        d = u2.connect()
        info = d.info
        print(f"Terhubung ke: {info.get('productName')}")
    except Exception as e:
        print("Gagal terhubung. Pastikan USB Debugging aktif.")
        sys.exit()

    print("------------------------------------------")
    print("SIAP DIJALANKAN!")
    print("1. Buka Tab Repost di Profil TikTok kamu.")
    print("2. Buka video pertama.")
    print("3. Script akan Tekan Tahan -> Hapus Repost -> Swipe.")
    print("Tekan Ctrl+C untuk STOP.")
    print("------------------------------------------")
    
    time.sleep(3) # Waktu buat user pindah ke HP

    count = 0
    while True:
        try:
            count += 1
            print(f"\n[Video ke-{count}] Memproses...")

            # --- LANGKAH 1: TEKAN TAHAN DI TENGAH LAYAR ---
            # Koordinat 0.5, 0.5 (Tengah layar persis)
            # Durasi 1.0 detik (Long Press)
            d.long_click(0.5, 0.5, 1.0)
            
            # Tunggu menu pop-up muncul
            time.sleep(1.5)

            # --- LANGKAH 2: CARI MENU "REMOVE REPOST" ---
            # Kita cari teks yang cocok (bisa Inggris atau Indo)
            tombol_inggris = d(text="Remove repost")
            tombol_indo = d(text="Hapus posting ulang")

            if tombol_inggris.exists:
                print("   -> Ditemukan: 'Remove repost'")
                tombol_inggris.click()
                
                # Cek konfirmasi tambahan (kadang muncul pop up "Remove?")
                time.sleep(1)
                if d(text="Remove").exists:
                    d(text="Remove").click()

            elif tombol_indo.exists:
                print("   -> Ditemukan: 'Hapus posting ulang'")
                tombol_indo.click()
                
                # Cek konfirmasi tambahan
                time.sleep(1)
                if d(text="Hapus").exists:
                    d(text="Hapus").click()

            else:
                print("   -> Bukan video repost / Menu tidak ketemu.")
                # Kalau menu tidak ketemu, klik sembarang (atas layar) buat nutup menu
                d.click(0.5, 0.2)

            # --- LANGKAH 3: SWIPE KE VIDEO BERIKUTNYA ---
            time.sleep(1) # Jeda sebentar
            print("   -> Next video...")
            d.swipe(0.5, 0.8, 0.5, 0.2, duration=0.1)
            
            # --- LANGKAH 4: JEDA ACAK (ANTI BAN) ---
            acak_waktu()

        except KeyboardInterrupt:
            print("\nStop.")
            sys.exit()
        except Exception as e:
            print(f"Error: {e}")
            # Kalau error, coba swipe aja biar jalan terus
            d.swipe(0.5, 0.8, 0.5, 0.2)
            time.sleep(2)

if __name__ == "__main__":
    main()