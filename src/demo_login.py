from src.login import validasi_login, cek_kekuatan_password


def jalankan_aplikasi():
    print("====================================")
    print("   APLIKASI LOGIN PORTAL KAMPUS     ")
    print("====================================")

    while True:
        print("\nMenu:")
        print("1. Coba Login")
        print("2. Cek Kekuatan Password Baru")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ")

        if pilihan == "1":
            user = input("Masukkan Username : ")
            pw = input("Masukkan Password : ")
            hasil = validasi_login(user, pw)
            print(">> Hasil:", hasil)

        elif pilihan == "2":
            pw_baru = input("Ketik password yang ingin dicek: ")
            if cek_kekuatan_password(pw_baru):
                print(">> Aman! Password sudah kuat (minimal 8 karakter & ada angka).")
            else:
                print(
                    ">> Lemah! Password harus minimal 8 karakter dan mengandung angka."
                )

        elif pilihan == "3":
            print("Terima kasih, program selesai!")
            break
        else:
            print(">> Pilihan tidak valid.")


if __name__ == "__main__":
    jalankan_aplikasi()
