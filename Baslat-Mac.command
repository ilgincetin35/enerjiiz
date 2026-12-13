#!/bin/bash
# Enerjiiz: cift tiklayarak calistirin
cd "$(dirname "$0")" || exit 1
for py in python3.14 python3.13 python3.12 python3.11 python3 /usr/local/bin/python3 /opt/homebrew/bin/python3; do
  if command -v "$py" >/dev/null 2>&1 && "$py" -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null; then
    "$py" baslat.py
    read -r -p "Kapatmak icin Enter tusuna basin."
    exit
  fi
done
echo "Python 3.11 veya uzeri gerekli. Indirme sayfasi aciliyor; kurduktan sonra bu dosyaya yeniden cift tiklayin."
open "https://www.python.org/downloads/"
read -r -p "Kapatmak icin Enter tusuna basin."
