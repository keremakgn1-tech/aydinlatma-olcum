# -*- coding: utf-8 -*-
"""Arayuz metin katmani.

Uygulamanin metinleri kaynakta ASCII Turkce ("Olcum", "Duzgunluk" ...) yazilmis durumda.
Bu modul her metni ekrana cizilmeden once:
  - Turkce modda: dogru Turkce karakterlere cevirir (Ölçüm, Düzgünluk ...)
  - Ingilizce modda: sozlukten Ingilizce karsiligini verir (bulunamazsa duzgun Turkce kalir)
Etiket/dugme siniflari (main.py) bu islevi otomatik cagirir; boylece tek tek metinleri
degistirmeye gerek kalmaz. Donusum idempotenttir (tx(tx(s)) == tx(s))."""
import re

LANG = "tr"


def set_lang(lang):
    global LANG
    LANG = "en" if lang == "en" else "tr"
    _cache.clear()


def get_lang():
    return LANG


_UP = str.maketrans({"i": "İ", "ı": "I"})


def _t_upper(s):
    return s.translate(_UP).upper()


def _t_cap(s):
    return s[:1].translate(_UP).upper() + s[1:] if s else s


# ASCII (kaynak) kelime -> dogru Turkce
WORDS = {w.split(":")[0]: w.split(":")[1] for w in """
acik:açık acilamadi:açılamadı adi:adı akgun:akgün aktarilabilir:aktarılabilir aktarildi:aktarıldı alici:alıcı
alinamadi:alınamadı alinamaz:alınamaz alinir:alınır alir:alır ayarlari:ayarları aydinlatma:aydınlatma ayri:ayrı
baglan:bağlan baglanti:bağlantı bagli:bağlı bakim:bakım basariyla:başarıyla basina:başına baslat:başlat
baslatin:başlatın baslatip:başlatıp basligi:başlığı belirtilmemis:belirtilmemiş bicimi:biçimi birakilan:bırakılan
bitmis:bitmiş bolge:bölge bolgede:bölgede bos:boş calisma:çalışma cati:çatı cerceve:çerçeve cevrilerek:çevrilerek
cihazi:cihazı degeri:değeri degerlendirme:değerlendirme degerler:değerler degerleri:değerleri degil:değil
degistir:değiştir degistirilecek:değiştirilecek degistirin:değiştirin disa:dışa disi:dışı dondurulemedi:döndürülemedi
dosyayi:dosyayı duzeni:düzeni duzenle:düzenle duzlem:düzlem duzlemde:düzlemde ekraninda:ekranında ekranindan:ekranından
fotograf:fotoğraf fotografi:fotoğrafı fotografin:fotoğrafın fotograflar:fotoğraflar fotograflari:fotoğrafları
fotografsiz:fotoğrafsız gecerlidir:geçerlidir gelistiren:geliştiren genisligi:genişliği girildikce:girildikçe alindikca:alındıkça hazirlanir:hazırlanır
golge:gölge gorsel:görsel gorunecek:görünecek goruntuleyebilir:görüntüleyebilir gorunum:görünüm gorunumu:görünümü
gorunur:görünür gosterimi:gösterimi gosterir:gösterir gun:gün gunduz:gündüz hazirlayan:hazırlayan henuz:henüz
hicbiri:hiçbiri ice:içe icin:için isiginda:ışığında isik:ışık isin:işin islem:işlem islemleri:işlemleri
islenemedi:işlenemedi istege:isteğe izgara:ızgara izgarayi:ızgarayı kapali:kapalı karsilamiyor:karşılamıyor
karsilastirma:karşılaştırma karsiliyor:karşılıyor kaynagi:kaynağı kenari:kenarı klasorunde:klasöründe komsu:komşu
kullanilacak:kullanılacak kullanilan:kullanılan kulup:kulüp kurulus:kuruluş kutuphanesi:kütüphanesi misiniz:mısınız
noktasinin:noktasının noktayi:noktayı okunamadi:okunamadı okunamadigi:okunamadığı okunmasi:okunması olc:ölç olcer:ölçer
olculecek:ölçülecek olculen:ölçülen olcum:ölçüm olcumler:ölçümler olcumleri:ölçümleri olcumu:ölçümü olusacak:oluşacak
olustu:oluştu olusturulacak:oluşturulacak olusturulamadi:oluşturulamadı olusturuldu:oluşturuldu
olusturulurken:oluşturulurken once:önce orani:oranı orn:örn ortaminda:ortamında payi:payı raporlarinda:raporlarında
satir:satır sayfalari:sayfaları sayfasinda:sayfasında sayi:sayı sec:seç secilen:seçilen secilenlerin:seçilenlerin
secili:seçili secilmezse:seçilmezse secin:seçin sehir:şehir sicakligi:sıcaklığı sifirla:sıfırla
sifirlanacak:sıfırlanacak sifirlandi:sıfırlandı sigdir:sığdır siniri:sınırı sonuc:sonuç sonuclari:sonuçları
standardi:standardı su:şu surum:sürüm sutun:sütun tamamlanmis:tamamlanmış tekduzeligi:tekdüzeliği titresim:titreşim
tum:tüm tumunu:tümünü turkce:türkçe ulke:ülke uretici:üretici uygulamanin:uygulamanın uzunlugu:uzunluğu
vazgec:vazgeç yakinda:yakında yalnizca:yalnızca yaninda:yanında yapilmadi:yapılmadı yapilmaz:yapılmaz
yedeklenmis:yedeklenmiş yonetimi:yönetimi yonler:yönler yonleri:yönleri yukle:yükle yuklendi:yüklendi
yuklenemedi:yüklenemedi yukleyin:yükleyin yuz:yüz iyi:iyi yetersiz:yetersiz fotograflar:fotoğraflar
tehlikeli:tehlikeli onerilir:önerilir armatur:armatür arayuz:arayüz aktarimi:aktarımı alani:alanı arasi:arası asagida:aşağıda atilir:atılır atlanir:atlanır ayari:ayarı ayni:aynı bagimsiz:bağımsız baglaniliyor:bağlanılıyor baglanildi:bağlanıldı baglanmayan:bağlanmayan baglantisini:bağlantısını basarisiz:başarısız baska:başka bazi:bazı baslik:başlık birakir:bırakır bosaltir:boşaltır cevirir:çevirir cevrilmis:çevrilmiş cikmaz:çıkmaz cesitlilik:çeşitlilik deger:değer degisebildigi:değişebildiği degisecek:değişecek degistirir:değiştirir dondurur:döndürür distaki:dıştaki dusuk:düşük duser:düşer esikleri:eşikleri ekranindaki:ekranındaki faktoru:faktörü farkli:farklı gecerli:geçerli gecersiz:geçersiz girisler:girişler gore:göre gosteren:gösteren gunceller:günceller guc:güç halkasi:halkası haritasi:haritası haritalari:haritaları haritasindaki:haritasındaki hesaplamalari:hesaplamaları hicbir:hiçbir hucre:hücre hucreyi:hücreyi icinde:içinde icindeki:içindeki isi:ısı istediginiz:istediğiniz izgaraniz:ızgaranız izgarasi:ızgarası kamasma:kamaşma karsilastirilan:karşılaştırılan karsilastirir:karşılaştırır karsilastirmasi:karşılaştırması karti:kartı kartinin:kartının kaydini:kaydını kayitli:kayıtlı kirmizi:kırmızı kisim:kısım kucuk:küçük kullanici:kullanıcı kullanilir:kullanılır kullaniliyor:kullanılıyor kullanir:kullanır luksmetreden:lüksmetreden luksmetreye:lüksmetreye mantik:mantık olculmedigi:ölçülmediği olculmemis:ölçülmemiş olculur:ölçülür olculuyor:ölçülüyor olcumde:ölçümde olcumleriniz:ölçümleriniz oldugunu:olduğunu olmadigindan:olmadığından olmali:olmalı olusturma:oluşturma olusturmadan:oluşturmadan olusturur:oluşturur onizleme:önizleme ozel:özel ozet:özet parlakligina:parlaklığına sahasi:sahası sari:sarı satirini:satırını satirlar:satırlar sayilir:sayılır sayisi:sayısı secer:seçer secersiniz:seçersiniz secilecek:seçilecek secilince:seçilince secilir:seçilir seyle:şeyle sifirlamada:sıfırlamada sonuclarini:sonuçlarını sonuclarinin:sonuçlarının sonuk:soluk surekliligine:sürekliliğine sureklilik:süreklilik suruyor:sürüyor sutunu:sütunu tamamlandi:tamamlandı tarafindan:tarafından tarzi:tarzı toleransli:toleranslı ulasilamiyor:ulaşılamıyor ust:üst vardi:vardı yapilacak:yapılacak yerlesik:yerleşik yesil:yeşil yonunde:yönünde yukaridaki:yukarıdaki yuksek:yüksek yon:yön don:dön tur:tur turu:turu aliniyor:alınıyor kriterleri:kriterleri bilgileri:bilgileri bilgilerini:bilgilerini girilen:girilen hedefleri:hedefleri golgeleri:gölgeleri kaydedilmedi:kaydedilmedi korunur:korunur korunacak:korunacak eski:eski eksik:eksik geri:geri uygunluk:uygunluk gelmesi:gelmesi sabit:sabit siler:siler oyuncu:oyuncu cakli:çakılı dengesi:dengesi denge:denge gelmesi:gelmesi bilgilerini:bilgilerini kaydedildi:kaydedildi dosyanin:dosyanın dosyadan:dosyadan galeriden:galeriden olan:olan ic:iç alin:alın varsayilana:varsayılana varsayilan:varsayılan raporlarin:raporların bazli:bazlı verilerini:verilerini sonu:sonu duzgunluk:düzgünlük okunakli:okunaklı olculmedi:ölçülmedi ayarlar:ayarlar daha:daha bilgisayar:bilgisayar kapak:kapak ekle:ekle eklenebilir:eklenebilir eklenemedi:eklenemedi
eklenmedi:eklenmedi eklenecek:eklenecek
""".split()}

