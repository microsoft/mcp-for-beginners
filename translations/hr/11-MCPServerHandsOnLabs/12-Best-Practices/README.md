# Najbolje prakse i optimizacija

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Dovršite [zajedničko rješenje](../solution/README.md) prije završnog projekta.
Najprije pregledajte prethodne
laboratorijske vježbe. Zadaci uživo za dohvaćanje podataka, rad s bazom podataka, pakiranje i rad u oblaku zahtijevaju
odgovarajuće neobavezne ovisnosti.

## Ciljevi učenja

- Primijenite optimizacije performansi utemeljene na mjerenjima.
- Ojačajte granice aplikacije, identiteta, mreže i baze podataka.
- Osmislite obrasce implementacije koji se mogu skalirati.
- Uspostavite postupke nadzora, održavanja i oporavka.
- Kontrolirajte troškove bez prikrivanja kvarova.
- Doprinesite ponovljivim poboljšanjima zajednici MCP-a.

## Optimizirajte na temelju dokaza

Očuvajte granice imenovanih upita i korisničkih prostora tijekom podešavanja. Započnite s
planovima upita, čekanjem u spremištu veza i latencijom pružatelja na poznatom skupu podataka. Očuvajte točne
rezultate i izolaciju korisničkih prostora pri usporedbi promjene indeksa, predmemorije ili rangiranja.

Nemojte globalno onemogućavati sekvencijalna skeniranja ni postavljati privilegirane postavke poslužitelja pri
uobičajenom preuzimanju veza iz skupa veza, niti povećavati ograničenja skupa samo na temelju broja CPU jezgri. Uzmite u obzir
svaku repliku, proces unosa podataka, zadatak održavanja i kvotu nizvodnog sustava.
Istek vremena i otkazivanje moraju poništiti transakciju i osloboditi veze.

Predmemoriranje uvodi novu granicu podataka. Ključeve rezultata određujte prema najmoprimcu i autorizacijski relevantnom
identitetu/verziji pravila, argumentima upita i verziji modelskog/korpusa, prema potrebi.
Ograničite veličinu i trajanje predmemorije. Opoziv pristupa i ažuriranja podataka zahtijevaju njezinu invalidaciju.
Edukativna aplikacija namjerno izbjegava globalnu predmemoriju rezultata/predmemoriju embeddinga,
pa nijedna skrivena predmemorija ne može izložiti rezultate jednog spremišta drugom.

## Očuvajte sigurnosni model

Pregledajte [sigurnosni laboratorij](../02-Security/README.md) prije izlaganja bilo koje mrežne
krajnje točke. Produkcijski kontrolni popis uključuje aktualne OAuth metapodatke/PKCE/resursne
pokazatelje, točnu provjeru odgovora izdavatelja, provjere publike, bez tokena za
prosljeđivanje, Host/Origin/DNS zaštita, najmanje ovlasti, parametrizirani SQL,
ključeve sigurne za pojedine klijente i stvarne negativne testove RLS-a.

Nijedan model/argument alata ne odobrava pristup spremištu. Token za nastavak mora biti
izričit, vezan uz pozivatelja, ograničenog opsega, s rokom isteka i mogućnošću opoziva, uz autorizaciju
koja se ponovno provjerava pri svakoj upotrebi. Nikad nemojte pretvoriti requestState, otkrivanje, postavku baze podataka,
ili trajnu vezu u vjerodajnicu identiteta.

Držite identitete izvršnog okruženja, unosa podataka, migracije, sigurnosnog kopiranja i implementacije odvojenima.
Rotirajte vjerodajnice prema odobrenom postupku operatera i provjerite da stare
vjerodajnice/reference više ne funkcioniraju. Nemojte rotirati stvarne vjerodajnice niti oslabljivati
sigurnosne postavke kao dio zadane testne naredbe vodiča.

## Planirajte pouzdane operacije

