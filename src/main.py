from src.login import validasi_login, cek_kekuatan_password


def main():
    print("=== SIMULASI SISTEM VALIDASI LOGIN ===")
    print("1. Login benar  :", validasi_login("Mada", "mada07810"))
    print("2. Password salah:", validasi_login("Mada", "salah123"))
    print("3. Cek password 'mada07810' kuat?:", cek_kekuatan_password("mada07810"))


if __name__ == "__main__":
    main()