WORDS.update({"basarili": "başarılı", "alininca": "alınınca", "alcak": "alçak", "kisa": "kısa", "hafif": "hafif", "dis": "dış", "ayrintilar": "ayrıntılar", "ayrintilari": "ayrıntıları", "icerigi": "içeriği",
              "cikti": "çıktı", "bilgilerini": "bilgilerini", "duzenle": "düzenle", "fotograflar": "fotoğraflar",
              "ogeler": "öğeler", "ozet": "özet", "olcum": "ölçüm", "adet": "adet", "kapak": "kapak",
              "armatur": "armatür", "kurulum": "kurulum", "cihaz": "cihaz", "kurulus": "kuruluş",
              "performans": "performans"})
_TOK = re.compile(r"[^\W\d_]+", re.UNICODE)


def fix_tr(s):
    def one(m):
        w = m.group(0)
        p = WORDS.get(w.lower())
        if p is None:
            return w
        if len(w) > 1 and w.isupper():
            return _t_upper(p)
        if w[0].isupper():
            return _t_cap(p)
        return p
    return _TOK.sub(one, s)


# ---------------------------------------------------------------- Ingilizce
EN = {
"Aktif nokta": "Active point", "Izgarayi baslatin": "Start the grid", "OLCUM AL": "TAKE MEASUREMENT",
"2. Turu Baslat (Yatay Olcum)": "Start Round 2 (Horizontal)", "Baglanti Ayarlari": "Connection Settings",
"Baglan": "Connect", "Kapat": "Close", "Vazgec": "Cancel", "Kaydet": "Save", "Izgara Ayarlari": "Grid Settings",
"Uygula": "Apply", "Tum Olcumleri Sifirla": "Reset All Measurements", "Izgara Boyutunu Degistir": "Change Grid Size",
"Evet, Degistir": "Yes, Change", "Sifirla": "Reset", "Evet, Sil": "Yes, Delete", "Baglanti Sorunu": "Connection Problem",
"Tamam": "OK", "Nokta Islemleri": "Point Actions", "Bu Noktayi Yeniden Olc": "Re-measure This Point",
"Bu Noktayi Sifirla": "Reset This Point", "Noktayi Sifirla": "Reset Point", "Evet, Sifirla": "Yes, Reset",
"Tum Detaylar (Bakim, Kamasma, Titresim..)  v": "All details (maintenance, glare, flicker..)  v",
"Tum Detaylar (Bakim, Kamasma, Titresim..)  ^": "All details (maintenance, glare, flicker..)  ^",
"Bu Standardi Kullan": "Use This Standard", "Prob ve Hedef Ayarlari": "Probe and Target Settings",
"EC degeri: Olcum ekraninda, her nokta icin 270 probu (Alici Kafa No.4) kameraya cevrilerek AYRI bir olcum olarak alinir.":
    "EC value: on the Measure screen, it is taken for each point as a SEPARATE measurement with the 270 probe (sensor head No.4) turned towards the camera.",
"Standardi Uygula": "Apply Standard", "Evet, Uygula": "Yes, Apply", "MAUR Gorunumu: Kapali": "MAUR View: Off", "MAUR: Kapali": "MAUR: Off", "MAUR: Acik": "MAUR: On", "Sigdir": "Fit",
"Tumunu Sigdir": "Fit All", "Dosyadan Ice Aktar": "Import from File", "Dosya yolunu girin:": "Enter the file path:",
"Yukle": "Load", "Ek Rapor Bilgileri": "Additional Report Information", "Sec": "Select",
"KRITERLERI KARSILIYOR": "MEETS THE CRITERIA", "KRITERLERI KARSILAMIYOR": "DOES NOT MEET THE CRITERIA",
"PDF Olarak Kaydet": "Save as PDF", "Excel Olarak Kaydet": "Save as Excel",
"Prob ve Hedef Ayarlari (serbest olcum)": "Probe and Target Settings (free measurement)",
"Ek Rapor Bilgilerini Duzenle": "Edit Additional Report Information", "Rapor Dili:": "Report Language:",
"Turkce": "Türkçe", "English": "English", "Ayarlar": "Settings", "GORUNUM": "APPEARANCE", "Gece Modu": "Night Mode",
"Gunduz Modu": "Day Mode", "Sahada gun isiginda okunabilirlik icin Gunduz Modu'nu secin": "Choose Day Mode for readability in daylight on the field",
"Gunduz": "Day", "Gece": "Night", "UYGULAMA": "APPLICATION", "VERI YONETIMI": "DATA MANAGEMENT",
"Tum olcum verisini (proje, izgara, FIFA bilgileri dahil) yedekleyin veya daha once yedeklenmis bir dosyayi geri yukleyin.":
    "Back up all measurement data (including project, grid and FIFA information) or restore a previously saved file.",
"Verileri Disa Aktar": "Export Data", "Verileri Ice Aktar": "Import Data", "TEHLIKELI BOLGE": "DANGER ZONE",
"Tum olcumleri, izgarayi ve proje/rapor bilgilerini (saha adi, tarih vb.) siler. Kurulus ve cihaz bilgileri (sabit) etkilenmez. Bu islem GERI ALINAMAZ.":
    "Deletes all measurements, the grid and the project/report information (venue name, date, etc.). Organisation and device details (fixed) are not affected. This action CANNOT BE UNDONE.",
"Tum Olcum ve Rapor Verilerini Sifirla": "Reset All Measurement and Report Data",
"Daha fazla ayar yakinda eklenecek.": "More settings coming soon.", "Tumunu Sifirla": "Reset Everything",
"TUM olcumler, izgara ve proje/rapor bilgileri\n(saha adi, tarih, luminaire, renk olcer vb.)\nsilinecek.\n\nKurulus ve cihaz bilgileri (sabit) etkilenmez.\n\nBu islem GERI ALINAMAZ. Emin misiniz?":
    "ALL measurements, the grid and the project/report information\n(venue name, date, luminaire, colour meter, etc.)\nwill be deleted.\n\nOrganisation and device details (fixed) are not affected.\n\nThis action CANNOT BE UNDONE. Are you sure?",
"Evet, Tumunu Sil": "Yes, Delete Everything", "Sifirlandi": "Reset", "Izgara": "Grid", "Pi IP": "Pi IP", "Port": "Port",
"Serbest Olcum Ayarlari": "Free Measurement Settings", "Satir": "Rows", "Sutun": "Columns",
"Tum olcum tablosu silinecek.\nBu islem geri alinamaz. Emin misiniz?": "The entire measurement table will be deleted.\nThis cannot be undone. Are you sure?",
"Durum": "Status", "AKTIF": "ACTIVE", "Aktif degil": "Not active", "Hedef Eh": "Target Eh", "Hedef Ev": "Target Ev",
"Hedef Kamera (EC)": "Target Camera (EC)", "girilmedi (istege bagli)": "not entered (optional)",
"Standartlar": "Standards", "Aktif standart": "Active standard", "Serbest Olcum (standart yok)": "Free Measurement (no standard)",
"FIBA Resmi Basketbol Aydinlatma Standardi": "FIBA Official Basketball Lighting Standard", "Izgarayi Uydur": "Fit Grid",
"Sonuc": "Results", "Henuz olcum yok.\nOlcum sekmesinden\nizgarayi baslatip olcum alin.":
    "No measurements yet.\nStart the grid from the Measure tab\nand take measurements.",
"Rapor": "Report", "Rapor Fotograflari": "Report Photos", "Not (istege bagli)": "Note (optional)",
"Isik Kaynagi (Tablo 6)": "Light Source (Table 6)", "Proje Bilgileri": "Project Information",
"Henuz olcum yok.\nOlcum alindikca standart karsilastirmasi\nve PDF / Excel raporu burada hazirlanir.": "No measurements yet.\nThe standard comparison and\nPDF / Excel report will be prepared\nhere as you measure.",
"MAUR - Komsu Nokta Tekduzeligi": "MAUR - Adjacent Point Uniformity", "Tum olcum ve rapor verileri sifirlandi.": "All measurement and report data have been reset.",
"Mavi cerceve = PPA siniri (disi = TPA)": "Blue frame = PPA boundary (outside = TPA)",
"Secili problar icin henuz olcum yok.": "No measurements yet for the selected probes.",
"GIRILEN HEDEFLERI KARSILIYOR": "MEETS THE ENTERED TARGETS", "GIRILEN HEDEFLERI KARSILAMIYOR": "DOES NOT MEET THE ENTERED TARGETS",
"Hedef girilmedi - karsilastirma yapilmadi": "No target entered - no comparison made",
"Bu standart seviyesi icin MAUR belirtilmemis.": "MAUR is not specified for this standard level.",
"UYGUN": "PASS", "UYGUN DEGIL": "FAIL", "Bu bolgede henuz olcum yok.": "No measurements in this area yet.",
"Bu duzlemde olcum yok": "No measurements in this plane", "OLCULECEK PROBLAR": "PROBES TO MEASURE",
"Secilen problar olcum tablosunda ve raporda yer alir. Sadece secilenlerin okunmasi zorunludur.":
    "The selected probes appear in the measurement table and the report. Only the selected ones need to be read.",
"HEDEF DEGERLER (istege bagli)": "TARGET VALUES (optional)",
"Bos birakilan hedef icin karsilastirma YAPILMAZ. Hicbiri girilmezse rapor sadece olculen degerleri gosterir. Dikey hedefler secili tum Ev yonleri icin gecerlidir.":
    "No comparison is made for a target left empty. If none is entered, the report shows only the measured values. Vertical targets apply to all selected Ev directions.",
"GENEL": "GENERAL", "Kulup Adi (UEFA icin)": "Club Name (for UEFA)", "Denetim Saati (orn. 20:30)": "Inspection Time (e.g. 20:30)",
"Hava Durumu (orn. Acik, 24 C)": "Weather (e.g. Clear, 24 C)", "Saha Genisligi (m)": "Pitch Width (m)", "Saha Uzunlugu (m)": "Pitch Length (m)",
"LUMINAIRE": "LUMINAIRE", "Uretici": "Manufacturer", "Model": "Model", "Armatur Adedi": "Number of Luminaires",
"Armatur Tipleri (orn. Asimetrik / Simetrik)": "Luminaire Types (e.g. Asymmetric / Symmetric)",
"Montaj Duzeni (orn. Cati kenari kuleler)": "Mounting Configuration (e.g. Roof-edge towers)",
"MODELLENEN PERFORMANS (varsa, lx) - FIFA/UEFA": "MODELLED PERFORMANCE (if available, lx) - FIFA/UEFA",
"Yatay (Eh) - modellenen ortalama": "Horizontal (Eh) - modelled average", "Dikey 0 - modellenen ortalama": "Vertical 0 - modelled average",
"Dikey 90 - modellenen ortalama": "Vertical 90 - modelled average", "Dikey 180 - modellenen ortalama": "Vertical 180 - modelled average",
"Dikey 270 - modellenen ortalama": "Vertical 270 - modelled average", "OLCUM CIHAZI": "MEASURING DEVICE", "Cihaz": "Device",
"Seri No": "Serial No", "Alici Kafa No.0 Seri No": "Sensor Head No.0 Serial No", "Alici Kafa No.1 Seri No": "Sensor Head No.1 Serial No",
"Alici Kafa No.2 Seri No": "Sensor Head No.2 Serial No", "Alici Kafa No.3 Seri No": "Sensor Head No.3 Serial No",
"Alici Kafa No.4 Seri No": "Sensor Head No.4 Serial No", "Kalibrasyon Tarihi": "Calibration Date",
"RENK OLCER (varsa)": "COLOUR METER (if available)", "Kullanilan Cihaz": "Device Used", "KURULUS BILGILERI": "ORGANISATION DETAILS",
"Kurulus": "Organisation", "Adres": "Address", "Telefon / E-posta": "Phone / E-mail", "Denetleyen": "Inspector",
"EK OLCUMLER (varsa)": "ADDITIONAL MEASUREMENTS (if available)", "Ort. Flicker Faktoru": "Avg. Flicker Factor",
"Maks. Flicker Faktoru": "Max. Flicker Factor", "Renk Sicakligi (Tc)": "Colour Temperature (Tc)", "Renk Gosterimi (Ra)": "Colour Rendering (Ra)",
"Kamasma Orani (Rg)": "Glare Rating (Rg)", "Ice Aktarildi": "Imported", "Veriler basariyla yuklendi.": "Data loaded successfully.",
"Once olcum girin, sonra rapor disa aktarilabilir.": "Enter measurements first; then the report can be exported.",
"Excel (FIBA)": "Excel (FIBA)", "EC (Ana Kamera)": "EC (Main Camera)", "EV - Yonler Arasi Denge": "EV - Balance Between Directions",
"EH (Yatay)": "EH (Horizontal)", "Flicker Faktoru": "Flicker Factor", "Renk Gosterimi (CRI)": "Colour Rendering (CRI)",
"Renk Sicakligi": "Colour Temperature", "Stadyum/Tesis": "Stadium/Venue", "Ulke / Sehir": "Country / City", "Olcum Tarihi": "Measurement Date",
"Hazirlayan": "Prepared by", "Rapor Notu (istege bagli)": "Report Note (optional)", "Rapor Notu": "Report Note", "Yazarsaniz son sayfa Notlar ve Onay olur": "If you write one, the last page becomes Notes & Approval", "Surum": "Version", "Gelistiren": "Developed by", "Cihaz": "Device",
"Disa Aktarma Hatasi": "Export Error", "Ice Aktarma Hatasi": "Import Error", "Fotograf Hatasi": "Photo Error", "Fotograf": "Photo",
"Degerlendirme (istege bagli):": "Assessment (optional):", "KAPAK FOTOGRAFI": "COVER PHOTO",
"Raporun ilk sayfasinda gorunur. Secilmezse kapakta fotograf olmaz.": "Shown on the first page of the report. If none is selected, the cover has no photo.",
"TAMAMLANMIS KURULUM FOTOGRAFLARI": "COMPLETED INSTALLATION PHOTOS",
"Isin bitmis halinin fotograflari; sayfa basina 4 fotograf. Sayi serbest.": "Photos of the finished installation; 4 photos per page. Any number.",
"PDF Kutuphanesi Sorunu": "PDF Library Problem", "PDF Hatasi": "PDF Error", "Fotograflar": "Photos",
"Bu cihazda gorsel kutuphanesi (Pillow) yok; rapor fotografsiz olusturulacak.": "The image library (Pillow) is missing on this device; the report will be created without photos.",
"Yeni rapor olusturulamadi": "New report could not be created", "Excel Kutuphanesi Sorunu": "Excel Library Problem", "Excel Hatasi": "Excel Error",
"Fotograf dondurulemedi.": "The photo could not be rotated.", "ARMATUR FOTOGRAFI": "LUMINAIRE PHOTO",
"Denetim ve Ekipman Bilgileri sayfasinda armatur kartinin yaninda gorunur.": "Shown next to the luminaire card on the Inspection & Equipment Details page.",
"Yuz modelleme ve golge sayfalari yalnizca FIFA / UEFA raporlarinda yer alir.": "Face modelling and shadow pages appear only in FIFA / UEFA reports.",
"Her fotografin raporda gorunecek basligi (dokunarak degistirin):": "Caption shown in the report for each photo (tap to change):",
"Fotograflar rapora eklenemedi; rapor fotografsiz olusturuldu.": "The photos could not be added; the report was created without photos.",
"Kaydetme Hatasi": "Save Error", "Iyi": "Good", "Kabul edilebilir": "Acceptable", "Yetersiz": "Poor",
"Yeni rapor olusturulamadi": "New report could not be created",
"OYUNCU YUZ MODELLEMESI (en fazla 2)": "PLAYER FACE MODELLING (max. 2)", "OYUNCU GOLGELERI (en fazla 2)": "PLAYER SHADOWS (max. 2)",
"FIFA/UEFA raporunda ayri bir sayfa olur. Fotograf eklenmezse sayfa cikmaz.": "Gets its own page in the FIFA/UEFA report. No photo, no page.",
"Kapak Fotografi Sec": "Select Cover Photo", "Kapak Fotografini Degistir": "Change Cover Photo",
"Armatur Fotografi Sec": "Select Luminaire Photo", "Armatur Fotografini Degistir": "Change Luminaire Photo",
"Rapor Logosu": "Report Logo", "Logo Sec": "Choose Logo", "Varsayilana Don": "Restore Default",
"Raporlarin kapak ve ust bilgisinde gorunecek logo. Secilmezse SAH logosu kullanilir.": "Logo shown on the cover and header of the reports. If none is chosen, the default logo is used.",
"Uygulama Dili": "App Language", "Arayuz dilini secin": "Choose the interface language",
"Logo kaydedildi.": "Logo saved.", "Logo okunamadi.": "The logo could not be read.", "Varsayilan logo kullaniliyor.": "The default logo is being used.",
"Ozel logo kullaniliyor.": "A custom logo is being used.",
"Kerem Akgun": "Kerem Akgün", "Sahada Gunduz modu onerilir": "Day mode recommended outdoors", "Tema": "Theme", "RAPOR": "REPORT", "OLCUM": "MEASUREMENT", "Olcum Sesi": "Measurement Sound", "Olcum alininca kisa bip": "Short beep when a measurement is taken", "Olcum Titresimi": "Measurement Vibration", "Olcum alininca hafif titresim": "Light vibration when a measurement is taken", "Acik": "On", "Kapali": "Off", "Olcum basarili olunca tek bip / tek titresim; hata olursa (baglanti yok, prob okunamadi) alcak ses ve iki titresim verilir.": "One beep / one vibration when a measurement succeeds; a low tone and two vibrations on error (no connection, probe not read).", "Fotograf": "Photo",
}

