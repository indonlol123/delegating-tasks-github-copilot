# Catatan kursus Delegating Tasks to GitHub Copilot

Kursus LinkedIn Learning oleh Tiffany Teasley, selesai 19 Desember 2026.
Ringkasan ini ditulis dengan kata-kata sendiri dari materi yang dipelajari.

## Pengantar

Vibe coding tidak tahan di pekerjaan sungguhan. Insinyur yang baik tidak
sekadar melengkapi kode, mereka mendelegasikan tugas. Kuncinya spec-driven
development: instruksi dan batasan yang jelas menghasilkan keluaran yang
bisa dipercaya, karena AI mengerjakan apa yang dikatakan, bukan apa yang
dipikirkan. Karena kebanyakan tim hidup di GitHub, kursus ini memakai
GitHub Copilot, tetapi keterampilan delegasinya berlaku di alat lain.

## Merancang file instruksi

File instruksi seperti `.github/muse-instructions.md` memberi konteks
tetap ke AI: keadaan proyek, gaya kode, batasan, dan cara verifikasi,
supaya tiap tugas tidak mulai dari nol. Contohnya ada di repo ini.

## Delegasi tugas terstruktur

Tugas didelegasikan sebagai brief: tujuan spesifik, konteks cukup, batasan
eksplisit, dan kriteria selesai yang bisa diperiksa. Alat di repo ini
menyusun brief seperti itu dan memberi peringatan bila ada bagian yang
kosong.

## Lingkungan yang ramah agent

Repo yang rapi, pengujian yang jalan, dan dokumentasi yang jelas membuat
agent AI bisa bekerja dan membuktikan hasilnya, bukan sekadar mengklaim.

## Debugging berbasis log

Saat hasil delegasi salah, log dan keluaran pengujian adalah bukti untuk
memperbaiki brief berikutnya, bukan tebakan.

## Batasan keamanan dan kondisi berhenti

AI perlu tahu batas yang tidak boleh dilewati dan kapan harus berhenti lalu
bertanya, misalnya saat spesifikasi tidak jelas atau perubahan menyentuh
di luar cakupan. Itu sebabnya brief di proyek ini mewajibkan kondisi
berhenti.

## Integrasi end-to-end

Delegasi yang baik mengalir dari brief, pengerjaan, verifikasi pengujian,
sampai peninjauan manusia sebelum digabungkan.
