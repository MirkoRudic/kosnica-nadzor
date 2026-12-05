# ATTEMPTS — šta je probano (R21)

Pre svakog predloga rešenja pročitaj ovo. Ono što je palo ne predlaže se ponovo bez novog razloga.
Format: datum / verzija — šta je probano → **radi / ne radi / delimično** — zašto.

- 20.11 / pre 0.8.0 (pre gita) — G-code posla sa K1 preko poznatih adresa → **ne radi** (K1 ga ne daje); rezerva: .gcode/.3mf istog imena iz `Desktop\3D`.
- 20.11 / pre 0.8.0 (pre gita) — `device_commit_files` iz iste putanje → **delimično** (ponekad pošalje staru verziju); nova fascikla + provera md5 radi.
- datum i verzija nepoznati — Pokretanje preuzetih .exe sa Claude strane → **ne radi** (sigurnosna zaštita); instalaciju pokreće Mirko.
- datum i verzija nepoznati — Link sa ključem u Telegram-u sa pregledom → **loše** (Telegram server otvori link); bez pregleda.
- datum i verzija nepoznati — Pragovi provere slike na sintetičkom testu → **delimično**: „niska“ ne hvata predmet ~3 % kadra, „visoka“ blizu lažnih uzbuna.
- 24.11 / 0.8.2 — strani predmet pored projekta posle 2 min pauzira štampu → **ne radi** — iste večeri lažna pauza 10-satne štampe zbog senke; 0.8.6 strožija provera (4 provere, prag ne ispod minimuma), pa odluka: strani predmet pored projekta samo poruka, bez pauze (STATUS „Odluke“).
- 26.11 / 0.8.11 — pauza i greška u istom trenutku = jedna poruka (greška se dopiše na poruku o pauzi samo ako stigne u istoj promeni stanja) → **ne radi** — greška stiže posle pauze; 01.12 / 0.12.0 ponovo „u jednoj poruci“ → **ne radi** (QA 01.12 DOK-5/LOG-3: pauza pa greška do 8 s = dve poruke); 01.12 / 0.14.1 (dc2aede) poruka o pauzi čeka do 8 s grešku → radi u testu (`tests/test_core_rules.py`), na štampaču nije provereno.
- 26.11 / 0.9.0 — oznake na ploči koja se spušta su izgledale kao strani predmet; poravnanje slike sa pločom pre poređenja → **delimično** — 27.11 dve poruke „strani predmet“ sa okvirom na gredi iznad ploče (K2, ukras_4_v13); 0.10.0 gleda samo ploču + „Nije problem“. Na pravim štampama nije provereno.
- 27.11 / 0.9.2 — model koji sam uči šta je greška → **odbačeno pre probe** — traži stotine primera, imamo desetak; učenje = zapamćena mesta „Nije problem“.
- 27.11 / 0.9.2 — `ugasi_mini_meni.vbs` (gašenje Edge mini menija) bez administratora → **ne radi** — traži administratora; Mirko pokreće sam.
- 27.11 / 0.9.2 — auto-login posle nestanka struje → **ne radi** — lozinka Microsoft naloga ne prolazi.
- 05.12 / 0.14.3 — localguard 1.1 (i GET sa tuđe stranice) → **delimično** — zatvorio CSRF preko GET-a, ali link `/?k=` kliknut u Telegram Web-u dobijao 403; 0.14.4 localguard 1.2 pušta samo GET navigaciju najvišeg nivoa na `/` (QA 05.12 krug 2).
