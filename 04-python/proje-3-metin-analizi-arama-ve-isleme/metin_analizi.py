import time
import sys
import os

dosya_ad=input("Okumak istediğiniz metin dosyasının adının giriniz: ").strip()
klasor = os.path.dirname(__file__)
tam_yol = os.path.join(klasor, dosya_ad)

try:
    with open(tam_yol,"r",encoding="utf-8") as f:
        metin=f.read()
except FileNotFoundError:
    print(f"{dosya_ad} dosyası bulunamadı. Lütfen dosya adını kontrol ediniz.")
    sys.exit()

def analiz(metin):
    metin_kucuk=metin.replace("I","ı").replace("İ","i").lower( )
    metin_bol=metin_kucuk.split( )
    kelimeler=[]

    for i in metin_bol:
        kontrol=i.strip(".,!?;:()[]{}\"'")
        if kontrol:
            kelimeler.append(kontrol)
    
    kelime_sayisi=len(kelimeler)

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
    for c in metin_cumle:
        if c.strip():  
            cumleler.append(c)

    cumle_sayisi = len(cumleler)

    return ort_kelime_uzunl, kelime_sayisi, en_cok_kelime, en_cok_sayi,cumle_sayisi

print(analiz(metin))

