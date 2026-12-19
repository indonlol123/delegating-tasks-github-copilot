"""Penyusunan brief delegasi tugas untuk AI coding.

Dari materi kursus: delegasi yang bisa dipercaya butuh tujuan yang spesifik,
konteks yang cukup, batasan yang eksplisit, kondisi berhenti, dan kriteria
selesai yang bisa diperiksa. Brief tanpa batasan atau kondisi berhenti
adalah vibe coding, bukan delegasi.
"""

from dataclasses import dataclass, field


@dataclass
class BriefDelegasi:
    """Satu tugas yang didelegasikan ke AI coding."""

    tujuan: str
    konteks: str = ""
    batasan: list[str] = field(default_factory=list)
    kondisi_berhenti: list[str] = field(default_factory=list)
    kriteria_selesai: list[str] = field(default_factory=list)

    def validasi(self) -> list[str]:
        """Kembalikan daftar kekurangan brief, kosong bila siap didelegasikan."""
        masalah = []
        if not self.tujuan.strip():
            masalah.append("tujuan wajib diisi")
        if not self.konteks.strip():
            masalah.append("konteks kosong, AI akan menebak keadaan proyek")
        if not self.batasan:
            masalah.append("batasan kosong, cakupan perubahan tidak terkendali")
        if not self.kondisi_berhenti:
            masalah.append("kondisi berhenti kosong, AI tidak tahu kapan bertanya")
        if not self.kriteria_selesai:
            masalah.append("kriteria selesai kosong, hasil sulit diverifikasi")
        return masalah


def susun_brief(brief: BriefDelegasi) -> str:
    """Susun brief dalam format markdown siap tempel sebagai issue."""
    baris = [f"## Tujuan\n{brief.tujuan.strip()}"]
    if brief.konteks.strip():
        baris.append(f"## Konteks\n{brief.konteks.strip()}")
    if brief.batasan:
        baris.append("## Batasan\n" + "\n".join(f"- {b}" for b in brief.batasan))
    if brief.kondisi_berhenti:
        baris.append(
            "## Kondisi berhenti\n"
            + "\n".join(f"- {k}" for k in brief.kondisi_berhenti)
        )
    if brief.kriteria_selesai:
        baris.append(
            "## Kriteria selesai\n"
            + "\n".join(f"- [ ] {k}" for k in brief.kriteria_selesai)
        )
    return "\n\n".join(baris)
