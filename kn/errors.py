"""Creality error codes (K1 Max, K2 Plus) -> short Serbian name for Telegram and the page.

The printer sends only a number (`err.errcode`, e.g. 101). K2 Plus shows the same error on its screen with
letters in front (AC0101): the letters are the module, the last 4 digits are the number we get.
Sources (01.12.2026): Creality wiki "K1 series error code summary", Creality forum "K2 Plus error code
correspondence table". Unknown number -> only the number, never a guess.
"""

# number -> (K2 screen code or "", name)
CODES = {
    100: ("", "kopiranje fajla sa USB-a nije uspelo"),
    101: ("AC0101", "AI kamera štampača vidi špagete / lošu štampu"),
    102: ("", "ime G-code fajla je predugačko"),
    103: ("AC0103", "AI kamera štampača vidi loš prvi sloj"),
    104: ("AC0104", "AI kamera štampača vidi strani predmet na ploči"),
    108: ("", "korekcija lidara nije uspela"),
    109: ("", "ventilator ne vraća signal"),
    110: ("BM0110", "nema veze sa matičnom pločom"),
    111: ("BM0111", "nema veze sa pločicom dizne"),
    112: ("BM0112", "nema veze sa pločicom grejne ploče"),
    115: ("CM0115", "nezavršena štampa, pita da li da nastavi"),
    116: ("TR0116", "nestalo filamenta"),
    500: ("AC0500", "AI kamera štampača vidi lošu štampu (samo upozorenje)"),
    501: ("TF0501", "ventilator grla dizne (heat break) ne radi kako treba"),
    502: ("", "ventilator matične ploče ne radi kako treba"),
    503: ("AC0503", "AI kamera štampača vidi problem u prvom sloju (samo upozorenje)"),
    504: ("AL0504", "fajl ne podržava proveru protoka"),
    505: ("AL0505", "lidar se ne javlja"),
    506: ("", "kalibracija lidara nije uspela"),
    507: ("", "poravnanje lidara nije uspelo"),
    508: ("", "memorija štampača je skoro puna"),
    526: ("TF0526", "ventilator za hlađenje modela se sporo okreće"),
    2000: ("XS2000", "sistemska greška, restartuj štampač"),
    2001: ("XS2001", "sistemska greška, restartuj štampač"),
    2002: ("", "matična ploča se ne povezuje"),
    2014: ("", "greška u G-code-u (dužina pokreta)"),
    2016: ("", "štampa nije pauzirana, nastavak odbijen"),
    2019: ("", "zadata temperatura je van opsega"),
    2020: ("", "greška pri vraćanju na nulu (homing)"),
    2021: ("", "vraćanje na nulu (homing) traje predugo"),
    2056: ("", "akcelerometar ne daje podatke"),
    2060: ("XS2060", "sistemska greška, restartuj štampač"),
    2065: ("", "greška akcelerometra (kabl ili čip)"),
    2069: ("", "u fajlu je komanda M107 P3"),
    2090: ("", "matična ploča preopterećena"),
    2091: ("", "prekid veze sa kontrolerom"),
    2093: ("XS2093", "sistemska greška, restartuj štampač"),
    2095: ("", "prvo vrati glavu na nulu (homing)"),
    2111: ("TE2111", "dizna je hladnija od najniže temperature za ekstruziju"),
    2112: ("", "pokret prelazi najveći presek ekstruzije"),
    2210: ("", "ne može da ubaci filament, dizna je hladna"),
    2211: ("", "pauza štampe"),
    2242: ("", "prvo vrati glavu na nulu (homing)"),
    2243: ("", "pokret van opsega"),
    2283: ("", "štampač nije spreman"),
    2294: ("", "kontroler ne odgovara"),
    2295: ("", "restart kontrolera nije uspeo"),
    2298: ("", "kontroler se ugasio"),
    2299: ("", "kontroler ne može da se podesi"),
    2300: ("", "greška kontrolera pri podešavanju"),
    2340: ("", "tražena temperatura grejača je van opsega"),
    2343: ("", "glavni kontroler se ne javlja"),
    2344: ("", "kontroler dizne se ne javlja"),
    2345: ("", "kontroler grejne ploče se ne javlja"),
    2503: ("", "ne čita senzor pritiska za Z"),
    2504: ("", "greška pri vraćanju Z na nulu"),
    2505: ("", "greška drajvera motora"),
    2506: ("", "greška u komunikaciji"),
    2509: ("TE2509", "ne čita temperaturu dizne (senzor otkačen?)"),
    2510: ("CB2510", "ne čita temperaturu grejne ploče (senzor otkačen?)"),
    2511: ("CT2511", "ne čita temperaturu komore (senzor otkačen?)"),
    2512: ("BM2512", "matična ploča se pregreva"),
    2515: ("TE2515", "temperatura dizne preko granice (kratak spoj senzora?)"),
    2516: ("CB2516", "greška senzora temperature grejne ploče"),
    2517: ("CT2517", "senzor temperature komore u kratkom spoju"),
    2520: ("", "senzor pritiska ne odgovara"),
    2521: ("", "greška senzora za nivelaciju"),
    2522: ("", "senzor za nivelaciju ne reaguje"),
    2523: ("", "senzor za nivelaciju gubi podatke"),
    2524: ("", "senzor za nivelaciju ima previše šuma"),
    2526: ("", "Z osa ne ide glatko (preskače korake)"),
    2527: ("", "senzor za nivelaciju šalje nepotpune podatke"),
    2529: ("", "Z homing van granice merenja"),
    2532: ("", "prekinut kabl između dva kontrolera"),
    2533: ("", "treba ponovo nivelisati ploču"),
    2560: ("", "greška veze sa glavnim kontrolerom"),
    2561: ("", "greška veze sa kontrolerom dizne"),
    2562: ("", "greška veze sa kontrolerom grejne ploče"),
    2563: ("", "greška veze računara i kontrolera"),
    2564: ("TE2564", "dizna se ne greje kako treba"),
    2565: ("CB2565", "grejna ploča se ne greje kako treba"),
    2571: ("XD2571", "fajl za štampu je oštećen"),
    2573: ("CX2573", "greška pri vraćanju X ose na nulu"),
    2761: ("TE2761", "fajl ne podržava proveru protoka"),
    2762: ("TE2762", "problem u kvalitetu prvog sloja"),
    2832: ("FR2832", "CFS: filament ne može da se izvuče (zaglavljen?)"),
    2833: ("FR2833", "CFS: filament ne može da se ubaci (zaglavljen?)"),
    2839: ("FR2839", "CFS: nestalo filamenta u slotu"),
    2840: ("FS2840", "CFS: komanda nije podržana u ovom trenutku"),
    2841: ("TC2841", "nož za filament je zaglavljen"),
    2844: ("FB2844", "CFS: PTFE cev ispala iz spojnice, štampa pauzirana"),
    2845: ("FO2845", "ekstruder je verovatno zapušen"),
    2854: ("TC2854", "filament u ekstruderu smeta kalibraciji noža"),
    2855: ("TC2855", "kalibracija noža nije uspela"),
    2856: ("TC2856", "nož je zaglavljen ili nedostaje"),
    2863: ("TR2863", "filament je verovatno pukao u ekstruderu"),
    3000: ("XS3000", "sistemska greška, restartuj štampač"),
    3001: ("XS3001", "sistemska greška, restartuj štampač"),
    3002: ("XS3002", "sistemska greška, restartuj štampač"),
    4828: ("FR4828", "CFS: filament je verovatno pukao u CFS-u"),
}


def describe(code, value="") -> str:
    """'AC0101 – AI kamera štampača vidi špagete / lošu štampu, sigurnost 72 %' (code as the printer shows it)."""
    try:
        n = int(str(code).strip())
    except ValueError:
        n = None
    screen, name = CODES.get(n, ("", ""))
    txt = f"{screen or code}" + (f" – {name}" if name else "")
    prob = _prob(value)
    if prob is not None:
        txt += f", sigurnost {round(prob * 100)} %"
    elif value and not name:
        txt += f" ({value})"
    return txt


def _prob(value):
    """K2 AI errors carry {"prob": 0.71}: how sure the printer's camera is."""
    import json
    try:
        v = json.loads(value) if isinstance(value, str) else value
        p = float(v.get("prob")) if isinstance(v, dict) else None
        return p if p is not None and 0 <= p <= 1 else None
    except (ValueError, TypeError, AttributeError):
        return None
