import pyautogui
import keyboard
import time
import random
import sys

# ================= KONFIGURASI =================
# Jeda waktu antar video (detik)
MIN_JEDA = 2.0
MAX_JEDA = 4.0
# ===============================================

def main():
    print("=== PC AUTO CLICKER (TIKTOK UNSAVE) ===")
    print("Cara pakai:")
    print("1. Buka TikTok di Chrome (Laptop), buka video pertama di tab Favorit.")
    print("2. Arahkan kursor MOUSE kamu tepat di atas tombol Bookmark/Save.")
    print("3. JANGAN KLIK, cukup taruh mouse di situ.")
    print("4. Tekan tombol 'S' di keyboard untuk MULAI.")
    print("---------------------------------------")
    print("Menunggu kamu menekan 'S'...")

    # Tunggu user siap
    keyboard.wait('s')
    
    # Kunci posisi mouse saat ini
    target_x, target_y = pyautogui.position()
    print(f"Posisi terkunci di: X={target_x}, Y={target_y}")
    print("Tekan dan tahan 'Q' untuk BERHENTI.")
    print("Mulai dalam 3 detik...")
    time.sleep(3)

    count = 0
    while True:
        try:
            # Cek kalau user mau stop
            if keyboard.is_pressed('q'):
                print("\nStop oleh pengguna.")
                break

            count += 1
            print(f"[Video ke-{count}]")

            # 1. KLIK UNSAVE
            pyautogui.click(target_x, target_y)
            print("   -> Klik Mouse")
            
            # 2. NEXT VIDEO (Tombol Panah Bawah)
            time.sleep(0.5)
            pyautogui.press('down')
            print("   -> Scroll Bawah")

            # 3. JEDA (Anti Spam)
            waktu_tunggu = random.uniform(MIN_JEDA, MAX_JEDA)
            print(f"   -> Menunggu {waktu_tunggu:.1f} detik...")
            time.sleep(waktu_tunggu)

        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()