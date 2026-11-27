# 2026-lev-zvorosmarty
DUE hallgatói projekt
Vörösmarty Zoltán-UQFFIW
Segédprogram műholdvevő programozáshoz

Hallgató kódja: UQFFIW

Feladat leírása
A program a szolgáltatói ÁSZF PDF dokumentumából (helyi fájlból vagy webes hivatkozásról) dinamikusan felderíti a benne található műholdas (DVB-S / DTH) díjcsomagokat,
majd a kiválasztott csomag alapján kiszűri a csatornakiosztások adatait (csatornanév, tematika, 5 jegyű frekvencia MHz-ben, polarizáció, szimbólumsebesség).
Az eredményt egy görgethető szöveges mezőben jeleníti meg – igény szerint frekvenciák szerint csoportosítva, számlálja a talált csatornák darabszámát,
és lehetővé teszi az eredmény exportálását PDF fájlba.

Indításhoz szükséges modulok
Beépített modulok: tkinter, threading, re, urllib.request, os
Külső modulok:
pypdf (PDF dokumentumok szövegének kiolvasásához)
reportlab (szűrt adatok PDF fájlba történő exportálásához)

Modulok és a modulokban használt függvények

tkinter (és ttk, filedialog, messagebox): Grafikus felhasználói felület és eseménykezelés megvalósítása.
    Használt függvények/elemek: Tk(), Frame(), LabelFrame(), Label(), Entry(), Button(), Checkbutton(), Text(), Scrollbar(), Combobox(), StringVar(), BooleanVar(), askopenfilename(),
asksaveasfilename(), showinfo(), showwarning(), showerror(), after(), mainloop().
threading: Háttérszál indítása a PDF letöltéséhez és feldolgozásához, hogy a grafikus felület és a forgó állapotjelző animáció (\ | / -) ne fagyjon le (Thread(), start()).
re: Reguláris kifejezések a DVB-S frekvenciasorok, csomagnevek és tematikák automatikus felismeréséhez (compile(), search(), sub()).
urllib.request: PDF dokumentum letöltése webes linkről (urlretrieve()).
os: Ideiglenesen letöltött PDF fájlok ellenőrzése és törlése (path.exists(), remove()).

Bemutatandó modul (reportlab)
reportlab (reportlab.pdfgen.canvas, reportlab.pdfbase.pdfmetrics, reportlab.pdfbase.ttfonts.TTFont): Új PDF dokumentum generálása a szűrési eredményekből.
Használt függvények:
    pdfmetrics.registerFont() Magyar ékezetes karaktereket támogató, fix szélességű (Consolas) betűtípus regisztrálása.
    canvas.Canvas() A PDF rajzvászon létrehozása A4-es lapmérettel.
    c.setFont() Betűtípus és betűméret beállítása a dokumentumban.
    c.drawString() A fejléc és a kiszűrt csatornasorok kiírása a PDF oldalra.
    c.showPage() Új oldal nyitása, ha a lista nem fér ki egy oldalra.
    c.save()  Az elkészült PDF fájl mentése a kiválasztott helyre.

pypdf PdfReader osztály és extract_text() eljárás a bemeneti PDF oldalainak beolvasásához.

Saját modul (vz_feldolgozo.py)
vz_szoveg_tisztitasa(szoveg): A PDF-ből kiolvasott szövegek felesleges szóközöinek és sortöréseinek eltávolítása (split(), join()).
vz_csomagok_felderitese(forras): A PDF dokumentumban szereplő műholdas (DVB-S / DTH) csomagok nevének dinamikus felderítése.
vz_nev_es_tema_szetvalasztasa(kozepso_resz): A csatornanév és a tematika automatikus szétválasztása a táblázatsorokból.
vz_adatok_kinyerese(forras, valasztott_csomag): A helyi vagy webes PDF megnyitása, a DVB-S oldalak kiszűrése és a frekvencia, polarizáció, valamint szimbólumsebesség adatok kinyerése.

Osztályok
VZMuholdFeldolgozo (vz_feldolgozo.py): A kinyert műholdas csatornaadatok tárolásáért, frekvencia szerinti csoportosításáért és oszlopos formázásáért felelős osztály.
  Metódusai: __init__(), vz_betoltes(), vz_formazott_szoveg().
VZMuholdFelulet (felulet.py): A Tkinter alapú grafikus felületet, a háttérszálas folyamatokat, a forgó állapotjelző animációt, a csatornaszámlálót és a felhasználói eseményeket (tallózás,
csomagok felderítése, szűrés, PDF export) kezelő osztály.
  Metódusai: __init__(), animacio_frissitese(), fajl_tallozasa(), csomagok_frissitese(), hatter_csomagok(), csomagok_betoltve(), szures_futtatasa(), hatter_szures(), szures_befejezve(),
nezet_frissitese(), exportalas_pdf().


Indítás: main.py
Alapablak: root (tk.Tk())
Programnév (példány): app (VZMuholdFelulet(root))
Link:https://multimedia.one.hu/pdf/one/aszf/20210630Utan/lakossagi/2026/2026-01-01/ASZF_1B_melleklet_1_fuggelek_hatalyos_20260101.pdf?_gl=1*2c9frp*_gcl_au*MjAyNzA0MjQ4LjE3OTU3NDAwMTkuMTE4NTc1MzQ2NC4xNzk1NzQxMzU0LjE3OTU3NDEzNjUuNzI2NjI0MjY2LjE3OTU3NDEzNTQuMTc5NTc0MTM2NQ..*_ga*Mzg4MzE1Mzc2LjE3OTU3NDAwMjA.*_ga_5EG6K08233*czE3OTU3NDAwMjAkbzEkZzEkdDE3OTU3NDE0OTIkajQyJGwwJGgw
A fájl is benne van a projektben
