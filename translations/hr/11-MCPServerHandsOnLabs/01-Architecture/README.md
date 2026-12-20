# Temeljni arhitekturni koncepti

Ova je lekcija namijenjena specifikaciji [MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Ovo je arhitekturna lekcija za [zajedničku aplikaciju](../solution/README.md),
a ne za drugi samostalni poslužitelj.
Predvidite 45–90 minuta, ne računajući postavljanje i preuzimanja. Najprije pročitajte
[uvod](../00-Introduction/README.md) ; za izvanmrežnu vježbu potrebno je i
postavljanje rješenja [rješenja.](../solution/README.md#run-without-external-services).

## Ciljevi učenja

- Analizirati slojeve protokola, poslovne logike, podataka i infrastrukture.
- Objasniti odgovornost svake komponente.
- Osmisliti relacijsku shemu za više zakupaca.
- Implementirati skup veza i upravljanje životnim ciklusom resursa.
- Primijeniti obrasce za obradu pogrešaka i zapisivanje.
- Procijeniti arhitekturne kompromise.

## Slijedite graf ovisnosti

| Datoteka | Odgovornost | Pročitajte radi |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, alata, provjera identiteta, MRTR | Granice zahtjeva |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Postavki, protokola repozitorija i ugrađivača te stvarnih adaptera | Životnog ciklusa resursa i SQL-a |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Maloprodajnih tablica, ključeva, RLS-a i indeksa | Integriteta podataka |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Službenog klijenta te eksplicitnog otkrivanja i poziva | Tijeka protokola na strani domaćina |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Unosa ugrađivanja samo za operatore | Razdvajanja ovlasti za čitanje i pisanje |

`create_server(repository, embedder, principal)` sastavlja službeni SDK s
umetnutim vanjskim ovisnostima. Produkcijsko okruženje izrađuje stvarne adaptere u
`dependencies`; testovi izrađuju lažne adaptere u testnom paketu. U produkcijskom okruženju ne postoji
varijabla okruženja koja isključuje sigurnost ili zamjenjuje bazu podataka lažnim podacima.

Tijekom pokretanja produkcijska aplikacija otvara skup veza i HTTP klijent te ih zatvara pri
gašenju. Svaka operacija baze podataka zasebno pribavlja vezu i transakciju.
Nikad ne čuvajte zauzetu vezu, odabir trgovine ni nositeljski token na
globalnom objektu procesa „trenutačni korisnik”.

## Odvojite životni ciklus prijenosa od ovlasti

Zahtjevi MCP-a 2026-07-28 samostalne su cjeline. Ponovna upotreba HTTP veze ili cijevi za stdio
ne autentificira novu operaciju. Identitet lokalnog procesa određuje njegov pouzdani operator, dok svaki poziv alata navodi trgovinu i
parametre upita.
parametre upita.

Za udaljeni rad s više korisnika izvedite identitet iz tokena provjerenog na
**svakom HTTP zahtjevu**, pa zatim upotrijebite identitet ograničen na taj zahtjev unutar iste granice
usluge. Nemojte ga učiniti `ALLOWED_STORES` pod kontrolom klijenta niti upotrebljavati proslavljeno zaglavlje
kao identitet bez zaštićenog, autentificiranog ugovora za pristupnik.

Za ove ograničene upite nije potreban aplikacijski objekt koji se dijeli među pozivima. Ako
dodate straničenje ili posao za izradu izvješća, neka objekt bude eksplicitan, neproziran, kratkotrajan,
opoziv i vezan uz autentificiranog pozivatelja, zakupca, operaciju i
normalizirane argumente. Ponovno provjerite ovlasti pri svakom dohvaćanju. Objekt nije nositeljska
vjerodajnica ni dopuštenje za promjenu trgovine.

## Osmislite sloj baze podataka

Svaka tablica povezana sa zakupcem sadrži `store_id`. Složeni vanjski ključevi sprječavaju
da stavka u jednoj trgovini upućuje na proizvod ili prodaju iz druge trgovine.
Upiti uključuju eksplicitan uvjet za trgovinu **i** upotrebljavaju RLS kao dodatni sloj zaštite.

`PostgresRepository.connection` otvara `transaction(readonly=True)` i poziva
`set_config('app.store_id', $1, true)`. Završni `true` čini kontekst
lokalnim za transakciju. Potvrda, vraćanje transakcije i otkazivanje moraju osloboditi
vezu, a da odabir trgovine ne ostane pridružen sljedećem pozivatelju.

Uloga izvođenja nije vlasnik tablice, superkorisnik ni `BYPASSRLS` uloga. Ima
samo ovlasti SELECT. Skup veza ograničava broj istodobnih veza na pet i
nameće vremensko ograničenje naredbi od deset sekundi/za izvođenje. To su ogledna ograničenja,
a ne univerzalne preporuke za dimenzioniranje.

## Odaberite korisne pogreške i telemetriju

Očekivane pogreške unosa, autorizacije i ovisnosti postaju pogreške alata,
a ne prazna uspješna izvješća. Pojedinosti o/davatelju baze podataka ostaju u dijagnostici za operatore samo kao sanitizirane vrste pogrešaka. Nazivi alata i proteklo vrijeme
sigurne su operativne oznake; neobrađeni upiti, vrijednosti SQL-a, tokeni i redci klijenata
nisu.
nisu.

Alat za izvješća zapisuje sanitizirani broj redaka na stderr putem Pythonova
`logging` modula. Ne šalje MCP obavijesti zapisnika: zapisivanje putem protokola
(`logging/setLevel`, `notifications/message`) zastarjelo je u verziji 2026-07-28, stoga
se primjer ne oslanja na zastarjelu pomoćnu funkciju zapisivanja iz SDK-a. Zahtjev koji
šalje ključ metapodataka `io.modelcontextprotocol/logLevel` i dalje ne prima obavijest zapisnika putem protokola. Zapisnici za operatore ostaju na stderru kako bi stdout ostao MCP
JSON-RPC.
JSON-RPC.

## Vježba

Pokrenite [izvanmrežni skup testova](../solution/README.md#run-without-external-services).
Pratite jedno uspješno izvješće i jednu pogrešku baze podataka kroz izvorni kod i
testove. Zatim nacrtajte vlastitu granicu sloja za udaljeni, tokenom autentificirani
identitet bez promjene sučelja repozitorija.

Usporedite dizajn RLS-a sa zajedničkom shemom i zasebne baze podataka za svakog zakupca. Razmotrite
broj veza, migracije, oporavak sigurnosnih kopija, pogreške operatora i opseg
posljedica. Objasnite zašto prisilno korištenje indeksnih pretraga ili povećanje skupa veza bez mjerenja
može pogoršati performanse.

Provjerite odgovor: postavka trgovine lokalna za transakciju prestaje vrijediti po završetku transakcije,
dok se veza može ponovno upotrijebiti iz skupa veza. Zasebna baza podataka za svakog zakupca pruža
drugu granicu izolacije, ali zahtijeva dodatni rad na dodjeli resursa i migracijama.

## Što ste naučili

Dijelite infrastrukturu, a ne implicitne ovlasti korisnika.
[Prethodno: uvod](../00-Introduction/README.md) |
[Sljedeće: sigurnost i više zakupaca](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->