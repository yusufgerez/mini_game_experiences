import os
import time

# Fonksiyon adını senin istediğin gibi 'temizle' yaptık
def temizle():
    # İşletim sistemine göre terminali temizler (Windows: cls, Mac/Linux: clear)
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" * 50)

def iki_kisilik_oyun():
    print("🎮 2 Kişilik Kelime Tahmin Oyununa Hoş Geldiniz! 🎮")
    
    BASLANGIC_PUANLARI = {"Oyuncu 1": 1453, "Oyuncu 2": 857}
    puanlar = BASLANGIC_PUANLARI.copy()
    
    soran = "Oyuncu 1"
    tahmin_eden = "Oyuncu 2"
    
    while True:
        print("\n" + "="*40)
        print("🏆 GÜNCEL SKOR TABLOSU 🏆")
        print(f"Oyuncu 1: {puanlar['Oyuncu 1']} Puan | Oyuncu 2: {puanlar['Oyuncu 2']} Puan")
        print("="*40)
        
        print(f"\nSıra {soran}'de! Lütfen {tahmin_eden} ekrana bakmasın. 🙈")
        
        # Kelime ve ipucu alma
        while True:
            kelime = input(f"{soran}, soracağın kelimeyi gir: ").strip().lower()
            ipucu = input("Bu kelime için rakibine bir ipucu ver: ").strip()
            if kelime and ipucu:
                break
            print("⚠️ Kelime ve ipucu boş bırakılamaz! Tekrar girin.\n")
        
        print("\nKelime kaydedildi! Ekran temizleniyor...")
        time.sleep(2)
        temizle()  # Artık direkt fonksiyon adıyla çağırıyorsun
        
        # Tahmin aşaması
        print(f"🎯 Sıra {tahmin_eden}'de! Kelimeyi bilmek için 5 hakkın var.")
        print(f"💡 İpucu: {ipucu}")
        print(f"🔤 Aranan kelime tam {len(kelime)} harfli.")
        
        hak = 5
        bildi_mi = False
        
        while hak > 0:
            print(f"\n❤️ Kalan Hakkın: {hak}")
            tahmin = input(f"{tahmin_eden}, tahminin nedir? ").strip().lower()
            
            if not tahmin:
                print("⚠️ Lütfen boş bırakma!")
                continue
                
            if tahmin == kelime:
                print(f"🎉 MÜKEMMEL! {tahmin_eden} doğru bildi! (+571 Puan)")
                puanlar[tahmin_eden] += 571
                bildi_mi = True
                break
            else:
                hak -= 1
                if hak > 0:
                    print("❌ Yanlış tahmin! Tekrar dene.")
        
        if not bildi_mi:
            print(f"💀 Maalesef {tahmin_eden} bilemedi! Hakkın bitti.")
            print(f"Doğru kelime: '{kelime}' (-610 Puan)")
            puanlar[tahmin_eden] -= 610
            
        # Rolleri Değiştir
        soran, tahmin_eden = tahmin_eden, soran
        
        # Oyun Sonu Menüsü
        print("\n" + "="*40)
        print("⚙️ OYUN SONU SEÇENEKLERİ")
        print("👉 'yeni oyun' : Mevcut skorlarla sonraki tura geç")
        print("👉 'temizle'   : Ekranı ve puanları sıfırla, sıfırdan başla")
        print("👉 Herhangi bir tuş : Oyundan çık")
        print("="*40)
        
        secim = input("Seçiminiz: ").strip().lower()
        
        if secim == "temizle":
            temizle()  # Ekranı temizler
            puanlar = BASLANGIC_PUANLARI.copy()
            soran = "Oyuncu 1"
            tahmin_eden = "Oyuncu 2"
            print("🧹 EKRAN VE PUANLAR TEMİZLENDİ! Yeni oyun başlangıç puanlarıyla kuruldu.\n")
        elif secim == "yeni oyun":
            print("🔄 Yeni oyun başlatılıyor...\n")
        else:
            print("\n🏁 OYUN BİTTİ! FİNAL SKORLARI 🏁")
            print(f"Oyuncu 1: {puanlar['Oyuncu 1']} Puan")
            print(f"Oyuncu 2: {puanlar['Oyuncu 2']} Puan")
            print("Oynadığınız için teşekkürler!")
            break

# Oyunu başlat
if __name__ == "__main__":
    iki_kisilik_oyun()