import re
import os
import tempfile
import urllib.request
from pypdf import PdfReader


def vz_szoveg_tisztitasa(szoveg):
    return " ".join(szoveg.split())


def vz_nev_es_tema_szetvalasztasa(kozepso_resz):
    szoveg = vz_szoveg_tisztitasa(kozepso_resz)

    tema_kezdet = re.search(
        r"\s+((?:Hírközszolgálati|Közszolgálati|Gyerek|Sport|Hír-|Film|Zene|Ismeretterjesztő|"
        r"Tematikus|Életmód|Lakberendezés|Idegen|Közösségi|Felnőtt).*)$",
        szoveg,
        re.IGNORECASE
    )
    if tema_kezdet:
        csatorna = szoveg[:tema_kezdet.start()].strip()
        tema = tema_kezdet.group(1).strip()
        return vz_szoveg_tisztitasa(csatorna), vz_szoveg_tisztitasa(tema)

    reszek = szoveg.rsplit(" ", 1)
    if len(reszek) == 2:
        return vz_szoveg_tisztitasa(reszek[0]), vz_szoveg_tisztitasa(reszek[1])
    return szoveg, ""


def vz_adatok_kinyerese(forras, valasztott_csomag):
    helyi_fajl = forras
    ideiglenes = False

    if forras.lower().startswith("https://"):
        fd, helyi_fajl = tempfile.mkstemp(suffix=".pdf")
        os.close(fd)
        ideiglenes = True

        req = urllib.request.Request(
            forras,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as valasz, open(helyi_fajl, "wb") as kimenet:
                kimenet.write(valasz.read())
        except Exception as e:
            if os.path.exists(helyi_fajl):
                os.remove(helyi_fajl)
            raise RuntimeError(f"Nem sikerült letölteni a PDF-et a webcímről:\n{e}")
    else:
        if not os.path.exists(helyi_fajl):
            raise FileNotFoundError(f"A megadott fájl nem található:\n{helyi_fajl}")

    talalatok = []

    minta = re.compile(
        r"(\d+)\s+(.+?)\s+"
        r"(?:High Definition \(HD\)|Standard Definition \(SD\))\s+"
        r"(\d{2}[.,]?\d{3})\s+([HV])\s+(\d+(?:[.,]\d+)?)"
    )

    try:
        olvaso = PdfReader(helyi_fajl)

        for oldal in olvaso.pages:
            oldal_szoveg = oldal.extract_text()
            if not oldal_szoveg:
                continue

            if "DVB-S" not in oldal_szoveg and "DTH" not in oldal_szoveg:
                continue

            if valasztott_csomag != "Összes DVB-S /új csomag is/":
                if valasztott_csomag.lower() not in oldal_szoveg.lower():
                    continue

            for sor in oldal_szoveg.splitlines():
                illesztes = minta.search(sor)
                if illesztes:
                    kozepso_szoveg = illesztes.group(2)
                    csatorna_nev, tema = vz_nev_es_tema_szetvalasztasa(kozepso_szoveg)
                    frekvencia = illesztes.group(3).replace(".", "").replace(",", "")
                    polarizacio = illesztes.group(4)
                    szimbolum = illesztes.group(5)

                    adat = {
                        "frekvencia": frekvencia,
                        "polarizacio": polarizacio,
                        "szimbolum": szimbolum,
                        "csatorna": csatorna_nev,
                        "tema": tema
                    }
                    if adat not in talalatok:
                        talalatok.append(adat)
    finally:
        if ideiglenes and os.path.exists(helyi_fajl):
            os.remove(helyi_fajl)

    return talalatok


class VZMuholdFeldolgozo:
    def __init__(self):
        self.adatok = []

    def vz_betoltes(self, forras, csomag):
        self.adatok = vz_adatok_kinyerese(forras, csomag)
        return self.adatok

    def vz_formazott_szoveg(self, csoportositva=True):
        if not self.adatok:
            return "Nincs találat a megadott feltételekkel (ellenőrizd, hogy DVB-S oldal van-e a PDF-ben)."

        max_nev_hossz = max(len(elem["csatorna"]) for elem in self.adatok)
        oszlop_szelesseg = max_nev_hossz + 4

        sorok = []

        if csoportositva:
            csoportok = {}
            for elem in self.adatok:
                kulcs = f"{elem['frekvencia']} MHz | Pol: {elem['polarizacio']} | Szimbólumseb.: {elem['szimbolum']}"
                if kulcs not in csoportok:
                    csoportok[kulcs] = []

                igazitott_nev = elem["csatorna"].ljust(oszlop_szelesseg)
                csoportok[kulcs].append(f"{igazitott_nev}{elem['tema']}")

            for transponder in sorted(csoportok.keys()):
                sorok.append(f"---> {transponder}")
                for csatorna_sor in csoportok[transponder]:
                    sorok.append(f"   - {csatorna_sor}")
                sorok.append("")
        else:
            for elem in self.adatok:
                igazitott_nev = elem["csatorna"].ljust(oszlop_szelesseg)
                sorok.append(
                    f"{elem['frekvencia']} MHz ({elem['polarizacio']}, SR: {elem['szimbolum']}) -> "
                    f"{igazitott_nev}{elem['tema']}"
                )

        return "\n".join(sorok)