# f-string sablonlari: {} yer tutucular sirayla doldurulur
EN.update({"Tesis": "Facility", "PROJE": "PROJECT", "RAPOR ICERIGI": "REPORT CONTENT", "CIKTI": "OUTPUT",
           "Ek rapor bilgileri": "Additional report info", "Rapor fotograflari": "Report photos",
           "Rapor dili": "Report language", "Armatur, cihaz, kurulus, modellenen performans":
           "Luminaire, device, facility, modelled performance", "Kapak, armatur, kurulum": "Cover, luminaire, installation"})

EN_DYN = [
("PPA Kenar Payi: {} halka   |   EC: 270 probu kameraya cevrilmis (ayri olcum)", "PPA Margin: {} ring(s)   |   EC: 270 probe turned to the camera (separate measurement)"),
("Izgara boyutu {} x {} olarak degistirilecek.\nMevcut {} olcum silinecek.\nEmin misiniz?", "The grid size will be changed to {} x {}.\nThe existing {} measurements will be deleted.\nAre you sure?"),
("Grid No {} noktasinin olcumu sifirlanacak.\nEmin misiniz?", "The measurement of Grid No {} will be reset.\nAre you sure?"),
("Standart: {} - {}", "Standard: {} - {}"),
("Toplam hata (5 duzlem): {}   /   izin verilen {}", "Total failures (5 planes): {}   /   allowed {}"),
("Toplam hata: {} / izin verilen {}", "Total failures: {} / allowed {}"),
("Fotograf {}:  {}", "Photo {}:  {}"),
("MAUR hata listesi ({})", "MAUR failure list ({})"),
("Grid No {} <-> {}    {} / {} lx    oran {}", "Grid No {} <-> {}    {} / {} lx    ratio {}"),
("Bir sorun olustu:\n{}", "A problem occurred:\n{}"),
("Veri islenemedi:\n{}", "The data could not be processed:\n{}"),
("Galeri acilamadi:\n{}", "The gallery could not be opened:\n{}"),
("{} fotograf okunamadi ve eklenmedi.\n{}", "{} photo(s) could not be read and were not added.\n{}"),
("Dosya kaydedildi:\n{}\n(bilgisayar/test ortaminda - uygulamanin calisma klasorunde)", "File saved:\n{}\n(computer/test environment - in the app's working folder)"),
("PDF olusturulurken bir sorun olustu:\n{}", "A problem occurred while creating the PDF:\n{}"),
("Eski rapor bicimi kullanilacak.\n\nTeknik detay:\n{}: {}", "The old report format will be used.\n\nTechnical detail:\n{}: {}"),
("Excel olusturulurken bir sorun olustu:\n{}", "A problem occurred while creating the Excel file:\n{}"),
("EV - Dikey {}", "EV - Vertical {}"), ("Excel olusturulamadi:\n{}: {}", "The Excel file could not be created:\n{}: {}"),
("Dosya okunamadi:\n{}", "The file could not be read:\n{}"), ("Galeriden Fotograf Ekle ({}/{})", "Add Photo from Gallery ({}/{})"),
("PDF olusturulamadi:\n{}: {}", "The PDF could not be created:\n{}: {}"), ("En fazla {} fotograf eklenebilir.", "At most {} photos can be added."),
("{} fotograf okunamadigi icin rapora eklenemedi. Rapor Fotograflari ekranindan bu fotograflari silip galeriden tekrar secin.",
 "{} photo(s) could not be added because they could not be read. Delete them on the Report Photos screen and select them again from the gallery."),
("'{}' secilen konuma kaydedildi.", "'{}' was saved to the selected location."), ("Fotograf alinamadi:\n{}", "The photo could not be taken:\n{}"),
("Dosya kaydedilemedi:\n{}", "The file could not be saved:\n{}"),
("Olculen: {}/{} nokta", "Measured: {}/{} points"),
("'fpdf2' kutuphanesi yuklenemedi.\n\nTeknik detay:\n{}: {}", "The 'fpdf2' library could not be loaded.\n\nTechnical detail:\n{}: {}"),
("'openpyxl' kutuphanesi yuklenemedi.\n\nTeknik detay:\n{}: {}", "The 'openpyxl' library could not be loaded.\n\nTechnical detail:\n{}: {}"),
]

