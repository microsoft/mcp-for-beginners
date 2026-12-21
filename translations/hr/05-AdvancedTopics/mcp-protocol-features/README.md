# Značajke protokola u MCP aplikaciji bez stanja

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Svi izvršivi primjeri u Pythonu koriste **3.13.17** i službeni `mcp` SDK
**2.3.0**. Instalirajte [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) za
`pytest` **9.2.0** i fiksirani skup ovisnosti.

**Faza 5 · Napredno · Procijenjeno trajanje: 60–120 minuta**, bez vremena za postavljanje, preuzimanja
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md),
pa pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Vrijeme važenja (TTL) označava koliko se dugo rezultat iz predmemorije može ponovno upotrebljavati.
JSON-RPC je format poruka koji se upotrebljava za zahtjeve, odgovore i pogreške.
Događaji koje poslužitelj šalje (SSE) prenose događaje poslužitelja putem HTTP-a.

## Ciljevi učenja

- Otkriti mogućnosti poslužitelja bez rukovanja inicijalizacije.
- Isprobati alate, resurse, predloške resursa i upite.
- Prijaviti napredak vezan uz zahtjev i očistiti otkazani rad.
- Dovršiti zahtjev s više izmjena (MRTR).
- Razlikovati pogreške protokola od neuspjeha izvršavanja alata.
- Primijeniti aktualne savjete za predmemoriranje, pravila zapisivanja i granice proširenja.

## Pokretanje stvarnih primjera

Iz `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Datoteke [poslužitelja](../../../../05-AdvancedTopics/samples/advanced_server.py) i
[klijenta](../../../../05-AdvancedTopics/samples/advanced_client.py) čine izvršivi izvorni kod za ovu
lekciju. Klijent pokreće stvarni podproces stdio pomoću `sys.executable`,
upotrebljava `Client(..., mode="2026-07-28")`, a poziva otkrivanje, popis alata,
čitanje resursa, dohvat upita i alat koji traži unos. Ne poziva
`initialize()` niti oglašava Roots, Sampling ili Logging.

Klijent ispisuje `Protocol: 2026-07-28 complete`, popis alata, resurs
i rezultate alata za sažetak i opažanje. Naredba za testiranje prikazuje
sažetak prolaza/i neuspjeha. Ako `mcp` uvoz ne uspije, aktivirajte okruženje iz
postavki modula [i](../README.md#run-and-validate) ponovno pokrenite naredbe.

## Otkrivanje i metapodaci zahtjeva

`server/discover` oglašava podržane verzije, mogućnosti i identitet
poslužitelja. Svaki zahtjev zasebno prenosi svoju verziju i mogućnosti
klijenta u `_meta`; preporučuje se identificirati klijenta. SDK
dodaje ta polja. Otkrivanje nije autentificirana sesija niti dodjela
dozvole. Metapodatke o identitetu klijenta nemojte smatrati dokazom pozivateljeva identiteta.

Klijent izričito poziva `client.session.send_discover("2026-07-28")`,
provjerava vraćeni `DiscoverResult`, a zatim ga primjenjuje. U SDK-u 2.3.0 prisilni odabir
modernog načina rada može unaprijed popuniti sintetičke podatke otkrivanja; sam poziv
`session.discover()` nakon toga ne dokazuje da je došlo do provjere putem protokola.
Primjenom stvarnog rezultata ažuriraju se lokalni metapodaci, a da se ne stvara
protokolna sesija.

Uspješni uobičajeni rezultati sadrže `resultType: "complete"`. Otkrivanje,
popisi, čitanja resursa i popisi predložaka resursa sadrže i `ttlMs`
i `cacheScope`. TTL nula znači da nema ponovne uporabe dok je podatak svjež. Privatni podaci iz predmemorije
moraju ostati ograničeni na ovlaštenog pozivatelja, čak i ako se URI resursa podudara.
Vraćajte deterministički poredak alata; ne mora biti abecedni.

## MRTR

Alat `prepare_brief` zahtijeva odabir publike koji ne sadrži osjetljive podatke:

1. Klijent poziva alat s temom.
2. Poslužitelj provjerava mogućnost klijenta za traženje unosa i vraća
   `InputRequiredResult` s `elicitation/create` zahtjevom i shemom objekta.
3. Klijent prikuplja podatak o publici i ponovno poziva isti alat s
   `inputResponses`, koristeći novi ID zahtjeva JSON-RPC-a.
4. Poslužitelj čita `ctx.input_responses`, provjerava odgovor i vraća
   dovršeni sažetak.

Apstrakcija više razine `Client` obrađuje ponovne pokušaje putem povratnog poziva. Test također
upotrebljava `client.session.call_tool(..., allow_input_required=True)` za pregled
privremenog rezultata i izričito zadavanje odgovora. Zastarjeli
`ctx.elicit()` pomoćnik za povratni kanal u SDK-u 2.3.0 namjerno se **ne** upotrebljava na modernom
poslužitelju. Prije provjere odgovora ne obavlja se nikakav rad sa sporednim učincima.

Neprozirni podatak `requestState`, ako postoji, mora se neizmijenjen vratiti. Zaštitite
stanje poslužitelja koje utječe na pristup ili poslovnu logiku vezivanjem uz integritet, identitet principal,
parametre zahtjeva i istek. Jednokratne radnje zahtijevaju i zaštitu od ponovne
reprodukcije na strani poslužitelja. Ovaj primjer publike samo za čitanje ne treba stanje
nastavka i ne smatra traženje unosa autentifikacijom ni odobrenjem radnje.

## Napredak i otkazivanje

`stream_observations` obrađuje ograničenu sintetičku seriju. Za svaki dovršeni
zapis generira se `ctx.report_progress(...)`; rezultat se vraća tek po
dovršetku serije. Klijent zadaje povratni poziv za napredak kako bi primao te
obavijesti vezane uz zahtjev.

Upotrebljavajte await pozive koji podržavaju otkazivanje, ograničene serije, rokove i `finally`
čišćenje. Nemojte hvatati `BaseException` otkazivanje niti ga potiskivati. Otkazivanje
MCP zahtjeva ne poništava naknadni upis. Prije ponovnog pokušaja neuspjelog
zahtjeva odlučite treba li aplikaciji ključ idempotentnosti.

Obavijesti o dugotrajnim promjenama pripadaju `subscriptions/listen`, opcionalnom
toku nakon odgovora POST-a, a ne samostalnom GET-u ili SSE kanalu za cijelu sesiju.
Napredak pojedinačne operacije ostaje u toku odgovora te operacije.

## Resursi, upiti i pogreške

Poslužitelj pruža `lesson://catalog`, predložak
`lesson://documents/{document}`i `review_evidence`. Parametar dokumenta
nalazi se na popisu dopuštenih vrijednosti i ne tumači se kao putanja datotečnog sustava. Upit
stvara predloženi ulaz za model; nije izvršiva pravila za autorizaciju.

