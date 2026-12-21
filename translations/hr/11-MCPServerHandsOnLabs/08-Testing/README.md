# Testiranje i otklanjanje pogrešaka

Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i opcionalni Inspector **2.18.0**.
Direktorij [test](../../../../11-MCPServerHandsOnLabs/solution/tests) izvršiv je izvorni kod, a ne pseudokod.
Odvojite 45–90 minuta, ne računajući postavljanje okruženja. Dovršite
[razvoj alata](../06-Tools/README.md) i
[izvanmrežno postavljanje](../solution/README.md#run-without-external-services).
Provjere baze podataka i pružatelja usluga uživo zahtijevaju neobavezne usluge iz laboratorijskih vježbi 04
i 07; izvanmrežni postupak možete dovršiti i bez njih.

## Ciljevi učenja

- Implementirati skupove jediničnih i integracijskih testova.
- Odabrati odgovarajuće granice testiranja alata/i baze podataka.
- Otklanjati pogreške protokola, aplikacije, baze podataka i pružatelja usluga.
- Provjeriti performanse pri realističnom opterećenju.
- Pratiti ishode pomoću korisne telemetrije.
- Automatizirati determinističke provjere u CI-ju.

## Pokrenite izvanmrežni skup testova

U `solution`, nakon instalacije `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Datoteka testa | Dokaz | Ne dokazuje |
| --- | --- | --- |
| `test_protocol.py` | stvarno službeno usmjeravanje poslužitelja putem klijenta/usmjeravanje poslužitelja, svi alati, deterministički redoslijed popisa, MRTR, provjera valjanosti, odbijene pohrane, pogreške ovisnosti | Izvršavanje pravila baze podataka |
| `test_stdio.py` | Stvarni JSON-RPC prijenos putem podprocesa, otkrivanje, `resultType`, pogreška verzije, pogreška zbog nedostajućeg resursa, MRTR, zapisivanje u stderr bez obavijesti o zapisivanju protokola | HTTP autorizaciju ni interoperabilnost s hostom |
| `test_database.py` | Postavke lokalne za transakciju, povezivanje parametara, vraćanje promjena/ugovor izdanja | Provedbu RLS-a u PostgreSQL-u |
| `test_embeddings.py` | Stvarni HTTP klijent s umetnutim prijenosom, uvođenje/tijela/ugovor publike, pogreške pružatelja usluga | Aktivni zahtjev za Foundry |
| `test_documents.py` | Trenutne ciljne naredbe, Python/sintaksu SQL-a, oblike JSON-a, izvatke izvornog koda, lokalne poveznice | ponašanje konfiguracije/u oblaku tijekom izvođenja |
| `test_live_database.py` | RLS s ograničenom ulogom i ponovna upotreba skupa veza kad su konfigurirani | visoku dostupnost u oblaku ni produkcijsko mjerilo |

Testni lažni objekti implementiraju vanjsko spremište/i sučelja pružatelja usluga. Aplikacija
ne sadrži lažni način rada ni zastavicu za zaobilaženje. Kablovski testni sklop pokreće samo za testove namijenjen
korijenski sastav s istom registracijom alata i stvarnim SDK-om.

## Pregledajte ponašanje višekružnog obilaska

Ručni MRTR test pregledava međurezultat `InputRequiredResult`, potvrđuje
metodu/oblik sheme i ponavlja pokušaj s `ElicitResult`. Također iskušava odgovor o neovlaštenoj pohrani i ishod odbijanja
i otkazivanja. JSON-RPC test/promatra isti tijek preko stvarnog STDIO kanala.
promatra isti tijek preko stvarnog STDIO kanala.

Testni klijent koristi trenutačni način rada i izričito šalje `server/discover`,
provjerava valjanost odgovora i prihvaća ga, a zatim provjerava odabranu verziju protokola.
Regresijski test pokreće ulaznu točku oglednog klijenta putem stvarnog SDK usmjeravanja
i zahtijeva zahtjev za otkrivanje unatoč sintetičkoj predmemoriji otkrivanja u fiksnom načinu rada.
Ne pokreće zastarjelu sesiju niti zaključuje o podršci protokolu samo na temelju
verzije paketa.
`input_required` je međurezultat, a ne uspješno dovršeno izvješće.

## Zasebno provjerite stvarni PostgreSQL

Pripremite i popunite namjensku bazu podataka kako je opisano u
[laboratorijskoj vježbi 04](../04-Database/README.md). Postavite `TEST_DATABASE_URL` na ograničenu
prijavu za izvođenje, a zatim pokrenite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test nikad ne stvara niti briše bazu podataka. Ne prihvaća superkorisničke vjerodajnice ni
`BYPASSRLS` vjerodajnice kao valjan dokaz. Koristi skup veza s jednim povezivanjem za
provjeru ponovne upotrebe konteksta, provjerava poznate ukupne vrijednosti za Seattle i/Redmond, uskraćivanje bez konteksta, provodi vraćanje promjena i pokušava nedopušteno pisanje.
i pokušava nedopušteno pisanje.

Bez tog DSN-a pytest preskače provjeru uživo. Ostatak skupa testova ne
dokazuje da je PostgreSQL proveo RLS. Koristite namjensku popunjenu bazu podataka, a ne
produkcijske vjerodajnice.

## Otklanjanje pogrešaka po granicama

Započnite s `test_protocol.py` za poslovno ponašanje, a zatim upotrijebite `test_stdio.py` za
serijalizaciju/uokvirivanje. U slučaju pogrešaka uživo provjerite povezivost baze podataka pomoću
ograničene prijave prije pokretanja MCP hosta. Zasebno provjerite konfiguraciju pružatelja usluga
pomoću odobrenih alata i redigiranih zapisnika.

Koristite točke prekida u `operation`, transakciji spremišta i prilagodniku pružatelja usluga.
Bilježite naziv alata, ishod i trajanje, a ne ulazne vrijednosti ni tokene za pristup.
Neka stderr bude vidljiv operatoru; nikad ne dodajte dijagnostičke `print` pozive na
stdout STDIO poslužitelja.

Poslužitelj zapisuje poruke pomoću Pythonova modula `logging` na stderr. Zapisivanje MCP protokola
zastarjelo je u verziji 2026-07-28, stoga ogledni primjer ne poziva pomoćnu funkciju SDK-a za
obavijesti o zapisivanju. Test na žici provjerava da zahtjev koji sadrži
ključ metapodataka `io.modelcontextprotocol/logLevel` i dalje ne prima
`notifications/message`, da se redak zapisnika operatora pojavljuje na stderr i
da stdout ostaje čist JSON-RPC. Ne poziva uklonjenu trajnu metodu
razine zapisivanja. Pokrenite skup testova tako da se upozorenja tretiraju kao pogreške, čime se dokazuje da aplikacija ne koristi
nijednu zastarjelu pomoćnu funkciju SDK-a:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Osmislite smislene testove opterećenja

Latencija je vrijeme potrebno za obradu zahtjeva. Latencija p95 vrijednost je na kojoj ili ispod koje se nalazi
95 % opaženih latencija zahtjeva. Posao kontinuirane integracije (CI)
automatski pokreće provjere pri promjenama.

Koristite sintetičke podatke i odvojene identitete za opterećenje. Postupno povećavajte istodobnost,
uz fiksan skup upita za/relevantnost. Mjerite latenciju p50/p95/i p99, stopu isteka vremena
čekanje na skup veza, CPU baze podataka/I/O, ograničavanje zahtjeva pružatelja usluga i ispravnost među pohranama.
Uključite otkazivanje, odgovore pružatelja usluga 429/i 5xx, hladne predmemorije te jedan spori
upit dok je druga pohrana aktivna.

Navedite veličinu skupa podataka, granice skupa veza, konfiguraciju indeksa, hardver/i razinu usluge,
mješavinu zahtjeva i opaženo trajanje. Brza lažirana petlja alata jest mikrobenchmark usmjeravanja,
a ne rezultat propusnosti produkcijskog sustava ni izolacije klijenata.

## Ugovor za CI

CI treba koristiti CPython 3.13.17, instalirati `solution/requirements-test.txt`i pokrenuti
`python -m pytest -q` iz `solution`. Neuspjeli posao mora imati izlazni kod različit od nule.
Za zadane provjere nisu potrebne vjerodajnice za aktivne usluge. Vjerodajnice za integraciju ograničite
na zaštićeni posao koji se uključuje po želji; nemojte ih izlagati nepouzdanom kodu.

Izgradnje spremnika, uvođenje u oblak i interakcija s korisničkim sučeljem zasebne su provjere,
a ne pretpostavke koje proizlaze iz uspješnog jediničnog testa.

## Provjerite

U testni zahtjev umetnite pogrešnu pohranu, a u lažni prijenos neispravan odgovor pružatelja usluga.
Potvrdite da svaka promjena uzrokuje pogrešku na očekivanoj granici.
Zatim uklonite promjene i ponovno pokrenite testove. Zabilježite koji bi dokazi bili potrebni
za provjeru svake vanjske ovisnosti u stvarnom okruženju.

Provjerite svoje razumijevanje: uspješan test `test_database.py` dokazuje lažirani
ugovor transakcije, a ne stvarnu provedbu RLS-a. Za provjeru samog pravila potreban je
konfigurirani test baze podataka uživo.

## Što ste naučili

Testovi dokazuju samo svojstva na granicama koje izvršavaju.
[Prethodno: semantičko pretraživanje](../07-Semantic-Search/README.md) |
[Sljedeće: integracija s VS Codeom](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->