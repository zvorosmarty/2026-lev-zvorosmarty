import json
import os

ALAP_CSOMAGOK = [
    "Összes DVB-S /új csomag is/",
    "Közszolgálati TV csomag",
    "TV Basic",
    "TV Medium",
    "TV Family",
    "Üzleti TV Midi",
    "Üzleti TV Maxi",
]


def csomagok_betoltese(fajlnev="csomagok.json"):
    if os.path.exists(fajlnev):
        try:
            with open(fajlnev, "r", encoding="utf-8") as f:
                betoltott = json.load(f)
                if isinstance(betoltott, list) and betoltott:
                    return betoltott
        except (OSError, json.JSONDecodeError):
            pass
    return list(ALAP_CSOMAGOK)


def csomagok_mentese(csomagok, fajlnev="csomagok.json"):
    with open(fajlnev, "w", encoding="utf-8") as f:
        json.dump(csomagok, f, ensure_ascii=False, indent=2)