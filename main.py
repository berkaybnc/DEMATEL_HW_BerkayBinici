from dematel_engine import DematelAnalysis

def main():
    # 1. Dosyadan veriyi yükle
    csv_file = "input_matrix.csv"
    print(f"--- {csv_file} dosyası yükleniyor...")
    
    dm = DematelAnalysis.from_csv(csv_file)

    if dm:
        # 2. Hesaplamaları yap
        results = dm.calculate()
        dm.display_results()
        
        # 3. Eşik değer ve anlamlı ilişkileri göster
        print(f"Hesaplanan Eşik Değer (Threshold): {results['Threshold']:.4f}")
        print("\nAnlamlı İlişkiler (Eşik Değer Üzeri):")
        sig_relations = dm.get_significant_relations()
        for src, dest, power in sig_relations:
            print(f"  {src} ---> {dest} (Güç: {power:.4f})")

        # 4. Excel raporu oluştur
        dm.export_to_excel("dematel_analiz_raporu.xlsx")

        # 5. Grafiği çiz ve kaydet
        dm.plot_diagram(save_path="dematel_sonuc_diyagrami.png")
        
        print("\n--- İşlem başarıyla tamamlandı.")
    else:
        print("Hata: Analiz başlatılamadı.")

if __name__ == "__main__":
    main()
