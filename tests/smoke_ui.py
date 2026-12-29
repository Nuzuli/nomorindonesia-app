"""Smoke test headless: xvfb-run -a python tests/smoke_ui.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kivy.core.window import Window  # noqa: E402
from main import NomorApp  # noqa: E402

Window.size = (400, 800)
app = NomorApp()
akar = app.build()
akar.size = Window.size
akar.do_layout()

for nama, w in [("tombol", app.tombol)] + list(app.tombol_salin.items()):
    assert 0 <= w.x and w.right <= Window.width + 1, (nama, w.x, w.right)
    assert w.height > 0, nama

app.masukan.text = "+62 812-3456-7890"
app.tombol.dispatch("on_press")
assert app.hasil["lokal"] == "0812-3456-7890", app.hasil
assert app.hasil["internasional"] == "+6281234567890"
assert app.hasil["whatsapp"] == "https://wa.me/6281234567890"
assert app.hasil["samaran"] == "0812****7890"
assert "0812-3456-7890" in app.label_hasil["lokal"].text

app.tombol_salin["whatsapp"].dispatch("on_press")
assert "wa.me/6281234567890" in app.status.text, app.status.text

app.masukan.text = "12345"
app.tombol.dispatch("on_press")
assert app.hasil == {} and "Tidak valid" in app.status.text
print("SMOKE OK")
