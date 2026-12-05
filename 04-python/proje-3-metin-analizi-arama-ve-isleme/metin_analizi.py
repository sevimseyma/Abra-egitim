import time
import sys
import os
import re

klasor = os.path.dirname(__file__)
while True:
    girdi=input("Analiz edilecek dosyanın adını (örn: metin.txt) veya metni giriniz: ").strip()
    if not girdi:
            print("Boş giriş yaptınız, lütfen tekrar deneyiniz.\n")
            continue

    olasi_yol = os.path.join(klasor, girdi)

    if girdi.endswith(".txt") or os.path.isfile(olasi_yol):
        try:
            with open(olasi_yol, "r", encoding="utf-8") as f:
                metin = f.read()
            tam_yol = olasi_yol
            dosyadan_mi = True
            break
        except FileNotFoundError:
            print(f"'{girdi}' dosyası bulunamadı. Lütfen dosya adını kontrol ediniz.\n")
    else:
        metin = girdi
        dosyadan_mi = False
        break

def analiz(metin):
    metin_kucuk=metin.replace("I","ı").replace("İ","i").lower( )
    metin_bol=metin_kucuk.split( )
    kelimeler=[]

    for i in metin_bol:
        kontrol=i.strip(".,!?;:()[]{}\"'")
        if kontrol:
            kelimeler.append(kontrol)
    
    kelime_sayisi=len(kelimeler)
    if kelime_sayisi == 0: return [], 0, 0, "-", 0, 0

    harf_sayisi=0
    for i in kelimeler:
        harf_sayisi+=len(i)

    ort_kelime_uzunl=round(harf_sayisi/kelime_sayisi, 2)

    frekans={}
    for i in kelimeler:
        frekans[i]=frekans.get(i,0)+1

    en_cok_kelime = max(frekans, key=frekans.get)
    en_cok_sayi = frekans[en_cok_kelime]

    metin_cumle = metin.replace("?", ".").replace("!", ".").split(".")
    cumleler = []
    for i in metin_cumle:
        if i.strip():  
            cumleler.append(i)

    cumle_sayisi = len(cumleler)

    return kelimeler,ort_kelime_uzunl, kelime_sayisi, en_cok_kelime, en_cok_sayi,cumle_sayisi

baslangic=time.perf_counter()
kelimeler, ort_kelime_uzunl, kelime_sayisi, en_cok_kelime, en_cok_sayi, cumle_sayisi = analiz(metin)
analiz_suresi = round(time.perf_counter() - baslangic,8)

aranan=input("Aramak istediğiniz kelimeyi giriniz: ").strip().replace("I","ı").replace("İ","i").lower()
baslangic=time.perf_counter()
eslesme_sayisi=kelimeler.count(aranan)
arama_suresi = round(time.perf_counter() - baslangic,8)

degistirme_suresi=0
yeni_kelime="-"

if eslesme_sayisi>0:
    while True:
        cevap=input(f"{aranan} kelimesi metin içerisinde {eslesme_sayisi} kez geçmektedir. Bu kelimeyi değiştirmek ister misiniz? (e/h) ").strip().lower()
        if cevap in ("e", "h"):
            break
        print("Lütfen sadece 'e' veya 'h' giriniz.")
    
    if cevap =="e":
        yeni_kelime=input("Yeni kelimeyi giriniz: ").strip().replace("I","ı").replace("İ","i").lower()
        baslangic=time.perf_counter()
        degisen_metin, degistirilen_sayi = re.subn(rf"\b{re.escape(aranan)}\b", yeni_kelime, metin, flags=re.IGNORECASE)
        if dosyadan_mi:
            with open(tam_yol,"w",encoding="utf-8") as f:
                f.write(degisen_metin)
        degistirme_suresi = round(time.perf_counter() - baslangic,8)
        print(f"{aranan} kelimesi {yeni_kelime} kelimesi ile değiştirildi.")
        if not dosyadan_mi:
            print(f"Güncel Metin:\n {degisen_metin}")
    elif cevap =="h":
        print("Kelime değiştirilmedi.")
else:
    print(f"{aranan} kelimesi metin içerisinde bulunamadı.")
    cevap="h"
if not dosyadan_mi and cevap == "h":
    print(f"\nOrijinal Metin:\n{metin}")

islem_listesi = [
    (analiz_suresi, "Analiz"),
    (arama_suresi, "Arama")
]
if degistirme_suresi > 0:
    islem_listesi.append((degistirme_suresi, "Kelime Değiştirme"))

en_uzun_islems, en_uzun_islem = max(islem_listesi)
en_kisa_islems, en_kisa_islem = min(islem_listesi)

rapor_yolu=os.path.join(klasor,"operation_report.txt")
with open(rapor_yolu,"w",encoding="utf-8") as f:
    f.write(f"### Metin Analizi Raporu ###\n")
    f.write(f"Toplam Kelime Sayısı: {kelime_sayisi}\n")
    f.write(f"Ortalama Kelime Uzunluğu: {ort_kelime_uzunl}\n")
    f.write(f"En Çok Geçen Kelime: '{en_cok_kelime}' ({en_cok_sayi} kez)\n")
    f.write(f"Toplam Cümle Sayısı: {cumle_sayisi}\n")
    f.write(f"Aranan Kelime: {aranan}\n")
    f.write(f"Aranan Kelimenin Metin İçindeki Sayısı: {eslesme_sayisi}\n")
    f.write(f"Değiştirilen Kelime: {yeni_kelime}\n")
    f.write(f"Degistirilen Kelime Sayisi: {eslesme_sayisi if cevap == 'e' else 0}\n\n")
    f.write("### Islem Sureleri ###\n")
    f.write(f"Analiz Süresi: {analiz_suresi:.6f} saniye\n")
    f.write(f"Kelime arama Süresi: {arama_suresi:.6f} saniye\n")
    f.write(f"Kelime değiştirme süresi: {degistirme_suresi:.6f} saniye\n" )
    f.write(f"\nEn uzun işlem : {en_uzun_islem}={en_uzun_islems:.6f} saniye\n")
    f.write(f"En kısa işlem : {en_kisa_islem}={en_kisa_islems:.6f} saniye\n")