Promovirajte nepromjenjive artefakte zajedno s njihovom izvornom revizijom, razrješenjem ovisnosti,
dokazima o izvršenim testovima i poznatim nedostacima. Ponovno provjerite ponašanje protokola nakon nadogradnji SDK-a: otkrivanje, obvezne vrste rezultata, pogreške verzije, MRTR i
metapodaci zahtjeva
predstavljaju ponašanje koje se može opažati, a ne samo stavku koju treba označiti za verziju paketa.

Održavajte testiranu sigurnosnu kopiju/priručnik za vraćanje, plan prebacivanja u slučaju kvara, artefakt za povratak na prethodno stanje,
dežurnu odgovornu osobu, politiku čuvanja i ograničenu politiku ponovnih pokušaja. Predvidite troškove zapisnika,
pohrane baze podataka/indeksa, embeddinga, umrežavanja i neiskorištenog kapaciteta. Pogreška davatelja usluge
nije dopuštenje za vraćanje izmišljenih embeddinga ili tvrdnju da je prazan
uspješan rezultat.

Implementacija u oblaku, interoperabilnost hostova i ciljevi razine usluge zahtijevaju
provjere u odgovarajućem okruženju.

## Završna procjena

| Zadatak | Dokazi o prihvaćanju |
| --- | --- |
| Pokrenuti službeni klijent | Trenutačno otkrivanje i strukturirano izvješće s očekivanim ukupnim brojem inicijalnih podataka |
| Demonstrirati MRTR | Runda pitanja bez rada s bazom podataka; prihvaćeni i otkazani ishodi |
| Odbiti neovlašteno spremište | Bez repozitorija/poziv pružatelju usluge i izričita pogreška |
| Provjeriti SQL povezivanje/kontekst | Izvanmrežni testovi ugovora i stvarni test RLS-a s jednim skupom veza |
| Usporediti dohvat | Ovlaštene semantičke/i hibridne rezultate te izmjeren skup relevantnosti pomoću stvarnih ugradnji |
| Prilagoditi upit | Prije/planovi nakon izmjena, ista ispravnost, realistični podaci o latenciji |
| Pakirati aplikaciju | Pregledani sadržaj slike, izvođenje bez root ovlasti, bez ugrađenih vjerodajnica |
| Osmisliti udaljenu implementaciju | Testirani token/Izvor/granica najmoprimca prije izlaganja ulaznoj točki |
| Uvježbati operativne postupke | Rezultat vraćanja iz sigurnosne kopije, kriteriji povrata na prethodnu verziju, odgovorna osoba za upozorenja i telemetrija s uklonjenim osjetljivim podacima |

Dovršite svaku primjenjivu provjeru prije nego što završni projekt smatrate dovršenim.
Samo prolazak offline skupa testova ne potvrđuje ponašanje baze podataka/u oblaku uživo
niti spremnost za produkciju.

## Doprinosite odgovorno

Otvorite promjene s minimalnom reprodukcijom, aktualnom verzijom SDK-a/revizijom specifikacije, izričitim
naredbama za testiranje i izvorom svakog primjera. Upotrijebite repozitorijev
[vodič za doprinos](../../CONTRIBUTING.md) i
[sigurnosna pravila](../../SECURITY.md) za odgovarajući kanal za prijavu.

Za daljnji rad dodajte jedno poslovno izvješće ograničenog opsega ili procijenite drukčiju
strategiju dohvaćanja. Nemojte proširivati poslužitelj tako da prihvaća proizvoljne SQL upite samo kako biste
demonstraciju učinili fleksibilnijom.

## Što ste naučili

Cjelovit put objedinjuje trenutačne mehanizme MCP-a, izričito ovlaštenje, koherentan
model baze podataka, stvarne adaptere za dohvat i operacije utemeljene na dokazima.
[Prethodno: nadzor](../11-Monitoring/README.md) |
[Sljedeće: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->