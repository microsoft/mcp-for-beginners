# Izričiti kontekst i ručice koje izdaje poslužitelj

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primjer koristi Python **3.13.17** i službeni `mcp` SDK **2.3.0**.

**Faza 5 · napredno · procijenjeno 60–120 minuta**, ne uključujući postavljanje, preuzimanja,
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
i pripremite [lokalno testno okruženje](../README.md#run-and-validate).
Ručka je neprozirni identifikator koji služi za upućivanje na stanje pohranjeno na poslužitelju. OS označava
operacijski sustav.

## Ishodi učenja

- Prosljeđujte kontekst izričito putem argumenata alata i URI-jeva resursa.
- Razlikujte odabir konteksta od dopuštenja za pristup podacima.
- Stvorite, upotrebljavajte, pustite da istekne i opozovite neprozirnu referencu na kontekst.
- Osmislite stanje koje se prenosi između poziva bez sesija protokola.

## Zašto ovo zamjenjuje Roots

Aplikaciji su često potrebni višestruki pozivi koji se odnose na isti dokument. To
ne zahtijeva da klijent objavljuje korijene datotečnog sustava niti da poslužitelj pamti
inicijaliziranu vezu. Odaberite jedan od tri trenutačna obrasca:

| Zahtjev | Obrazac |
| --- | --- |
| Mali kontekst | Proslijedite naziv dokumenta s popisa dopuštenih kao argument |
| Sadržaj kojem se može pristupiti | Čitanje `lesson://documents/weather` |
| Stanje između poziva | Proslijedite kao argument neprozirnu oznaku koju je izdao poslužitelj |

Ni URI ni ručka nisu odluka o autorizaciji. Dostavljena datotečnosustavna
putanja ne daje dopuštenje za čitanje te putanje.

## Pokrenite primjer

Iz `05-AdvancedTopics`, instalirajte [zaključane ovisnosti](../../../../05-AdvancedTopics/requirements.txt)
u virtualnom okruženju, a zatim pokrenite:

```powershell
python samples\advanced_client.py
```

Taj [poslužitelj](../../../../05-AdvancedTopics/samples/advanced_server.py) koristi mali popis dopuštenih javnih dokumenata
umjesto prihvaćanja proizvoljnih putanja datotečnog sustava. Taj
[klijent](../../../../05-AdvancedTopics/samples/advanced_client.py) otvara `weather`, prosljeđuje vraćeni
deskriptor za `read_context`te ga zatvara unutar `finally` bloka. Upotrebljava
`Client(..., mode="2026-07-28")`; nema rukovanja inicijalnim povezivanjem.

Taj `ContextStore` povezuje svaki identifikator s lokalnim principalom OS-a i poništava ga
nakon 60 sekundi te pri svakom čitanju ponovno provjerava popis dopuštenih dokumenata. Opoziv
uklanja identifikator. Nepoznati, istekli, oni s pogrešnim vlasnikom i opozvani identifikatori uzrokuju istu pogrešku, pa pozivatelji ne mogu razlikovati identifikator drugog korisnika.
što pozivateljima onemogućuje razlikovanje identifikatora drugog korisnika.

Ovo je **primjer konteksta samo za stdio**. Njegovo povezivanje s korisnikom OS-a prikladno je
za lokalno pokrenut podproces, a ne za zajednički udaljeni HTTP poslužitelj. Implementirana
verzija mora pribaviti identitet korisnika iz provjerenog middlewarea za autentifikaciju,
a ne iz argumenta alata, metapodataka klijenta ili proizvoljnog zaglavlja zahtjeva.
Pohranite identifikatore u ovlašteni zajednički pozadinski sustav ako ih treba koristiti više replika.
Zadržite provjere isteka i autorizacije za svaku operaciju čak i kada je identifikator
kriptografski nepredvidiv.

## Dokažite da je pozivatelju B uskraćen pristup ručki pozivatelja A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` u
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) pokreće dva unutarprocesna
klijenta prema jednom zajedničkom `ContextStore`, s principalima `alice` i `bob`,
i dogovara `2026-07-28`. Alice otvara kontekst i dobiva ručku. Bob
ponovno upotrebljava tu istu ručku i dobiva istu `Context unavailable` pogrešku kao kod
krivotvorene ručke, pa pogreška ne otkriva da ručka postoji. Bobov
`close_context` također ne uspijeva, a Alice i nakon toga može čitati. Uklonite
`entry.principal != principal` provjeru u `ContextStore.read` i ovaj test
ne uspijeva. Ručka označava stanje; ona nikada ne ovlašćuje pozivatelja.

## MRTR nije sesija

Kad je alatu potrebno više neosjetljivih ulaznih podataka, vratite `InputRequiredResult`
i dopustite klijentu da ponovno pokuša izvornu operaciju s `inputResponses`.
Lekcija o [protokolu](../mcp-protocol-features/README.md) uvježbava taj tijek.
Ako upotrebljavate `requestState`, povežite stanje zaštićeno integritetom sa sigurnosnim subjektom,
operaciju, parametre i kratak rok valjanosti; na strani poslužitelja ograničite upotrebu na jedanput kada
operacija to zahtijeva. Ovaj primjer ne treba `requestState` jer njegov odabir ciljne publike
utječe samo na sažetak samo za čitanje.

## Vježba

Pokrenite testove konteksta, a zatim dodajte treći dokument na popis dopuštenih dokumenata poslužitelja.
Provjerite da nepoznati naziv, niz za prolazak kroz direktorije, pogrešan vlasnik i istekli rukovatelj
te zatvoreni rukovatelj ne prolaze. Objasnite gdje bi autentifikacija osigurala identitet u
udaljenoj implementaciji.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Povijest: kako su Roots prije funkcionirali

> [!NOTE]
> Prije `2026-07-28`, poslužitelj je mogao poslati neželjeni `roots/list` zahtjev
> kako bi saznao koje je direktorije klijent izložio. Roots je zastario u
> `2026-07-28` i može se ukloniti od 2027-07-28 nadalje; taj
> datum nije obećanje uklanjanja. Poslužitelj kojem su roots i dalje potrebni radi
> kompatibilnosti traži ih unutar MRTR `input_required` , a ne kao
> zahtjev koji je pokrenuo poslužitelj. Roots nikad nisu bili granica kontrole pristupa: klijent
> ih ne provodi, pa poslužitelj i dalje autorizira svaku putanju.
> Umjesto toga, naučite koristiti izričite argumente, URI-je resursa i ručke koje izdaje poslužitelj,
> kao što čini ova lekcija.

## Provjerite i ponovite

Dokazuje li posjedovanje ručke da pozivatelj smije čitati dokument? Ne. Poslužitelj
mora provjeriti pozivatelja i istek valjanosti pri svakom čitanju. Ovaj lokalni primjer veže
ručke uz korisnika operacijskog sustava; zajednička usluga zahtijeva autentificirani
identitet i odgovarajuću zajedničku pohranu.

## Reference

- [Zastarjele značajke i njihove zamjene](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Životni ciklus bez stanja](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Zahtjevi s više ciklusa zahtjev–odgovor](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Što slijedi

**Prethodno:** [multimodalni sadržaj](../mcp-multi-modality/README.md) ·
**Sljedeće:** [usmjeravanje](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->