# Cok satirli/sablon metinler (standart aciklamalari, tablo basliklari...) icin ifade tabanli
# Ingilizce karsiliklar. Uzun ifadeler once uygulanir.
EN_PHRASES = [
("Su problardan deger okunamadi:", "No value was read from these probes:"),
("Olcum KAYDEDILMEDI. Kablo/prob\nbaglantisini kontrol edip\ntekrar olcum alin.", "Measurement was NOT saved. Check the cable/probe\nconnection and measure again."),
("Pi'ye ulasilamiyor.\nWi-Fi baglantisini ve Pi'nin\nacik oldugunu kontrol edin.", "Cannot reach the Pi.\nCheck the Wi-Fi connection and that\nthe Pi is powered on."),
("Pi'ye baglanildi ama cihazdan\nveri gelmiyor. Olcum cihazinin USB\nbaglantisini kontrol edin.", "Connected to the Pi but no data is coming\nfrom the device. Check the measuring\ndevice USB connection."),
("min/maks", "min/max"),
("Ana Oyun Alani", "Main Playing Area"), ("Toplam Oyun Alani", "Total Playing Area"),
("EC kamera", "EC camera"), ("EV dikey", "EV vertical"), ("EH yatay", "EH horizontal"),
("Yon dengesi", "Direction balance"), ("Titresim", "Flicker"), ("Renk gosterimi", "Color rendering"),
("Renk sicakligi", "Color temperature"), ("Isik kaynagi", "Light source"), ("Olcum duzeni", "Measurement layout"),
("secilince otomatik", "automatic when selected"), ("en dis halka TPA, ic kisim hem PPA hem TPA", "outer ring TPA, inner area both PPA and TPA"),
("her nokta icin 270 probu (Kafa No.4) kameraya cevrilerek ayri olculur", "measured separately per point with the 270 probe (Head No.4) turned to the camera"),
("serbest (Olcum ekraninda ayarlanir)", "free (set on the Measurement screen)"), ("istege bagli", "optional"),
("Ort. >=", "Avg. >="), ("Problar", "Probes"), ("Hedef", "Target"), ("Olculen", "Measured"),
("girilmedi - karsilastirma yapilmadi", "not entered - no comparison made"),
("Girilen hedefleri karsiliyor", "Meets the entered targets"), ("Girilen hedefleri karsilamiyor", "Does not meet the entered targets"),
("Serbest olcum (standart yok)", "Free measurement (no standard)"), ("Serbest olcum", "Free measurement"),
("Bu duzlemde olcum yok", "No measurement in this plane"), ("(EKSIK)", "(INCOMPLETE)"),
("Hicbir standarda baglanmayan manuel olcum. Hedef deger girmezseniz rapor karsilastirma yapmaz; sadece ort/min/maks/U1/U2 ve haritalari gosterir.",
 "Manual measurement not tied to any standard. If you enter no target values the report makes no comparison; it only shows avg/min/max/U1/U2 and the maps."),
("Tum ayrintilar (bakim, kamasma, titresim) \u203a", "All details (maintenance, glare, flicker) \u203a"),
("Ayrintilari gizle \u2039", "Hide details \u2039"),
("komsu < ana nokta x", "neighbour < primary point x"), ("en fazla ", "at most "), ("en cok ", "at most "), (" hata", " failures"),
("SECILI", "SELECTED"), ("Eh yatay", "Eh horizontal"), ("Ev dikey", "Ev vertical"), ("Izgara", "Grid"),
("Standardi uygula", "Apply standard"), ("olarak degistirilecek.", "will be set as the active standard."),
("Evet, uygula", "Yes, apply"), ("Vazgec", "Cancel"),

("Ana Oyun Alani", "Primary Playing Area"), ("Toplam Oyun Alani", "Total Playing Area"),
("ayni degerler, sadece Duzgunluk\nesikleri biraz daha toleransli", "same values, only the uniformity\nthresholds are slightly more tolerant"),
("ayni değerler, sadece Duzgunluk\nesikleri biraz daha toleransli", "same values, only the uniformity\nthresholds are slightly more tolerant"),
("Isik kaynagi:", "Light source:"), ("Işık kaynağı:", "Light source:"), ("Titresim", "Flicker"), ("Titreşim", "Flicker"),
("Renk gosterimi", "Colour rendering"), ("Renk gösterimi", "Colour rendering"),
("Renk sicakligi", "Colour temperature"), ("Renk sıcaklığı", "Colour temperature"),
("Izgara:  secilince otomatik", "Grid:  when selected, automatically"), ("olur. En distaki nokta halkasi TPA, ic kisim hem PPA hem TPA sayilir.", "points. The outermost ring of points is TPA; the inner part counts as both PPA and TPA."),
("Komsu Nokta Duzgunluk Orani (MAUR)", "Adjacent Point Uniformity Ratio (MAUR)"), ("Komşu Nokta Duzgunluk Oranı (MAUR)", "Adjacent Point Uniformity Ratio (MAUR)"),
("belirtilmemis (MAUR bu standartta yok)", "not specified (no MAUR in this standard)"), ("belirtilmemiş (MAUR bu standartta yok)", "not specified (no MAUR in this standard)"),
("belirtilmemis", "not specified"), ("belirtilmemiş", "not specified"),
("(en fazla ", "(at most "), (" hata)", " failures)"),
("Referans izgara:", "Reference grid:"), ("Referans ızgara:", "Reference grid:"), (" nokta (", " points ("),
("Yon Dengesi (min/maks)", "Direction balance (min/max)"), ("her biri ayri", "each separate"), ("her biri ayrı", "each separate"),
("hepsi ayni", "all the same"), ("yon-bazli, asagida", "per direction, below"), ("gereksinim yok", "no requirement"),
("ort 1500-3000 lx arasi", "avg between 1500-3000 lx"), ("lx arasi", "lx range"),
("Duzgunluk", "Uniformity"), ("Min/Maks", "Min/Max"), ("Olculmedi", "Not measured"),
("Ortalama", "Average"), ("(Kamera)", "(Camera)"), ("Kamera", "Camera"), ("ort ", "avg "), ("Eh (yatay)", "Eh (horizontal)"), ("EH (Yatay)", "EH (Horizontal)"),
("Ev (", "Ev ("), ("Olculen", "Measured"), ("Ölçülen", "Measured"), ("Referans", "Reference"), ("Kriter", "Criterion"),
("UYGUN DEGIL", "FAIL"), ("UYGUN DEĞİL", "FAIL"), ("UYGUN", "PASS"),
("nokta", "points"), ("Standart:", "Standard:"), ("Standart", "Standard"), ("Olcum", "Measure"), ("Serbest", "Free"),
("1. Tur tamamlandi - 2. Turu baslatin", "Round 1 complete - start Round 2"),
("Bagli", "Connected"), ("Bağlı", "Connected"), ("Baglanti yok", "Not connected"), ("Baglaniyor", "Connecting"),
("Tema", "Theme"), ("RAPOR", "REPORT"), ("Izgara:", "Grid:"),
("Kriterleri karsiliyor", "Meets the criteria"), ("Kriterleri karsilamiyor", "Does not meet the criteria"),
("Yonler Arasi Denge", "Balance Between Directions"), ("Ana Kamera", "Main Camera"),
("Toplam hata (5 duzlem)", "Total failures (5 planes)"), ("Bu yon icin gereksinim yok", "No requirement for this direction"),
("(EKSIK)", "(INCOMPLETE)"), ("Ortalama (aralik)", "Average (range)"), ("Komsu Nokta Tekduzeligi", "Adjacent Point Uniformity"),
("Komsu Nokta", "Adjacent Point"), ("aydinlatma", "illuminance"), ("Maksimum", "Maximum"), ("Ozet", "Summary"), ("Cesitlilik", "Diversity"), ("Tamamlandi", "Completed"), ("Tekduzeligi", "Uniformity"), ("Yatay", "Horizontal"), ("Dikey", "Vertical"),
]
# --- Serbest olcum: Kamera (EC) + olcum adimi yazilari ---
EN.update({
"OLCUM AL (Problar)": "TAKE MEASUREMENT (Probes)", "OLCUM AL (4 Dikey)": "TAKE MEASUREMENT (4 Vertical)",
"EC OLC (270->Kamera)": "MEASURE EC (270->Camera)",
"Secilirse her noktada once secili problar okunur, sonra 270 probu kameraya cevrilip ikinci bir olcum alinir (basketboldaki EC gibi).":
    "If selected, the chosen probes are read first at each point, then the 270 probe is turned to the camera and a second measurement is taken (like EC in basketball).",
"Bos birakilan hedef icin karsilastirma YAPILMAZ. Hicbiri girilmezse rapor sadece olculen degerleri gosterir. Dikey hedefler secili tum Ev yonleri icin gecerlidir; Kamera (EC) icin ayri hedef girilir.":
    "No comparison is made for a target left empty. If none is entered, the report shows only the measured values. Vertical targets apply to all selected Ev directions; a separate target is entered for Camera (EC).",
"Kamera (EC)": "Camera (EC)",
})
EN_DYN += [
("Yeniden olculuyor: Grid No {}", "Re-measuring: Grid No {}"),
("Yeniden olculuyor - EC: Grid No {}", "Re-measuring - EC: Grid No {}"),
("Yeniden olculuyor (Yatay): Grid No {}", "Re-measuring (Horizontal): Grid No {}"),
("Grid No {} ({}/{}) - Problar", "Grid No {} ({}/{}) - Probes"),
("EC (270->Kamera): Grid No {}", "EC (270->Camera): Grid No {}"),
]

