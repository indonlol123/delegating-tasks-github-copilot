import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from delegasi_copilot import BriefDelegasi, susun_brief


def test_brief_lengkap():
    brief = BriefDelegasi(
        tujuan="tambah validasi email",
        konteks="modul auth Python",
        batasan=["jangan ubah skema database"],
        kondisi_berhenti=["berhenti bila format email tidak jelas"],
        kriteria_selesai=["pengujian validasi lulus"],
    )
    hasil = susun_brief(brief)
    assert "## Tujuan" in hasil
    assert "- jangan ubah skema database" in hasil
    assert "- [ ] pengujian validasi lulus" in hasil
    assert brief.validasi() == []


def test_brief_kosong_diperingatkan():
    brief = BriefDelegasi(tujuan="")
    assert len(brief.validasi()) == 5


def test_bagian_kosong_tidak_dicetak():
    hasil = susun_brief(BriefDelegasi(tujuan="perbaiki bug"))
    assert "## Batasan" not in hasil
    assert "perbaiki bug" in hasil
