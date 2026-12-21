# Značilnosti protokola v brezstanjski aplikaciji MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Vsi izvedljivi primeri Python uporabljajo **3.13.17** in uradni `mcp` SDK
**2.3.0**. Namestite [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) za
`pytest` **9.2.0** in zaklenjeni nabor odvisnosti.

**5. stopnja · Napredno · Ocenjeni čas 60–120 minut**, brez upoštevanja namestitve, prenosov
in zagotavljanja virov v oblaku. Dokončajte [modul 09](../../09-CaseStudy/README.md),
nato pripravite [lokalno testno okolje](../README.md#run-and-validate).
Čas do poteka (TTL) označuje, kako dolgo je mogoče znova uporabiti predpomnjeni rezultat.
JSON-RPC je oblika sporočil, ki se uporablja za zahteve, odgovore in napake.
Dogodki, poslani s strežnika (SSE) prenašajo dogodke strežnika prek HTTP.

## Cilji učenja

- Odkrijte zmožnosti strežnika brez rokovanja za inicializacijo.
- Preizkusite orodja, vire, predloge virov in pozive.
- Sporočajte napredek, vezan na zahtevo, in počistite preklicano delo.
- Dokončajte zahtevo z več krožnimi izmenjavami (MRTR).
- Razlikujte med napakami protokola in neuspešnimi izvedbami orodij.
- Uporabite aktualne namige za predpomnjenje, pravila beleženja in meje razširitev.

## Zaženite dejanske primere

Iz `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Datoteki [strežnika](../../../../05-AdvancedTopics/samples/advanced_server.py) in
[odjemalca](../../../../05-AdvancedTopics/samples/advanced_client.py) sta izvedljiva izvorna koda za to
lekcijo. Odjemalec zažene dejanski podproces stdio z uporabo `sys.executable`,
uporablja `Client(..., mode="2026-07-28")`, kliče pa odkrivanje, seznam orodij,
branje virov, pridobivanje pozivov in orodje, ki sproži poziv. Ne kliče
`initialize()` in ne oglašuje Roots, Sampling ali Logging.

Odjemalec izpiše `Protocol: 2026-07-28 complete`, seznam orodij, vir
in rezultate orodij za kratek povzetek in opazovanje. Testni ukaz prikaže
povzetek/uspešnih `mcp` uvoz spodleti, aktivirajte okolje iz
nastavitve [modula](../README.md#run-and-validate) in znova zaženite ukaze.

## Odkrivanje in metapodatki zahteve

`server/discover` oglašuje podprte različice, zmožnosti in identiteto
strežnika. Vsaka zahteva neodvisno vsebuje različico in zmožnosti
odjemalca v `_meta`; priporočljivo je navesti identiteto odjemalca. SDK
samodejno doda ta polja. Odkrivanje ne ustvari preverjene seje ali ne podeli dovoljenja.
Metapodatkom o identiteti odjemalca ne zaupajte kot dokazu o klicatelju.

Odjemalec izrecno pokliče `client.session.send_discover("2026-07-28")`,
preveri vrnjeni `DiscoverResult`in ga uporabi. V SDK 2.3.0 lahko prisilni
sodobni način vnaprej ustvari sintetično odkrivanje; že sam klic
`session.discover()` zatem ne dokazuje, da je prišlo do poizvedbe po žici.
Uporaba dejanskega rezultata posodobi lokalne metapodatke, ne da bi ustvarila sejo
protokola.

Uspešni običajni rezultati vsebujejo `resultType: "complete"`. Odkrivanje,
seznami, branja virov in seznami predlog virov prav tako vsebujejo `ttlMs`
in `cacheScope`. Ničelni TTL pomeni, da se svežina ne upošteva pri ponovni uporabi. Zasebni predpomnjeni podatki
morajo ostati omejeni na pooblaščenega klicatelja, tudi če se URI vira ujema.
Vrnite determinističen vrstni red orodij; ni nujno, da je abecedni.

## MRTR

Orodje `prepare_brief` zahteva neobčutljivo izbiro občinstva:

1. Odjemalec pokliče orodje s temo.
2. Strežnik preveri zmožnost odjemalca za sprožanje pozivov in vrne
   `InputRequiredResult` s `elicitation/create` zahtevo in shemo objekta.
3. Odjemalec pridobi občinstvo in znova pokliče isto orodje z
   `inputResponses`, pri čemer uporabi nov ID zahteve JSON-RPC.
4. Strežnik prebere `ctx.input_responses`, preveri odgovor in vrne
   dokončani povzetek.

Visokonivojski `Client` obravnava ponovne poskuse prek povratnega klica. Test uporablja tudi
za `client.session.call_tool(..., allow_input_required=True)` pregled
vmesnega rezultata in izrecno posredovanje odgovora. Pomožna funkcija za starejši povratni
`ctx.elicit()` kanal v SDK 2.3.0 se namenoma **ne** uporablja v sodobnem
strežniku. Pred preverjanjem odgovora se ne izvede nobeno delo s stranskimi učinki.

Neprosojni `requestState`, če je prisoten, je treba nespremenjenega vrniti. Zaščitite
stanje strežnika, ki vpliva na dostop ali poslovno logiko, tako da ga povežete z integriteto, principalom,
parametri zahteve in potekom veljavnosti. Enkratna dejanja zahtevajo tudi zaščito pred
ponovitvami na strani strežnika. Ta primer samo za branje, ki se nanaša na občinstvo, ne potrebuje
stanja za nadaljevanje in poziva ne obravnava kot preverjanje pristnosti ali odobritev dejanja.

## Napredek in preklic

`stream_observations` obdela omejeno sintetično serijo. Vsak dokončan
zapis ustvari `ctx.report_progress(...)`; rezultat se vrne šele, ko je
serija dokončana. Odjemalec posreduje povratni klic za napredek, da prejme ta
obvestila, vezana na zahtevo.

Uporabljajte čakanja, ki upoštevajo preklic, omejene serije, roke in `finally`
čiščenje. Ne prestrezajte `BaseException` in ne zadušite preklica. Preklic
zahteve MCP ne razveljavi nadaljnjega zapisa. Pred ponovnim poskusom neuspele
zahteve presodite, ali aplikacija potrebuje ključ idempotentnosti.

Dolgotrajna obvestila o spremembah spadajo v `subscriptions/listen`, neobvezni
tok po odgovoru POST, ne pa v samostojno zahtevo GET ali tok SSE za celotno sejo.
Napredek posamezne operacije ostane v toku odgovora te operacije.

## Viri, pozivi in napake

Strežnik ponuja `lesson://catalog`, predlogo
`lesson://documents/{document}`in `review_evidence`. Parameter dokumenta
je na seznamu dovoljenih, namesto da bi se obravnaval kot pot datotečnega sistema. Poziv
ustvari predlagani vhod za model; ni izvršljiva politika avtorizacije.

| Napaka | Trenutna obravnava |
| --- | --- |
| Nepodprta različica | napaka JSON-RPC `-32022`, s podprtimi različicami |
| Neujemanje/glave za usmerjanje HTTP | napaka JSON-RPC `-32020` |
| Manjkajoča zahtevana zmožnost | napaka JSON-RPC `-32021` |
| Manjkajoč vir ali neveljavni parametri | napaka JSON-RPC `-32602` |
| Neznana metoda | napaka JSON-RPC `-32601` |
| Napaka pri preverjanju orodja/napaka ponudnika | rezultat orodja z `isError: true` |

Pri Streamable HTTP koda stanja predstavlja del odgovora:

- Nepodprta metoda, kot je odstranjena `ping`, vrne HTTP `404` z
  `-32601`. To se razlikuje od samega `404` na končni točki, ki sploh ne podpira
  MCP.
- Sprejet POST z obvestilom vrne `202 Accepted` brez telesa. Julijsko jedro
  ne določa nobenega obvestila, ki bi ga moral poslati odjemalec HTTP; za preklic
  zahteve HTTP zaprite njen odgovor.
- Ko klic pred zaključkom sporoča napredek, strežnik potrdi
  `text/event-stream` odgovor. Strežniki NAJ pošljejo `X-Accel-Buffering: no` da
  posredniki ne bi medpomnili podatkov, občasni komentarji SSE pa ohranjajo povezavo aktivno. Klic, ki
  ne pošlje ničesar, vrne navaden JSON.

`test_http_request_contract_and_boundary` in
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
v [testih/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) preverita vsak primer.

Za pričakovane napake orodja sprožite `ToolError` iz SDK; ne vrnite
navidezno uspešnega niza, ki se začne z »Error«. Ne razkrivajte URL-jev ponudnika
s ključi, žetoni ali neobdelanimi vsebinami izjem.

## Beleženje in razširitve

Pri stdio zapisujte operativne dnevnike v stderr, nikoli v stdout. Za telemetrijo v produkciji raje uporabite
OpenTelemetry. Beleženje protokola je zastarelo; če
ga vzdržujete, nastavite `io.modelcontextprotocol/logLevel` na **vsakem** zahtevanem
klicu in za klice, ki tega ne vključujejo, ne pošljite protokolnega sporočila. `logging/setLevel`
in `ping` sta odstranjena.

Dolgotrajna opravila so bila izločena iz jedra v razširitev
[Tasks](https://modelcontextprotocol.io/extensions/tasks).
Podporo razširitvam izrecno dogovorite. Primerov nekdanjih eksperimentalnih funkcij
`tasks/result` ali `tasks/list` ne prenašajte v sodobno implementacijo. Ta
omejeni primer jedra ne oglašuje Tasks.

## Preizkusite

V testu preglejte neobdelani rezultat MRTR. Zavrnite poziv in potrdite, da
se ne vrne noben povzetek. Dodajte test preklica okoli operacije ponudnika, ki jo nadzorujete,
vključno s čiščenjem njenih virov, namesto da predpostavite, da preklic
razveljavi zunanje dejanje.

## Preverite in povzemite

Ali rezultat `input_required` dovoljuje stranski učinek? Ne. Zahteva
dodatne podatke; avtorizacija in morebitna zahtevana odobritev ostaneta ločeni.
Odkrivanje opisuje zmožnosti, vsaka aktualna zahteva pa vsebuje svoje
metapodatke, namesto da bi se zanašala na sejo protokola.

## Viri

- [Dnevnik sprememb revizij](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Izvorna koda Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Kaj sledi

**Prejšnje:** [prilagojen prenos](../mcp-transport/README.md) ·
**Naslednje:** [adverzarialno večagentno sklepanje](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->