_PHR = sorted(EN_PHRASES, key=lambda p: -len(p[0]))
_DYN = []
for _tr, _en in EN_DYN:
    _rx = re.compile("^" + re.escape(_tr).replace(r"\{\}", "(.*?)") + "$", re.S)
    _DYN.append((_rx, _en))

_FILL = re.compile(r"\{\}")
_cache = {}


def _en_dyn(s):
    for rx, en in _DYN:
        m = rx.match(s)
        if m:
            it = iter(m.groups())
            return _FILL.sub(lambda _m: next(it, ""), en)
    return None


# Dinamik (sayili) kisa etiketler
_EN_PREFIX = [("Olculen: ", "Measured: "), ("Aktif nokta", "Active point"), ("Bagli", "Connected"), ("Bagli degil", "Not connected")]


def tx(s):
    """Metni gecerli dile cevirir (idempotent)."""
    if not s or not isinstance(s, str):
        return s
    c = _cache.get(s)
    if c is not None:
        return c
    out = s
    if LANG == "en":
        e = EN.get(s)
        if e is None:
            e = _en_dyn(s)
        if e is None:
            t = s
            for a, b in _PHR:
                if a in t:
                    t = t.replace(a, b)
            e = t if t != s else None
        out = e if e is not None else fix_tr(s)
    else:
        out = fix_tr(s)
    if len(_cache) > 6000:
        _cache.clear()
    _cache[s] = out
    return out
