import json
import os
import sys
import time

dosyaad=input(" Okumak istediğiniz JSON dosyasının adını giriniz: ").strip()
klasor = os.path.dirname(__file__)
tam_yol = os.path.join(klasor, dosyaad)
try:
    with open(tam_yol,"r",encoding="utf-8") as f:
        ceviri=(json.load(f))
except FileNotFoundError:
    print(f"{dosyaad} dosyası bulunamadı. Lütfen dosya adını kontrol ediniz.")
    sys.exit()
except (json.JSONDecodeError, KeyError):
    print("Hata: JSON formatı bozuk veya beklenen 'kume1'/'kume2' anahtarları eksik.")
    sys.exit()

kume1=set(ceviri["kume1"])
kume2=set(ceviri["kume2"])

def sureolcumu(kume1,islem,kume2):
    baslangic=time.perf_counter()
    sonuc=islem(kume1,kume2)
    bitis=time.perf_counter()
    return (bitis-baslangic,sonuc)


birlesimsure,birlesimsonuc=sureolcumu(kume1, lambda x, y: x | y, kume2)
kesisimsure,kesisimsonuc=sureolcumu(kume1, lambda x, y: x & y, kume2)
fark12sure,fark12sonuc=sureolcumu(kume1, lambda x, y: x - y, kume2)
fark21sure,fark21sonuc=sureolcumu(kume2, lambda x, y: x - y, kume1)

sure_listesi=[(birlesimsure,"birlesim islemi"),(kesisimsure,"kesisim islemi"),(fark12sure,"fark12 islemi"),(fark21sure,"fark21 islemi")]
sure_sirala=sorted(sure_listesi)

enhizli=sure_sirala[0][1]
enyavas=sure_sirala[-1][1]

tam_yol = os.path.join(klasor, "cikti.json")
with open(tam_yol, "w", encoding="utf-8") as f:
    json.dump({"birlesim": sorted(birlesimsonuc),
               "birlesim_sure": birlesimsure,
               "kesisim": sorted(kesisimsonuc),
               "kesisim_sure": kesisimsure,
               "fark12": sorted(fark12sonuc),
               "fark12_sure": fark12sure,
               "fark21": sorted(fark21sonuc),
               "fark21_sure":fark21sure}, f)

with open(tam_yol, "r+", encoding="utf-8") as f:
    icerik = f.read()
    f.seek(len(icerik) - 1)  
    f.write(f',\n    "en hizli islem": "{enhizli}",\n    "en yavas islem": "{enyavas}"\n}}')
    
