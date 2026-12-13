@echo off
rem Enerjiiz: cift tiklayarak calistirin
cd /d "%~dp0"
set PYTHONUTF8=1
chcp 65001 >nul
py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
if not errorlevel 1 (
  py -3 baslat.py
  pause
  exit /b
)
python -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
if not errorlevel 1 (
  python baslat.py
  pause
  exit /b
)
echo Python 3.11 veya uzeri gerekli. Indirme sayfasi aciliyor.
echo Kurulumda "Add python.exe to PATH" kutusunu isaretleyin, sonra bu dosyaya yeniden cift tiklayin.
start "" https://www.python.org/downloads/
pause
