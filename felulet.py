import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from vz_feldolgozo import VZMuholdFeldolgozo


class VZMuholdFelulet:
    def __init__(self, root):
        self.root = root
        self.root.title("ONE ÁSZF feldolgozó program")
        self.root.geometry("820x620")

        self.feldolgozo = VZMuholdFeldolgozo()


        self.dolgozik = False
        self.forgo_jelek = ["\\", "|", "/", "-"]
        self.jel_index = 0


        fejlec_keret = tk.Frame(self.root)
        fejlec_keret.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(
            fejlec_keret,
            text="Segédprogram műholdvevő programozáshoz",
            font=("Arial", 11, "bold"),
            fg="navy"
        ).pack()


        forras_keret = tk.LabelFrame(self.root, text="Helyi PDF fájl vagy webes elérési út", padx=10, pady=8)
        forras_keret.pack(fill=tk.X, padx=10, pady=5)

        self.forras_var = tk.StringVar()
        tk.Entry(forras_keret, textvariable=self.forras_var, width=70).pack(side=tk.LEFT, padx=5)
        tk.Button(forras_keret, text="Tallózás...", command=self.fajl_tallozasa).pack(side=tk.LEFT, padx=5)


        szuro_keret = tk.LabelFrame(self.root, text=" Szűrés", padx=10, pady=8)
        szuro_keret.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(szuro_keret, text="Csomag:").pack(side=tk.LEFT, padx=5)
        self.csomag_var = tk.StringVar(value="TV Medium")
        csomagok = [
            "Összes DVB-S /új csomag is/",
            "Közszolgálati TV csomag",
            "TV Basic",
            "TV Medium",
            "TV Family",
            "Üzleti TV Midi",
            "Üzleti TV Maxi"
        ]
        ttk.Combobox(szuro_keret, textvariable=self.csomag_var, values=csomagok, width=25, state="readonly").pack(side=tk.LEFT, padx=5)

        self.csoportosit_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            szuro_keret,
            text="Csoportosítás frekvencia szerint (kézi hangoláshoz)",
            variable=self.csoportosit_var,
            command=self.nezet_frissitese
        ).pack(side=tk.LEFT, padx=15)


        gomb_keret = tk.Frame(self.root)
        gomb_keret.pack(fill=tk.X, padx=10, pady=5)

        self.szures_gomb = tk.Button(gomb_keret, text="Szűrés indítása", bg="lightgreen", command=self.szures_futtatasa)
        self.szures_gomb.pack(side=tk.LEFT, padx=5)

        self.export_gomb = tk.Button(gomb_keret, text="Exportálás PDF-be", bg="lightblue", command=self.exportalas_pdf)
        self.export_gomb.pack(side=tk.LEFT, padx=5)


        self.allapot_cimke = tk.Label(gomb_keret, text="", font=("Consolas", 11, "bold"), fg="red")
        self.allapot_cimke.pack(side=tk.LEFT, padx=15)


        self.szamlalo_cimke = tk.Label(gomb_keret, text="Talált csatornák: 0 db", font=("Arial", 10, "bold"),
                                       fg="darkgreen")
        self.szamlalo_cimke.pack(side=tk.RIGHT, padx=10)


        nezet_keret = tk.LabelFrame(self.root, text=" Kiszűrt csatornák ", padx=10, pady=8)
        nezet_keret.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        gorgeto = tk.Scrollbar(nezet_keret)
        gorgeto.pack(side=tk.RIGHT, fill=tk.Y)

        self.view_szoveg = tk.Text(nezet_keret, wrap=tk.WORD, yscrollcommand=gorgeto.set, font=("Consolas", 10))
        self.view_szoveg.pack(fill=tk.BOTH, expand=True)
        gorgeto.config(command=self.view_szoveg.yview)

    def animacio_frissitese(self):

        if self.dolgozik:
            aktualis_jel = self.forgo_jelek[self.jel_index]
            self.allapot_cimke.config(text=f"Kérem várjon {aktualis_jel}")
            self.jel_index = (self.jel_index + 1) % len(self.forgo_jelek)
            self.root.after(150, self.animacio_frissitese)
        else:
            self.allapot_cimke.config(text="")

    def fajl_tallozasa(self):
        utvonal = filedialog.askopenfilename(filetypes=[("PDF fájlok", "*.pdf")])
        if utvonal:
            self.forras_var.set(utvonal)

    def szures_futtatasa(self):
        forras = self.forras_var.get().strip()
        if not forras:
            messagebox.showwarning("Hiányzó adat", "Adj meg egy PDF fájlt vagy webes linket!")
            return

        self.dolgozik = True
        self.szures_gomb.config(state=tk.DISABLED)
        self.animacio_frissitese()


        szal = threading.Thread(target=self.hatter_szures, args=(forras, self.csomag_var.get()))
        szal.start()

    def hatter_szures(self, forras, csomag):
        hiba_uzenet = None
        try:
            self.feldolgozo.vz_betoltes(forras, csomag)
        except Exception as hiba:
            hiba_uzenet = str(hiba)


        self.root.after(0, lambda: self.szures_befejezve(hiba_uzenet))

    def szures_befejezve(self, hiba_uzenet):
        self.dolgozik = False
        self.szures_gomb.config(state=tk.NORMAL)

        if hiba_uzenet:
            messagebox.showerror("Hiba", f"Hiba történt a feldolgozás során:\n{hiba_uzenet}")
        else:
            self.nezet_frissitese()

    def nezet_frissitese(self):

        darab = len(self.feldolgozo.adatok)
        self.szamlalo_cimke.config(text=f"Talált csatornák: {darab} db")

        szoveg = self.feldolgozo.vz_formazott_szoveg(self.csoportosit_var.get())
        self.view_szoveg.delete("1.0", tk.END)
        self.view_szoveg.insert(tk.END, szoveg)

    def exportalas_pdf(self):
        tartalom = self.view_szoveg.get("1.0", tk.END).strip()
        if not tartalom:
            messagebox.showwarning("Üres lista", "Nincs mit exportálni!")
            return

        mentes_helye = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF fájl", "*.pdf")],
            initialfile="muhold_frekvenciak.pdf"
        )
        if not mentes_helye:
            return

        #betutipus = "Courier"
        try:
            pdfmetrics.registerFont(TTFont("Consolas", "C:/Windows/Fonts/consola.ttf"))
            betutipus = "Consolas"
        except Exception:
            betutipus = "Courier"

        try:
            c = canvas.Canvas(mentes_helye, pagesize=A4)
            szelesseg, magassag = A4
            y = magassag - 40

            c.setFont(betutipus, 12)
            c.drawString(40, y, "Segédprogram műholdvevő programozáshoz - Exportált lista")
            y -= 25
            c.setFont(betutipus, 10)

            for sor in tartalom.splitlines():
                if y < 40:
                    c.showPage()
                    c.setFont(betutipus, 10)
                    y = magassag - 40
                c.drawString(40, y, sor)
                y -= 15

            c.save()
            messagebox.showinfo("Siker", "A PDF exportálás sikeresen megtörtént!")
        except Exception as hiba:
            messagebox.showerror("Mentési hiba", f"Nem sikerült elmenteni a PDF fájlt:\n{hiba}")
