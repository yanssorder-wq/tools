# WEB-RETAS

Banner: YANSS
Platform: Android / Termux
Runtime: Python 3

## Instalasi di Termux

### Jalankan perintah berikut satu per satu:
```bash
pkg update -y && pkg upgrade -y
pkg install -y git python
git clone https://github.com/yanssorder-wq/tools.git
cd tools
chmod +x install.sh
bash install.sh
python main.py



## Menu yang tersedia ditampilkan melalui program setelah dijalankan. Pilih nomor menu sesuai fitur yang ingin dibuka.

NIK format checker
Fitur NIK format checker tersedia pada menu 28.
Memeriksa apakah input terdiri dari tepat 16 digit angka.
Pemrosesan dilakukan secara lokal.
Tampilan nomor disamarkan.
Pemeriksaan format tidak membuktikan bahwa NIK asli, aktif, atau terdaftar.
Fitur ini tidak menguraikan data identitas seperti tanggal lahir, jenis kelamin, atau wilayah.
Memperbarui dari GitHub
Untuk mengambil perubahan terbaru:
cd REPOSITORY
git pull
Menjalankan dari folder hasil clone
Pastikan posisi terminal berada di folder project yang berisi main.py dan requirements.txt:
pwd
ls
python main.py
Catatan
Pastikan koneksi internet aktif saat clone repository dan memasang dependency.
Jangan mengunggah token, password, API key, atau data pribadi ke repository publik.
Gunakan fitur pengujian web hanya pada sistem yang kamu miliki atau yang secara jelas mengizinkan pengujian.
