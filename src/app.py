from flask import Flask, jsonify, render_template_string, request

from src.login import validasi_login

app = Flask(__name__)

HALAMAN = """
<!doctype html>
<html lang="id">
<head><meta charset="utf-8"><title>Login Portal Kampus</title></head>
<body style="font-family:sans-serif;max-width:360px;margin:60px auto">
  <h2>Login Portal Kampus</h2>
  <form method="post" action="/login">
    <p><input name="username" placeholder="Username" required></p>
    <p><input name="password" type="password" placeholder="Password" required></p>
    <p><button type="submit">Masuk</button></p>
  </form>
  {% if hasil %}<p><b>Hasil:</b> {{ hasil }}</p>{% endif %}
</body>
</html>
"""


@app.get("/")
def index():
    return render_template_string(HALAMAN, hasil=None)


@app.post("/login")
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    return render_template_string(HALAMAN, hasil=validasi_login(username, password))


@app.get("/health")
def health():
    return jsonify(status="ok", app="validasi-login")


if __name__ == "__main__":
    app.run(debug=True)
