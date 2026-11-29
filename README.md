DUE hallgatói projekt
Vörösmarty Zoltán-UQFFIW
Segédprogram műholdvevő programozáshoz

Hallgató kódja: UQFFIW

Feladat leírása
Régi műholdvevőt használunk a családban két darabot,melyekre nem tölthető fel csatornalista,ezért kézzel kell felprogramozni,ha változik valamelyik 
csatorna frekvencia.Alkalomszerűen többet is változtatnak.Ehhez ad segítséget a program.Ígx nem kell havonta bérelni 1500 Ft-ért a két műholdvevőt,
de egy kis munka akad néha vele.
A program a szolgáltatói ÁSZF PDF dokumentumából (helyi fájlból vagy webes hivatkozásról) a kiválasztott vagy újonnan regisztrált műholdas
(DVB-S / DTH) díjcsomag alapján kiszűri a csatornakiosztások adatait (csatornanév, tematika, 5 jegyű frekvencia MHz-ben, polarizáció, szimbólumsebesség).
A grafikus felületen új díjcsomagok regisztrálhatók a legördülő listába, illetve törölhetők a nem kívánt elemek; a módosított lista automatikusan mentésre
kerül (csomagok.json). A feldolgozó a PDF-ben előforduló, ponttal vagy vesszővel elírt frekvenciákat is (pl. 12.111 -> 12111) egységesítve felismeri.
Az eredményt egy sortördelés nélküli, két irányban görgethető szöveges mezőben jeleníti meg igény szerint frekvenciák szerint csoportosítva, számlálja a
talált csatornák darabszámát,és lehetővé teszi az eredmény exportálását PDF fájlba,a csomagnévvel együtt.Az Összes DVB-S /új csomag is/ azért kell,mert 
karácsony tájékán szoktak elérhetővé tenni a csomagomban egyébként nem elérhető csatornákat is néhány hétre.A program még feljesztés alatt van ,
nincs mindenre felkészítve,például nem szabad csomagot módosítani, amikor szűrés van folyamatban,mert nem valós eredmények születnek!


Indításhoz szükséges modulok
Beépített modulok: tkinter, threading, re, urllib.request, tempfile, os, json, textwrap
Külső modulok:
pypdf (PDF dokumentumok szövegének kiolvasásához)
reportlab (szűrt adatok PDF fájlba történő exportálásához)

Modulok és a modulokban használt függvények

tkinter (és ttk, filedialog, messagebox): Grafikus felhasználói felület és eseménykezelés megvalósítása.
    Használt függvények/elemek: Tk(), Frame(), LabelFrame(), Label(), Entry(), Button(), Checkbutton(), Text(), Scrollbar(), Combobox(), StringVar(), BooleanVar(), askopenfilename(),
asksaveasfilename(), showinfo(), showwarning(), showerror(), askyesno(), after(), mainloop().
threading: Háttérszál indítása a PDF letöltéséhez és feldolgozásához, hogy a grafikus felület és a forgó állapotjelző animáció (\ | / -) ne fagyjon le (Thread(), start()).
re: Reguláris kifejezések a DVB-S frekvenciasorok (beleértve az elírt frekvenciákat is) és tematikák automatikus felismeréséhez (compile(), search(), sub()).
urllib.request: PDF dokumentum letöltése webes linkről (Request(), urlopen()).
tempfile és os: Ideiglenesen letöltött PDF fájlok létrehozása, ellenőrzése és törlése (mkstemp(), close(), path.exists(), remove()).
json: A regisztrált és törölt díjcsomagok tartós tárolása JSON formátumban (load(), dump()).
textwrap: Hosszú sorok tördelése a PDF exportálás során (wrap()).

