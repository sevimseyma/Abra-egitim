import zmq
import os
import json

dosya_yolu = os.path.join(os.path.dirname(__file__), "ornek.json")


def kitaplari_yukle():
    if not os.path.exists(dosya_yolu):
        return []
    with open(dosya_yolu, "r", encoding="utf-8") as f:
        return json.load(f)


def kitaplari_kaydet(liste):
    with open(dosya_yolu, "w", encoding="utf-8") as f:
        json.dump(liste, f, ensure_ascii=False, indent=2)

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")
print("SUNUCU DİNLİYOR...")

while True:
    istek = socket.recv_json()
    islem = istek.get("islem")
    kitaplar = kitaplari_yukle()

    if islem == "listele":
        cevap = {"durum": "ok", "mesaj": "Kitaplar listelendi", "kitaplar": kitaplar}

    elif islem == "ekle":
        yeni_kitap = {
            "isbn": istek["isbn"],
            "ad": istek["ad"],
            "yazar": istek["yazar"],
            "adet": int(istek["adet"]),
            "toplam_adet": int(istek["adet"])
        }
        kitaplar.append(yeni_kitap)
        kitaplari_kaydet(kitaplar)
        cevap = {"durum": "ok", "mesaj": "Yeni kitap eklendi", "kitaplar": kitaplar}

    elif islem=="ara":
        kelime=istek.get("kelime","").lower()
        bulunanlar=[]
        for kitap in kitaplar:
            if kelime in kitap["ad"].lower() or kelime in kitap["yazar"].lower():
                bulunanlar.append(kitap)
                
        if len(bulunanlar) > 0:
            cevap={"durum": "ok", "mesaj": "Arama tamamlandı", "kitaplar" :bulunanlar}

        else:cevap={"durum": "hata","mesaj": f" '{kelime}' bulunamadı.", "kitaplar" :[]}

    elif islem=="odunc_al":
        isbn=istek.get("isbn","")
        cevap = {"durum": "hata", "mesaj": "Kitap bulunamadı."}
        for kitap in kitaplar:
            if isbn==kitap["isbn"] and kitap["adet"]==0:
                cevap = {"durum": "hata", "mesaj": "Stokta kitap kalmamış."}
                break
            
            elif isbn==kitap["isbn"] and kitap["adet"]>0:
                kitap["adet"]-=1
                kitaplari_kaydet(kitaplar)
                cevap = {"durum": "ok", "mesaj": "Ödünç alma işlemi başarıyla tamamlandı.","kitaplar": kitaplar}
                break
        
    elif islem=="iade_et":
         isbn=istek.get("isbn","")
         for kitap in kitaplar:
            if isbn==kitap["isbn"]:
                if kitap["adet"] < kitap["toplam_adet"]:
                    kitap["adet"] += 1
                    kitaplari_kaydet(kitaplar)
                    cevap = {"durum": "ok", "mesaj": "İade işlemi tamamlandı.", "kitaplar": kitaplar}
                else:
                    cevap = {"durum": "hata", "mesaj": "Bu kitabın tüm kopyaları zaten kütüphanede!"}
        
    else:
        cevap = {"durum": "hata", "mesaj": "Bilinmeyen işlem"}

    socket.send_json(cevap)  