# Instruksi untuk GitHub Copilot

## Konteks proyek

Alat baris perintah Python untuk menyusun brief delegasi tugas ke AI coding.
Kode ada di `src/delegasi_copilot/`, pengujian di `tests/`.

## Gaya kode

- Python 3.10 ke atas, hanya pustaka standar.
- Nama fungsi dan variabel bahasa Indonesia yang jelas.
- Setiap modul punya docstring singkat yang menjelaskan maksudnya.

## Batasan

- Jangan menambah dependensi baru tanpa persetujuan.
- Jangan mengubah perilaku perintah yang sudah ada di luar tugas.
- Jangan mengarang data atau hasil pengujian.

## Cara verifikasi

- Jalankan pengujian di `tests/` dan pastikan semuanya lulus.
- Coba perintah `brief` dengan contoh di README dan periksa keluarannya.

## Kondisi berhenti

Berhenti dan tanyakan bila spesifikasi tugas tidak jelas, bila perubahan
menyentuh berkas di luar cakupan tugas, atau bila pengujian lama mulai gagal.
