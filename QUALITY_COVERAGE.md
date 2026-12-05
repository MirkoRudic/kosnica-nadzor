# QUALITY COVERAGE: kosnica-nadzor

Napravio `vajb-osnova/moduli/qa/popis.py`. Status: OK | NALAZ <id> | NE MOŽE <razlog>. Prazno = nije provereno.
QA nije gotov dok `popis.py <app> --provera` ne prođe. Redove koje skripta ne vidi agent dopiše pre provere.

## SPEC (26)

Za svaki red: radi kako piše, u svakoj varijanti koja se na to odnosi.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 1 | SPEC | 1. Pokretanje: Računar se upali i prijavi → Nadzor se pokrene sam, bez prozora (`--tiho`), | SPECIFICATION.md:13 | NE MOŽE Windows prijava/Startup prečica | Mirko: restartuj računar u radionici i prijavi se → posle ~1 min ikonica Košnice pored sata, bez prozora; Telegram grupa radi /status → ako se otvori prozor ili nema ikonice, pošalji snimak ekrana i poslednjih 30 redova `data\logs\kosnica-nadzor_<datum>.log` [korisnik-status] |
| 2 | SPEC | 1. Pokretanje: Ikonica → Otvori: strana Nadzora u sopstvenom prozoru app (WebView2; Edge b | SPECIFICATION.md:14 | NE MOŽE WebView2 prozor i meni ikonice | Mirko: desni klik na ikonicu pored sata → Otvori → mora sopstveni prozor bez adresne trake (ikonica Košnice u traci zadataka); Ugasi u istom meniju → app nestaje (ikonica i prozor) → ako ne, snimak ekrana + dnevnik [korisnik-status] |
| 3 | SPEC | 1. Pokretanje: X na prozoru → prozor se sakrije, nadzor radi dalje pored sata (Podešavanja | SPECIFICATION.md:15 | NE MOŽE X prozora (Windows) | Mirko: X na prozoru → prozor nestaje, ikonica ostaje, Telegram /status i dalje odgovara; isključi „Ostani pored sata kad se zatvori“ pa X → app se gasi (ikonica nestaje) → ako ne, snimak + dnevnik [korisnik-status] |
| 4 | SPEC | 1. Pokretanje: Telegram: bot se veže za prvu **grupu** koja pošalje `/start`; privatna por | SPECIFICATION.md:16 | OK | [dokumentacija-status] telegram.py `_handle`: /start veže samo group/supergroup; tests/test_telegram_bind.py prolazi |
| 5 | SPEC | 1. Pokretanje: Telefon: link iz Telegram grupe (`/strana`) otvara istu stranu preko tunela | SPECIFICATION.md:17 | NE MOŽE pravi Cloudflare tunel | Mirko: u grupi pošalji /strana → otvori link na telefonu (mobilni internet, ne Wi-Fi radionice) → mora strana sa oba štampača; isti link bez `?k=…` (obriši deo posle /) u privatnom prozoru → mora poruka „Otvori link koji je bot poslao…“ → ako ne, snimak ekrana telefona [korisnik-status] |
| 6 | SPEC | 2. Telegram poruke: Pauza i greška u istom trenutku ili do 8 s razmaka → jedna poruka („št | SPECIFICATION.md:39 | OK | [dokumentacija-status] core.py:347-365 (pauza čeka JOIN_S=8 s), :386-395 (greška čeka 8 s), :397-415; test PauseErrorOneMessageTest prolazi |
| 7 | SPEC | 2. Telegram poruke: Javljena promena postaje novo normalno → ista stvar se ne javlja ponov | SPECIFICATION.md:40 | OK | [dokumentacija-status] detect.py:156-162 (posle uzbune `muted_until` 10 min, kandidat se briše), :220-226 (strani predmet 30 min); poređenje uvek sa medijanom od pre 60 s |
| 8 | SPEC | 2. Telegram poruke: „Nije problem“ → to mesto na slici tog štampača se više ne proverava ( | SPECIFICATION.md:41 | OK | [dokumentacija-status] core.py:648-676 (10 % šire, IGNORE_MAX=20, najstarije ispada), :704-705 dugme nestaje + „Zapamćeno…“; app.js renderPlaces + /api/np/delete |
| 9 | SPEC | 2. Telegram poruke: „Obriši poruke“ → briše sve poruke o tom poslu iz grupe, i samu sebe ( | SPECIFICATION.md:42 | OK | [dokumentacija-status] core.py:716-724 briše poruke posla i samu poruku sa dugmetom (AGENTS tvrdi suprotno → NALAZ D1) |
| 10 | SPEC | 2. Telegram poruke: Komande: `/slika` (slika samo štampača koji štampaju; ostali jedan red | SPECIFICATION.md:43 | OK | [dokumentacija-status] core.py:790-801 (/strana, /status, /slika, /ocistichat sa potvrdom), :803-818 slika samo štampača koji štampaju, :826-838 status sa „stanje redovno“; telegram.py wipe |
| 11 | SPEC | 2. Telegram poruke: Pauziraj i Zaustavi iz Telegrama traže potvrdu. Posle komande app čeka | SPECIFICATION.md:44 | OK | [dokumentacija-status] core.py:728-745 potvrda za Pauziraj i Zaustavi; :607-621 čeka promenu state, inače „prethodna komanda nije prošla, proveri!“ |
| 12 | SPEC | 2. Telegram poruke: Dugmad Pauziraj / Nastavi / Zaustavi deluju samo na posao o kome je po | SPECIFICATION.md:45 | OK | [svez] dugmad sa starih poruka: „Taj posao je završen.“, dugmad nestaju, štampaču ništa (test e0054d9) |
| 13 | SPEC | 2. Telegram poruke: Kad Telegram ne primi poruku (previše poruka, greška servera, nema vez | SPECIFICATION.md:46 | OK | [svez] ponovno slanje posle 500/429/timeout, bez HTML-a posle 400 parse; zaglavlje „Telegram nije povezan“ (testovi 303ee37, 842c40d) |
| 14 | SPEC | 3. Provera slike: Gleda se samo ploča (Mirko 27.11): greda, šine, glava i odsjaji iznad pl | SPECIFICATION.md:49 | OK | [dokumentacija-status] core.py:859-866 `_bed` (pogled kamere, inače donjih 55 %, BED_TOP 0.45); detect.py:112-114 |
| 15 | SPEC | 3. Provera slike: Zapamćena mesta („Nije problem“) se ne proveravaju, osim tamo gde je pro | SPECIFICATION.md:50 | OK | [dokumentacija-status] detect.py:115-118 `look & ~(ig & ~r)` — u projektu se uvek proverava |
| 16 | SPEC | 3. Provera slike: Prva 3 sloja se ne proverava; ploča koja se spušta se poravnava pre pore | SPECIFICATION.md:51 | OK | [dokumentacija-status] core.py:553-558 `layer < 3` reset; detect.py:105 `_align` pre poređenja |
| 17 | SPEC | 3. Provera slike: Uzbuna tek kad promena ostane na istom mestu 2 min (4 provere) i pređe p | SPECIFICATION.md:52 | OK | [dokumentacija-status] detect.py:26-27 WARMUP 4 (učenje praga ~2 min), CONFIRM 4; napomena: 4. provera dolazi ~90 s posle prve (HIST_EVERY_S 30) |
| 18 | SPEC | 3. Provera slike: Promena na vrhu predmeta koji upravo raste se ne broji ako nije velika. | SPECIFICATION.md:53 | OK | [dokumentacija-status] detect.py:148-151, 175-185 (`_growth`, `_came_back`) |
| 19 | SPEC | 3. Provera slike: Automatska pauza samo kad je uključeno „Sama pauzira štampu“ (podrazumev | SPECIFICATION.md:54 | OK | [dokumentacija-status] core.py:32 `auto_pause.slika` False; :571-577 bez mesta projekta samo poruka; :578-587 pauza samo uz prekidač |
| 20 | SPEC | 3. Provera slike: Osetljivost: Niska / Srednja / Visoka (Podešavanja). | SPECIFICATION.md:55 | OK | [dokumentacija-status] detect.py:18-22 LEVELS; src/index.src.html:61 seg Niska/Srednja/Visoka |
| 21 | SPEC | 4. Strana: Po štampaču: uživo slika, Projekat (do trenutnog sloja: urađeno žuto, trenutni | SPECIFICATION.md:58 | NALAZ K3 | [korisnik-status] Slika uživo, Projekat (urađeno žuto, trenutni belo, ostalo sivo — main_1280_dark.png), sloj, dizna, ploča, do kraja, Pauziraj/Zaustavi rade (s6). Dugačko ime posla sakriva procenat i izlazi iz kartice na 1024 i 390 |
| 22 | SPEC | 4. Strana: Podešavanja (dve kolone: levo oblasti, desno opcije): Tema, provera slike (uklj | SPECIFICATION.md:59 | OK | [dokumentacija-status] src/index.src.html:56-101 sve navedene oblasti postoje, redosled po UI12; napomena: SPEC ne navodi oblasti „Windows“ i „O programu“ ni dugme „Pošalji link u Telegram“ |
| 23 | SPEC | 4. Strana: Arhiva slika događaja (poslednjih 300). | SPECIFICATION.md:60 | NALAZ D4 | [dokumentacija-status] arhiva čuva ≥ 3000 slika (core.py:252), ne 300 — ponovljen iz prethodnog QA (DOK-2) |
| 24 | SPEC | Nije provereno na pravom štamp: Nastavak i zaustavljanje komandom na K2 (pauza na K1 radi) | SPECIFICATION.md:67 | NE MOŽE pravi K2 | Mirko: na K2 dok štampa: strana → Pauziraj → potvrdi; pa Nastavi; pa Zaustavi → svaki put u Događajima „štampač je potvrdio: …“ u roku 1 min → ako stoji „prethodna komanda nije prošla“, pošalji dnevnik [korisnik-status] |
| 25 | SPEC | Nije provereno na pravom štamp: Pogled kamere K2 (kalibracija); K1 pogled čeka pogodan pro | SPECIFICATION.md:68 | NE MOŽE prava kamera K2 | Mirko: K2 kartica → nišan na slici uživo → klikni 4 ugla ploče (prednji levi, prednji desni, zadnji desni, zadnji levi) → Sačuvaj → u Projektu crtež mora pasti na predmet na ploči → ako ne, pošalji `data\slike\kalibracija_k2.jpg` [korisnik-status] |
| 26 | SPEC | Nije provereno na pravom štamp: Slika projekta sa štampača kao poslednja rezerva. | SPECIFICATION.md:69 | NE MOŽE pravi K1 | Mirko: na K1 pokreni posao čiji .gcode/.3mf NIJE u Desktop\3D → Projekat mora pokazati sliku sa štampača (ne „Projekat nije dostupan“) → ako ne, pošalji red `job preview` iz dnevnika [korisnik-status] |
| 27 | SPEC | SPEC 2 tabela: Štampa počne → „počela štampa“ | dopisano | OK | [dokumentacija-status] core.py:326-332 (napomena: prvi posao koji app vidi posle starta se ne javlja, `if not first` — vidi LOG-5 iz prethodnog QA, nije dokazano) |
| 28 | SPEC | SPEC 2 tabela: Štampa se završi → „štampa završena za …“ + Obriši poruke | dopisano | OK | [dokumentacija-status] core.py:341-346, isključivo „Javi kad se završi“ |
| 29 | SPEC | SPEC 2 tabela: Prekid → „štampa prekinuta“ + Obriši poruke | dopisano | OK | [dokumentacija-status] core.py:370-372 |
| 30 | SPEC | SPEC 2 tabela: Štampač sam pauzira / nastavi | dopisano | NALAZ D5 | [dokumentacija-status] pauza core.py:362/406 sa Nastavi·Zaustavi; nastavak core.py:367 bez dugmadi |
| 31 | SPEC | SPEC 2 tabela: Nema filamenta | dopisano | OK | [dokumentacija-status] core.py:352 materialStatus 1, dugmad Nastavi·Zaustavi |
| 32 | SPEC | SPEC 2 tabela: Štampač javi grešku (naziv, nepoznat kod = broj) | dopisano | OK | [dokumentacija-status] core.py:408-415; errors.py:114-127 (`screen or code`) |
| 33 | SPEC | SPEC 2 tabela: Odlepljivanje ili špagete (+ „Košnica pauzira štampu.“) | dopisano | OK | [dokumentacija-status] core.py:578-587 |
| 34 | SPEC | SPEC 2 tabela: Strani predmet → Pauziraj·Zaustavi·Nije problem, bez pauze | dopisano | OK | [dokumentacija-status] core.py:565-570 |
| 35 | SPEC | SPEC 2 tabela: Promena, mesto projekta nepoznato | dopisano | OK | [dokumentacija-status] core.py:571-577 |
| 36 | SPEC | SPEC 2 tabela: Temperatura dizne | dopisano | OK | [dokumentacija-status] core.py:535-542 (±15°, 90 s, posle 5 min posla — pragovi nisu u SPEC, DOK-10 iz prethodnog QA) |
| 37 | SPEC | SPEC 2 tabela: Glava stoji 10 min | dopisano | OK | [dokumentacija-status] core.py:544-549 |
| 38 | SPEC | SPEC 2 tabela: Štampač nestane 2 min | dopisano | OK | [dokumentacija-status] core.py:515-516 |
| 39 | SPEC | SPEC 2 tabela: Kamera ne daje sliku | dopisano | OK | [dokumentacija-status] core.py:524-525 |
| 40 | SPEC | SPEC 2 tabela: Komanda ne prođe | dopisano | OK | [dokumentacija-status] core.py:620 |
| 41 | SPEC | SPEC 2: Format prvog reda poruke | dopisano | NALAZ D3 | [dokumentacija-status] core.py:287-296 |

## Varijanta (8)

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 42 | Varijanta | Širina prozora 390 / 1024 / 1280+ px |  | NALAZ K1 | [korisnik-status] 1280/1024/390 u obe teme (full_*.png, set_*.png): praznina iznad štampača (K1), procenat nestaje na 1024/390 (K3), dnevnik bočno na 390 (K12), zaglavlje se dodiruje na 390 (K13) |
| 43 | Varijanta | Tamna i svetla tema |  | OK | [korisnik-status] full_{1280,1024,390}_{light,dark}.png, set_light_*.png: obe teme čitljive, tema se čuva i vraća posle osvežavanja |
| 44 | Varijanta | Prazno stanje (prvo pokretanje, bez podataka) i puno stanje (mnogo stavki, dugačka imena) |  | NALAZ K1 | [korisnik-status] Prazno (s17, empty_1280.png): „Telegram nije podešen“, „Još nema događaja.“, „Nema slike“, „Nema slika.“, „nema“ mesta — ali ~200 px praznine iznad kartica. Puno: 57 događaja, dugo ime → K3 |
| 45 | Varijanta | Stari podaci (projekat / podešavanja iz prethodne verzije) posle ažuriranja |  | OK | [korisnik-status] s18: settings iz 0.8.0 (notify.start, bez close_to_tray/ignore/theme, keep_photos 300) dopunjen, vrednosti prikazane; stari događaji bez imena/posla prikazani sa datumom, pokvaren red preskočen, slika u korenu `slike` → grupa „starije“ |
| 46 | Varijanta | Spoljni servis nije povezan / ne odgovara / vrati grešku |  | NALAZ K2 | [korisnik-status] Telegram nedostupan (502 na sve): zaglavlje i dalje zeleno „Telegram: Radionica“; štampači bez veze → „nije povezan“; kamera bez slike → „Nema slike“ (s17); remote dugmad → K9 |
| 47 | Varijanta | Osvežavanje strane i restart app usred posla (stanje se vrati, ništa se ne izgubi ni ne ponovi) |  | OK | [korisnik-status] s16: ubijen server usred štampe (K1 štampa, K2 pauziran) → strana „Aplikacija ne odgovara“ → posle starta sama se vraća, događaji 57→57, nijedna ponovljena Telegram poruka, K2 i dalje Nastavi; s15: osvežavanje dok komanda čeka potvrdu → tačno stanje |
| 48 | Varijanta | Dva zahteva istovremeno (dvoklik, dva prozora, dva posla odjednom) |  | NALAZ K7 | [korisnik-status] Dvoklik na Pauziraj = otkazano (drugi klik pada na pozadinu dijaloga), dvoklik na OK u potvrdi = jedna komanda; dvoklik „Probna poruka“ = dve poruke + dva dijaloga; dvoklik Obriši mesto = jedno brisanje po kliku (ispravno) |
| 49 | Varijanta | Redosled van očekivanog (korisnik odobri / klikne pre nego što prethodni korak završi) |  | NALAZ K6 | [korisnik-status] Potvrda pauze ostaje otvorena kad se posao završi, OK šalje komandu → lažna poruka posle 60 s; stara Telegram dugmad deluju na novi posao (K5); Nastavi dok je stanje „pauzira se“ radi |
| 50 | Varijanta | Bezbednost: Tunel: ključ daje i trajno članstvo u grupi (B1, B2) | dopisano | NALAZ ? | [bezbednost-status] remote.py |
| 51 | Varijanta | Bezbednost: Telegram callback podaci se ne proveravaju po opsegu (B3) | dopisano | NALAZ ? | [bezbednost-status] np2.py |
| 52 | Varijanta | Strana: Telefon kroz tunel (Cf-Ray), dugmad koja server odbija | dopisano | NALAZ K9 | [korisnik-status] s20, s21 |
| 53 | Varijanta | Strana: Pogled kamere na 844×390 i 4:3 slika na 1280×860/1366×768/1280×720 | dopisano | NALAZ K11 | [korisnik-status] s11b |
| 54 | Varijanta | Strana: Esc kad su otvorena dva prozora (Dnevnik/slika iznad Podešavanja ili Arhive) | dopisano | NALAZ K4 | [korisnik-status] s5, s10 |
| 55 | Varijanta | Pravila: Moduli prema `moduli/` (12 kopija) | dopisano | NALAZ PR1 | [pravila-status] localguard, settings, appwindow.js, dialog.js, settingsnav.js, version.js isti; appwindow 1.3<1.4, base.css 1.4<1.5; applog/runlock/tempdir/version isto zaglavlje, drugi sadržaj |
| 56 | Varijanta | Pravila: Izuzeci iz AGENTS.md (V2, V5, P1, P2, P4) | dopisano | OK | [pravila-status] V5 i P1 odluka 01.12; P4 izuzetak je sada deo samog P4 |

## Ruta (0)

Za svaki red: pogrešan ili prazan ulaz, nepostojeći id, ponovljen poziv, tuđa stranica (F9).

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 57 | Ruta | GET /api/state, /api/settings, /api/archive, /api/update | dopisano | OK | [logika-status] 200, ispravan JSON (t_routes.py, živ server 9122) |
| 58 | Ruta | GET /api/raw/<nepostojeći>, /api/frame/<nepostojeći>.jpg, /nema | dopisano | OK | [logika-status] 404 |
| 59 | Ruta | GET /api/preview/k1.jpg?layer=abc / -1 / 999999 | dopisano | OK | [logika-status] 404 bez slike, bez pada |
| 60 | Ruta | GET /api/np/..%2F…, /api/photo/../settings.json, /static/../kn/web.py | dopisano | OK | [logika-status] 404 (regex + Path.name) |
| 61 | Ruta | GET /api/log?days=abc | dopisano | OK | [logika-status] 500 „Greška na serveru.“ (strana šalje samo broj; server ostaje živ) |
| 62 | Ruta | POST /api/cmd prazno / nepostojeći štampač / nepoznata radnja / pokvaren JSON | dopisano | OK | [logika-status] „Nepoznata komanda.“ |
| 63 | Ruta | POST /api/cmd, /api/mute sa nizom umesto teksta; telo JSON niz; Content-Length „abc“ | dopisano | OK | [logika-status] 500, server živ (samo ručno sastavljen zahtev) |
| 64 | Ruta | POST /api/cmd ponovljen (dvoklik Pauziraj) | dopisano | OK | [logika-status] dve komande, obe potvrđene; Telegram „Da, pauziraj“ 2× → 2 poziva on_button (t_poll.py), bezopasno |
| 65 | Ruta | POST /api/view 4 iste tačke / pts tekst / reset | dopisano | OK | [logika-status] „Nema slike sa kamere.“ / ok |
| 66 | Ruta | POST /api/np/delete nepostojeći id / prazno | dopisano | OK | [logika-status] ok:false |
| 67 | Ruta | POST /api/secret loš token / nepoznata vrsta | dopisano | OK | [logika-status] „To ne liči na token.“ |
| 68 | Ruta | POST /api/log/delete days -1 / „abc“ | dopisano | OK | [logika-status] strana dozvoljava samo ≥ 1 (app.js:427); server bez provere, ali samo sa sopstvene strane |
| 69 | Ruta | POST /api/settings pogrešan tip (sensitivity, keep_photos, auto_pause) | dopisano | OK | [logika-status] prihvata; to je B5 (bezbednost), strana šalje samo ispravne vrednosti |

## Kontrola (56)

Za svaki red: vidljiva i klikabilna (uitest.covered), radi, posle klika stanje sačuvano i posle osvežavanja.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 70 | Kontrola | dugme „Tamna“ (index.src.html) | src/index.src.html:58 | OK | [korisnik-status] Tamna: `theme` dark u settings.json, posle osvežavanja aktivna (s3) |
| 71 | Kontrola | dugme „Svetla“ (index.src.html) | src/index.src.html:58 | OK | [korisnik-status] Svetla: `theme` light, `data-theme=light`, posle osvežavanja (s3) |
| 72 | Kontrola | input/checkbox sDetect (index.src.html) | src/index.src.html:60 | OK | [korisnik-status] sDetect: false/true u settings.json, vraćeno posle osvežavanja (s3) |
| 73 | Kontrola | dugme „Niska“ (index.src.html) | src/index.src.html:61 | OK | [korisnik-status] Niska: `sensitivity` niska, vraćeno (s3) |
| 74 | Kontrola | dugme „Srednja“ (index.src.html) | src/index.src.html:61 | OK | [korisnik-status] Srednja: isto (s3) |
| 75 | Kontrola | dugme „Visoka“ (index.src.html) | src/index.src.html:61 | OK | [korisnik-status] Visoka: isto (s3) |
| 76 | Kontrola | input/checkbox sAuto (index.src.html) | src/index.src.html:62 | OK | [korisnik-status] sAuto: `auto_pause.slika` true/false, vraćeno (s3) |
| 77 | Kontrola | dugme „Sačuvaj“ (index.src.html) | src/index.src.html:67 | NALAZ K9 | [korisnik-status] Sačuvaj: loš token → „To ne liči na token.“, dobar → `.env` upisan, bot ponovo povezan (s4); spolja prazan dijalog |
| 78 | Kontrola | input tgToken (index.src.html) | src/index.src.html:67 | OK | [korisnik-status] tgToken: polje prima, posle čuvanja prazno, `covered` prazan (s4) |
| 79 | Kontrola | input/checkbox sDone (index.src.html) | src/index.src.html:69 | OK | [korisnik-status] sDone: `notify.done` false/true, vraćeno (s3) |
| 80 | Kontrola | dugme „Probna poruka“ (index.src.html) | src/index.src.html:70 | NALAZ K7 | [korisnik-status] Probna poruka: radi (poruka stigla, „Poruka je poslata.“), bez grupe „Poruka nije poslata…“; dvoklik šalje dve |
| 81 | Kontrola | dugme „Odveži grupu“ (index.src.html) | src/index.src.html:70 | OK | [korisnik-status] Odveži grupu: Odustani ne menja, OK → chat_id None, zaglavlje „Pošalji /start botu u grupi“, ponovni /start veže (s4) |
| 82 | Kontrola | input/checkbox sRemote (index.src.html) | src/index.src.html:72 | OK | [korisnik-status] sRemote: `remote` false/true, stanje „isključena“/„povezuje se…“, vraćeno (s3) |
| 83 | Kontrola | dugme „Pošalji link u Telegram“ (index.src.html) | src/index.src.html:74 | OK | [korisnik-status] Pošalji link: bez tunela „Strana još nije dostupna preko interneta.“ (s5); /strana poruka u grupi (s9) |
| 84 | Kontrola | dugme „Novi link“ (index.src.html) | src/index.src.html:74 | OK | [korisnik-status] Novi link: Odustani/Esc ne menjaju `remote_key`, OK briše ključ (novi se pravi pri slanju linka, `core.remote_key`) (s5) |
| 85 | Kontrola | input/checkbox sAutostart (index.src.html) | src/index.src.html:76 | NE MOŽE Startup prečica | Mirko: Podešavanja → Windows → isključi Start sa Windows-om → u `shell:startup` nema „Košnica Nadzor“; uključi → prečica se vrati → ako ne, snimak foldera [korisnik-status] |
| 86 | Kontrola | input/checkbox sTray (index.src.html) | src/index.src.html:77 | OK | [korisnik-status] sTray: `close_to_tray` false/true, vraćeno (s3); dejstvo na X → #3 |
| 87 | Kontrola | dugme „Prikaži dnevnik“ (index.src.html) | src/index.src.html:79 | NALAZ K12 | [korisnik-status] Prikaži dnevnik: otvara, 61 red, filteri rade (s5); na 390 sadržaj se pomera bočno |
| 88 | Kontrola | dugme „Obriši starije od…“ (index.src.html) | src/index.src.html:79 | NALAZ K9 | [korisnik-status] Obriši starije od…: lokalno prompt 30, „abc“/„0“ → „Upiši broj dana.“, 30 → „Obrisano fajlova: 0.“ (s5); spolja „undefined“ |
| 89 | Kontrola | dugme „Više“ (index.src.html) | src/index.src.html:85 | OK | [korisnik-status] Više/Manje: otvara/zatvara licence (s5) |
| 90 | Kontrola | dugme „Deinstaliraj“ (index.src.html) | src/index.src.html:101 | NE MOŽE Windows deinstalacija | Mirko: Podešavanja → Deinstaliraj → potvrdi → prečica na Desktopu i u Startup nestaje, app se gasi, folder `kosnica-nadzor` ostaje → ako ne, snimak + dnevnik [korisnik-status] |
| 91 | Kontrola | input logQ (index.src.html) | src/index.src.html:111 | OK | [korisnik-status] logQ: „telegram“ filtrira, nepostojeće → „Nema redova.“ (s5) |
| 92 | Kontrola | dugme „Danas“ (index.src.html) | src/index.src.html:112 | OK | [korisnik-status] Danas: aktivno dugme, učitava (s5) |
| 93 | Kontrola | dugme „2 dana“ (index.src.html) | src/index.src.html:112 | OK | [korisnik-status] 2 dana (s5) |
| 94 | Kontrola | dugme „7 dana“ (index.src.html) | src/index.src.html:112 | OK | [korisnik-status] 7 dana (s5) |
| 95 | Kontrola | input/checkbox logP (index.src.html) | src/index.src.html:113 | OK | [korisnik-status] logP: samo WARNING/ERROR redovi (s5) |
| 96 | Kontrola | dugme „Ponovi“ (index.src.html) | src/index.src.html:122 | OK | [korisnik-status] Ponovi: posle 2 tačke vraća na „1 · prednji levi“, crtež obrisan (s12) |
| 97 | Kontrola | dugme „Odustani“ (index.src.html) | src/index.src.html:122 | OK | [korisnik-status] Odustani: zatvara, `views` nepromenjen (s12). Vidi K11 (dijalog ne staje u prozor) |
| 98 | Kontrola | dugme „Tamna“ (index.html) | static/index.html:58 | OK | [korisnik-status] = #33 (static/index.html je build iz src, isti kod i kontrole; proveren stvarni posluženi fajl) |
| 99 | Kontrola | dugme „Svetla“ (index.html) | static/index.html:58 | OK | [korisnik-status] = #34 |
| 100 | Kontrola | input/checkbox sDetect (index.html) | static/index.html:60 | OK | [korisnik-status] = #35 |
| 101 | Kontrola | dugme „Niska“ (index.html) | static/index.html:61 | OK | [korisnik-status] = #36 |
| 102 | Kontrola | dugme „Srednja“ (index.html) | static/index.html:61 | OK | [korisnik-status] = #37 |
| 103 | Kontrola | dugme „Visoka“ (index.html) | static/index.html:61 | OK | [korisnik-status] = #38 |
| 104 | Kontrola | input/checkbox sAuto (index.html) | static/index.html:62 | OK | [korisnik-status] = #39 |
| 105 | Kontrola | dugme „Sačuvaj“ (index.html) | static/index.html:67 | NALAZ K9 | [korisnik-status] = #40 |
| 106 | Kontrola | input tgToken (index.html) | static/index.html:67 | OK | [korisnik-status] = #41 |
| 107 | Kontrola | input/checkbox sDone (index.html) | static/index.html:69 | OK | [korisnik-status] = #42 |
| 108 | Kontrola | dugme „Probna poruka“ (index.html) | static/index.html:70 | NALAZ K7 | [korisnik-status] = #43 |
| 109 | Kontrola | dugme „Odveži grupu“ (index.html) | static/index.html:70 | OK | [korisnik-status] = #44 |
| 110 | Kontrola | input/checkbox sRemote (index.html) | static/index.html:72 | OK | [korisnik-status] = #45 |
| 111 | Kontrola | dugme „Pošalji link u Telegram“ (index.html) | static/index.html:74 | OK | [korisnik-status] = #46 |
| 112 | Kontrola | dugme „Novi link“ (index.html) | static/index.html:74 | OK | [korisnik-status] = #47 |
| 113 | Kontrola | input/checkbox sAutostart (index.html) | static/index.html:76 | NE MOŽE Startup prečica | Mirko: Podešavanja → Windows → isključi Start sa Windows-om → u `shell:startup` nema „Košnica Nadzor“; uključi → prečica se vrati → ako ne, snimak foldera [korisnik-status] = #48 (isto uputstvo) |
| 114 | Kontrola | input/checkbox sTray (index.html) | static/index.html:77 | OK | [korisnik-status] = #49 |
| 115 | Kontrola | dugme „Prikaži dnevnik“ (index.html) | static/index.html:79 | NALAZ K12 | [korisnik-status] = #50 |
| 116 | Kontrola | dugme „Obriši starije od…“ (index.html) | static/index.html:79 | NALAZ K9 | [korisnik-status] = #51 |
| 117 | Kontrola | dugme „Više“ (index.html) | static/index.html:85 | OK | [korisnik-status] = #52 |
| 118 | Kontrola | dugme „Deinstaliraj“ (index.html) | static/index.html:101 | NE MOŽE Windows deinstalacija | Mirko: Podešavanja → Deinstaliraj → potvrdi → prečica na Desktopu i u Startup nestaje, app se gasi, folder `kosnica-nadzor` ostaje → ako ne, snimak + dnevnik [korisnik-status] = #53 (isto uputstvo) |
| 119 | Kontrola | input logQ (index.html) | static/index.html:111 | OK | [korisnik-status] = #54 |
| 120 | Kontrola | dugme „Danas“ (index.html) | static/index.html:112 | OK | [korisnik-status] = #55 |
| 121 | Kontrola | dugme „2 dana“ (index.html) | static/index.html:112 | OK | [korisnik-status] = #56 |
| 122 | Kontrola | dugme „7 dana“ (index.html) | static/index.html:112 | OK | [korisnik-status] = #57 |
| 123 | Kontrola | input/checkbox logP (index.html) | static/index.html:113 | OK | [korisnik-status] = #58 |
| 124 | Kontrola | dugme „Ponovi“ (index.html) | static/index.html:122 | OK | [korisnik-status] = #59 |
| 125 | Kontrola | dugme „Odustani“ (index.html) | static/index.html:122 | OK | [korisnik-status] = #60 |

## Dijalog (10)

Za svaki red: otvara se, Cancel ne menja ništa, OK radi, Esc, ništa ga ne pokriva.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 126 | Dijalog | vd.confirm „Pauzirati štampu na ${p.name}?“ | static/app.js:39 | NALAZ K6 | [korisnik-status] Pauzirati: Odustani/Esc/klik van → nijedna komanda; OK → komanda, poruka, dugme Nastavi (s6); ostaje otvoren kad se štampa završi |
| 127 | Dijalog | vd.confirm „Zaustaviti štampu na ${p.name}?\nNe može da se nas“ | static/app.js:44 | OK | [korisnik-status] Zaustaviti: Odustani/Esc bez komande, OK → stop, „zaustavljeno“, dugmad onemogućena, Telegram „štampa prekinuta“ + Obriši poruke (s6) |
| 128 | Dijalog | vd.confirm „Deinstalirati Košnicu Nadzor?\nUkloniće se prečice“ | static/app.js:366 | NALAZ K4 | [korisnik-status] Deinstalirati: Odustani/Esc bez poziva, OK jedan poziv (s5); Esc zatvara i Podešavanja |
| 129 | Dijalog | vd.confirm „Napraviti novi link? Stari linkovi prestaju da rad“ | static/app.js:393 | NALAZ K4 | [korisnik-status] Novi link: Odustani/Esc ne menjaju ključ, OK menja (s5); Esc zatvara i Podešavanja |
| 130 | Dijalog | vd.confirm „Odvezati Telegram grupu? Posle toga se povezuje sl“ | static/app.js:401 | NALAZ K4 | [korisnik-status] Odvezati: Odustani/Esc ne menjaju, OK odvezuje (s4); Esc zatvara i Podešavanja |
| 131 | Dijalog | vd.confirm „Ugasiti Košnicu Nadzor?“ | static/app.js:406 | OK | [korisnik-status] Ugasiti: Odustani/Esc → server živ; OK → „Košnica Nadzor je ugašena.“, `/health` ne odgovara, proces izašao, dnevnik „stopped“ (s12, s24) |
| 132 | Dijalog | vd.prompt „Obriši dnevnik starije od koliko dana?“ | static/app.js:426 | NALAZ K4 | [korisnik-status] Obriši dnevnik: Odustani → ništa, Enter = OK, provera broja (s5); Esc zatvara i Podešavanja |
| 133 | Dijalog | vd.confirm „Obrisati projekat?“ | static/dialog.js:3 | OK | [korisnik-status] Nije dijalog app: primer upotrebe u zaglavlju `static/dialog.js:3` (komentar), app ga ne poziva |
| 134 | Dijalog | vd.prompt „Naziv“ | static/dialog.js:5 | OK | [korisnik-status] Nije dijalog app: komentar `static/dialog.js:5` |
| 135 | Dijalog | vd.choose „Obrada traje.“ | static/dialog.js:6 | OK | [korisnik-status] Nije dijalog app: komentar `static/dialog.js:6`; app ne koristi `vd.choose` |

## Upis (20)

Za svaki red: atomski (tmp + os.replace), pokvaren fajl pri čitanju, istovremeni upis, svi putevi upisa čuvaju sva polja.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 136 | Upis | build.py:10 open('static/index.html','w').write(s.replace('<!--ICONS-->' | build.py:10 | OK | [logika-status] build.py: alat za razvoj (src → static/index.html), ne radi u app i ne dira podatke korisnika |
| 137 | Upis | kn/applog.py:81 crash = open(_dir / "crash.log", "a", encoding="utf-8") | kn/applog.py:81 | OK | [logika-status] crash.log samo dopisuje ("a"); delimičan red pri padu ne kvari ništa |
| 138 | Upis | kn/camera.py:34 conf.write_text("".join(lines), encoding="utf-8") | kn/camera.py:34 | OK | [logika-status] go2rtc.yaml se piše iznova pri svakom startu/restartu (camera.py:29-34), pokvaren se sam popravi |
| 139 | Upis | kn/camera.py:41 stdout=open(self.logfile, "a", encoding="utf-8"), stderr=sub | kn/camera.py:41 | OK | [logika-status] go2rtc.txt samo dopisuje |
| 140 | Upis | kn/core.py:161 (self.photos / fn).write_bytes(_small(photo)) | kn/core.py:161 | OK | [logika-status] slika događaja: jedinstveno ime (vreme + ev_id), core.py:188 briše referencu na fajl koji ne postoji |
| 141 | Upis | kn/core.py:195 self._events_file().write_text("\n".join(lines[-1000:]) + "\ | kn/core.py:195 | NALAZ L6 | [logika-status] dogadjaji.jsonl se skraćuje sa write_text (bez tmp + os.replace), van try → pad usred upisa = svi događaji izgubljeni, greška diska = app ne krene |
| 142 | Upis | kn/core.py:225 self._msgs_file().write_text(json.dumps(d), encoding="utf-8" | kn/core.py:225 | NALAZ L6 | [logika-status] tg_poruke.json write_text bez tmp/os.replace; os._exit pri gašenju (nadzor.pyw:307) ne čeka nit koja piše |
| 143 | Upis | kn/core.py:248 self._msgs_file().write_text(json.dumps(d), encoding="utf-8" | kn/core.py:248 | NALAZ L6 | [logika-status] tg_poruke.json write_text bez tmp/os.replace; os._exit pri gašenju (nadzor.pyw:307) ne čeka nit koja piše |
| 144 | Upis | kn/core.py:683 (self.ign_dir / img).write_bytes(b.tobytes()) | kn/core.py:683 | OK | [logika-status] slika mesta „Nije problem“: jedinstveno ime, briše se zajedno sa stavkom (core.py:669-672, 684-686); vidi L5 za izgubljenu stavku |
| 145 | Upis | kn/core.py:729 self._msgs_file().write_text(json.dumps({}), encoding="utf-8 | kn/core.py:729 | NALAZ L6 | [logika-status] isti fajl kao #105 (wipe), ne-atomski upis |
| 146 | Upis | kn/core.py:812 f.write_text(json.dumps({"msg": mid}), encoding="utf-8") | kn/core.py:812 | NALAZ L6 | [logika-status] tg_link.json ne-atomski; posledica samo stari link ostane u grupi |
| 147 | Upis | kn/core.py:913 (d / f"{pid}.json").write_text(json.dumps({ | kn/core.py:913 | OK | [logika-status] kalibracija/<id>.json: dijagnostika, prepisuje se na 5 min |
| 148 | Upis | kn/runlock.py:61 self.path.write_text(f"pid={os.getpid()}\ntime={datetime.now | kn/runlock.py:61 | NALAZ L7 | [logika-status] RunLock: provera pa upis (nije atomski) → dva istovremena starta oba dobiju zaključavanje, 4/20 (t_runlock.py) |
| 149 | Upis | kn/settings.py:55 tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2), | kn/settings.py:55 | OK | [logika-status] tmp + os.replace; pokvaren / prazan fajl → .broken.json i podrazumevano (t_settings.py) |
| 150 | Upis | kn/settings.py:56 os.replace(tmp, _path) # atomic: a crash never leaves half | kn/settings.py:56 | NALAZ L5 | [logika-status] atomski je jedan upis, ali čitanje-izmena-upis nije pod zajedničkom bravom: 20 „Nije problem“ uz istovremeno čuvanje Podešavanja → ostane 13–18 (t_race.py) |
| 151 | Upis | kn/telegram.py:187 tmp.write_text(json.dumps(d), encoding="utf-8") | kn/telegram.py:187 | OK | [logika-status] tg_sve.json: tmp + os.replace pod _seen_lock; brisanje stavki pri wipe: vidi L4 |
| 152 | Upis | kn/telegram.py:188 os.replace(tmp, self.seen_file) | kn/telegram.py:188 | OK | [logika-status] isto kao #114 |
| 153 | Upis | kn/tunnel.py:55 stdout=open(self.logfile, "a", encoding="utf-8"), stderr=sub | kn/tunnel.py:55 | OK | [logika-status] cloudflared.txt samo dopisuje (proces koji ostaje: L2) |
| 154 | Upis | nadzor.pyw:127 mark.write_text(h) | nadzor.pyw:127 | OK | [logika-status] precice.txt se piše tek posle rc==0 (nadzor.pyw:123-124); delimičan upis = drugačiji hash = prečice ponovo (bezopasno) |
| 155 | Upis | nadzor.pyw:302 (APP_DIR / ".env").write_text("".join(f"{k}={v}\n" for k, v | nadzor.pyw:302 | NALAZ L8 | [logika-status] .env write_text direktno (ponovljen iz prethodnog QA, PRA-11; nije odluka) |
| 156 | Upis | kn/core.py:159 (self.photos / fn).write_bytes(_small(photo)) | dopisano | OK | [logika-status] slika događaja: jedinstveno ime (vreme + ev_id), core.py:188 briše referencu na fajl koji ne postoji |
| 157 | Upis | kn/core.py:193 self._events_file().write_text("\n".join(lines[-1000:]) + "\ | dopisano | NALAZ L6 | [logika-status] dogadjaji.jsonl se skraćuje sa write_text (bez tmp + os.replace), van try → pad usred upisa = svi događaji izgubljeni, greška diska = app ne krene |
| 158 | Upis | kn/core.py:223 self._msgs_file().write_text(json.dumps(d), encoding="utf-8" | dopisano | NALAZ L6 | [logika-status] tg_poruke.json write_text bez tmp/os.replace; os._exit pri gašenju (nadzor.pyw:307) ne čeka nit koja piše |
| 159 | Upis | kn/core.py:246 self._msgs_file().write_text(json.dumps(d), encoding="utf-8" | dopisano | NALAZ L4 | [logika-status] _cleanup_job prvo izbaci id-jeve iz fajla, pa briše u Telegramu; neuspelo brisanje = poruke ostaju zauvek (t_clean.py) |
| 160 | Upis | kn/core.py:665 (self.ign_dir / img).write_bytes(b.tobytes()) | dopisano | OK | [logika-status] slika mesta „Nije problem“: jedinstveno ime, briše se zajedno sa stavkom (core.py:669-672, 684-686); vidi L5 za izgubljenu stavku |
| 161 | Upis | kn/core.py:710 self._msgs_file().write_text(json.dumps({}), encoding="utf-8 | dopisano | NALAZ L6 | [logika-status] isti fajl kao #105 (wipe), ne-atomski upis |
| 162 | Upis | kn/core.py:788 f.write_text(json.dumps({"msg": mid}), encoding="utf-8") | dopisano | NALAZ L6 | [logika-status] tg_link.json ne-atomski; posledica samo stari link ostane u grupi |
| 163 | Upis | kn/core.py:889 (d / f"{pid}.json").write_text(json.dumps({ | dopisano | OK | [logika-status] kalibracija/<id>.json: dijagnostika, prepisuje se na 5 min |
| 164 | Upis | kn/telegram.py:149 tmp.write_text(json.dumps(d), encoding="utf-8") | dopisano | OK | [logika-status] tg_sve.json: tmp + os.replace pod _seen_lock; brisanje stavki pri wipe: vidi L4 |
| 165 | Upis | kn/telegram.py:150 os.replace(tmp, self.seen_file) | dopisano | OK | [logika-status] isto kao #114 |
| 166 | Upis | kn/tunnel.py:49 stdout=open(self.logfile, "a", encoding="utf-8"), stderr=sub | dopisano | OK | [logika-status] cloudflared.txt samo dopisuje (proces koji ostaje: L2) |
| 167 | Upis | nadzor.pyw:124 mark.write_text(h) | dopisano | OK | [logika-status] precice.txt se piše tek posle rc==0 (nadzor.pyw:123-124); delimičan upis = drugačiji hash = prečice ponovo (bezopasno) |
| 168 | Upis | nadzor.pyw:260 (APP_DIR / ".env").write_text("".join(f"{k}={v}\n" for k, v | dopisano | NALAZ L8 | [logika-status] .env write_text direktno (ponovljen iz prethodnog QA, PRA-11; nije odluka) |
| 169 | Upis | settings polje ignore: putevi remember_place (Telegram), forget_place (strana), web POST, _scan, set_chat | dopisano | NALAZ L5 | [logika-status] svaki put čita-menja-piše bez zajedničke brave |
| 170 | Upis | settings polje telegram: set_chat (veza/migracija, ime sačuvano), unbind sa strane | dopisano | OK | [logika-status] nadzor.pyw:237-241, web.py:193-194 |
| 171 | Upis | settings polje remote_key: remote_key(), Novi link | dopisano | OK | [logika-status] prazno → nov ključ pri sledećem linku; bez ključa tunel odbija (web.py:66) |

## Spolja (19)

Za svaki red: uspeh, greška, sporo / timeout, neočekivan oblik odgovora; za Claude i katalog odgovora iz QUALITY_ASSURANCE.md.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 172 | Spolja | kn/camera.py:40 self.proc = subprocess.Popen([str(self.exe), "-c", str(self. | kn/camera.py:40 | NALAZ L7 | [logika-status] go2rtc Popen: kad start padne posle pokretanja (zauzet port), go2rtc ostaje bez roditelja (pokazano); pad samog go2rtc → restart za 5 s (camera.py:46-56) OK |
| 173 | Spolja | kn/preview.py:163 with urllib.request.urlopen(url, timeout=15) as r: | kn/preview.py:163 | NALAZ L9 | [logika-status] G-code: katalog ok/HTML/prazno/binarno/404/sporo 17 s → ispravno; odsečen prenos (veza zatvorena ranije) prihvaćen kao ceo: 17 od 50 slojeva, stanje „gcode“ (t_preview.py) |
| 174 | Spolja | kn/preview.py:186 with urllib.request.urlopen(f"http://{self.ip}/downloads/ori | kn/preview.py:186 | OK | [logika-status] slika projekta sa štampača: svaka greška/HTML → cv2.imdecode None ili izuzetak → „nedostupno“ (preview.py:185-198) |
| 175 | Spolja | kn/preview.py:367 with urllib.request.urlopen(f"http://{ip}:7125/printer/objec | kn/preview.py:367 | OK | [logika-status] exclude_object: ok, drugi oblik (prazne liste), bez ključa, pokvaren, prazno, null, 404, sporo 7 s → None ili skup, bez pada (t_preview.py) |
| 176 | Spolja | kn/telegram.py:77 req = urllib.request.Request(url, body, {"Content-Type": f"m | kn/telegram.py:77 | OK | [logika-status] sendPhoto multipart: ok i 429 obrađeni (t_send.py) |
| 177 | Spolja | kn/telegram.py:79 req = urllib.request.Request(url, json.dumps(data or {}).enc | kn/telegram.py:79 | OK | [logika-status] JSON zahtevi: ok, drugi oblik (ključevi drugim redom, message_id kao string), ponavljanje → message_id dobar (t_send.py) |
| 178 | Spolja | kn/telegram.py:81 with urllib.request.urlopen(req, timeout=timeout) as r: | kn/telegram.py:81 | NALAZ L1 | [logika-status] 429, timeout, 502/HTML, pokvaren/odsečen JSON → message_id 0, jedan pokušaj, uzbuna se nikad ne pošalje ponovo (t_send.py); getUpdates oporavak posle svih grešaka OK (t_poll.py) |
| 179 | Spolja | kn/tunnel.py:54 self.proc = subprocess.Popen(args, env=env, | kn/tunnel.py:54 | NALAZ L2 | [logika-status] cloudflared: svaki novi token tunela dodaje još jednu nit nadzora; posle pada → 3 procesa, posle gašenja app 2 ostaju (t_tunnel.py) |
| 180 | Spolja | kn/update.py:47 r = subprocess.run([exe, *args], cwd=APP_DIR, capture_output | kn/update.py:47 | OK | [logika-status] git: pad fetch, čudan izlaz, visi (timeout), nema gita → status ok:false; apply sa timeout → izuzetak → web 500 „Greška na serveru.“ (t_update.py) |
| 181 | Spolja | kn/update.py:84 r = subprocess.run([str(py), "-m", "pip", "install", "-q", " | kn/update.py:84 | NALAZ L3 | [logika-status] pip install padne → apply ipak vrati ok:true i restartuje na kod kome fali paket (t_update2.py) |
| 182 | Spolja | kn/update.py:100 subprocess.Popen([sys.executable, str(APP_DIR / LAUNCHER), " | kn/update.py:100 | OK | [logika-status] --restart na Linux-u (test režim, port 9122): stari proces ugašen, novi odgovara na /health |
| 183 | Spolja | nadzor.pyw:34 with urllib.request.urlopen(URL + "health", timeout=1) as r: | nadzor.pyw:34 | OK | [logika-status] health: drugi start dok app radi izlazi odmah, ostaje jedna instanca (port 9122); tuđ program na portu → L7 |
| 184 | Spolja | nadzor.pyw:104 subprocess.Popen([exe, f"--app={URL}", f"--user-data-dir={DA | nadzor.pyw:104 | NE MOŽE Windows (Edge --app) | Mirko: isključi WebView2 prozor (pokreni prečicu sa `--edge`) → mora da se otvori Edge prozor bez adresne trake sa Nadzorom → ako se otvori običan pregledač ili ništa, pošalji data/logs/kosnica-nadzor_<datum>.log [logika-status] |
| 185 | Spolja | nadzor.pyw:123 r = subprocess.run(args, capture_output=True, text=True, tim | nadzor.pyw:123 | NE MOŽE Windows (powershell precice.ps1) | Mirko: obriši data/precice.txt i pokreni Nadzor → na Desktop-u i u Startup folderu mora biti „Košnica Nadzor“ sa ikonicom Košnice → ako nema, pošalji red „shortcuts refreshed (rc=…)“ iz dnevnika [logika-status] |
| 186 | Spolja | nadzor.pyw:198 req = urllib.request.Request(URL + "api/shutdown", data=_jso | nadzor.pyw:198 | OK | [logika-status] stop_running šalje /api/shutdown {keep_window} i čeka da health padne (proba --restart) |
| 187 | Spolja | nadzor.pyw:200 urllib.request.urlopen(req, timeout=3).read() | nadzor.pyw:200 | OK | [logika-status] isto kao #133 |
| 188 | Spolja | nadzor.pyw:210 subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture | nadzor.pyw:210 | NE MOŽE Windows (taskkill) | Mirko: Podešavanja → Verzija → Ažuriraj odmah (kad grana uđe u main) → za ≤ 20 s strana se osveži sa novom verzijom, u Task Manager-u jedan Nadzor, štampa se i dalje prati → ako ne, pošalji data/logs dnevnik |
| 189 | Spolja | nadzor.pyw:227 req = urllib.request.Request(URL + "api/show", data=b"{}", h | nadzor.pyw:227 | OK | [logika-status] show_running: u test režimu show=None → ok:false → open_window (pregledač) bez nove instance |
| 190 | Spolja | nadzor.pyw:228 with urllib.request.urlopen(req, timeout=3) as r: | nadzor.pyw:228 | OK | [logika-status] isto kao #135 |
| 191 | Spolja | kn/telegram.py:60 req = urllib.request.Request(url, body, {"Content-Type": f"m | dopisano | OK | [logika-status] sendPhoto multipart: ok i 429 obrađeni (t_send.py) |
| 192 | Spolja | kn/telegram.py:62 req = urllib.request.Request(url, json.dumps(data or {}).enc | dopisano | OK | [logika-status] JSON zahtevi: ok, drugi oblik (ključevi drugim redom, message_id kao string), ponavljanje → message_id dobar (t_send.py) |
| 193 | Spolja | kn/telegram.py:64 with urllib.request.urlopen(req, timeout=timeout) as r: | dopisano | NALAZ L1 | [logika-status] 429, timeout, 502/HTML, pokvaren/odsečen JSON → message_id 0, jedan pokušaj, uzbuna se nikad ne pošalje ponovo (t_send.py); getUpdates oporavak posle svih grešaka OK (t_poll.py) |
| 194 | Spolja | kn/tunnel.py:48 self.proc = subprocess.Popen(args, env=env, | dopisano | NALAZ L2 | [logika-status] cloudflared: svaki novi token tunela dodaje još jednu nit nadzora; posle pada → 3 procesa, posle gašenja app 2 ostaju (t_tunnel.py) |
| 195 | Spolja | kn/update.py:97 subprocess.Popen([sys.executable, str(APP_DIR / LAUNCHER), " | dopisano | OK | [logika-status] --restart na Linux-u (test režim, port 9122): stari proces ugašen, novi odgovara na /health |
| 196 | Spolja | nadzor.pyw:32 with urllib.request.urlopen(URL + "health", timeout=1) as r: | dopisano | OK | [logika-status] health: drugi start dok app radi izlazi odmah, ostaje jedna instanca (port 9122); tuđ program na portu → L7 |
| 197 | Spolja | nadzor.pyw:101 subprocess.Popen([exe, f"--app={URL}", f"--user-data-dir={DA | dopisano | NE MOŽE Windows (Edge --app) | Mirko: isključi WebView2 prozor (pokreni prečicu sa `--edge`) → mora da se otvori Edge prozor bez adresne trake sa Nadzorom → ako se otvori običan pregledač ili ništa, pošalji data/logs/kosnica-nadzor_<datum>.log [logika-status] |
| 198 | Spolja | nadzor.pyw:120 r = subprocess.run(args, capture_output=True, text=True, tim | dopisano | NE MOŽE Windows (powershell precice.ps1) | Mirko: obriši data/precice.txt i pokreni Nadzor → na Desktop-u i u Startup folderu mora biti „Košnica Nadzor“ sa ikonicom Košnice → ako nema, pošalji red „shortcuts refreshed (rc=…)“ iz dnevnika [logika-status] |
| 199 | Spolja | nadzor.pyw:171 req = urllib.request.Request(URL + "api/shutdown", data=_jso | dopisano | OK | [logika-status] stop_running šalje /api/shutdown {keep_window} i čeka da health padne (proba --restart) |
| 200 | Spolja | nadzor.pyw:173 urllib.request.urlopen(req, timeout=3).read() | dopisano | OK | [logika-status] isto kao #133 |
| 201 | Spolja | nadzor.pyw:186 req = urllib.request.Request(URL + "api/show", data=b"{}", h | dopisano | OK | [logika-status] show_running: u test režimu show=None → ok:false → open_window (pregledač) bez nove instance |
| 202 | Spolja | nadzor.pyw:187 with urllib.request.urlopen(req, timeout=3) as r: | dopisano | OK | [logika-status] isto kao #135 |
| 203 | Spolja | Telegram: ispravan odgovor (lažni API) | dopisano | OK | [korisnik-status] s4, s7, s9: send/edit/delete/answer rade |
| 204 | Spolja | Telegram: 401 Unauthorized | dopisano | OK | [korisnik-status] `telegram.py:226` → ok=False → „Telegram nije povezan“; nije pokretano |
| 205 | Spolja | Telegram: 502 na sve pozive (internet pao) | dopisano | NALAZ K2 | [korisnik-status] s19: zaglavlje zeleno, poruke izgubljene |
| 206 | Spolja | Telegram: 500 samo na slanje | dopisano | NALAZ K2 | [korisnik-status] isti uzrok (`send failed` samo u dnevniku) |
| 207 | Spolja | Štampač ne potvrdi komandu | dopisano | OK | [korisnik-status] s7: posle 60 s poruka + dugme vraćeno |
| 208 | Spolja | Štampač ne odgovara (port zatvoren) | dopisano | OK | [korisnik-status] s17: „nije povezan“, dugmad onemogućena |
| 209 | Spolja | Kamera bez slike | dopisano | OK | [korisnik-status] s17: „Nema slike“ |
| 210 | Spolja | Telegram: Stara poruka (prethodni posao) Zaustavi → Da, zaustavi | dopisano | NALAZ K5 | [korisnik-status] s25_stale.py: stop poslat novom poslu „posaoB“, stanje „zaustavljeno“ |
| 211 | Spolja | Telegram: Ne / Da, pauziraj na poruci sa „Nije problem“ | dopisano | NALAZ K8 | [korisnik-status] s7: vraćena samo dva dugmeta |
| 212 | Spolja | Telegram getUpdates: višak zareza, odsečeno, prazno, result null, HTML 502, HTML 200, 429, 409, drugi oblik | dopisano | OK | [logika-status] posle 8 grešaka zaredom poll se vraća (offset 18, sve komande obrađene), čekanje do 60 s (t_poll.py) |
| 213 | Spolja | Telegram poruke: /start iz privatnog četa, edited_message, poruka bez teksta, /start@bot, /STATUS | dopisano | OK | [logika-status] veže samo grupu, komanda velikim slovima radi (t_poll.py) |
| 214 | Spolja | Telegram callback za poruku koja više nije dostupna (bez „message“) | dopisano | OK | [logika-status] „Nije dozvoljeno.“, ništa se ne izvrši |
| 215 | Spolja | Telegram sendMessage 400 „can't parse entities“ | dopisano | NALAZ L1 | [logika-status] uzbuna izgubljena; uzrok (ime posla sa < ili &, bez escape) je SEC-4 iz prethodnog QA |
| 216 | Spolja | Telegram deleteMessage 502 / 429 („Obriši poruke“, /ocistichat) | dopisano | NALAZ L4 | [logika-status] id-jevi zaboravljeni pre brisanja (t_clean.py) |
| 217 | Spolja | Telegram sendMessage sporo 22 s (timeout 20) | dopisano | NALAZ L1 | [logika-status] app misli da nije poslato, ne ponavlja; poruka ipak stigne, ali se ne pamti za brisanje |
| 218 | Spolja | Creality WS: pun status, samo promene, heart_beat, „ok“, višak zareza, odsečeno, prazno, niz, string/null vrednosti, okv | dopisano | OK | [logika-status] ispravno spojeno, loše preskočeno, ponovno povezivanje (t_printer.py) |
| 219 | Spolja | Creality: štampač nestane bez zatvaranja veze (nestanak struje) | dopisano | NALAZ L10 | [logika-status] nedostupan posle 60 s, poruka „više od 2 minuta“ tek posle ~180 s (t_offline.py) |
| 220 | Spolja | Creality: komanda kad nema veze | dopisano | OK | [logika-status] command() → False → „Komanda nije poslata.“ |
| 221 | Spolja | Kamera: nema slike | dopisano | OK | [logika-status] „kamera se ne odaziva“ (t_cam.py) |
| 222 | Spolja | Kamera: crna slika / ista (zamrznuta) slika | dopisano | NALAZ L11 | [logika-status] nikakva poruka, provera slike tiho ne radi (t_cam.py) |
| 223 | Spolja | Moonraker G-code odsečen | dopisano | NALAZ L9 | [logika-status] vidi #120 |
| 224 | Spolja | git/pip (ažuriranje) | dopisano | NALAZ L3 | [logika-status] vidi #128 |
