# Daftar akun contoh (username: password)
AKUN_TERDAFTAR = {
    "admin": "Admin123",
    "mada": "Kuliah2026",
}


def cek_kekuatan_password(password: str) -> bool:
    """Password dianggap kuat jika minimal 8 karakter dan mengandung angka."""
    if len(password) < 8:
        return False
    ada_angka = any(karakter.isdigit() for karakter in password)
    return ada_angka


def validasi_login(username: str, password: str) -> str:
    """Mengecek apakah username dan password valid untuk login."""
    if not username or not password:
        return "Username dan password wajib diisi"

    if username not in AKUN_TERDAFTAR:
        return "Akun tidak ditemukan"

    if AKUN_TERDAFTAR[username] != password:
        return "Login ditolak: password salah"

    return "Login berhasil"
