import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from src.login import AKUN_TERDAFTAR


def hash_kredensial(username: str, password: str) -> str:
    data = f"{username}:{password}".encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def build_site(output_dir: str = "dist") -> None:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Ambil password admin dari GitHub Secrets jika tersedia (Syarat Poin 6)
    akun = dict(AKUN_TERDAFTAR)
    if os.environ.get("ADMIN_PASSWORD"):
        akun["Admin"] = os.environ["ADMIN_PASSWORD"]

    daftar_hash = {user: hash_kredensial(user, pw) for user, pw in akun.items()}
    commit_sha = os.environ.get("GITHUB_SHA", "lokal")[:7]
    waktu_build = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    # 1. Buat endpoint aktif /health.json
    (out / "health.json").write_text(
        json.dumps(
            {
                "status": "ok",
                "app": "validasi-login-ci",
                "commit": commit_sha,
                "built_at": waktu_build,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    # 2. Buat halaman web interaktif index.html
    html = f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Portal Validasi Login - CI/CD Cloud</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #f1f5f9; margin: 0; padding: 40px 16px; color: #0f172a; }}
    .card {{ max-width: 420px; margin: 0 auto; background: #fff; padding: 28px; border-radius: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); }}
    h2 {{ margin-top: 0; color: #1e3a8a; }}
    input {{ width: 100%; box-sizing: border-box; padding: 10px 12px; margin: 6px 0 14px; border: 1px solid #cbd5e1; border-radius: 8px; }}
    button {{ width: 100%; padding: 11px; background: #1d4ed8; color: #fff; border: 0; border-radius: 8px; font-weight: 600; cursor: pointer; }}
    button:hover {{ background: #1e40af; }}
    .box {{ margin-top: 14px; padding: 10px 12px; border-radius: 8px; font-weight: 600; display: none; }}
    .ok {{ background: #dcfce7; color: #166534; display: block; }}
    .err {{ background: #fee2e2; color: #991b1b; display: block; }}
    hr {{ border: 0; border-top: 1px solid #e2e8f0; margin: 22px 0; }}
    .meta {{ font-size: 12px; color: #64748b; margin-top: 18px; text-align: center; }}
  </style>
</head>
<body>
  <div class="card">
    <h2>Login Portal Kampus</h2>
    <form id="formLogin">
      <label>Username</label>
      <input id="user" placeholder="Masukkan username">
      <label>Password</label>
      <input id="pw" type="password" placeholder="Masukkan password">
      <button type="submit">Masuk</button>
    </form>
    <div id="hasilLogin" class="box"></div>

    <hr>
    <h3>Cek Kekuatan Password</h3>
    <input id="pwCek" type="password" placeholder="Minimal 8 karakter & ada angka">
    <button type="button" id="btnCek">Periksa Password</button>
    <div id="hasilCek" class="box"></div>

    <div class="meta">
      Versi Deploy: <b>{commit_sha}</b> &bull; {waktu_build}<br>
      <a href="./health.json">Cek Endpoint /health.json</a>
    </div>
  </div>

  <script>
    const AKUN_HASH = {json.dumps(daftar_hash)};

    async function sha256(teks) {{
      const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(teks));
      return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, "0")).join("");
    }}

    document.getElementById("formLogin").addEventListener("submit", async (e) => {{
      e.preventDefault();
      const u = document.getElementById("user").value.trim();
      const p = document.getElementById("pw").value;
      const box = document.getElementById("hasilLogin");

      if (!u || !p) {{
        box.className = "box err";
        box.textContent = "Username dan password wajib diisi";
        return;
      }}
      if (!(u in AKUN_HASH)) {{
        box.className = "box err";
        box.textContent = "Akun tidak ditemukan";
        return;
      }}
      const h = await sha256(u + ":" + p);
      if (AKUN_HASH[u] !== h) {{
        box.className = "box err";
        box.textContent = "Login ditolak: password salah";
        return;
      }}
      box.className = "box ok";
      box.textContent = "Login berhasil";
    }});

    document.getElementById("btnCek").addEventListener("click", () => {{
      const p = document.getElementById("pwCek").value;
      const box = document.getElementById("hasilCek");
      const kuat = p.length >= 8 && /\\d/.test(p);
      box.className = kuat ? "box ok" : "box err";
      box.textContent = kuat
        ? "Password kuat (minimal 8 karakter & mengandung angka)"
        : "Password lemah (harus >= 8 karakter & mengandung angka)";
    }});
  </script>
</body>
</html>
"""
    (out / "index.html").write_text(html, encoding="utf-8")
    print(f"Build web berhasil di folder '{output_dir}/'")


if __name__ == "__main__":
    build_site()
