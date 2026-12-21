# Poročilo o vrzeli pri prehodu v produkcijo: poročilo o izvedbi

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Datum poročila:** 2026-12-05.
**Povzetek:** »MCP za začetnike: kje se trenutni tečaj ustavi pred produkcijo«,
preverjeno `063e064` glede na stabilno revizijo 2026-07-28.
**Osnova veje:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Obseg:** angleške vire v modulih 00–12, korenske dokumente in CI. Nobena datoteka v
`translations/` ali `translated_images/` ni bila urejena.

> [!NOTE]
> To poročilo nadomešča izjave o odprtih vrzelih v
> [popisu migracije z dne 2026-07-28](mcp-2026-07-28-migration.md) tam, kjer se ti dve poročili
> ne ujemata. Ta popis ostaja nespremenjen kot datirana revizijska zgodovina.

## Kako brati rezultate

**Manjkajoči prehod za odjemalce/in strežnike je zdaj izveden.** Uskladitev načrta
5. decembra je pokazala, da je prvotni prehod preverjal samo strežnike. Nadaljnja posodobitev
doda vseh 32 zahtevanih nadaljnjih scenarijev za odjemalce in negativni odjemalec, pri čemer
so ohranjeni dokazi. Vseh 36 vrstic matrike je označenih z OK po merilih/preizkusne naprave
v nadaljevanju, ne pa kot potrdilo pripravljenosti za produkcijo. Pet kanoničnih
napak strežnika je bilo odpravljenih; **29 jih je izrecno uvrščenih med ne
implementirane v obsegu lekcije**.

- **Preizkušeno** pomeni, da preverjena preizkušnja v repozitoriju pokriva vedenje in je uspešno prestala preizkus v
  spodaj navedenem okolju.
- **Poučeno** pomeni, da lekcija razloži pravilo, vendar noben vzorec v tečaju zanj nima
  izvedljive površine. Razlog je naveden.
- **NEPREVERJENO** pomeni, da preverjanje ni bilo izvedeno, skupaj z razlogom.
- Stanje OK v matriki vrzeli pomeni, da je bilo izvedeno priporočeno dejanje iz poročila
  in da je preizkusna naprava oziroma preizkus uspešno prestal preverjanje. To ne potrjuje vsake
  implementacije v tečaju.

## Okolje

