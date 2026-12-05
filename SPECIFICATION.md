# Košnica Nadzor — specifikacija

Šta app radi iz ugla korisnika. Svaka izmena ponašanja prvo se upiše ovde, pa u kod.
Oblik: **kad se desi X → app uradi Y**. Tehnika i zamke su u `AGENTS.md`, gde smo stali u `STATUS.md`.

## Svrha
Prati 3D štampu na **K1 Max** i **K2 Plus** u radionici i javlja na Telegram (grupa radionice) kad nešto krene naopako, pre svega kad se predmet odlepi od ploče i napravi zbrku. Radi lokalno na računaru u radionici, bez naloga i bez oblaka štampača.

## Najgora greška
**Lažna pauza** (Mirko 24.11): pauzirati ispravnu štampu od 10 sati je gore od propuštene uzbune. Zato pauza tek kad je promena sigurna (vidi 3).

## 1. Pokretanje
- Računar se upali i prijavi → Nadzor se pokrene sam, bez prozora (`--tiho`), samo ikonica pored sata.
- Ikonica → Otvori: strana Nadzora u sopstvenom prozoru app (WebView2; Edge bez adresne trake ako WebView2 nije dostupan). Ugasi: gasi app (vidi se samo na računaru u radionici).
- X na prozoru → prozor se sakrije, nadzor radi dalje pored sata (Podešavanja → Windows → „Ostani pored sata kad se zatvori“, podrazumevano uključeno). Isključeno → X gasi app.
- Telegram: bot se veže za prvu **grupu** koja pošalje `/start`; privatna poruka botu se ne veže.
- Telefon: link iz Telegram grupe (`/strana`) otvara istu stranu preko tunela; bez linka sa ključem strana se ne otvara. Sa telefona se ne mogu odvezati grupa, napraviti novi link, isključiti pristup spolja ni menjati start sa Windows-om i „Ostani pored sata“ (ta dugmad se tamo ne vide), kao ni ugasiti app ili menjati tokeni.

## 2. Telegram poruke
Svaka poruka: prvi red `Štampač: posao · sloj X/Y · N% · još T`, drugi red šta se desilo, ispod slika i dugmad.

| Kad | Poruka | Dugmad |
|---|---|---|
| Štampa počne | „počela štampa“ (uvek, od 0.9.2) | — |
| Štampa se završi | „štampa završena za …“ | Obriši poruke |
| Prekid (sa štampača ili greškom) | „štampa prekinuta“ | Obriši poruke |
| Štampač sam pauzira / nastavi | „štampač pauzirao štampu“ / „štampa nastavljena“ | Nastavi · Zaustavi |
| Nestane filamenta | „nema filamenta“ | Nastavi · Zaustavi |
| Štampač javi grešku | „štampač javlja grešku AC0101 – AI kamera štampača vidi špagete / lošu štampu, sigurnost 72 %“ (kod kao na ekranu štampača, naziv iz `kn/errors.py`; nepoznat kod → samo broj) | Pauziraj · Zaustavi |
| Odlepljivanje ili špagete | „moguće odlepljivanje ili špagete“; uz uključeno „Sama pauzira štampu“ (podrazumevano isključeno): „…, Košnica pauzira štampu.“ | Pauziraj · Zaustavi (posle pauze Nastavi · Zaustavi) |
| Strani predmet pored projekta | „strani predmet u projektu, proveri!“ (bez pauze, Mirko 24.11) | Pauziraj · Zaustavi · Nije problem |
| Promena a mesto projekta nije poznato (K1) | „promena u slici, proveri!“ (bez pauze) | Pauziraj · Zaustavi · Nije problem |
| Temperatura dizne odstupa | „temperatura dizne 180° umesto 210°“ | Pauziraj · Zaustavi |
| Glava stoji 10 min | „glava se ne pomera, štampa stoji već 10 minuta“ | Pauziraj · Zaustavi |
| Štampač nestane 2 min | „štampač se ne javlja više od 2 minuta“ | — |
| Kamera ne daje sliku | „kamera se ne odaziva“ | — |
| Komanda ne prođe | „prethodna komanda nije prošla, proveri!“ | — |

