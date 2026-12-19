# Delegating Tasks to GitHub Copilot

Proyek Python yang menerapkan materi kursus LinkedIn Learning
Delegating Tasks to GitHub Copilot: Building Faster, Smarter Engineering
Practices oleh Tiffany Teasley, selesai 19 Desember 2026.

Inti materinya: berhenti vibe coding dan sekadar melengkapi kode, lalu
beralih mendelegasikan tugas sungguhan ke AI dengan spec-driven development.
AI mengerjakan apa yang dikatakan, bukan apa yang dipikirkan, jadi instruksi,
batasan, dan kondisi berhenti harus ditulis jelas supaya hasilnya bisa
dipercaya. Keterampilan delegasinya berlaku di alat AI coding lain juga.

## Isi proyek

- `.github/muse-instructions.md` contoh file instruksi untuk Copilot:
  konteks proyek, gaya kode, batasan, dan cara verifikasi.
- `src/delegasi_copilot/` alat baris perintah penyusun brief delegasi tugas:
  tujuan, konteks, batasan, kondisi berhenti, dan kriteria selesai.
- `docs/catatan-kursus.md` ringkasan materi per bab.
- `tests/` pengujian.

## Cara pakai

```bash
PYTHONPATH=src python -m delegasi_copilot brief \
  --tujuan "tambah validasi email di formulir pendaftaran" \
  --konteks "modul auth, Python 3.12, tanpa dependensi baru" \
  --batasan "jangan ubah skema database" \
  --berhenti "berhenti dan tanya bila format email yang diterima tidak jelas" \
  --selesai "pengujian validasi lulus"
```

Brief yang dihasilkan siap ditempel sebagai issue atau prompt untuk Copilot
agent, lengkap dengan batasan dan kondisi berhenti.
