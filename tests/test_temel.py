import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from decision_support import karar_ver  # noqa: E402
from features import kullanici_ozellikleri  # noqa: E402


class TemelTest(unittest.TestCase):
    def test_karar_sinirlari(self):
        self.assertEqual(karar_ver(0.20, 0.21, 0.5), "Onayla")
        self.assertEqual(karar_ver(0.21, 0.21, 0.5), "Manuel İnceleme")
        self.assertEqual(karar_ver(0.50, 0.21, 0.5), "Reddet")

    def test_oranlar(self):
        x = kullanici_ozellikleri(1000, 500, 900, 0, 0, 0, 30).iloc[0]
        self.assertEqual(x["limit_kullanim_orani"], 0.5)
        self.assertEqual(x["odeme_orani"], 1.0)


if __name__ == "__main__":
    unittest.main()
