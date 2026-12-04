import time
import sys
import os

dosya_ad=input("Okumak istediğiniz metin dosyasının adının giriniz: ").strip()
klasor = os.path.dirname(__file__)
tam_yol = os.path.join(klasor, dosya_ad)

try:
    with open(tam_yol,"r",encoding="utf-8") as f:
        metin=f.read()
        metin=metin.split()
        metin=metin.strip(".,!?;:()[]{}\"'").replace("I","ı").replace("İ","i").lower( )
        print(len(metin))
        print(metin)
except FileNotFoundError:
    print(f"{dosya_ad} dosyası bulunamadı. Lütfen dosya adını kontrol ediniz.")
    sys.exit()
