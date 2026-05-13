import numpy as np
import matplotlib.pyplot as plt

import pandas as pd

class DematelAnalysis:
    """
    DEMATEL (Decision Making Trial and Evaluation Laboratory) analizini yürüten sınıf.
    """
    def __init__(self, matrix, criteria):
        """
        :param matrix: Direkt İlişki Matrisi (numpy array veya list)
        :param criteria: Kriter isimleri listesi
        """
        self.A = np.array(matrix, dtype=float)
        self.criteria = criteria
        self.n = len(criteria)
        self.validate_matrix() # Matrisi doğrula
        self.T = None
        self.D = None
        self.R = None
        self.D_plus_R = None
        self.D_minus_R = None

    def validate_matrix(self):
        """
        Matrisin DEMATEL kurallarına uygunluğunu kontrol eder.
        """
        if self.A.shape[0] != self.A.shape[1]:
            raise ValueError("Hata: Matris kare matris olmalıdır!")
        
        if self.A.shape[0] != len(self.criteria):
            raise ValueError("Hata: Matris boyutu kriter sayısı ile eşleşmiyor!")
            
        if not np.all(np.diag(self.A) == 0):
            print("Uyarı: DEMATEL matrisinde köşegenler (öz-etki) genellikle 0 olmalıdır. Otomatik olarak 0'lanıyor.")
            np.fill_diagonal(self.A, 0)

    @classmethod
    def from_csv(cls, file_path):
        """
        Verileri bir CSV dosyasından yükler. 
        CSV formatı: İlk sütun kriter isimleri, diğer sütunlar matris değerleri olmalıdır.
        """
        try:
            df = pd.read_csv(file_path, index_col=0)
            criteria = df.columns.tolist()
            matrix = df.values
            return cls(matrix, criteria)
        except Exception as e:
            print(f"Dosya okuma hatası: {e}")
            return None

    def calculate(self):
        """
        DEMATEL hesaplama adımlarını yürütür.
        """
        row_sums = self.A.sum(axis=1)
        col_sums = self.A.sum(axis=0)
        s = 1 / max(row_sums.max(), col_sums.max())
        
        X = s * self.A
        I = np.eye(self.n)
        self.T = X @ np.linalg.inv(I - X)
        
        self.D = self.T.sum(axis=1)
        self.R = self.T.sum(axis=0)
        self.D_plus_R = self.D + self.R
        self.D_minus_R = self.D - self.R
        
        # Eşik Değer (Threshold) - T matrisinin ortalaması
        self.threshold = self.T.mean()
        
        return {
            "D": self.D,
            "R": self.R,
            "D+R": self.D_plus_R,
            "D-R": self.D_minus_R,
            "Threshold": self.threshold
        }

    def get_significant_relations(self):
        """
        Eşik değerin üzerindeki anlamlı ilişkileri döner.
        """
        if self.T is None: self.calculate()
        relations = []
        for i in range(self.n):
            for j in range(self.n):
                if self.T[i, j] > self.threshold:
                    relations.append((self.criteria[i], self.criteria[j], self.T[i, j]))
        return relations

    def export_to_excel(self, file_path="dematel_results.xlsx"):
        """
        Tüm hesaplama sonuçlarını bir Excel dosyasına kaydeder.
        """
        if self.T is None: self.calculate()
        
        with pd.ExcelWriter(file_path) as writer:
            # 1. Ana Sonuçlar
            df_results = pd.DataFrame({
                "Kriter": self.criteria,
                "D (Etki Eden)": self.D,
                "R (Etki Edilen)": self.R,
                "D+R (Önem)": self.D_plus_R,
                "D-R (Net Etki)": self.D_minus_R,
                "Tür": ["Neden" if val > 0 else "Sonuç" for val in self.D_minus_R]
            })
            df_results.to_excel(writer, sheet_name="Genel Sonuçlar", index=False)
            
            # 2. Toplam İlişki Matrisi (T)
            df_t = pd.DataFrame(self.T, index=self.criteria, columns=self.criteria)
            df_t.to_excel(writer, sheet_name="Toplam İlişki Matrisi (T)")
            
            # 3. Anlamlı İlişkiler
            sig_rel = self.get_significant_relations()
            df_sig = pd.DataFrame(sig_rel, columns=["Kaynak", "Hedef", "Etki Gücü"])
            df_sig.to_excel(writer, sheet_name="Anlamlı İlişkiler", index=False)
            
        print(f"--- Excel raporu oluşturuldu: {file_path}")

    def plot_diagram(self, save_path=None):
        """
        Neden-Sonuç diyagramını çizer ve figure objesini döner.
        """
        if self.T is None: self.calculate()
            
        fig, ax = plt.subplots(figsize=(10, 7))
        ax.axvline(0, color='black', linestyle='-', linewidth=0.8, alpha=0.3)
        ax.axhline(np.mean(self.D_plus_R), color='red', linestyle='--', linewidth=1, label="Ortalama Önem")
        
        ax.scatter(self.D_minus_R, self.D_plus_R, color='skyblue', s=150, edgecolors='navy', alpha=0.8, zorder=3)
        
        for i, txt in enumerate(self.criteria):
            ax.annotate(txt, (self.D_minus_R[i], self.D_plus_R[i]), 
                         xytext=(10, 10), textcoords='offset points', fontsize=10, fontweight='bold')
            
        ax.set_xlabel("D - R (Net Etki)", fontsize=12)
        ax.set_ylabel("D + R (Toplam Önem)", fontsize=12)
        ax.set_title(f"DEMATEL Analizi (Eşik Değer: {self.threshold:.3f})", fontsize=14)
        ax.grid(True, linestyle=':', alpha=0.4)
        ax.legend()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"--- Grafik kaydedildi: {save_path}")
        
        return fig

    def display_results(self):
        """
        Hesaplanan sonuçları tablo formatında yazdırır.
        """
        if self.T is None:
            self.calculate()
            
        print("\n" + "="*80)
        print(f"{'Kriter':<15} | {'D (Etki)':<10} | {'R (Edilen)':<10} | {'D+R (Önem)':<10} | {'D-R (Net)':<10} | {'Tür'}")
        print("-" * 80)
        
        for i in range(self.n):
            result_type = "Neden (Cause)" if self.D_minus_R[i] > 0 else "Sonuç (Effect)"
            print(f"{self.criteria[i]:<15} | {self.D[i]:.4f}   | {self.R[i]:.4f}     | {self.D_plus_R[i]:.4f}     | {self.D_minus_R[i]:.4f}     | {result_type}")
        print("="*80 + "\n")
