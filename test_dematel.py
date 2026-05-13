import unittest
import numpy as np
import os
import pandas as pd
from dematel_engine import DematelAnalysis

class TestDematel(unittest.TestCase):
    def setUp(self):
        # Test verileri
        self.criteria = ["C1", "C2"]
        self.valid_matrix = [[0, 3], [1, 0]]
        self.invalid_diagonal = [[1, 3], [1, 1]] # Köşegenler 0 değil
        self.non_square = [[0, 3, 1], [1, 0, 2]] # Kare matris değil

    def test_calculation_consistency(self):
        """Hesaplamaların numpy ile tutarlılığını test et."""
        dm = DematelAnalysis(self.valid_matrix, self.criteria)
        results = dm.calculate()
        
        # D ve R toplamlarının T matrisi ile uyumu
        self.assertAlmostEqual(dm.D.sum(), dm.T.sum())
        self.assertAlmostEqual(dm.R.sum(), dm.T.sum())
        
        # D-R ve D+R doğruluğu
        self.assertAlmostEqual(dm.D_minus_R[0], dm.D[0] - dm.R[0])
        self.assertAlmostEqual(dm.D_plus_R[0], dm.D[0] + dm.R[0])

    def test_validation_diagonal(self):
        """Köşegenlerin otomatik 0'lanmasını test et."""
        dm = DematelAnalysis(self.invalid_diagonal, self.criteria)
        # validate_matrix sonrası diyagonal 0 olmalı
        self.assertTrue(np.all(np.diag(dm.A) == 0))

    def test_validation_square(self):
        """Kare olmayan matris hatasını test et."""
        with self.assertRaises(ValueError):
            DematelAnalysis(self.non_square, self.criteria)

    def test_export_files(self):
        """Dosya çıktılarını test et."""
        dm = DematelAnalysis(self.valid_matrix, self.criteria)
        dm.calculate()
        
        excel_path = "test_results.xlsx"
        img_path = "test_plot.png"
        
        # Temizlik
        if os.path.exists(excel_path): os.remove(excel_path)
        if os.path.exists(img_path): os.remove(img_path)
        
        dm.export_to_excel(excel_path)
        dm.plot_diagram(save_path=img_path)
        
        self.assertTrue(os.path.exists(excel_path))
        self.assertTrue(os.path.exists(img_path))
        
        # Temizlik
        os.remove(excel_path)
        os.remove(img_path)

if __name__ == "__main__":
    unittest.main()
