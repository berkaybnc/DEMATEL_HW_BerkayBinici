# 📊 DEMATEL Karar Destek Sistemi (Decision Support System)

Bu proje, çok kriterli karar verme (MCDM) yöntemlerinden biri olan **DEMATEL (Decision Making Trial and Evaluation Laboratory)** metodunu kullanarak kriterler arasındaki karmaşık etkileşimleri analiz eden profesyonel bir Python uygulamasıdır.

## 🚀 Genel Bakış
DEMATEL yöntemi, bir sistem içindeki faktörlerin birbirleri üzerindeki doğrudan ve dolaylı etkilerini belirlemek, bu faktörleri "Neden" (Cause) ve "Sonuç" (Effect) gruplarına ayırmak ve önem derecelerini görselleştirmek için kullanılır. 

Bu uygulama, klasik hesaplama yöntemlerini modernize ederek kullanıcıya **interaktif bir web arayüzü** ve **detaylı raporlama** imkanı sunar.

## ✨ Temel Özellikler
- **Modüler Analiz Motoru**: `numpy` tabanlı yüksek hassasiyetli matematiksel hesaplamalar.
- **Dinamik Veri Girişi**: CSV dosyaları üzerinden kolay veri yükleme.
- **Veri Doğrulama**: Matris hatalarını (kare matris kontrolü, öz-etki temizleme) otomatik düzeltme.
- **Eşik Değer (Threshold) Analizi**: Sistemdeki sadece anlamlı ve kritik ilişkilerin otomatik tespiti.
- **Profesyonel Görselleştirme**: `matplotlib` ile yüksek çözünürlüklü Neden-Sonuç diyagramları.
- **Excel Raporlama**: Tüm analiz sonuçlarını (D, R, T matrisi, anlamlı ilişkiler) tek tıkla Excel'e aktarma.
- **Web Dashboard**: `Streamlit` ile kod yazmadan tarayıcı üzerinden kullanım.

## 🛠️ Kurulum

1. Depoyu bilgisayarınıza indirin:
   ```bash
   git clone https://github.com/berkaybnc/DEMATEL_HW_BerkayBinici.git
   cd DEMATEL_HW_BerkayBinici
   ```

2. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```
   *(requirements.txt yoksa: `pip install numpy pandas matplotlib streamlit openpyxl`)*

## 💻 Kullanım

### 1. Web Arayüzü (Önerilen)
Uygulamayı tarayıcıda başlatmak için:
```bash
python -m streamlit run app.py
```
Açılan ekranda `input_matrix.csv` dosyanızı yükleyerek tüm analizi interaktif olarak yapabilirsiniz.

### 2. Terminal Üzerinden
Hızlı bir çıktı almak için:
```bash
python main.py
```

## 📂 Dosya Yapısı
- `dematel_engine.py`: Analiz algoritmasının bulunduğu çekirdek dosya.
- `app.py`: Web arayüzü (Streamlit) kodu.
- `main.py`: Terminal üzerinden çalışan ana script.
- `input_matrix.csv`: Örnek veri seti formatı.
- `test_dematel.py`: Sistemin doğruluğunu kontrol eden birim testler.

## 📊 Örnek Çıktı
Analiz sonucunda oluşan **Neden-Sonuç Diyagramı**'nda:
- **X Ekseni (D-R)**: Pozitif değerler "Neden", negatif değerler "Sonuç" kriterlerini temsil eder.
- **Y Ekseni (D+R)**: Kriterin sistem genelindeki toplam etkileşim ve önem gücünü gösterir.

---
*Bu proje Berkay Binici tarafından bir ödev kapsamında geliştirilmiş ve modern yazılım standartlarına göre optimize edilmiştir.*
