"""NomorIndonesia - rapikan nomor HP Indonesia, semua lokal."""
from kivy.app import App
from kivy.core.clipboard import Clipboard
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

from nomor import uraikan

TEAL = (0, 0.55, 0.5, 1)
ABU = (0.25, 0.27, 0.3, 1)
BARIS = [("Lokal", "lokal"), ("Internasional", "internasional"),
         ("WhatsApp", "whatsapp"), ("Samaran", "samaran")]


class NomorApp(App):
    def build(self):
        self.title = "NomorIndonesia"
        akar = BoxLayout(orientation="vertical", padding=16, spacing=10)
        akar.add_widget(Label(text="NomorIndonesia", font_size="28sp",
                              size_hint_y=None, height=48, bold=True))
        akar.add_widget(Label(
            text="Rapikan nomor HP: 08..., +62..., atau 62...",
            size_hint_y=None, height=30))
        self.masukan = TextInput(hint_text="Contoh: +62 812-3456-7890",
                                 multiline=False, font_size="20sp",
                                 size_hint_y=None, height=64,
                                 input_type="tel")
        akar.add_widget(self.masukan)
        self.tombol = Button(text="Rapikan", font_size="20sp",
                             size_hint_y=None, height=64,
                             background_normal="", background_color=TEAL)
        self.tombol.bind(on_press=self.rapikan)
        akar.add_widget(self.tombol)
        self.status = Label(text="Semua diproses lokal, tanpa internet.",
                            size_hint_y=None, height=36)
        akar.add_widget(self.status)
        self.label_hasil = {}
        self.tombol_salin = {}
        for nama, kunci in BARIS:
            baris = BoxLayout(spacing=8, size_hint_y=None, height=56)
            lbl = Label(text=nama + ": -", halign="left", valign="middle",
                        font_size="16sp")
            lbl.bind(size=lambda w, s: setattr(w, "text_size", s))
            btn = Button(text="Salin", size_hint_x=None, width=110,
                         background_normal="", background_color=ABU)
            btn.bind(on_press=lambda b, k=kunci: self.salin(k))
            baris.add_widget(lbl)
            baris.add_widget(btn)
            akar.add_widget(baris)
            self.label_hasil[kunci] = lbl
            self.tombol_salin[kunci] = btn
        self.hasil = {}
        return akar

    def rapikan(self, *_):
        hasil = uraikan(self.masukan.text)
        if not hasil["valid"]:
            self.hasil = {}
            self.status.text = "Tidak valid: harus 10-13 digit diawali 08."
            for nama, kunci in BARIS:
                self.label_hasil[kunci].text = nama + ": -"
            return
        self.hasil = hasil
        self.status.text = "Berhasil dirapikan."
        for nama, kunci in BARIS:
            self.label_hasil[kunci].text = nama + ": " + hasil[kunci]

    def salin(self, kunci):
        nilai = self.hasil.get(kunci)
        if not nilai:
            self.status.text = "Rapikan nomor dulu ya."
            return
        try:
            Clipboard.copy(nilai)
            self.status.text = "Tersalin: " + nilai
        except Exception:
            self.status.text = nilai


if __name__ == "__main__":
    NomorApp().run()
