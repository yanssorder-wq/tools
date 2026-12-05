#!/data/data/com.termux/files/usr/bin/bash
# install.sh - WEB-RETAS Termux installer

echo "[*] WEB-RETAS installer for Termux"
echo

# update & install deps
pkg update -y
pkg install -y python git

# pip
pip install --upgrade pip
pip install -r requirements.txt

# make executable
chmod +x main.py
chmod +x install.sh

echo
echo "[+] Done."
echo "[+] Jalankan: python main.py"
echo
