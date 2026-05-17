import hashlib
import os

def metin_hashle():
    metin = input("Hash üretilecek metni giriniz: ")

    if metin == "":
        print("Boş metin girdiniz.")
        return

    md5_hash = hashlib.md5(metin.encode()).hexdigest()
    sha256_hash = hashlib.sha256(metin.encode()).hexdigest()

    print("\nMD5 Hash:")
    print(md5_hash)

    print("\nSHA256 Hash:")
    print(sha256_hash)

    kaydet(md5_hash, sha256_hash)


def dosya_hashle():
    dosya_yolu = input("Dosya yolunu giriniz: ")

    if not os.path.exists(dosya_yolu):
        print("Dosya bulunamadı.")
        return

    md5 = hashlib.md5()
    sha256 = hashlib.sha256()

    with open(dosya_yolu, "rb") as dosya:
        while True:
            veri = dosya.read(4096)
            if not veri:
                break
            md5.update(veri)
            sha256.update(veri)

    md5_hash = md5.hexdigest()
    sha256_hash = sha256.hexdigest()

    print("\nDosyanın MD5 Hash Değeri:")
    print(md5_hash)

    print("\nDosyanın SHA256 Hash Değeri:")
    print(sha256_hash)

    kaydet(md5_hash, sha256_hash)


def hash_karsilastir():
    hash1 = input("Birinci hash değerini giriniz: ")
    hash2 = input("İkinci hash değerini giriniz: ")

    if hash1 == hash2:
        print("Hash değerleri aynı. Veri değişmemiştir.")
    else:
        print("Hash değerleri farklı. Veri değiştirilmiş olabilir.")


def kaydet(md5_hash, sha256_hash):
    with open("hash_kayitlari.txt", "a", encoding="utf-8") as dosya:
        dosya.write("MD5: " + md5_hash + "\n")
        dosya.write("SHA256: " + sha256_hash + "\n")
        dosya.write("--------------------------\n")

    print("\nHash değerleri hash_kayitlari.txt dosyasına kaydedildi.")


while True:
    print("\n--- HASH ÜRETİCİ ---")
    print("1 - Metin Hashle")
    print("2 - Dosya Hashle")
    print("3 - Hash Karşılaştır")
    print("4 - Çıkış")

    secim = input("Seçiminizi yapınız: ")

    if secim == "1":
        metin_hashle()

    elif secim == "2":
        dosya_hashle()

    elif secim == "3":
        hash_karsilastir()

    elif secim == "4":
        print("Programdan çıkılıyor...")
        break

    else:
        print("Geçersiz seçim yaptınız.")