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
