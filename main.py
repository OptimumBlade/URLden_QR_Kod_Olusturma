import qrcode
import os

def qr_kod_olustur():
    print("------------------------------------------")
    print("   QR KOD OLUŞTURUCU - HOŞ GELDİNİZ")
    print("------------------------------------------")
    
    # Kullanıcıdan veri alıyoruz (Link veya Metin)
    veri = input("QR Koda dönüştürülecek linki veya metni girin: ")
    
    # Dosya ismini belirliyoruz
    dosya_ismi = input("Resim dosyası ne olarak kaydedilsin? (Örn: benim_qr): ")
    if not dosya_ismi.endswith(".png"):
        dosya_ismi += ".png"
        
    print("\nQR Kod oluşturuluyor, lütfen bekleyin...")

    # QR Kodu oluşturan sihirli kısım
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    qr.add_data(veri)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    # Kaydetme işlemi
    img.save(dosya_ismi)
    
    print(f"\nHarika! '{dosya_ismi}' başarıyla oluşturuldu.")
    print(f"Dosya şu konumda: {os.getcwd()}")
    print("------------------------------------------")

if __name__ == "__main__":
    qr_kod_olustur()
