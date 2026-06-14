import unittest

class Kalkulator: 
    def Tambah(self,a, b):
        pertambahan = (a + b)
        return pertambahan
    
    def Kurang(self,a, b):
        perkurangan = (a - b)
        return perkurangan
    
    def Kali(self,a, b):
        perkalian = (a * b)
        return perkalian
    
    def Bagi(self,a, b):
        pembagian = (a / b)
        return pembagian

 
class TestKalkulator(unittest.TestCase):
    # Test Fixture
    def setUp(self):
        self.kalkulator = Kalkulator()
 
    # Test Case 1
    def test_tambah(self):
        hasil = self.kalkulator.Tambah(10, 5)
        print (f'hasil Tambah {hasil}')
        self.assertEqual(hasil, 15)

    # Test Case 2
    def test_kurang(self):
        self.assertEqual(self.kalkulator.Kurang(10, 5), 5)

    # Test Case 3
    def test_kali(self):
        self.assertEqual(self.kalkulator.Kali(10, 5), 50)

    # Test Case 4
    def test_bagi(self):
        self.assertEqual(self.kalkulator.Bagi(10, 5), 2)
 
if __name__ == "__main__":
    # Test Runner
    unittest.main()