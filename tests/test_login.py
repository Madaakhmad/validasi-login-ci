import unittest
from src.login import validasi_login, cek_kekuatan_password


class TestValidasiLogin(unittest.TestCase):
    def test_login_berhasil(self):
        # Skenario 1: Username & password benar -> harus "Login berhasil"
        self.assertEqual(validasi_login("mada", "Kuliah2026"), "Login berhasil")

    def test_login_password_salah(self):
        # Skenario 2: Password salah -> harus ditolak
        self.assertEqual(
            validasi_login("mada", "salah123"),
            "Login ditolak: password salah",
        )

    def test_login_akun_tidak_ditemukan(self):
        # Skenario 3: Username belum terdaftar -> "Akun tidak ditemukan"
        self.assertEqual(validasi_login("budi", "12345678"), "Akun tidak ditemukan")

    def test_login_input_kosong(self):
        # Skenario 4: Username atau password kosong -> wajib diisi
        self.assertEqual(validasi_login("", ""), "Username dan password wajib diisi")

    def test_kekuatan_password(self):
        # Skenario 5: Password kuat (True) vs password lemah tanpa angka/pendek (False)
        self.assertTrue(cek_kekuatan_password("Kuliah2026"))
        self.assertFalse(cek_kekuatan_password("pendek"))


if __name__ == "__main__":
    unittest.main()
