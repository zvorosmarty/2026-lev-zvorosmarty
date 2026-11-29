import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from csomag_tarolo import csomagok_betoltese, csomagok_mentese
from pdf_export import pdf_mentese
from vz_feldolgozo import VZMuholdFeldolgozo


class VZMuholdFelulet:

    def __init__(self, root):
        self.root = root
        self.root.title("ONE ÁSZF feldolgozó program v1.0")
        self.root.geometry("950x660")

        self.feldolgozo = VZMuholdFeldolgozo()

        self.dolgozik = False
        self.forgo_jelek = ["\\", "|", "/", "-"]
        self.jel_index = 0

        self.csomag_fajl = "csomagok.json"
        self.csomagok = csomagok_betoltese(self.csomag_fajl)

        fejlec_keret = tk.Frame(self.root)
        fejlec_keret.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(
            fejlec_keret,
            text="Segédprogram műholdvevő programozáshoz",
            font=("Arial", 11, "bold"),
            fg="navy",
        ).pack()

        forras_keret = tk.LabelFrame(
            self.root,
            text="Helyi PDF fájl vagy webes elérési út",
            padx=10,
            pady=8,
        )
        forras_keret.pack(fill=tk.X, padx=10, pady=5)

        self.forras_var = tk.StringVar()
        tk.Entry(forras_keret, textvariable=self.forras_var).pack(
            side=tk.LEFT, padx=5, fill=tk.X, expand=True
        )
        tk.Button(
            forras_keret, text="Tallózás...", command=self.fajl_tallozasa
        ).pack(side=tk.LEFT, padx=5)

        szuro_keret = tk.LabelFrame(
            self.root, text=" Szűrés és csomagkezelés ", padx=10, pady=8
        )
        szuro_keret.pack(fill=tk.X, padx=10, pady=5)

        felso_szuro_sor = tk.Frame(szuro_keret)
        felso_szuro_sor.pack(fill=tk.X, pady=(0, 6))

        tk.Label(felso_szuro_sor, text="Csomag:").pack(side=tk.LEFT, padx=5)
        kezdo_csomag = (
            "TV Medium" if "TV Medium" in self.csomagok else self.csomagok[0]
        )
        self.csomag_var = tk.StringVar(value=kezdo_csomag)
        self.csomag_combo = ttk.Combobox(
            felso_szuro_sor,
            textvariable=self.csomag_var,
            values=self.csomagok,
            width=48,
            state="readonly",
        )
        self.csomag_combo.pack(side=tk.LEFT, padx=5)

        tk.Button(
            felso_szuro_sor,
            text="Kiválasztott törlése",
            bg="#ffcccc",
            command=self.csomag_torlese,
        ).pack(side=tk.LEFT, padx=5)

        self.csoportosit_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            felso_szuro_sor,
            text="Csoportosítás frekvencia szerint (kézi hangoláshoz)",
            variable=self.csoportosit_var,
            command=self.nezet_frissitese,
        ).pack(side=tk.LEFT, padx=15)

        also_szuro_sor = tk.Frame(szuro_keret)
        also_szuro_sor.pack(fill=tk.X)

        tk.Label(also_szuro_sor, text="Új csomag neve:").pack(
            side=tk.LEFT, padx=5
        )
        self.uj_csomag_var = tk.StringVar()
        uj_csomag_mezo = tk.Entry(
            also_szuro_sor, textvariable=self.uj_csomag_var, width=44
        )
        uj_csomag_mezo.pack(side=tk.LEFT, padx=5)
        uj_csomag_mezo.bind(
            "<Return>", lambda event: self.csomag_hozzaadasa()
        )

        tk.Button(
            also_szuro_sor,
            text="Csomag regisztrálása",
            bg="Lightblue",
            command=self.csomag_hozzaadasa,
        ).pack(side=tk.LEFT, padx=5)

        gomb_keret = tk.Frame(self.root)
        gomb_keret.pack(fill=tk.X, padx=10, pady=5)

        self.szures_gomb = tk.Button(
            gomb_keret,
            text="Szűrés indítása",
            bg="lightgreen",
            command=self.szures_futtatasa,
        )
        self.szures_gomb.pack(side=tk.LEFT, padx=5)

        self.export_gomb = tk.Button(
            gomb_keret,
            text="Exportálás PDF-be csomagnévvel",
            bg="lightblue",
            command=self.exportalas_pdf,
        )
        self.export_gomb.pack(side=tk.LEFT, padx=5)

        self.allapot_cimke = tk.Label(
            gomb_keret, text="", font=("Consolas", 11, "bold"), fg="red"
        )
        self.allapot_cimke.pack(side=tk.LEFT, padx=15)

        self.szamlalo_cimke = tk.Label(
            gomb_keret,
            text="Talált csatornák: 0 db",
            font=("Arial", 10, "bold"),
            fg="black",
        )
        self.szamlalo_cimke.pack(side=tk.RIGHT, padx=10)

        nezet_keret = tk.LabelFrame(
            self.root, text=" Kiszűrt csatornák-szerkeszthető! ", padx=10, pady=8
        )
        nezet_keret.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        gorgeto_y = tk.Scrollbar(nezet_keret, orient=tk.VERTICAL)
        gorgeto_y.pack(side=tk.RIGHT, fill=tk.Y)

        gorgeto_x = tk.Scrollbar(nezet_keret, orient=tk.HORIZONTAL)
        gorgeto_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.view_szoveg = tk.Text(
            nezet_keret,
            wrap=tk.NONE,
            yscrollcommand=gorgeto_y.set,
            xscrollcommand=gorgeto_x.set,
            font=("Consolas", 10),
        )
        self.view_szoveg.pack(fill=tk.BOTH, expand=True)

        gorgeto_y.config(command=self.view_szoveg.yview)
        gorgeto_x.config(command=self.view_szoveg.xview)

        messagebox.showwarning(
            "Figyelmeztetés",
            "Szűrés közben ne módosítsa a csomagot,mert a program erre még nincs felkészítve!",
        )

    def csomag_hozzaadasa(self):
        uj_nev = self.uj_csomag_var.get().strip()
        if not uj_nev:
            messagebox.showwarning("Hiányzó név", "Írd be az új csomag nevét!")
            return

        if any(c.lower() == uj_nev.lower() for c in self.csomagok):
            messagebox.showinfo(
                "Már létezik", f"A '{uj_nev}' csomag már benne van a listában."
            )
            return

        self.csomagok.append(uj_nev)
        self.csomag_combo["values"] = self.csomagok
        self.csomag_var.set(uj_nev)
        self.uj_csomag_var.set("")
        try:
            csomagok_mentese(self.csomagok, self.csomag_fajl)
        except OSError as e:
            messagebox.showwarning(
                "Mentési figyelmeztetés",
                f"A csomaglista mentése nem sikerült:\n{e}",
            )

    def csomag_torlese(self):
        kivalasztott = self.csomag_var.get()
        if kivalasztott == "Összes DVB-S /új csomag is/":
            messagebox.showwarning(
                "Nem törölhető",
                "Az 'Összes DVB-S /új csomag is/' alapértelmezett csomag nem törölhető.",
            )
            return

        if kivalasztott in self.csomagok:
            if messagebox.askyesno(
                "Törlés megerősítése",
                f"Biztosan törölni szeretnéd  '{kivalasztott}' csomagot a listából?",
            ):
                self.csomagok.remove(kivalasztott)
                self.csomag_combo["values"] = self.csomagok
                self.csomag_var.set(self.csomagok[0])
                try:
                    csomagok_mentese(self.csomagok, self.csomag_fajl)
                except OSError as e:
                    messagebox.showwarning(
                        "Mentési figyelmeztetés",
                        f"A csomaglista mentése nem sikerült:\n{e}",
                    )

    def animacio_frissitese(self):
        if self.dolgozik:
            aktualis_jel = self.forgo_jelek[self.jel_index]
            self.allapot_cimke.config(text=f"Kérem várjon {aktualis_jel}")
            self.jel_index = (self.jel_index + 1) % len(self.forgo_jelek)
            self.root.after(150, self.animacio_frissitese)
        else:
            self.allapot_cimke.config(text="")

    def fajl_tallozasa(self):
        sajat_konyvtar = os.path.dirname(os.path.abspath(__file__))
        utvonal = filedialog.askopenfilename(
            initialdir=sajat_konyvtar,
            defaultextension=".pdf",
            filetypes=[("PDF fájlok", "*.pdf")]
        )
        if utvonal:
            self.forras_var.set(utvonal)

    def szures_futtatasa(self):
        forras = self.forras_var.get().strip()
        if not forras:
            messagebox.showwarning(
                "Hiányzó adat", "Adj meg egy PDF fájlt vagy webes linket!"
            )
            return

        self.view_szoveg.delete("1.0", tk.END)
        self.szamlalo_cimke.config(text="Talált csatornák: 0 db")
        self.feldolgozo.adatok = []

        self.dolgozik = True
        self.szures_gomb.config(state=tk.DISABLED)
        self.export_gomb.config(state=tk.DISABLED)
        self.animacio_frissitese()

        szal = threading.Thread(
            target=self.hatter_szures,
            args=(forras, self.csomag_var.get()),
            daemon=True,
        )
        szal.start()

    def hatter_szures(self, forras, csomag):
        hiba_uzenet = None
        try:
            self.feldolgozo.vz_betoltes(forras, csomag)
        except Exception as hiba:
            hiba_uzenet = str(hiba)

        self.root.after(0, self.szures_befejezve, hiba_uzenet)

    def szures_befejezve(self, hiba_uzenet):
        self.dolgozik = False
        self.szures_gomb.config(state=tk.NORMAL)
        self.export_gomb.config(state=tk.NORMAL)

        if hiba_uzenet:
            messagebox.showerror(
                "Hiba", f"Hiba történt a feldolgozás során:\n{hiba_uzenet}"
            )
        else:
            self.nezet_frissitese()

    def nezet_frissitese(self):
        if not hasattr(self.feldolgozo, "adatok"):
            return

        darab = len(self.feldolgozo.adatok)
        self.szamlalo_cimke.config(text=f"Talált csatornák: {darab} db")

        szoveg = self.feldolgozo.vz_formazott_szoveg(self.csoportosit_var.get())
        self.view_szoveg.delete("1.0", tk.END)
        self.view_szoveg.insert(tk.END, szoveg)

    def exportalas_pdf(self):
        tartalom = self.view_szoveg.get("1.0", tk.END).strip()
        if not tartalom:
            messagebox.showwarning("Üres a lista", "Nincs mit exportálni!")
            return

        mentes_helye = filedialog.asksaveasfilename(
            initialdir=os.path.join(os.path.expanduser("~"), "Documents"),
            defaultextension=".pdf",
            filetypes=[("PDF fájl", "*.pdf")],
            initialfile="műholdvevő_programozás.pdf",
        )
        if not mentes_helye:
            return

        csomag_nev = self.csomag_var.get()
        cim = f"Műholdas csatornakiosztás - Csomag: {csomag_nev}"

        try:
            pdf_mentese(mentes_helye, tartalom, cim=cim)
            messagebox.showinfo(
                "Kész!", "A PDF exportálás sikeresen megtörtént!"
            )
        except Exception as hiba:
            messagebox.showerror(
                "Nincs kész!", f"Nem sikerült elmenteni a PDF fájlt:\n{hiba}"
            )