Bemutatandó modul (reportlab)
reportlab (reportlab.pdfgen.canvas, reportlab.pdfbase.pdfmetrics, reportlab.pdfbase.ttfonts.TTFont, reportlab.lib.pagesizes.A4): Új PDF dokumentum generálása a 
szűrési eredményekből (pdf_export.py).
Használt függvények:
    pdfmetrics.registerFont() Magyar ékezetes karaktereket támogató, fix szélességű (Consolas) betűtípus regisztrálása.
    canvas.Canvas() A PDF rajzvászon létrehozása A4-es lapmérettel.
    c.setFont() Betűtípus és betűméret beállítása a dokumentumban.
    c.drawString() A fejléc és a kiszűrt csatornasorok kiírása a PDF oldalra.
    c.showPage() Új oldal nyitása, ha a lista nem fér ki egy oldalra.
    c.save()  Az elkészült PDF fájl mentése a kiválasztott helyre.

pypdf PdfReader osztály és extract_text() eljárás a bemeneti PDF oldalainak beolvasásához.

Saját modulok
vz_feldolgozo.py:
    vz_szoveg_tisztitasa(szoveg): A PDF-ből kiolvasott szövegek felesleges szóközöinek és sortöréseinek eltávolítása (split(), join()).
    vz_nev_es_tema_szetvalasztasa(kozepso_resz): A csatornanév és a tematika automatikus szétválasztása a táblázatsorokból.
    vz_adatok_kinyerese(forras, valasztott_csomag): A helyi vagy webes PDF megnyitása, a DVB-S / DTH oldalak kiszűrése és a frekvencia (elírások javításával), polarizáció,
valamint szimbólumsebesség adatok kinyerése.

csomag_tarolo.py:
    csomagok_betoltese(fajlnev): A mentett díjcsomagok beolvasása a csomagok.json fájlból, vagy az alapértelmezett lista visszaadása.
    csomagok_mentese(csomagok, fajlnev): A módosított díjcsomaglista mentése a csomagok.json fájlba.

pdf_export.py:
    pdf_mentese(mentes_helye, tartalom, cim): A szűrt csatornalista formázott exportálása A4-es PDF dokumentumba a reportlab modul segítségével.

Osztályok
VZMuholdFeldolgozo (vz_feldolgozo.py): A kinyert műholdas csatornaadatok tárolásáért, frekvencia szerinti csoportosításáért és oszlopos formázásáért felelős osztály.
  Metódusai: __init__(), vz_betoltes(), vz_formazott_szoveg().
VZMuholdFelulet (felulet.py): A Tkinter alapú grafikus felületet, a csomagregisztrációt és törlést, a háttérszálas folyamatokat, a forgó állapotjelzőt, a csatornaszámlálót
és a felhasználói eseményeket (tallózás, szűrés, PDF export) kezelő osztály.
  Metódusai: __init__(), csomag_hozzaadasa(), csomag_torlese(), animacio_frissitese(), fajl_tallozasa(), szures_futtatasa(), hatter_szures(), szures_befejezve(),
nezet_frissitese(), exportalas_pdf().


Indítás: main.py
Alapablak: root (tk.Tk())
Programnév (példány): app (VZMuholdFelulet(root))

A programban az alábbi linken elérhető fájlt kell megnyitni,
mely a projekt könyvtárában is megtalálható ASZF_1B_melleklet_1_fuggelek_hatalyos_20260101.pdf
néven

Link:https://multimedia.one.hu/pdf/one/aszf/20210630Utan/lakossagi/2026/2026-01-01/ASZF_1B_melleklet_1_fuggelek_hatalyos_20260101.pdf?_gl=1*2c9frp*_gcl_au*MjAyNzA0MjQ4LjE3OTU3NDAwMTkuMTE4NTc1MzQ2NC4xNzk1NzQxMzU0LjE3OTU3NDEzNjUuNzI2NjI0MjY2LjE3OTU3NDEzNTQuMTc5NTc0MTM2NQ..*_ga*Mzg4MzE1Mzc2LjE3OTU3NDAwMjA.*_ga_5EG6K08233*czE3OTU3NDAwMjAkbzEkZzEkdDE3OTU3NDE0OTIkajQyJGwwJGgw

