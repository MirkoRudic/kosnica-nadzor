# ATTEMPTS — šta je probano (R21)

Pre svakog predloga rešenja pročitaj ovo. Ono što je palo ne predlaže se ponovo bez novog razloga.
Format: datum / verzija — šta je probano → **radi / ne radi / delimično** — zašto.

- 20.11 — G-code posla sa K1 preko poznatih adresa → **ne radi** (K1 ga ne daje); rezerva: .gcode/.3mf istog imena iz `Desktop\3D`.
- 20.11 — `device_commit_files` iz iste putanje → **delimično** (ponekad pošalje staru verziju); nova fascikla + provera md5 radi.
- Pokretanje preuzetih .exe sa Claude strane → **ne radi** (sigurnosna zaštita); instalaciju pokreće Mirko.
- Link sa ključem u Telegram-u sa pregledom → **loše** (Telegram server otvori link); bez pregleda.
- 24.11–07.12 / do 0.14.3 — pojas rasta 4 mm nadole, 15 mm okolo → **ne radi za ravne predmete**: ramić (Z ~1 mm) je ceo u pojasu, odlepljen ugao 07.12 nije javljen. 0.15.0 uzak pojas (zc −0,6…+1,2 mm) → **ne radi**: lažno „moguće odlepljivanje“ svaki sat na K2, jer kalibracija K2 pogrešno računa visinu. Vraćeno u 0.15.1. Pre uskog pojasa ispraviti visinu u pogledu kamere.
- do 0.15.1 — „velika promena nikad nije rast“ (> 3× praga) → **ne radi** na visokim ravnim predmetima: sloj preko vrhova 9 ramića = lažna pauza 07.12 17:34. Od 0.15.2: ≥ 90 % u pojasu je rast.
- Pragovi provere slike na sintetičkom testu → **delimično**: „niska“ ne hvata predmet ~3 % kadra, „visoka“ blizu lažnih uzbuna.
