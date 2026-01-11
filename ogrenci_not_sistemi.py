# Öğrenci Not Sistemi

ogrenciler = {}

# ---------------- DOSYA ----------------

def dosyadan_yukle():
    try:
        with open("ogrenciler.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                isim, notlar_str = satir.strip().split(":")
                notlar = eval(notlar_str)
                ogrenciler[isim] = notlar
    except FileNotFoundError:
        pass


def dosyaya_kaydet():
    with open("ogrenciler.txt", "w", encoding="utf-8") as dosya:
        for isim, notlar in ogrenciler.items():
            dosya.write(f"{isim}:{notlar}\n")

# ---------------- TEMEL ----------------

def ogrenci_ekle(isim):
    if isim in ogrenciler:
        print("Bu öğrenci zaten var")
    else:
        ogrenciler[isim] = []


def ogrenci_sil(isim):
    if isim in ogrenciler:
        del ogrenciler[isim]
        print(isim, "silindi")
    else:
        print("Öğrenci bulunamadı")


def not_ekle(isim, notu):
    if isim not in ogrenciler:
        print("❌ Öğrenci yok")
        return

    if notu < 0 or notu > 100:
        print("❌ Not 0-100 arası olmalı")
        return

    ogrenciler[isim].append(notu)


def ortalama_hesapla(isim):
    notlar = ogrenciler[isim]
    return sum(notlar) / len(notlar)


def durum_goster(isim):
    ort = ortalama_hesapla(isim)
    if ort >= 50:
        print(isim, "Başarılı")
    else:
        print(isim, "Başarısız")

# ---------------- EXTRA ----------------

def en_basarili_ogrenci():
    if not ogrenciler:
        print("Henüz öğrenci yok")
        return

    en_yuksek = -1
    en_iyi = ""

    for isim in ogrenciler:
        if ogrenciler[isim]:
            ort = ortalama_hesapla(isim)
            if ort > en_yuksek:
                en_yuksek = ort
                en_iyi = isim

    print("En başarılı öğrenci:", en_iyi)
    print("Ortalama:", en_yuksek)


def notlari_goster(isim):
    if isim not in ogrenciler:
        print("❌ Öğrenci yok")
        return

    for notu in ogrenciler[isim]:
        print(notu, ":", "*" * (notu // 5))

# ---------------- MENÜ ----------------

dosyadan_yukle()

while True:
    print("\n1- Öğrenci Ekle")
    print("2- Not Ekle")
    print("3- Ortalama Göster")
    print("4- Durum Göster")
    print("5- Öğrenci Sil")
    print("6- En Başarılı Öğrenci")
    print("7- Notları Grafik Göster")
    print("8- Çıkış")

    secim = input("Seçim: ")

    if secim == "1":
        isim = input("İsim: ")
        ogrenci_ekle(isim)

    elif secim == "2":
        isim = input("İsim: ")
        notu = int(input("Not: "))
        not_ekle(isim, notu)

    elif secim == "3":
        isim = input("İsim: ")
        print(ortalama_hesapla(isim))

    elif secim == "4":
        isim = input("İsim: ")
        durum_goster(isim)

    elif secim == "5":
        isim = input("İsim: ")
        ogrenci_sil(isim)

    elif secim == "6":
        en_basarili_ogrenci()

    elif secim == "7":
        isim = input("İsim: ")
        notlari_goster(isim)

    elif secim == "8":
        dosyaya_kaydet()
        print("Kaydedildi, çıkılıyor...")
        break
