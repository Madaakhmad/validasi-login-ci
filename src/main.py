from src.login import validasi_login, cek_kekuatan_password


def main():
    print("=== SIMULASI SISTEM VALIDASI LOGIN ===")
    print("1. Login benar  :", validasi_login("mada", "Kuliah2026"))
    print("2. Password salah:", validasi_login("mada", "salah123"))
    print("3. Cek password 'Kuliah2026' kuat?:", cek_kekuatan_password("Kuliah2026"))


if __name__ == "__main__":
    main()
