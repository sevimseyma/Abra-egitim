import sys
import zmq
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox,QDialog, QFormLayout
)

class KitapEkleDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Yeni Kitap Ekle")
        self.resize(300, 180)

        form = QFormLayout()
        self.isbn_kutusu = QLineEdit()
        self.isbn_kutusu.setMaxLength(13)  # Kutuya en fazla 13 karakter yazılabilir
        self.ad_kutusu = QLineEdit()
        self.yazar_kutusu = QLineEdit()
        self.adet_kutusu = QLineEdit()

        form.addRow("ISBN:", self.isbn_kutusu)
        form.addRow("Kitap Adı:", self.ad_kutusu)
        form.addRow("Yazar:", self.yazar_kutusu)
        form.addRow("Adet:", self.adet_kutusu)

        self.btn_kaydet = QPushButton("Kaydet")
        self.btn_kaydet.clicked.connect(self.dogrula_ve_kapat)
        form.addRow(self.btn_kaydet)

        self.setLayout(form)

    def dogrula_ve_kapat(self):
        if not self.isbn_kutusu.text().isdigit() or not self.ad_kutusu.text() or not self.yazar_kutusu.text() or not self.adet_kutusu.text().isdigit():
            QMessageBox.warning(self, "Uyarı", "Tüm alanları doldurun ve adedi sayı girin!")
            return
        self.accept()  # Her şey tamamsa pencereyi "Onaylandı" diyerek kapat

class KutuphaneIstemci(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(650, 450)

        # ZEROMQ BAĞLANTISI (Sunucuya bağlan)
        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.REQ)
        self.socket.connect("tcp://127.0.0.1:5555")

        # Tüm elemanlar alt alta dizilecek
        self.ana_duzen = QVBoxLayout()

        # TABLO OLUŞTURMA (4 Sütunlu)
        self.tablo = QTableWidget()
        self.tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tablo.setSelectionBehavior(QTableWidget.SelectRows)
        self.tablo.setColumnCount(4)
        self.tablo.setHorizontalHeaderLabels(["ISBN", "Kitap Adı", "Yazar", "Adet"])
        self.ana_duzen.addWidget(self.tablo)  # Tabloyu rafa ekle

        # LİSTELE BUTONU VE BAĞLANTISI
        self.btn_listele = QPushButton("Tüm Kitapları Listele")
        self.btn_listele.clicked.connect(self.kitaplari_listele)
        self.ana_duzen.addWidget(self.btn_listele)
        
        #Arama satırı
        self.arama_rafi=QHBoxLayout()
        self.arama_kutusu=QLineEdit()
        self.arama_kutusu.setPlaceholderText("Kitap adı veya yazar ara...")
        self.btn_ara=QPushButton("Ara")
        self.btn_ara.clicked.connect(self.kitap_ara)
        self.arama_rafi.addWidget(self.arama_kutusu)
        self.arama_rafi.addWidget(self.btn_ara)
        self.ana_duzen.addLayout(self.arama_rafi)

        #Kitap ekleme satırı
        self.kitap_ekle=QPushButton("Yeni Kitap Ekle")
        self.kitap_ekle.clicked.connect(self.ekle_penceresi_ac)
        self.ana_duzen.addWidget(self.kitap_ekle)
        
        #Ödünç İade satırı
        self.odunc_iade_rafi=QHBoxLayout()
        self.odunc_al=QPushButton("Kitap ödünç al")
        self.iade_et=QPushButton("Kitap iade et")
        self.odunc_al.clicked.connect(self.odunc_alma)
        self.iade_et.clicked.connect(self.iade_etme)
        self.odunc_iade_rafi.addWidget(self.odunc_al)
        self.odunc_iade_rafi.addWidget(self.iade_et)
        self.ana_duzen.addLayout(self.odunc_iade_rafi)

        self.setLayout(self.ana_duzen)  # Rafı pencereye oturt
        self.kitaplari_listele()        # Pencere açılır açılmaz kitapları çek

    # Sunucuya istek atıp cevabı alan ortak yardımcı fonksiyon
    def sunucuya_sor(self, veri):
        self.socket.send_json(veri)
        cevap = self.socket.recv_json()
        if cevap.get("durum") == "hata":
            QMessageBox.warning(self, "Uyarı", cevap.get("mesaj", "Hata oluştu"))
        return cevap

    # Gelen kitap listesini tabloya basan ortak yardımcı fonksiyon
    def tabloyu_guncelle(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for satir, kitap in enumerate(kitaplar):
            self.tablo.setItem(satir, 0, QTableWidgetItem(kitap["isbn"]))
            self.tablo.setItem(satir, 1, QTableWidgetItem(kitap["ad"]))
            self.tablo.setItem(satir, 2, QTableWidgetItem(kitap["yazar"]))
            self.tablo.setItem(satir, 3, QTableWidgetItem(str(kitap["adet"])))
        self.tablo.clearSelection()
        self.tablo.setCurrentCell(-1, -1)

    def kitaplari_listele(self):
        cevap = self.sunucuya_sor({"islem": "listele"})
        if cevap.get("durum") == "ok":
            self.tabloyu_guncelle(cevap["kitaplar"])

    def kitap_ara(self):
        kelime =self.arama_kutusu.text()
        cevap=self.sunucuya_sor({"islem":"ara", "kelime":kelime })
        if cevap.get("durum") == "ok":
            self.tabloyu_guncelle(cevap["kitaplar"])
    
    def ekle_penceresi_ac(self):
        pencere = KitapEkleDialog(self)
        if pencere.exec_() == QDialog.Accepted:  # Kullanıcı "Kaydet"e basıp onayladıysa
            veri = {
                "islem": "ekle",
                "isbn": pencere.isbn_kutusu.text(),
                "ad": pencere.ad_kutusu.text(),
                "yazar": pencere.yazar_kutusu.text(),
                "adet": int(pencere.adet_kutusu.text())
            }
            cevap = self.sunucuya_sor(veri)
            if cevap.get("durum") == "ok":
                self.tabloyu_guncelle(cevap["kitaplar"])
    def odunc_alma(self):
        secili_satir=self.tablo.currentRow()
        if secili_satir==-1:
            QMessageBox.warning(self, "Uyarı", "Lütfen tablodan bir kitap seçin!")
            return
        isbn=self.tablo.item(secili_satir,0).text()
        cevap=self.sunucuya_sor({"islem": "odunc_al", "isbn": isbn})
        if cevap.get("durum")=="ok":
            self.tabloyu_guncelle(cevap["kitaplar"])

    def iade_etme(self):
        secili_satir=self.tablo.currentRow()
        if secili_satir==-1:
            QMessageBox.warning(self, "Uyarı", "Lütfen tablodan bir kitap seçin!")
            return
        isbn=self.tablo.item(secili_satir,0).text()
        cevap=self.sunucuya_sor({"islem": "iade_et", "isbn": isbn})
        if cevap.get("durum")=="ok":
            self.tabloyu_guncelle(cevap["kitaplar"])
    
    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = KutuphaneIstemci()
    pencere.show()
    sys.exit(app.exec_())