| Orodje | Uporabljena različica | Cilj repozitorija |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ni na voljo na računalniku za gradnjo; NEPREVERJENO za točno ta popravek) |
| `mcp` (SDK za Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK za .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Skladnost z nadrejenim projektom | `@modelcontextprotocol/conformance@0.2.0-alpha.12` pri `c37eec8` | Glejte [zabeleženo različico skladnosti](#open-decisions-and-defaults) |

Vsi lokalni zagoni so bili izvedeni v sistemu Windows 11. Paketi so bili pridobljeni z notranjega zrcalnega strežnika, zato pridobivanje iz
javnega npm ali PyPI ni preverjeno.

Zgornje lokalno okolje je ločeno od
[opaženih zagonov GitHub Actions](#observed-github-actions).
[Datirana oddaljena opažanja](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
so bila izvedena z istim odjemalcem Python, brez poverilnic ali klicev orodij.

## Ponovitev razdelka 10

| Ukaz | Rezultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 preizkusov uspešno, vključno z localhost/sprejemom izvora 127.0.0.1 in zavrnitvijo zunanjega izvora |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 preizkusov uspešno |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 uspešnih |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 uspešnih |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 uspešnih |

Vseh pet ukazov je bilo po spremembah oddaljenih opažanj znova izvedenih 5. decembra.
Po spremembi izvora za povratno zanko so bili znova izvedeni protokolarni preizkusi 3.17 in oba zagona
strežnika iz nadrejenega projekta: strežnik lekcije ima 29 znanih, 0 nepričakovanih in 0 zastarelih
preverjanj izhodiščnega stanja, referenčna preizkusna naprava pa uspešno prestane vseh 37 zahtevanih scenarijev
brez izhodiščnega stanja. Razširjeni migracijski preizkus je ločeno uspešno prestal **25 preizkusov,
21 podpreizkusov**; njegovih pet preizkusov opažanj uporablja samo povratno zanko ali zamrznjene okvirje.

Preizkus pripravljenosti HTTP v različici 3.18 pri prvem zagonu na novo ne poteče več. Popravek
je v [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
nobena trditev ni bila oslabljena.

### Vzorčni CI in jezikovni nabori preizkusov

Vzorčni zaganjalnik je [`samples_ci.py`](../../../.github/scripts/samples_ci.py), poganja pa ga
. Lastni enotski preizkusi so uspešni [`samples.json`](../../../.github/samples.json)z uporabo (55 uspešnih,
vključno z izbiro nespletnega migracijskega nabora, ko se spremeni oddaljeni zajem).
To so rezultati posameznih naborov, ne stopnja uspešnosti za celoten tečaj.

| Ekosistem | Rezultat | Ni bilo izvedeno, razlog |
| --- | --- | --- |
| npm (TypeScript) | Uspešno | Brez |
| pip (Python) | Uspešno | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEPREVERJENO (potrebuje gostitelja AI Toolkit). Ukaz zbirke preizkusov modula 05 je uspešen (33 uspešnih), vendar namestitev v CI ni preverjena, ker zrcalni strežnik zaostaja za `openai==3.61.0`, pripenjanjem različice iz nadrejenega projekta Dependabot |
| NuGet (.NET) | Uspešno | Brez |
| Maven (Java) | Uspešno | Brez |
| Cargo (Rust) | Uspešno | `03-llm-client` in `06-http-streaming` strežnik HTTP za `ring`/`aws-lc-sys`potrebujeta prevajalnik C; v tem računalniku ni preverjeno |
| Skladnost z nadrejenim projektom | Nadaljnji lokalni zagoni: vseh 32 zahtevanih scenarijev za odjemalce je uspešnih (402 preverjanja); uspešnih je vseh 37 zahtevanih scenarijev strežnika preizkusne naprave; oba negativna kontrolna preizkusa spodletita natančno po pričakovanjih; kanonični strežnik ima 29 znanih, 0 nepričakovanih in 0 zastarelih napak | Prejšnji zagoni GitHub Actions pri `def2bac38` so pokrivali samo strežnike in 34 kanoničnih napak; ne potrjujejo nadaljnje posodobitve |

Samostojni ukaz `pytest` v `05-AdvancedTopics` je prej za zbiranje laboratorijskih map uporabljal
rekurzivno, pri čemer so `client.py` in `server.py` imena v sporu.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) zdaj omejuje na nabor preizkusov modula
in tako ustreza ukazu CI. Laboratoriji imajo svoje
`unittest` ukaze.

### Opažanja GitHub Actions

Zagon [preizkusa skladnosti](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
se je uspešno končal **2026-12-05 ob 01:58:02 UTC** za
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Njegovi dnevniki prikazujejo:

- Kanonični strežnik: 34 znanih napak v izhodiščnem stanju, 0 nepričakovanih, 0 zastarelih.
- Strežnik preizkusne naprave: nobeno zahtevano preverjanje ni spodletelo.
- Negativna preizkusna naprava: izhodna koda 1 natanko pri treh pričakovanih preverjanjih različice.

Zagon [vzorčnega CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
za isto revizijo se je uspešno končal **2026-12-05 ob 02:08:12 UTC**:
vseh **58 opravil** je bilo uspešnih (izbira in 57 vzorčnih opravil). To vključuje
preizkuse preverjanja pristnosti TypeScript, gonilnike komunikacijskega protokola, Python/pogodbe .NET in Java/nize preizkusov Rust.
Potek dela se je izvajal na `ubuntu-24.04`; uspešno je prestalo preizkus vseh pet jezikovnih opravil lekcije 3.20, vključno z
novimi nespletnimi preizkusi oddaljenih opažanj. To so rezultati opravil v poteku dela,
ne stopnja uspešnosti posameznih preizkusov za celoten tečaj.

Ti zagoni nadomeščajo prejšnje dokaze pri `da9ffd081`, vključno s poročilovim
nekdanjim pridržkom glede čakajočega preverjanja v Linuxu. Potrjujejo samo navedeno revizijo;
niti opravilo v čakalni vrsti niti uspešen preizkus starejše revizije ne potrjuje novejše objave.

### Nadaljnje preverjanje skladnosti, 5. december

Novi prehod za [odjemalce](../.github/conformance/README.md#sdk-client-and-negative-client)
nima izhodiščnih napak. Uspešnih je vseh 32 zahtevanih scenarijev, vključno s
primeri negativnega izdajatelja, zvišanjem obsega dovoljenj, metapodatki, zrcaljenjem glav in MRTR.
Sedem dodatnih informativnih scenarijev ta gonilnik izrecno ne podpira, njihovi neuspehi v nadrejenem projektu pa so
ohranjeni ločeno.

Odjemalec z manjkajočimi metapodatki spodleti samo pri
`request-metadata:sep-2575-client-populates-meta`. Sedem preizkusov zaganjalnika pokriva
manjkajoče rezultate, nepričakovane uspehe in napačne napake. Dva preizkusa z resničnim prehodom
pokrivata popravljeni tok naročnin in metapodatke identitete. Vseh pet ukazov §10
po spremembah ohranja zabeleženo število uspešnih preizkusov.

Kanonično izhodiščno stanje se je zmanjšalo s 34 na 29 po popravku medpomnjenih odgovorov poslušalnika,
dodajanju metapodatkov različice replike in dovoljevanju izvorov samo za povratno zanko
v jezikovnih prenosih HTTP 3.17.
Vsak preostali vnos je označen z `not implemented in lesson scope`;
vzorec z dvema orodjema teh zmožnosti preizkusne naprave iz nadrejenega projekta ne izpostavlja.
Ločeno referenčna preizkusna naprava brez izhodiščnega stanja uspešno prestane vseh 37 zahtevanih strežniških scenarijev.
Rezultat preizkusne naprave ne potrjuje vzorca v lekciji.

Pripeti `json-schema-ref-no-deref` odjemalčev navidezni objekt zahteva izrecno
izbrani starejši življenjski cikel. Uspešen preizkus potrjuje varno `$ref` obravnavo, ne pa podpore žičnemu protokolu iz julija
. Gonilnik to izjemo beleži skupaj z drugimi dokazi o žičnem protokolu.

## Posodobljena matrika vrzeli

Vsaka vrstica ohranja besedilo poročila za posamezno področje. Številke vrstic v poročilu se nanašajo
na preverjeno objavo.

| Področje specifikacije | Prej | Zdaj | Dokazi | Preostala ovira ali omejitev |
| --- | --- | --- | --- | --- |
| Sodobna ovojnica zahteve in napake različic | OK | OK | Označena ovojnica v [prvem strežniškem](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) preverjanju `-32022` z `supported`/`requested` | Brez |
| Ali mora odjemalec najprej odkriti strežnik? | NAPAČNO | OK | [Pregledovalnik](../03-GettingStarted/13-mcp-inspector/README.md) zdaj pravi »ta odjemalec najprej izvede odkrivanje« in prikazuje dve veljavni prvi zahtevi; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) pošlje `tools/list` kot prvo sodobno zahtevo v petih jezikih | Brez |
| Polja identitete in preverjanje pristnosti | NESKLADNO | OK | [Varnost](../02-Security/README.md) in [Osnovni pojmi](../01-CoreConcepts/README.md) se strinjajo: identiteta je SHOULD in konvencija vzorčne implementacije. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Brez |
| Združljivost stdio in nadomestna možnost | POVRŠNO | OK | Zamrznjeni vrstniki v [lekciji 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 preizkusov, vključno z zaščitami oddaljenih opažanj) ter prenosi TypeScript, C#, Rust in Java. Napake dovoljenj so ločene od nadomestne možnosti | Oddaljena opažanja ne potrjujejo gostovane podpore za julijsko različico |
| Brez sej; ročice dodeli strežnik | OK | OK | Besedilo »zahtevek za pridobitev« v [3.17](../03-GettingStarted/17-stateless-core/README.md); ročica klicatelja A je zavrnjena klicatelju B v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Brez |
| Zahtevane glave HTTP in zastareli GET | OK | OK | Negativni primeri glav, ponovno uporabljeni v [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), vključno z `test_tools_list_without_mcp_name_passes` | Brez |
| Zrcaljenje parametrov po meri in pravilnik prehoda | POVRŠNO | OK | [Laboratorij prehoda](../05-AdvancedTopics/mcp-gateway-policy/README.md): označeno in ne skrivno `region`, veljavno/neveljavne opombe, neujemanje telesa; Python (44 preizkusov) in [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Izbirni pravilnik APIM ni uporabljen na prehodu v živo (NEPREVERJENO; plačljivih virov ni) |
| Izgubljeni odgovor SSE, ponovni poskusi | POVRŠNO | OK | Preizkusi izgubljenih odgovorov prehoda (nov ID zahteve ne ponovi zapisa); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [sledi v realnem času](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Sledi v realnem času uporabljajo transportne mehanizme v pomnilniku |
| Naročnine in obvestila o zahtevah | POVRŠNO | OK | [Lekcija 3.19](../03-GettingStarted/19-subscriptions/README.md): potrditev, filter, ID naročnine, prekinitev in vnovično poslušanje, `test_graceful_close_then_relisten_and_refetch`; [zapisovalnik komunikacijskega protokola](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | samo Python |
| Polja predpomnilnika in stabilno zaporedje orodij | OK | OK | preverjanja 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Brez |
| Zasebni predpomnilnik, ostranjevanje, ekonomika predpomnilnika pozivov | POVRŠNO | OK | [Laboratorij predpomnjenja](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: hladno/toplo/štetja poteklih zapisov, različni kazalci, zamenjava klicatelja, eno `listChanged` razveljavljanje, MRTR nikoli ni v predpomnilniku, stabilnost predpone poziva se meri ločeno); [prenos TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilnost predpone poziva se meri v bajtih, ne kot zadetki predpomnilnika ponudnika |
| Napake virov in rezervirane napake | V redu | V redu | Hitri pregled napak v [vodniku z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) zajema `-32021`, stari strežnik `-32002` in rezervirani obseg | Brez |
| Odstranjene metode in zastarelo beleženje | V redu | V redu | Opomba o ravneh beleženja na referenčni kartici; `ping` in `logging/setLevel` vrne `404` z `-32601` v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Brez |
| Širjenje sledi na skoku MCP | POVRŠNO | V redu | W3C `traceparent`/`tracestate`/`baggage` trditve v preizkusih prehoda; korelirane sledi v dveh procesih v [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Zaledni sistem za izvoz ni zagnan |
| MRTR in `resultType` | V redu | V redu | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) zavrne neznano vrednost in omeji pomen »odsotnost pomeni popolno« na starejše vrstnike | Brez |
| Priklic v načinu URL | POVRŠNO | V redu | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): natančen cilj, soglasje, brez vnaprejšnjega pridobivanja, brez skrivnosti v okvirih, ponovni poskus za rezultat, brez `elicitation/complete`; enakovrednost v Javi [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Brskalnik se ne zažene; cilj je zanka nazaj |
| Korenine/Vzorčenje kot koncepta združljivosti | V redu | V redu | [3.14](../03-GettingStarted/14-sampling/README.md) ohrani svoj URL in preusmeritev; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) najprej poda izrecne argumente; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) je »Neposredno pokličite model« | Brez |
| Splošno pogajanje o razširitvah | POVRŠNO | V redu | Ista zahteva z razširitvijo in brez nje v [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) in [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); nadomestni odziv EMA ob nepodpori | Brez |
| Pravilnik o izdaji razširitev | ZASTARELO | V redu | Eksperimentalno, Beta in Stabilno ter podpora paketa, žične povezave in gostitelja v [vodniku z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Brez |
| Asinhrona opravila | POVRŠNO | V redu | [Praktična vaja Tasks](../05-AdvancedTopics/mcp-tasks/README.md): privolitev, takojšnja izvedba ali opravilo, ponovni zagon, poizvedovanje z naključnim odmikom, `tasks/update`, končni rezultat, namen preklica, napačni klicatelj; Python (21 preizkusov) in C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | specifikacija Tasks, pripeta pri `ext-tasks@cc9aaac`; brez praktične vaje Tasks za TypeScript ali Rust |
| Aplikacije MCP | V redu | V redu | Primerjava gostitelja brez uporabniškega vmesnika v [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Brez |
| Upravljano preverjanje pristnosti za podjetja in razširitev M2M | MANJKA | V redu | [Izbirna podjetniška vaja](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sedem prepisov HTTP, Python (33 preizkusov) in TypeScript (13); tri ločene ciljne skupine, zavrnitev napačne ciljne skupine in nadomestni odziv ob nepodpori | Samo lokalni izdajatelji: pravi Entra in Okta, trditve SAML ter `server/discover` vaje niso PREVERJENE |
| Veščine, kartice strežnika, dogodki | MANJKA | V redu | [Stran s primerjavo](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) z razvojno stopnjo in datumom; ena omejena izbirna vaja v [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 preizkusih); preverjanja kartic in veščin v [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Veščine se preizkušajo samo na strani gostitelja |
| OAuth, metapodatki virov, CIMD/DCR | V redu | V redu | Vrstni red registracije je naveden v [Varnost](../02-Security/README.md); preizkus nadomestnega postopka DCR je ohranjen | Brez |
| Preverjanja zmede RFC 9207 | V redu | V redu | Lekcija povezuje `flow.test.ts` primer in navede tri izdajatelje | Brez |
| Obsegi in dodatno preverjanje pristnosti | POVRŠNO | V redu | Združitev obsegov, omejeni ponovni poskusi, zavrnitev ohrani obstoječi dostop: preizkusi dodatnega preverjanja pristnosti na prehodu | Brez poteka brskalnika PKCE (NEPREVERJENO) |
| Žetoni za osvežitev in odkrivanje izdajatelja na podlagi poti | POVRŠNO | V redu | Vrstni red odkrivanja izdajatelja na podlagi poti in zavrnjen žeton za osvežitev v podjetniških preizkusih; nič od tega ne razširi dostopa | Brez |
| Posredovanje žetonov, posrednik, SSRF, kraja ročaja | V redu | V redu | »Ugrabitev ročaja stanja« za sodobne končne točke v [Varnost](../02-Security/README.md) | Brez |
| Zastrupljanje orodij, vbrizgani izhod orodja, dobavna veriga | POVRŠNO | V redu | Prehod brez povezave v [razlikovanje med odkrivanjem in zaupanjem](../06-CommunityContributions/discover-vs-trust/README.md): spremenjen opis zahteva novo odobritev, izhod ostane podatek; preverjanja zasnove orodij | Brez |
| Register/odkrivanje/objavljanje | POVRŠNO | V redu | Lokalno `server.json` preverjeno glede na pripeto shemo; identiteta paketa in imenski prostor sta usklajena; brez javne oddaje | Brez |
| Inspector, pogodbe in regresijski preizkusi | POVRŠNO | V redu | [`conformance.yml`](../../../.github/workflows/conformance.yml) zdaj vključuje 32 zahtevanih scenarijev odjemalca SDK in 37 zahtevanih scenarijev strežnika za preizkuse, ohranjene žične zapise ter negativne kontrolnike z natančnimi napakami za obe vlogi; [rezultati nadaljnjih ukrepov](#conformance-follow-up-december-5) | Kanonični strežnik ohranja 29 preverjanj z oznako `not implemented in lesson scope`; čist rezultat vaje ne potrjuje njegove ustreznosti. Ena nadaljnja odjemalska imitacija je izrecno podedovana; ta gonilnik ne podpira sedmih informativnih scenarijev. Inspector 2.17.0 ostaja NEPREVERJEN |
| Horizontalno skaliranje, brezstrežniška arhitektura in stroški/zakasnitev | POVRŠNO | V redu | [Vaja z dvema replikama](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ločeni procesi, skupna shramba, zamenjana replika, zakasnitev in korelirane sledi (7 preizkusov) | Uvedba ACA je izbirna vaja in ni bila izvedena (NEPREVERJENO; plačljivo) |
| Zasnova orodij in strukturirani rezultati | POVRŠNO | V redu | [Zasnova orodij](../08-BestPractices/tool-design/README.md) (37 preizkusov): izhodi kot polja in skalarji, napaka sheme, omejeno sestavljanje, samo lokalno `$ref` | Pri izbiri orodja modela se uporablja deterministični nadomestek, ne delujoči model |
| Prazen kazalec straničenja | V redu | V redu | Prazni in izpuščeni kazalci so preizkušeni ločeno v [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Brez |
| Selitev med jeziki | NESKLADNO | V redu | En [skupni žični prepis](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kartice](../../../03-GettingStarted/20-migrate-legacy-peer/cards) za vsak jezik; [matrika zmožnosti](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) z [zajetimi posnetki Learn z datumi](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) in pričakovano nepodprto sodobno sondo | Go in Ruby sta samo referenčna zapiska; gostujoče revizije Foundry ostajajo NEPREVERJENE |
| Navodila za sodelavce in ažurnost dokazov | ZASTARELO | V redu | [AGENTS.md](../AGENTS.md) uporablja 00–12, vrstico C# 2.4.1 in izrecno pravilo o nadomeščanju | Brez |

## Pokritost normativnega kontrolnega seznama

| Postavka kontrolnega seznama | Lekcija | Preizkus | Rezultat |
| --- | --- | --- | --- |
| M1 Ni sej; ročaji niso pooblastilo | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Varnost](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (klicatelj B nima dovoljenja za ročaj klicatelja A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Preizkušeno |
| M2 Brez inicializacije; za vsako zahtevo `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [prvi strežnik](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Preizkušeno |
| M3 `server/discover`; pravila za sonde stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) in vrata | Preizkušeno |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Preizkušeno (Python) |
| M5 Brez `ping`/`logging/setLevel`; za vsako zahtevo `logLevel` | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Preizkušeno |
| M6 Privolitev za Tasks; pridobi/posodobi/prekliči | [Praktična vaja Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Preizkušeno |
| M7 MRTR `input_required`, nov ID, neprosojno vezano stanje | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Preizkušeno |
| M8 `resultType`; neznano zavrnjeno; odsotnost velja samo za starejše vrstnike | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Preizkušeno |
| M9 Brez nadaljevanja SSE; nov ID; varnost ponovnega predvajanja na ravni aplikacije | [Praktična vaja prehoda](../05-AdvancedTopics/mcp-gateway-policy/README.md), [stranski procesi](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Preizkušeno |
| m1 Pogajanje o razširitvah | [Praktična vaja Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [izbirna Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Preizkušeno |
| m2 Ključi sledi W3C v `_meta` | [Praktična vaja prehoda](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dveh replikah](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Preizkušeno |
| m3 Deterministični `tools/list` vrstni red | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Preizkušeno |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ne poverilnice | [Praktična vaja prehoda](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Preizkušeno |
| m5 `ttlMs`/`cacheScope`; zasebni predpomnilniki; TTL ni poizvedovanje | [Praktična vaja predpomnjenja](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Preizkušeno |
| m6 Manjkajoči vir `-32602`; sprejmi starega `-32002` | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` preizkušeno; sprejemanje `-32002` je obravnavano (ni vaje strežnika virov za stare različice) |
| m7 RFC 9207 `iss` | [Varnost](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; podjetniški preizkusi | Preizkušeno |
| m8 DCR `application_type` | [Varnost](../02-Security/README.md), [podjetniški prepis 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` preizkus DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Preizkušeno |
| m9 Poverilnice, indeksirane po izdajatelju | [Varnost](../02-Security/README.md) | `flow.test.ts`; podjetniški preizkusi za Python in TypeScript | Preizkušeno |
| m10 JSON Schema 2020-12; poljubna vrednost JSON; brez omrežja `$ref`; omejeno sestavljanje | [Zasnova orodij](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testi izhodne sheme 3.20 | Preizkušeno |
| m11 Ne `elicitation/complete`; način URL za občutljive vnose | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Preizkušeno |
| m12 Dodeljevanje napak | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` prehodnik, `-32021` opravila, `-32022` 3.17 | Preizkušeno; uči se »nikoli ne oddaj `-32002` ali `-32042`« |
| D1 Korenine, vzorčenje, beleženje protokola | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Preizkušene zamenjave: izrecna zavrnitev ročaja v `test_advanced.py`; za vsako zahtevo `logLevel` v [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Zamenjave preizkušene; uči se datum upravičenosti 2027-07-28, ne pa obljube o odstranitvi |
| D2 Stari HTTP+SSE | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Stari goli `404` v `05-AdvancedTopics/tests/conftest.py` | Preizkušeno |
| D3 Vzorčenje `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Brez | Uči se: trenutno noben vzorec ne pošilja vzorčenja |
| D4 Združljivost DCR samo za nazaj | [Varnost](../02-Security/README.md) | Preizkus nadomestne možnosti DCR ohranjen | Preizkušeno |
| PR 2710 številčne omejitve | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Brez | Uči se: popravek generatorja sheme brez vpliva na izvajanje |
| SEP-2596 življenjski cikel, SEP-1850 proces | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Brez | Uči se kot proces, ne kot RPC-je |
| Žetoni za osvežitev SEP-2207 | [Izbirna možnost za podjetja](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Preizkus žetona za osvežitev zavrnjen | Preizkušeno |
| Kopičenje obsegov SEP-2350 | [Delavnica o prehodniku](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Preizkusi ponovnega preverjanja | Preizkušeno |
| Vrstni red metapodatkov AS SEP-2351 | [Izbirna možnost za podjetja](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Preizkus izdajatelja s potjo | Preizkušeno |
| PR 2463 seznam = pooblaščeni nabor, lahko je prazen | [vodnik z dne 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [delavnica o predpomnjenju](../04-PracticalImplementation/caching/README.md) | Preklop klicatelja v `test_caching.py` | Uči se; preizkušeni so seznami za posamezne klicatelje, ne pa prazen pooblaščeni seznam |
| Paginacija: prazen kazalec, en obseg, nihanje/čakanje s podaljševanjem | [Paginacija](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Preizkušeno |
| Preklic in uokvirjanje HTTP | [Funkcije protokola](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` prazno) | Preizkušeno |
| Ohranjanje povezave SSE, `X-Accel-Buffering: no` | [Funkcije protokola](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Preizkušeno |
| življenjska doba stdio, zaustavitev, enoličnost ID-jev zahtev | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [v realnem času](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | preizkusi zaprtja stdin; preizkus ID-ja zahteve v [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Preizkušeno |
| V obrazcih ni skrivnosti; koreni ne uveljavljajo pravil; dokončanja so omejena na 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Preizkusi skrivnosti v okvirju v `test_url_mode.py` | Obrazci preizkušeni; omejitev 100 se poučuje (noben vzorec v tečaju ne izvaja dokončanja) |
| SEP-2484 je pogoj za SEP | [README za skladnost](../.github/conformance/README.md) | Brez | Poučeno |
| Razširitev: Apps (Stabilno) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Obstoječi gostiteljski projekt Apps | Poučeno s primerjavo gostitelja brez uporabniškega vmesnika |
| Razširitev: EMA, poverilnice odjemalca (Stabilno) | [Izbirna možnost za podjetja](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Preizkušeno (lokalni izdajatelji) |
| Razširitev: Tasks (Beta) | [Delavnica Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` je ID opravila; preklic ne pomeni dokončanja | Preizkušeno |
| Razširitev: Skills, Server Cards, Events (Beta) | [Stran s primerjavo](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Preizkušeno (izbirna možnost) |
| Razširitev: Experimental | [Stran s primerjavo](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Brez | Poučeno: pripnite revizije, samo izbirne možnosti |

## Povzetek sprememb

| Kratek razdelek | Element | Kaj se je spremenilo | Datoteke | Preizkusi | Rezultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Vrzel 1: zasebno predpomnjenje | Odjemalec predpomnilnika z dvema glavnima subjektoma; ena `listChanged` razveljavitev; MRTR ni nikoli predpomnjen | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Uspešno |
| §1, §6.2 | Vrzel 2: poslušanje in obnovitev | Lekcija 3.19 z dvema zajetima tokovoma, ponovnim poslušanjem in ključem operacije | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Uspešno |
| §1, §6.3 | Vrzel 3: trajna opravila Tasks | Delavnica Tasks v Pythonu in C# (Paket Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Uspešno |
| §1, §6.5 | Vrzel 4: prehodnik | `x-mcp-header` zrcaljenje, preverjeni pravilniki, ponovno preverjanje in sled W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Uspešno |
| §1, §6.7 | Vrzel 5: migracijska vrata | Lekcija 3.20 z zamrznjenimi vrstniki v petih jezikih | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Uspešno |
| §2 | Kartice za migracijo SDK | Kartice za TypeScript, Python, C#, Rust in Java; Go/referenčna opomba za Ruby; opombe o ravneh in orodjih | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Zbirke preizkusov lekcije 3.20 | Uspešno |
| §2, §4 | C# 2.4.1 | Po regresijskih preizkusih so bile različice premaknjene z 2.4.0; dodan je bil paket Tasks | `.csproj` datoteke v modulih 03–05 | Zbirke preizkusov NuGet | Uspešno |
| §3 | Vrstice matrike vrzeli | Vseh 36 vrstic je zdaj označenih z OK, z opombami o preostalih vrzelih | Glejte [matriko vrzeli](#updated-gap-matrix) | Kot je navedeno | Uspešno |
| §4 | Preverjanje pripravljenosti 3.18 | Preverjanje čaka na dejanski odgovor; nobena trditev ni bila omiljena | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | zagon §10 | Uspešno |
| §4 | Enakovrednost Jave in Rusta | Java 3.17 samo za jedro/priprave za 3.18 in prenos starega vrstnika Java 3.20; Rust 3.17 z izbiro Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Zbirke preizkusov Maven in Cargo | Uspešno |
| §4 | Opozorila glede gostovanja | Strani Foundry navajajo, da revizija gostovane končne točke ni potrjena | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Brez (besedilo) | Dokončano |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Opuščene stare navigacijske oznake, URL-ji ohranjeni; stavki o življenjskem ciklu preoblikovani | README-ji lekcij | Brez (besedilo) | Dokončano |
| §5 | Dogajanje v realnem času in stranski procesi | »Vprašaj znova pozneje«, »povej mi, ko se spremeni«, »povej mi, kako poteka« drug ob drugem, po ena sled napake | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Uspešno |
| §6.4 | Soglasje za način URL | Način obrazca v primerjavi z načinom URL, natančen cilj, soglasje, brez vnaprejšnjega pridobivanja, ponovni poskus za izid | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Uspešno |
| §6.6 | Discover ne pomeni zaupanja | Register, Server Cards, `server/discover` in `tools/list` so primerjani; lokalni `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Uspešno |
| §6.8 | Izbirna možnost za podjetja | Delegiranje uporabnika, M2M, EMA ID-JAG, tri ciljne skupine, nadomestna možnost | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Uspešno |
| §6.9 | Dve repliki | Ločeni procesi, skupna shramba, reciklirana replika, zakasnitev in sledi | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Uspešno; ACA NI PREVERJEN |
| §3 | Zasnova orodij | Strukturirani rezultati in varnost sheme | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Uspešno |
| §3 | Razširitve beta | Primerjava z oznakami stopenj in ena izbirna možnost Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Uspešno |
| §3, §7 | Vrata skladnosti | Pripete zbirke preizkusov odjemalca in strežnika; negativni kontrolni primeri; pretakanje/identiteta/popravljanje izvora v kanoničnem strežniku | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [prehodnik](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scenarijev odjemalca, 37 scenarijev strežnika za priprave, oba negativna kontrolna primera in regresijski preizkusi prehodnika | Priprave prestanejo brez težav; vzorec lekcije ohranja 29 izrecno omejenih osnovnih preverjanj |
| §7 Pozneje | Datirana oddaljena opažanja | Zabeležena zavrnjena julijska poizvedba za odkrivanje in neodvisno izbrana stara povezava, ki je izpogajala 2025-06-18; brez poverilnic ali klicev orodij | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Pet `RemoteObservationTests` v zbirki 25 migracijskih preizkusov; samo lokalni vrstniki in ohranjeni okvirji | Uspešno; brez trditve o podpori oddaljenega julijskega okolja |
| §8 | Pokritost | Vsak element kontrolnega seznama je preslikan | Glejte [pokritost](#coverage-of-the-normative-checklist) | Kot je navedeno | Dokončano |
| §0.7 | Navodila za prispevke | Obseg 00–12, datirana tabela SDK, pravilo nadomeščanja | [AGENTS.md](../AGENTS.md), [dnevnik sprememb](../changelog.md) | Brez (besedilo) | Dokončano |
| §10 | Popravek zbirke | Golo `pytest` v modulu 05 zažene samo zbirko preizkusov modula | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 uspešnih | Uspešno |

## Opredelitve dokončanega za časovni načrt

| Faza | Opredelitev dokončanega | Stanje |
| --- | --- | --- |
| Zdaj | Na poti za udeležence ni univerzalne trditve o rokovanju ali prvem klicu | Izpolnjeno: lekciji Inspector in odjemalca sta preoblikovani; skupni prepis pošlje `tools/list` prvi |
| Zdaj | Preizkus predpomnilnika spodleti, če ključi prehajajo med glavnimi subjekti | Izpolnjeno: `test_caching.py` preizkusi particioniranja in preklopa klicatelja |
| Zdaj | CI navede točno različico v nadrejenem viru, revizijo in scenarij; negativna priprava povzroči neuspeh opravila | Izpolnjeno: `conformance.yml` pripne različico, revizijo in nabor zahtev; `broken_server.py` spodleti `sep-2575`. [dokazi GitHub Actions](#observed-github-actions) pri navedeni reviziji |
| Zdaj | ovrednoten popravek .NET | Doseženo: pregledana različica 2.4.1 in posodobljene zaklenjene različice |
| Naslednje | Zajeta dva ločena toka | Doseženo: snemalnik žičnega protokola 3.19 |
| Naslednje | Opravilo preživi ponovni zagon odjemalca; Tasks se ne uporabljajo brez izrecne privolitve | Doseženo: `test_tasks.py` |
| Naslednje | Glava/skladnost telesa in identiteta preverjeni | Doseženo: preizkusi prehoda |
| Naslednje | Noben preizkus ne potrebuje produkcijskih poverilnic | Doseženo: samo lokalni izdajatelji, lokalni vrstniki in zamrznjeni podatki |
| Pozneje | Matrika zmogljivosti z dokazili ali razlogom NEPREVERJENO za vsako celico | Doseženo: [matrika zmogljivosti](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Pozneje | Časovno označena oddaljena opažanja | Doseženo za javno končno točko Learn: [okvirji z UTC-časovnim žigom in ponovitev](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ločijo pričakovani nepodprti julijski preizkus od kataloga z dne 2025-06-18. Foundry in interaktivni gostitelji ostajajo NEPREVERJENI |
| Pozneje | Po objavi znova preverite razširitve Beta in cilj za marec 2027 | Odloženo, dokler ne bo na voljo označena stabilna revizija, kot zahteva povzetek |

### Usklajena merila za sprejem izvedbe

Vrata za strežniški preizkusni zagon faze Zdaj niso bila celotno priporočilo iz §3. Nadaljnje delo
doda odjemalca SDK, ki upošteva scenarije, vseh 32 zahtevanih odjemalskih
scenarijev, ločeno opravilo CI za odjemalca in ohranjene rezultate. Omejitve
[skladnosti](../.github/conformance/README.md#read-the-results-with-care)
še vedno ločujejo pokritost s celotnim naborom primerov od kanoničnega strežnika zbirke preizkusov ter
nepodprte informativne scenarije od zahtevanih neuspehov.

Predhodno odprte postavke izvedbe so bile usklajene z njihovimi objavami sprememb
in dokazi o izvajanju. Sledenje prevodom je na uporabnikovo zahtevo izključeno,
ker se prevodi ustvarjajo samodejno.

## Odprte odločitve in privzete nastavitve

Vzdrževalci naj potrdijo te privzete nastavitve.

1. **Zahtevana vrata za interoperabilnost:** Python in TypeScript. Kanonični
   cilj skladnosti je strežnik Python iz lekcije 3.17.
2. **Zagotovljene razširitve:** Aplikacije (stabilne) in Tasks (beta). Vse drugo je
   izbirno.
3. **Plačljiva uvedba v oblak:** izbirna možnost, ne ocenjevani učni izid.
4. **Brez jamstev za vsako celico:** Omejitve razširitev Java, dve opombi glede gostovanih okolij
   in manjkajoči modul Go so navedeni v matriki zmogljivosti.
5. **Zaklenjena različica skladnosti:** v povzetku je bila navedena različica v0.1.16, ki je starejša od julijskega
   nabora zahtev. Vrata uporabljajo različico `0.2.0-alpha.12` pri `c37eec8` z
   `--requirements 2026-07-28`. Zamenjajte jo s prvo stabilno izdajo, ki
   vsebuje julijski nabor.

### Opombe za vzdrževalce

- TypeScript, C# in Rust `Auto` preideta na `initialize` po stdio
  `-32010`. Laboratorijske vaje preprečujejo ta prehod na slabšo možnost; to varovalo je vaja, ne
  pravilo specifikacije. Za zdaj še ni bila prijavljena nobena težava v izvornem projektu.
- Notranji posredniški strežnik npm se pojavlja v URL-jih nekaterih datotek `resolved` lockfiles.
- Primeri Aspire in Foundry še vedno posredno vključujejo starejše pakete MCP.
- `openai==3.61.0` (zaklepanje različice iz nadrejenega Dependabota) ni bilo na voljo v zrcalnem strežniku
  računalnika za gradnjo; namestitve CI modula 05 lokalno ni bilo mogoče ponoviti.
- markdownlint (privzeta pravila) ne pokažejo nobenih novih zadetkov pravil v primerjavi z osnovno
  objavo sprememb, razen dolžine vrstic (MD013, ki je že del osnovne nastavitve,) in enega MD034 v
  `08-BestPractices/tool-design/README.md`. Ta samostojni e-poštni naslov je tam namenoma:
  `test_lesson_readme_lists_every_fixture_request` preverja, ali README
  vsebuje vsako zahtevo za primer dobesedno.

## NEPREVERJENE postavke

| Postavka | Razlog |
| --- | --- |
| Lokalni zagoni sistema Windows s Pythonom 3.13.17 | Lokalno je bila na voljo samo različica 3.13.14; opaženi potek dela Linux je nastavljen za različico 3.13.17 |
| Javni prenosi iz npm in PyPI | Prenosi so uporabili notranji zrcalni strežnik |
| Informativni scenariji vrat odjemalca | Sedem neizvedenih razširitvenih primerov/po izdaji je ohranjenih kot nepodprtih in se ne ocenjujejo za julij. Zahtevani scenariji se izvajajo |
| Inspector 2.17.0 | Zahteva interaktivno sejo brskalnika |
| Pravilnik APIM | Ni uporabljen; potreboval bi plačljiv prehod |
| Uvedba ACA z dvema replikama | Izbirna plačljiva možnost |
| Pravi Entra ali Okta, SAML, tok brskalnika PKCE | Po zasnovi samo lokalni izdajatelji |
| Lokalni primeri Rust v sistemu Windows, ki potrebujejo prevajalnik C | Na lokalnem računalniku ni prevajalnika; njihova vzorčna opravila CI so bila uspešna v sistemu Linux pri navedeni reviziji |
| Integracija gostitelja AI Toolkit v modulu 10 | Njegovo vzorčno opravilo CI brez povezave je bilo uspešno; to ne preizkusi dejanskega gostitelja AI Toolkit |
| Gostovane revizije Foundry in interoperabilnost z interaktivnim gostiteljem | Časovno označeno oddaljeno opažanje zajema samo javno končno točko Learn in odjemalca SDK Python; ni bil uporabljen noben končni naslov najemnika, prava poverilnica, Inspector ali VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` od pravega vrstnika | Zbirka preizkusov neposredno uporablja SDK; noben zamrznjeni vrstnik ne pošilja teh napak, zato jih pokriva nadomestni transport |
| Specifikacija Tasks poleg `ext-tasks@cc9aaac` | razširitev Beta se lahko spremeni |
| Tasks za TypeScript ali Rust; Rust 3.18; naročnine, ki niso Python | Zunaj zahtevanih jezikov iz povzetka |

## Nadaljnje delo na prevodih

Na uporabnikovo zahtevo izključeno: prevodi se ustvarjajo samodejno.
Datoteke s prevodi ali konfiguracija prevodov niso bile spremenjene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->