| Neuspjeh | Trenutačna obrada |
| --- | --- |
| Nepodržana verzija | JSON-RPC `-32022`, s podržanim verzijama |
| Neusklađenost HTTP usmjeravanja/zaglavlja | JSON-RPC `-32020` |
| Nedostaje obavezna mogućnost | JSON-RPC `-32021` |
| Nedostaje resurs ili su parametri nevaljani | JSON-RPC `-32602` |
| Nepoznata metoda | JSON-RPC `-32601` |
| Neuspjela provjera alata/neuspjeh pružatelja | Rezultat alata s `isError: true` |

Kod Streamable HTTP-a, statusni kod prenosi dio odgovora:

- Nepodržana metoda, kao što je uklonjena metoda `ping`, vraća HTTP `404` s
  `-32601`. To se razlikuje od pukog `404` odgovora krajnje točke koja uopće ne podržava
  MCP.
- Prihvaćeni POST s obavijesti vraća `202 Accepted` bez tijela. Osnovna specifikacija iz srpnja
  ne definira obavijest koju HTTP klijent mora poslati; za otkazivanje
  HTTP zahtjeva zatvorite njegov odgovor.
- Kad poziv emitira napredak prije dovršetka, poslužitelj šalje
  `text/event-stream` odgovor. Poslužitelji bi TREBALI slati `X-Accel-Buffering: no` kako
  proxyji ne bi međuspremili odgovor, a periodični SSE komentari održavaju vezu otvorenom. Poziv koji
  ne emitira ništa vraća običan JSON.

`test_http_request_contract_and_boundary` i
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
u [testovima/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) provjeravaju svaki slučaj.

Za očekivane neuspjehe alata podignite iznimku `ToolError` SDK-a; nemojte vraćati
prividno uspješan niz koji počinje s „Error”. Nemojte izlagati URL-ove pružatelja
koji sadrže ključeve, tokene ili sirove podatke iznimke.

## Zapisivanje i proširenja

Operativne zapise za stdio šaljite na stderr, nikad na stdout. Za telemetriju u produkciji prednost dajte
OpenTelemetryju. Protokolno zapisivanje je zastarjelo; ako ga
održavate, postavite `io.modelcontextprotocol/logLevel` na **svaki** zahtijevajući
poziv i nemojte slati protokolnu poruku za pozive koji to izostave. `logging/setLevel`
i `ping` su uklonjeni.

Dugotrajni zadaci premješteni su iz osnovne specifikacije u proširenje
[Tasks](https://modelcontextprotocol.io/extensions/tasks).
Podršku proširenju dogovorite izričito. Nemojte kopirati nekadašnje eksperimentalne primjere
`tasks/result` niti `tasks/list` u aktualnu implementaciju. Ovaj
ograničeni uzorak osnovne specifikacije ne oglašava Tasks.

## Vježba

Pregledajte sirovi rezultat MRTR-a u testu. Odbijte zahtjev za unosom i potvrdite
da se sažetak ne vraća. Dodajte test otkazivanja oko operacije pružatelja koju
kontrolirate, uključujući čišćenje njezinih resursa, umjesto da pretpostavite kako otkazivanje
poništava vanjsku radnju.

## Provjera i sažetak

Autorizira li rezultat `input_required` sporedni učinak? Ne. On traži
dodatni unos; autorizacija i sva potrebna odobrenja ostaju zasebni.
Otkrivanje opisuje mogućnosti, a svaki aktualni zahtjev nosi vlastite
metapodatke umjesto oslanjanja na protokolnu sesiju.

## Reference

- [Dnevnik izmjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Izvorni kod Python SDK-a u verziji v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Što slijedi

**Prethodno:** [prilagođeni transport](../mcp-transport/README.md) ·
**Sljedeće:** [adverzarno zaključivanje s više agenata](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->