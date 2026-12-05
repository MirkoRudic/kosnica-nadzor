# Košnica Nadzor — stanje (05.12.2026)

Verzija **0.14.4**. Računar u radionici `desktop-fk7e7jt`, `C:\Users\zzroz\Desktop\VAJB\kosnica-nadzor`, port 8800, git klon ovog repoa.
Nastavak u novom četu: pročitaj `AGENTS.md`, `SPECIFICATION.md`, ovaj fajl; pravila `vajb-osnova/RULES.md`.

## Poslednje urađeno
- 0.14.4 (05.12, QA 05.12 krug 2): kartice odmah ispod zaglavlja (K1); zaglavlje pokazuje „Telegram nije povezan“ kad Telegram ne odgovara ili slanje ne uspe (K2); dugmad sa Telegrama vezana za posao — stari/završen posao → „Taj posao je završen.“ (K5); spolja zabranjeni start sa Windows-om i „Ostani pored sata“ (B4); localguard 1.2 — link `/?k=` sa tuđe stranice (Telegram Web) se otvara (bio 403).
- 0.14.3 (05.12, QA 05.12, grana `qa-2026-12-05`): Telegram šalje ponovo posle 429/5xx/timeout i bez HTML-a posle greške parsiranja (L1); tunel bez viška niti i cloudflared procesa (L2); update.py 1.5 — pad pip-a vraća kod i ne restartuje (L3); spolja se ne mogu odvezati grupa, novi link ni tunel (B1); appwindow 1.4, base.css 1.5, localguard 1.1, `allow_foreground` pre `/api/show` (PR1); restart čeka slobodan port (PR2); AGENTS/ATTEMPTS usklađeni (D1, D6). Nije provereno na Windows-u: `allow_foreground`/prozor napred, `taskkill` starog pid-a, `SO_EXCLUSIVEADDRUSE` bind proba, `git reset --keep` sa zaključanim .ico.
- 0.14.2 (03.12): Telegram komanda `/ocistichat` — briše poruke iz grupe iz poslednjih 48 h (posle potvrde). Pamte se tek od ove verzije, pa starije poruke ne briše.
- 0.14.1 (01.12): odluke posle QA — pauza i greška do 8 s jedna poruka, stop sa ekrana nije pauza, bez prekidača „Javi kad štampa počne“, update.py 1.4, izuzeci V5 i P1 u AGENTS.md.
- 0.14.0 (01.12, pun QA, `QUALITY_REPORT.md`): F9 localguard (tuđa stranica više ne može da zaustavi štampu ni promeni token); Telegram veže samo grupu; neuspela pauza iz app ne utišava pauzu štampača; poruka kad štampač nestane dok je pauziran; dugme „Pogled kamere“ (kalibracija); dialog.js 1.2, base.css 1.4, appwindow.js 1.0 (desni klik); prvi testovi (`tests/`).
- 0.13.x: ponovni pull, settingsnav 1.1, favicon (P3), restart ne zapinje (appwindow 1.3), Podešavanja u dve kolone, version.js 1.3.
- 0.12.1: ikonica Nadzora u traci zadataka umesto Python ikonice (appwindow 1.2).
- 0.12.0: nazivi grešaka štampača (`kn/errors.py`, ~100 kodova sa Creality wiki/foruma, 01.12); greška i pauza do 8 s razmaka = jedna poruka.
- 0.11.0 (30.11): sopstveni prozor (WebView2, P3) umesto Edge --app; X sakriva prozor (podešavanje „Ostani pored sata kad se zatvori“). pywebview se instalira pri ažuriranju (requirements).
- 0.10.0: provera slike gleda samo ploču (K2 iz kalibracije, K1 donjih 55 %); dugme „Nije problem“ pamti mesto po štampaču, lista u Podešavanjima. Povod: 27.11 dve poruke „strani predmet“ sa okvirom na gredi iznad ploče (K2, ukras_4_v13).
- 0.9.0: slika se poravnava sa spuštanjem ploče pre poređenja (nema lažnog stranog predmeta zbog oznaka na ploči). Važi za K1 i K2, bez kalibracije.
- 0.9.1: javljena promena postaje novo normalno (nema ponavljanja na 30 min).
- 0.9.2: početak štampe uvek ide na Telegram; 0.8.10: i nastavak.
- 0.8.6: strožija provera pre pauze (2 min, 4 provere, prag ne ispod minimuma, vrh predmeta koji raste se ne broji).
- 0.8.5: format Telegram poruka po Mirku (24.11).

## Odluke
- Bez modela koji sam uči šta je greška: traži stotine primera, imamo desetak (27.11). Učenje = zapamćena mesta „Nije problem“.
- Lažna pauza je najgora greška (24.11, posle pauze 10-satne štampe zbog senke).
- Strani predmet pored projekta: samo poruka, bez pauze (24.11).
- Bez poznatog mesta projekta (K1) nema automatske pauze.
- `materialStatus == 1` = nema filamenta (izmereno na K1).

## Otvoreno
- Šta šalje Telegram aplikacija na telefonu pri otvaranju linka — nije provereno (Telegram Web radi od 0.14.4).
- QA 05.12 P2 nalazi (PR3–PR6, K3, K4, K6–K13) nisu rađeni.
- Da li vratiti pauzu za strani predmet.
- Kalibracija pogleda K1 — čeka projekat sa više predmeta po ploči, visokih ≥ 2 cm.
- Edge mini meni: `ugasi_mini_meni.vbs` u VAJB folderu traži administratora — Mirko pokreće sam.
- Auto-login posle nestanka struje: lozinka Microsoft naloga ne prolazi.
- Nadzor za druge radionice: plan u `docs/OTHER_WORKSHOPS_PLAN.md` (korak 1: stabilno kod nas).

## Nije provereno
- 0.10.0 na pravoj štampi: da li maska ploče K2 tačno pada na ploču (provereno na veštačkim slikama).
- Ispravka 0.9.0 na pravim štampama (provereno na veštačkom snimku).
- Nastavak/stop komandom na K2.
