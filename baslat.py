"""Enerjiİz'i tek adımda çalıştırır: ortamı kurar, sunucuyu başlatır, tarayıcıyı açar.

Windows'ta Baslat-Windows.bat, macOS'ta Baslat-Mac.command dosyasına çift tıklayın.
İlk çalıştırmada internet gerekir; sonraki çalıştırmalarda gerekmez.
"""

import os
import secrets
import socket
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
READY = VENV / "kurulum-tamam"


def setup() -> None:
    requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8")
    if not (PYTHON.exists() and READY.exists() and READY.read_text(encoding="utf-8") == requirements):
        print("İlk kurulum yapılıyor, birkaç dakika sürebilir...", flush=True)
        subprocess.run([sys.executable, "-m", "venv", "--clear", str(VENV)], check=True)
        subprocess.run([str(PYTHON), "-m", "pip", "install", "--quiet", "--disable-pip-version-check",
                        "-r", str(ROOT / "requirements.txt")], check=True)
        READY.write_text(requirements, encoding="utf-8")
    env = ROOT / ".env"
    if not env.exists():
        # Her bilgisayar kendi gizli anahtarını üretir; .env GitHub'a gönderilmez.
        env.write_text(f"DATABASE_URL=sqlite:///enerji.db\nSECRET_KEY={secrets.token_hex(32)}\n"
                       "ACCESS_TOKEN_EXPIRE_MINUTES=240\nDEMO_MODE=true\n", encoding="utf-8")


def free_port() -> int:
    for port in range(8000, 8020):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    raise RuntimeError("Boş port bulunamadı. Açık sunucuları kapatıp yeniden deneyin.")


def open_browser(url: str) -> None:
    for _ in range(60):
        try:
            urllib.request.urlopen(f"{url}/health", timeout=1)
            webbrowser.open(url)
            return
        except OSError:
            time.sleep(0.5)


def main() -> None:
    if sys.version_info < (3, 11):
        sys.exit("Python 3.11 veya üzeri gerekli: https://www.python.org/downloads/")
    setup()
    port = free_port()
    url = f"http://127.0.0.1:{port}"
    print(f"\nEnerjiİz açılıyor: {url}\nKapatmak için bu pencereyi kapatın.\n", flush=True)
    threading.Thread(target=open_browser, args=(url,), daemon=True).start()
    subprocess.run([str(PYTHON), "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1",
                    "--port", str(port), "--log-level", "warning"], cwd=ROOT)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except subprocess.CalledProcessError:
        sys.exit("Kurulum tamamlanamadı. İnternet bağlantısını kontrol edip yeniden deneyin.")