- Pauza i greška u istom trenutku ili do 8 s razmaka → jedna poruka („štampač pauzirao štampu: AC0101 – …“), koja god stigne prva. Zato poruka o pauzi štampača bez greške stiže do 8 s kasnije; ako se štampa za to vreme zaustavi sa ekrana štampača (prolazi kroz stanja pauze), javlja se samo „štampa prekinuta“.
- Javljena promena postaje novo normalno → ista stvar se ne javlja ponovo.
- „Nije problem“ → to mesto na slici tog štampača se više ne proverava (malo šire od okvira); dugme nestaje, odgovor „Zapamćeno“. Mesto se vidi u Podešavanjima sa slikom i može da se obriše. Najviše 20 mesta po štampaču (najstarije ispada).
- „Obriši poruke“ → briše sve poruke o tom poslu iz grupe, i samu sebe (Telegram dozvoljava do 48 h).
- Komande: `/slika` (slika samo štampača koji štampaju; ostali jedan red), `/status` (posao, temperature, „stanje redovno“), `/strana` („Strana nadzora:“ + link), `/ocistichat` (pita „Obrisati sve poruke iz grupe iz poslednjih 48 h?“ → Da, obriši briše sve poruke iz grupe koje je bot video ili poslao u poslednjih 48 h, i tuđe; starije Telegram ne dozvoljava; za tuđe poruke bot mora biti administrator sa pravom brisanja).
- Pauziraj i Zaustavi iz Telegrama traže potvrdu. Posle komande app čeka da štampač promeni stanje; ako ne promeni → poruka da nije prošla.
- Dugmad Pauziraj / Nastavi / Zaustavi deluju samo na posao o kome je poruka: kad se taj posao završi (ili posle njega počne drugi) → odgovor „Taj posao je završen.“, dugmad nestaju, štampaču ne ide ništa.
- Kad Telegram ne primi poruku (previše poruka, greška servera, nema veze), app šalje ponovo do 3 puta (posle 2, 5 i 15 s; kod „previše poruka“ koliko Telegram kaže); ako Telegram ne razume oblikovanje (npr. čudno ime fajla), ista poruka ide bez podebljanja.

## 3. Provera slike
- Gleda se samo ploča (Mirko 27.11): greda, šine, glava i odsjaji iznad ploče se ne gledaju. K2: ploča iz kalibracije pogleda, na trenutnoj visini. Bez kalibracije (K1): donjih 55 % slike.
- Zapamćena mesta („Nije problem“) se ne proveravaju, osim tamo gde je projekat — projekat se uvek proverava.
- Prva 3 sloja se ne proverava; ploča koja se spušta se poravnava pre poređenja.
- Uzbuna tek kad promena ostane na istom mestu 2 min (4 provere) i pređe prag koji se uči na početku svake štampe.
- Promena na vrhu predmeta koji upravo raste se ne broji ako nije velika. Mesto koje je skoro izgledalo kao ranije (glava) se ne broji.
- Automatska pauza samo kad je uključeno „Sama pauzira štampu“ (podrazumevano isključeno, zbog lažne pauze) i kad je poznato gde je projekat (G-code / 3MF i pogled kamere). K1 bez izmerenog pogleda → samo poruka.
- Osetljivost: Niska / Srednja / Visoka (Podešavanja).

## 4. Strana
- Po štampaču: uživo slika, Projekat (do trenutnog sloja: urađeno žuto, trenutni belo, ostalo sivo), sloj, dizna, ploča, do kraja; Pauziraj, Zaustavi.
- Podešavanja (dve kolone: levo oblasti, desno opcije): Tema, provera slike (uključeno, osetljivost, sama pauzira štampu, Mesta koja nisu problem: slika · štampač · datum · Obriši), Telegram (grupa, javi kraj, probna poruka, odveži grupu), pristup spolja (stanje, Novi link), Dnevnik, Verzija (ažuriranje; ako instalacija paketa posle ažuriranja ne uspe, ostaje stara verzija i piše „Ažuriranje nije uspelo“), Deinstaliraj.
- Arhiva slika događaja (poslednjih 300).

## Namerno ne radi
- Ne šalje ništa preko Creality oblaka i ne traži root na štampačima.
- Ne pauzira zbog stranog predmeta (samo javlja) — otvoreno da li vratiti pauzu.

## Nije provereno na pravom štampaču
- Nastavak i zaustavljanje komandom na K2 (pauza na K1 radi).
- Pogled kamere K2 (kalibracija); K1 pogled čeka pogodan projekat.
- Slika projekta sa štampača kao poslednja rezerva.
