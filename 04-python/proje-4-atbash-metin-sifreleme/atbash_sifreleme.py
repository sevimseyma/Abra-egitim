import time
import os

kucuk=["a", "b", "c", "ç", "d", "e", "f", "g", "ğ", "h", "ı", "i", "j", "k", "l", "m", "n", "o", "ö", "p", "r", "s", "ş", "t", "u", "ü", "v", "y", "z"]
ters_kucuk=kucuk[::-1]

buyuk=["A", "B", "C", "Ç", "D", "E", "F", "G", "Ğ", "H", "I", "İ", "J", "K", "L", "M", "N", "O", "Ö", "P", "R", "S", "Ş", "T", "U", "Ü", "V", "Y", "Z"]
ters_buyuk=buyuk[::-1]

klasor = os.path.dirname(__file__)
while True:
    dosya_ad=input("Şifrelemek istediğinin dosyanın adını giriniz: ").strip()
    if not dosya_ad:continue
    tam_yol = os.path.join(klasor, dosya_ad)
    try:
        with open(tam_yol,"r",encoding="utf-8") as f:
            metin=f.read()
            break
    except FileNotFoundError:
                print(f"'{dosya_ad}' dosyası bulunamadı. Lütfen dosya adını kontrol ediniz.\n")

eslesme={}
for i in range(len(kucuk)):
    eslesme[kucuk[i]]=ters_kucuk[i]
    eslesme[buyuk[i]]=ters_buyuk[i]

def atbash(metin):
    sonuc=[]

    for karakter in (metin):

        sonuc.append(eslesme.get(karakter,karakter))
    
    return "".join(sonuc)
baslangic=time.perf_counter()
sifreli_metin=atbash(metin)
sifreleme_suresi=round(time.perf_counter()-baslangic,8)

tam_yol=os.path.join(klasor,"sifrelenmis_metin.txt")
with open (tam_yol,"w+",encoding="utf-8") as f:
    f.write(sifreli_metin)
    f.seek(0) 
    sifreli_metin=f.read()

baslangic=time.perf_counter()
cozulmus_metin=atbash(sifreli_metin)
cozme_suresi=round(time.perf_counter()-baslangic,8)

tam_yol=os.path.join(klasor,"cozulmus_metin.txt")
with open (tam_yol,"w+",encoding="utf-8") as f:
    f.write(cozulmus_metin)
    f.seek(0)
    cozulmus_metin=f.read()

if metin==cozulmus_metin:
     dogrulama=("Doğru:)")
else:
     dogrulama=("Hatalı!")


tam_yol=os.path.join(klasor,"operation_report.txt")
with open(tam_yol,"w",encoding="utf-8") as f:
    f.write("### Atbash Şifreleme ve Çözme Raporu ###\n")
    f.write("1. İşlem Türü: Atbash Şifreleme\n")
    f.write(f"   Giriş Dosyası: {dosya_ad}\n")
    f.write("   Çıkış Dosyası: sifrelenmis_metin.txt\n")
    f.write(f"   İşlem Süresi: {sifreleme_suresi:.6f} saniye\n\n")
    f.write("2. İşlem Türü: Atbash Şifre Çözme\n")
    f.write("   Giriş Dosyası: sifrelenmis_metin.txt\n")
    f.write("   Çıkış Dosyası: cozulmus_metin.txt\n")
    f.write(f"   İşlem Süresi: {cozme_suresi:.6f} saniye\n\n")
    f.write(f"Bütünlük Doğrulaması: {dogrulama}\n")