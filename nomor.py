"""Rapikan nomor HP Indonesia. Tanpa dependensi, tanpa internet."""
import re

POLA = re.compile(r"^08[1-9]\d{7,10}$")


def normalisasi(teks):
    bersih = re.sub(r"[\s\-().]", "", str(teks).strip())
    if bersih.startswith("+62"):
        bersih = "0" + bersih[3:]
    elif bersih.startswith("62") and len(bersih) >= 11:
        bersih = "0" + bersih[2:]
    elif bersih.startswith("8"):
        bersih = "0" + bersih
    return bersih if POLA.match(bersih) else None


def uraikan(teks):
    nomor = normalisasi(teks)
    if nomor is None:
        return {"valid": False}
    internasional = "62" + nomor[1:]
    return {
        "valid": True,
        "lokal": "-".join([nomor[:4], nomor[4:8], nomor[8:]]),
        "internasional": "+" + internasional,
        "whatsapp": "https://wa.me/" + internasional,
        "samaran": nomor[:4] + "****" + nomor[-4:],
    }
