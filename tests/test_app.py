from src.app import app


def test_health_endpoint():
    client = app.test_client()
    respons = client.get("/health")
    assert respons.status_code == 200
    assert respons.get_json()["status"] == "ok"


def test_halaman_login_tampil():
    client = app.test_client()
    respons = client.get("/")
    assert respons.status_code == 200
    assert b"Login Portal Kampus" in respons.data


def test_login_web_berhasil():
    client = app.test_client()
    respons = client.post("/login", data={"username": "Mada", "password": "mada07810"})
    assert b"Login berhasil" in respons.data


def test_login_web_password_salah():
    client = app.test_client()
    respons = client.post("/login", data={"username": "Mada", "password": "salah"})
    assert b"Login ditolak" in respons.data
