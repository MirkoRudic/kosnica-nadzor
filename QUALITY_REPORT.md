# Košnica Nadzor — pun QA (R20), 05.12.2026

**Pokrivenost 224/224 (OK 147, NALAZ 61, NE MOŽE 16); sveži prolaz: čist.**

Polazna verzija 0.14.2 (`main`, 4aa7a0f), popravke na grani `qa-2026-12-05` → **0.14.4**. Na `main` ništa nije išlo.

## Ukratko
| Nađeno | Potvrđeno | Popravljeno | Ostalo | Krugova |
|---|---|---|---|---|
| 55 nalaza od 5 pregledača + 6 P2 iz svežeg prolaza | 12 od 12 (+ K1, K2, K5 i P0 iz popravke modula, reprodukovani u krugu 2) | 13 | P2 spisak | 2 |

## Popravljeno (testova 18 → 44, svaki novi pada bez popravke)
- **L1 (P1)** uzbuna se gubila posle prvog neuspelog slanja (429, timeout, 5xx, ime posla sa `<` ili `&`). Sada ponovno slanje, pa bez oblikovanja.
- **K2 (P1)** zaglavlje je bilo zeleno „Telegram: Radionica“ i kad Telegram ne radi — sada „Telegram nije povezan“.
- **K5 (P1)** „Da, zaustavi“ sa **stare poruke prethodnog posla zaustavljalo je novi posao**. Dugmad su sada vezana za posao.
- **B1 (P1)** ko ima link sa ključem mogao je preko tunela da odveže Telegram grupu i preveže bota na svoju; isto za novi link, remote, autostart, ostani pored sata (B4).
- **L2 (P1)** svaki nov token tunela dodavao je nit; posle gašenja app ostajala su 2 cloudflared procesa.
- **L3 (P1)** ažuriranje javljalo uspeh i restartovalo kad pip padne → modul `update.py` 1.5 vraća kod i ne restartuje (važi za sve app; kopija ovde).
- **PR2 (P1)** restart posle ažuriranja po V2 (proba porta, gašenje starog procesa).
- **PR1** appwindow 1.4, base.css 1.5, localguard 1.2.
- **P0 iz popravke modula:** localguard 1.1 (popravka iz PDFactory) odbijao bi link `/?k=` otvoren iz Telegrama → strana spolja ne bi radila. localguard 1.2 pušta samo navigaciju na `/` (pravi Chromium: 303 → 200).
- **K1** prazan pojas ~200 px iznad kartica; **D1, D6** AGENTS i ATTEMPTS.

## Ostalo (P2)
S-P2-4 **ključ linka se upisuje u dnevnik** pri odbijenom zahtevu (`web.py:84`; F6 — sledeće na spisku); S-P2-1 „Ažurirano: 0.14.4“ pre restarta; S-P2-2 zaglavlje crveno do sledeće poruke; S-P2-3 Probna poruka bez znaka dok čeka; S-P2-5 posle ponavljanja redosled/duplikat; S-P2-6 pauza < 8 s šalje samo „nastavljena“; K3 dugo ime posla sakriva procenat; K4 Esc zatvara sve; K6 dijalog pauze ostaje posle kraja štampe; K7 dvoklik Probna poruka; K8–K13; L4–L11 (brisanje poruka pre potvrde, istovremene izmene settings, ne-atomski upisi, start sa zauzetim portom ostavlja go2rtc/cloudflared, odsečen G-code, „2 min“ stiže posle 180 s, crna/zamrznuta kamera bez poruke); B2, B3, B5; PR3–PR6 (os._exit, „…“, title, logo u zaglavlju); D2–D5, D7–D9; R17 STATUS 42 reda.

## Proveri ti (QA ovo ne može)

1. **1. Pokretanje: Računar se upali i prijavi → Nadzor se pokrene sam, bez prozora (`--tiho`),** (Windows prijava/Startup prečica)  
   restartuj računar u radionici i prijavi se → posle ~1 min ikonica Košnice pored sata, bez prozora; Telegram grupa radi /status → ako se otvori prozor ili nema ikonice, pošalji snimak ekrana i poslednjih 30 redova `data\logs\kosnica-nadzor_<datum>.log` [korisnik-status]
