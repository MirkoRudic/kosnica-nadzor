# Košnica Nadzor — stanje (11.12.2026)

Verzija **0.15.5** (grana `ui33-37`, nije spojena). Računar u radionici `desktop-fk7e7jt`, `C:\Users\zzroz\Desktop\VAJB\kosnica-nadzor`, port 8800, git klon ovog repoa.
Nastavak u novom četu: pročitaj `AGENTS.md`, `SPECIFICATION.md`, ovaj fajl; pravila `vajb-osnova/RULES.md`.

## Poslednje urađeno
- 0.15.5 (17.12.): RULES_UI UI33–UI37 — base.css 1.10 (slojevi, krive, smanjen pokret, UI27), pill.js (Tema, Osetljivost), Zaustavi držanjem (hold.js), traka napretka preko `transform`. Proba u Chrome-u (Linux) sa lažnim štampačem; testovi prolaze; Windows nije proveren.
- 0.15.4 (14.12): Instalacija git kopije po P14: `Install Kosnica Nadzor.vbs` + `install.pyw` (modul `moduli/install/`); `instaliraj.bat` izbačen, gašenje go2rtc pre pip-a je u `BEFORE`. Nije pokretano na Windows-u (ne znam da li radi dok Mirko ne proba).
- 0.15.3 (11.12): Telegram meni — `/slika` izbačena, `/status` šalje isti tekst, a štampač koji štampa dobija sliku sa kamere (tekst kao opis, sa dugmadima). `/ocistichat` u meniju: „Obriši poslednje poruke“.
- 0.15.2 (07.12): lažna pauza K2 u 17:34 (ramic2_venac, sloj 77): novi sloj preko vrhova svih ramića je velika promena (0,047, prag 0,014) i nije se smatrao rastom jer je veći od 3× praga. Sada: ≥ 90 % u pojasu rasta = rast bez obzira na veličinu; ≥ 50 % u pojasu = samo poruka „moguće odlepljivanje, proveri!“, nikad pauza.
- 0.15.1 (07.12): uski pojas rasta vraćen na širok. 0.15.0 je na K2 (ramic2_venac) slao lažno „moguće odlepljivanje“ otprilike na sat (14:11–17:07, 5 puta, okvir na vrhu zadnjih ramića), jer pogled kamere K2 pogrešno računa visinu (kamera skoro u ravni ploče, 4 ugla ne određuju Z). „Nije problem“ ne važi u projektu, pa se ponavljalo. Odlepljeni ramići 07.12 bili su u zadnjem redu — kamera ih ne vidi (zaklonjeni prednjim).
- 0.15.0 (07.12): odlepljen ramić na K2 (ramic2_venac, Z 1 mm) nije javljen. Uzrok: pojas „ovde štampa raste“ bio je 4 mm nadole i 15 mm okolo, pa je ravan predmet ceo bio „rast“ — 13 promena iznad praga za 30 min, sve oproštene. Sada pojas rasta zc −0,6…+1,2 mm, 4 mm okolo. Promena u starom širokom pojasu = „moguće odlepljivanje, proveri!“ (samo poruka, bez pauze). Test `tests/test_detect_lift.py` (sintetički).
- 0.14.2 (03.12): Telegram komanda `/ocistichat` — briše poruke iz grupe iz poslednjih 48 h (posle potvrde). Pamte se tek od ove verzije, pa starije poruke ne briše.
- 0.14.1 (01.12): odluke posle QA — pauza i greška do 8 s jedna poruka, stop sa ekrana nije pauza, bez prekidača „Javi kad štampa počne“, update.py 1.4, izuzeci V5 i P1 u AGENTS.md.
- 0.14.0 (01.12, pun QA, `QUALITY_REPORT.md`): F9 localguard (tuđa stranica više ne može da zaustavi štampu ni promeni token); Telegram veže samo grupu; neuspela pauza iz app ne utišava pauzu štampača; poruka kad štampač nestane dok je pauziran; dugme „Pogled kamere“ (kalibracija); dialog.js 1.2, base.css 1.4, appwindow.js 1.0 (desni klik); prvi testovi (`tests/`).
- 0.13.6: ponovni pull kad ga prekine istovremena provera. 0.13.5: settingsnav.js 1.1.
- 0.13.4: favicon strane sa ikonicom app (P3).

- 0.13.3: restart posle ažuriranja ne zapinje: ako se skriven prozor ne zatvori, app se gasi sama (nadzor.pyw `finish`, appwindow 1.3).
- 0.13.0: Podešavanja u dve kolone (UI12, settingsnav.js 1.0), version.js 1.3 (svoj izgled dugmeta).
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
- K2 kamera je skoro u ravni ploče: zadnji redovi ravnih predmeta se ne vide. Rešenje: druga kamera odozgo (čeka Mirka). Kalibracija K2 bez visine (treba tačka sa poznatim Z) → zone po visini su pogrešne.
- Spora provera (poređenje sa slikom od pre 10–15 min) — predložena, nije rađena.
- Da li vratiti pauzu za strani predmet.
- Kalibracija pogleda K1 — čeka projekat sa više predmeta po ploči, visokih ≥ 2 cm.
- Edge mini meni: `ugasi_mini_meni.vbs` u VAJB folderu traži administratora — Mirko pokreće sam.
- Auto-login posle nestanka struje: lozinka Microsoft naloga ne prolazi.
- Nadzor za druge radionice: plan u `docs/OTHER_WORKSHOPS_PLAN.md` (korak 1: stabilno kod nas).

## Nije provereno
- 0.10.0 na pravoj štampi: da li maska ploče K2 tačno pada na ploču (provereno na veštačkim slikama).
- Ispravka 0.9.0 na pravim štampama (provereno na veštačkom snimku).
- Nastavak/stop komandom na K2.
