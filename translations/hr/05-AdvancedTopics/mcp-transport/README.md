# Prilagodba transporta bez promjene MCP-a

Ova lekcija namijenjena je za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17** i službeni `mcp` SDK **2.3.0**, fiksiran u
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Procijenjeno trajanje 60–120 minuta**, ne uključujući postavljanje, preuzimanja,
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Transport prenosi MCP poruke između klijenta i poslužitelja.
Otrovna poruka opetovano ne uspijeva u obradi i zahtijeva promišljeno
pravilo postupanja, a ne beskonačnu petlju ponovnih pokušaja.
Idempotentna operacija može se ponoviti bez dodatnog učinka.
Događaji koje poslužitelj šalje (SSE) način su na koji poslužitelj šalje događaje putem HTTP-a.
JSON-RPC je format poruka koji se upotrebljava za zahtjeve i odgovore.
Zahtjev s više razmjena (MRTR) omogućuje poslužitelju da zatraži unos prije nego što klijent
ponovi operaciju s odgovorom.

## Ciljevi učenja

- Odvojiti JSON-RPC/semantiku MCP-a od mehanizma isporuke transporta.
- Implementirati ograničene redove čekanja, povezivanje odgovora sa zahtjevima i čišćenje otkazivanja.
- Sačuvati metapodatke za svaki zahtjev i postojeće ponašanje otkrivanja.
- Procijeniti dizajne Event Grid/i Event Hubs bez izmišljanja sučelja SDK-a.
- Dati prednost standardnim transportima kada se interoperabilni klijent treba povezati.

## Pokretanje primjera

Transport [reda čekanja](../../../../05-AdvancedTopics/samples/queue_transport.py) prikazuje
granicu adaptera. Upotrebljava javne niskorazinske `Server` povratne pozive,
memorijske tokove službenog SDK-a i `ClientSession`.

Iz `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

primjera reda čekanja ispisuju se `echo` alat i `Bounded queue transport`.
Testovi prikazuju sažetak prolaza i/padova. Ako se `mcp` ne može uvesti, aktivirajte
okruženje iz postavki [modula](../README.md#run-and-validate).

Dva ograničena reda čekanja s jednom porukom prenose `SessionMessage` objekte između
klijenta i poslužitelja. SDK obrađuje ID-jeve zahtjeva, otkrivanje, metapodatke verzije,
sheme i omotnice odgovora. Adapter pokreće poslužitelj u grupi
zadataka i otkazuje ga te/čeka njegovo dovršenje kad se veza zatvori. Provjera valjanosti sadržaja
ograničava ulaz za odjek na 1 000 znakova.

Ovo je **nastavni transport unutar procesa,**, a ne žični format posrednika poruka,
trajni red čekanja ni mehanizam za distribuiranu autorizaciju. Ne tvrdi da omogućuje povezivanje s
Event Gridom, Event Hubsom, Kafkom ili Pulsarom. Pravi mrežni adapter
mora neovisno serijalizirati i provjeravati valjanost okvira te autentificirati svoje ravnopravne sudionike.

## Očuvanje postojećeg ugovora

Svaki je zahtjev samostalan; otkrivanje ne stvara sesiju.
Upotrijebite `server/discover`, verziju za svaki zahtjev i mogućnosti klijenta te
`resultType` za rezultate. Stabilni popisi uključuju trenutačne savjete za predmemoriju. Razlikujte
identitet poruke transporta od ID-ja zahtjeva JSON-RPC-a.

Dostavljajte obavijesti o napretku i dijagnostičke obavijesti vezane uz zahtjev zajedno s
izvornom operacijom. Vratite rezultate MRTR-a `input_required` i obradite
ponovni pokušaj klijenta umjesto slanja neželjenih obrnutih RPC poziva. Provjerite valjanost svakog
stanja nastavka i nemojte zaključivati o autorizaciji na temelju particije reda čekanja.

Isporuka trajnog posrednika poruka s jamstvom najmanje jednom ne čini alat s nuspojavama
idempotentnim. Definirajte idempotentnost na razini aplikacije, uklanjanje duplikata, ograničeno
zadržavanje, rokove, otkazivanje i postupanje s otrovnim porukama. Ponovna isporuka
nakon neizvjesnog ishoda ne smije neprimjetno dvaput izvršiti plaćenu operaciju.

## Standardna alternativa putem HTTP-a

Uzorak [za HTTP](../../../../05-AdvancedTopics/samples/http_server.py) upotrebljava službeni Streamable HTTP
transport i provjere zaglavlja Host za loopback/i zaglavlja Origin. Pokrenite ga iz direktorija modula:

```powershell
python samples\http_server.py
```

Trenutačni POST zahtjevi sadrže `Mcp-Method` i `Mcp-Name` kada je to potrebno.
`MCP-Protocol-Version` Metapodaci i tijelo moraju se podudarati. Tokovi GET, ID-jevi događaja SSE-a,
ponovna isporuka `Last-Event-ID` i zaglavlja sesije protokola nisu dio
trenutačnog transporta. Dugotrajne obavijesti o promjenama koriste izričito odobreni
`subscriptions/listen` tok POST.

Lokalni poslužitelj za aritmetiku namjerno nema autentifikaciju i ne sadrži
zaštićene podatke. Upotrijebite primjer za [OAuth](../mcp-oauth2-demo/README.md) prije
osmišljavanja zaštićene udaljene implementacije.

## Vježba dizajna za Event Grid i Event Hubs

Zadržite standardnu MCP krajnju točku na rubu i upotrebljavajte posrednik poruka iza alata,
osim ako i klijent i poslužitelj namjerno ne implementiraju isti prilagođeni
transport. Time se čuva interoperabilnost klijenata i izoliraju semantike isporuke
posrednika poruka od ponašanja protokola.

Za Event Grid odlučite kako će webhook potvrditi primitak odvojeno od
dovršetka alata, kako će se otkrivati duplicirani događaji i gdje će se moći
dohvatiti odgovor. Za Event Hubs definirajte ključeve particija, kontrolne točke potrošača,
redoslijed i zadržavanje. U oba dizajna upotrebljavajte upravljane vjerodajnice, načelo najmanjih ovlasti,
šifriranje, sigurnu telemetriju i autorizaciju za svaku operaciju.

Testirajte isporuku izvan redoslijeda, dupliciranu isporuku, prevelike poruke,
otkazivanje, istekle zahtjeve i izgubljene odgovore. Mjerite latenciju i dubinu reda čekanja
pri ograničenom opterećenju. Testovi uzorka reda čekanja ne potvrđuju isporuku putem posrednika
Azurea uživo, implementaciju ni performanse; za to su potrebni dodijeljeni
resursi i zasebni testovi.

## Provjera i sažetak

Omogućuje li primjer reda čekanja unutar procesa trajnu isporuku? Ne. Njegovi ograničeni
redovi čekanja prikazuju razmjenu poruka i čišćenje unutar jednog procesa. Za distribuirani
adapter potrebno je neovisno provjeriti autentifikaciju, isporuku i ponašanje pri ponovnoj reprodukciji,
uz očuvanje ugovora MCP-a o zahtjevima i odgovorima.

## Reference

- [Zahtjevi za transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Što slijedi

**Prethodno:** [inženjerstvo konteksta](../mcp-contextengineering/README.md) ·
**Sljedeće:** [značajke protokola](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->