2. **1. Pokretanje: Ikonica → Otvori: strana Nadzora u sopstvenom prozoru app (WebView2; Edge b** (WebView2 prozor i meni ikonice)  
   desni klik na ikonicu pored sata → Otvori → mora sopstveni prozor bez adresne trake (ikonica Košnice u traci zadataka); Ugasi u istom meniju → app nestaje (ikonica i prozor) → ako ne, snimak ekrana + dnevnik [korisnik-status]
3. **1. Pokretanje: X na prozoru → prozor se sakrije, nadzor radi dalje pored sata (Podešavanja** (X prozora (Windows))  
   X na prozoru → prozor nestaje, ikonica ostaje, Telegram /status i dalje odgovara; isključi „Ostani pored sata kad se zatvori“ pa X → app se gasi (ikonica nestaje) → ako ne, snimak + dnevnik [korisnik-status]
4. **1. Pokretanje: Telefon: link iz Telegram grupe (`/strana`) otvara istu stranu preko tunela** (pravi Cloudflare tunel)  
   u grupi pošalji /strana → otvori link na telefonu (mobilni internet, ne Wi-Fi radionice) → mora strana sa oba štampača; isti link bez `?k=…` (obriši deo posle /) u privatnom prozoru → mora poruka „Otvori link koji je bot poslao…“ → ako ne, snimak ekrana telefona [korisnik-status]
5. **Nije provereno na pravom štamp: Nastavak i zaustavljanje komandom na K2 (pauza na K1 radi)** (pravi K2)  
   na K2 dok štampa: strana → Pauziraj → potvrdi; pa Nastavi; pa Zaustavi → svaki put u Događajima „štampač je potvrdio: …“ u roku 1 min → ako stoji „prethodna komanda nije prošla“, pošalji dnevnik [korisnik-status]
6. **Nije provereno na pravom štamp: Pogled kamere K2 (kalibracija); K1 pogled čeka pogodan pro** (prava kamera K2)  
   K2 kartica → nišan na slici uživo → klikni 4 ugla ploče (prednji levi, prednji desni, zadnji desni, zadnji levi) → Sačuvaj → u Projektu crtež mora pasti na predmet na ploči → ako ne, pošalji `data\slike\kalibracija_k2.jpg` [korisnik-status]
7. **Nije provereno na pravom štamp: Slika projekta sa štampača kao poslednja rezerva.** (pravi K1)  
   na K1 pokreni posao čiji .gcode/.3mf NIJE u Desktop\3D → Projekat mora pokazati sliku sa štampača (ne „Projekat nije dostupan“) → ako ne, pošalji red `job preview` iz dnevnika [korisnik-status]
8. **input/checkbox sAutostart (index.src.html)** (Startup prečica)  
   Podešavanja → Windows → isključi Start sa Windows-om → u `shell:startup` nema „Košnica Nadzor“; uključi → prečica se vrati → ako ne, snimak foldera [korisnik-status]
9. **dugme „Deinstaliraj“ (index.src.html)** (Windows deinstalacija)  
   Podešavanja → Deinstaliraj → potvrdi → prečica na Desktopu i u Startup nestaje, app se gasi, folder `kosnica-nadzor` ostaje → ako ne, snimak + dnevnik [korisnik-status]
10. **input/checkbox sAutostart (index.html)** (Startup prečica)  
   Podešavanja → Windows → isključi Start sa Windows-om → u `shell:startup` nema „Košnica Nadzor“; uključi → prečica se vrati → ako ne, snimak foldera [korisnik-status] = #48 (isto uputstvo)
11. **dugme „Deinstaliraj“ (index.html)** (Windows deinstalacija)  
   Podešavanja → Deinstaliraj → potvrdi → prečica na Desktopu i u Startup nestaje, app se gasi, folder `kosnica-nadzor` ostaje → ako ne, snimak + dnevnik [korisnik-status] = #53 (isto uputstvo)
12. **nadzor.pyw:104 subprocess.Popen([exe, f"--app={URL}", f"--user-data-dir={DA** (Windows (Edge --app))  
   isključi WebView2 prozor (pokreni prečicu sa `--edge`) → mora da se otvori Edge prozor bez adresne trake sa Nadzorom → ako se otvori običan pregledač ili ništa, pošalji data/logs/kosnica-nadzor_<datum>.log [logika-status]
13. **nadzor.pyw:123 r = subprocess.run(args, capture_output=True, text=True, tim** (Windows (powershell precice.ps1))  
   obriši data/precice.txt i pokreni Nadzor → na Desktop-u i u Startup folderu mora biti „Košnica Nadzor“ sa ikonicom Košnice → ako nema, pošalji red „shortcuts refreshed (rc=…)“ iz dnevnika [logika-status]
14. **nadzor.pyw:210 subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture** (Windows (taskkill))  
   Podešavanja → Verzija → Ažuriraj odmah (kad grana uđe u main) → za ≤ 20 s strana se osveži sa novom verzijom, u Task Manager-u jedan Nadzor, štampa se i dalje prati → ako ne, pošalji data/logs dnevnik
15. **nadzor.pyw:101 subprocess.Popen([exe, f"--app={URL}", f"--user-data-dir={DA** (Windows (Edge --app))  
   isključi WebView2 prozor (pokreni prečicu sa `--edge`) → mora da se otvori Edge prozor bez adresne trake sa Nadzorom → ako se otvori običan pregledač ili ništa, pošalji data/logs/kosnica-nadzor_<datum>.log [logika-status]
16. **nadzor.pyw:120 r = subprocess.run(args, capture_output=True, text=True, tim** (Windows (powershell precice.ps1))  
   obriši data/precice.txt i pokreni Nadzor → na Desktop-u i u Startup folderu mora biti „Košnica Nadzor“ sa ikonicom Košnice → ako nema, pošalji red „shortcuts refreshed (rc=…)“ iz dnevnika [logika-status]

Uz to: na računaru u radionici pokreni `bin\go2rtc.exe -version` i `bin\cloudflared.exe --version` i pošalji ispis (go2rtc pre 1.9.0 ima CSRF → pokretanje komandi, CVE-2024-29192).

---

# Košnica Nadzor — pun QA (R20), 01.12.2026

Polazna verzija 0.13.6 (`main`, e180137), popravke na grani `qa-2026-12-01` → 0.14.0. Postupak: `vajb-osnova/moduli/qa/QUALITY_ASSURANCE.md`.

## Ukratko
| Nađeno | Potvrđeno (P0/P1 ≥ 80) | Popravljeno | Ostalo za odluku | Krugova |
|---|---|---|---|---|
| 42 nalaza od 5 pregledača (dosta ih se ponavlja) | 14 od 14 proverenih | 10 (+ SPEC/AGENTS/STATUS) | 4 potvrđena + 1 predlog modula | 2 |

Polazno: nijedan test u repou; `provera.py` 1 GREŠKA (P3). Na kraju: 11 testova (svaki pada bez svoje popravke), `provera.py` bez GREŠKE.

## Popravljeno (commit po popravci)
| Nalaz | Šta je bilo | Popravka | Test / provera |
|---|---|---|---|
| PRA-1, SEC-1, SEC-2 (P0) | F9: bilo koja stranica otvorena na računaru mogla je da zaustavi štampu, odveže Telegram grupu, upiše svoj token (pa preuzme uzbune i link sa ključem), obriše dnevnik, ugasi app; tuđ Host (DNS rebinding) čitao stanje | `kn/localguard.py` 1.0 + `_foreign` u `kn/web.py`; kroz tunel odlučuju ključ i `Sec-Fetch-Site`/`Origin` | `tests/test_web_guard.py` |
| SEC-3 (P1) | `/start` iz privatnog četa vezivao taj čet | Veže se samo group/supergroup | `tests/test_telegram_bind.py` |
| LOG-1, KOR-1 (P0) | Neuspela ili nepotvrđena pauza iz app ostavljala `paused_by_app`, pa pauza štampača (npr. nema filamenta) nije išla na Telegram, a auto-pauza nije radila | Vraća se na False kad komanda ne prođe ili istekne potvrda | `tests/test_core_rules.py` |
| LOG-2 (P1) | Štampač nestane dok je štampa pauzirana → nema poruke | Pauziran posao se računa kao posao | `tests/test_core_rules.py` |
| KOR-2 (P1) | Dugme za kalibraciju pogleda kamere nije postojalo (od 0.8.0), pa se pogled K1 nije mogao izmeriti | Dugme sa nišanom na slici uživo | Chromium 1280 i 390 px |
| PRA-2 (P1) | `provera.py` GREŠKA P3: meni pregledača na desni klik | `appwindow.js` 1.0, `writingsuggestions=false` | Chromium, provera.py |
| PRA-3 (P1) | Zastareli moduli | `dialog.js` 1.2, `base.css` 1.4 | Chromium |
| DOK-1, 4, 8, 9, 14 | SPEC/AGENTS/STATUS ne odgovaraju kodu | Usklađeno (auto-pauza je prekidač, podrazumevano isključen; 4 provere; podaci; potvrda za Pauziraj) | — |

## Odluke posle izveštaja (Mirko: „odluči ti“, 01.12)
- V5 i P1: izuzeci u AGENTS.md (razlozi tamo).
- Prekidač „Javi kad štampa počne“ uklonjen; početak se javlja uvek (odluka 0.9.2).
- Pauza i greška do 8 s: poruka o pauzi štampača čeka do 8 s → jedna poruka; usput i stop sa ekrana štampača više ne šalje lažno „pauzirao“ (DOK-6). Test: `PauseErrorOneMessageTest`.
- `update.py`: modul 1.4 u vajb-osnova (git u `%LOCALAPPDATA%`), kopiran u app.

## Bilo za odluku (potvrđeno)
1. **V5** (P1, potvrđeno): app ne proverava i ne instalira novu verziju sama kad radi bez prozora (`--tiho`); samo dugme „Ažuriraj odmah“. Ili uraditi V5 (`update.py` 1.3 `restart("--tiho")`), ili upisati izuzetak u AGENTS.md.
2. **P1** (potvrđeno): app radi kao `pythonw.exe`, nema svoj `.exe` (`winsetup.app_exe`). Isto: uraditi ili izuzetak.
3. **Prekidač „Javi kad štampa počne“** (P1, potvrđeno): ne radi ništa, poruka o početku ide uvek (odluka 0.9.2). Ukloniti prekidač ili ga povezati.
4. **Pauza pa greška do 8 s** (DOK-5/LOG-3, potvrđeno): stižu dve poruke, SPEC traži jednu. Popravka traži da poruka o pauzi čeka do 8 s — nije urađeno bez odluke.
5. **`kn/update.py`**: zaglavlje 1.1, sadržaj mešan (ima ispravku iz 1.3, nema `restart(*extra)`), a ima i dodatak koji modul nema (git u `%LOCALAPPDATA%\Programs\Git`). Predlog (R9/R14): vratiti taj dodatak u `moduli/update.py` kao 1.4, pa ga kopirati u app.

## Na spisku (P2 i sigurnost < 80, nije menjano)
- SEC-4: ime posla sa `&` ili `<` može da obori Telegram poruku (HTML režim bez escape-a) — nije provereno na pravom Telegramu.
- LOG-4: moguće lažno „glava se ne pomera“ odmah posle nastavka duge pauze (zavisi od štampača).
- LOG-5/DOK-13: prva štampa posle starta app možda ne ide na Telegram (zavisi da li štampač u mirovanju šalje printId).
- LOG-6: traženje nove adrese štampača može da pregazi izmenu podešavanja napravljenu u tih nekoliko sekundi.
- DOK-6: zaustavljanje sa ekrana štampača možda prvo pošalje „štampač pauzirao štampu“ (izvedeno iz izmerenog niza 1→6→5→7→4).
- KOR-4: jedan Esc zatvara i poruku i Podešavanja; KOR-5: dnevnik se na uskom prozoru pomera bočno (UI1); KOR-6: spolja „Obriši starije od…“ javlja „undefined“; KOR-7: na 390 px „Telegram: …“ dodiruje dugme Arhiva (UI15).
- PRA-8 ATTEMPTS.md bez verzija i datuma; PRA-9 datumi mimo `fmt.py`; PRA-10 pywebview nije u licencama; PRA-11 `.env` bez `os.replace`.
- DOK-2/3/7/10/11/12: sitne razlike dokumentacije (300 vs 3000 slika, state kodovi, pragovi nisu u SPEC, šta je dozvoljeno spolja).
- Krug 2: stari Safari (pre iOS 16.4) kroz tunel može dobiti 403 ako cloudflared prosleđuje Host 127.0.0.1 (sig. 35); trka dve pauze < 60 s (kozmetička poruka, sig. 25); novo ponašanje: ugašen pauziran štampač posle 2 min šalje „ne javlja se“.

## Nije provereno
Windows (WebView2 prozor, ikonica pored sata, X, Start sa Windows-om, Deinstaliraj, ažuriranje), pravi K1/K2, kamera, pravi Telegram i Cloudflare tunel, uzbune iz provere slike na pravom snimku. Popravke nisu na `main` i nisu na računaru u radionici.

## Potrošnja
10 agenata (5 pregledača, 4 potvrde, 1 ponovna provera), ~1,3 M tokena agenata, ~75 min.
