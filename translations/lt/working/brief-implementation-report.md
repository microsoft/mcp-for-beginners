# Atotrūkio tarp mokymo ir produkcinės aplinkos ataskaita

Šioje pamokoje siekiama atitikti [MCP specifikaciją 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ataskaitos data:** 2026-12-05.
**Santrauka:** „MCP pradedantiesiems: kur dabartiniam kursui trūksta iki produkcinės aplinkos“,
patikrinta `063e064` pagal stabilią 2026-07-28 redakciją.
**Šakos bazė:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Aprėptis:** Modulių 00–12 angliški šaltiniai, pagrindiniai dokumentai ir CI. Neredaguotas nė vienas failas aplanke
`translations/` arba `translated_images/` .

> [!NOTE]
> Ši ataskaita pakeičia atvirų spragų teiginius, pateiktus
> [2026-07-28 migracijos inventoriuje](mcp-2026-07-28-migration.md) tais atvejais, kai šie du dokumentai
> nesutampa. Inventorius nekeičiamas ir paliekamas kaip datuota audito istorija.

## Kaip skaityti rezultatus

**Trūkstami kliento/ir serverio patikros vartai jau įgyvendinti.** Plano suderinimas
gruodžio 5 d. parodė, kad pradiniai patikros vartai tikrino tik serverius. Vėlesnis papildymas
įtraukia visus 32 privalomus pirminės sistemos kliento scenarijus ir vieną neigiamą kliento scenarijų, kartu išsaugant
įrodymus. Visos 36 matricos eilutės pažymėtos „OK“ pagal toliau nurodytus mokomuosius/fikstūros
kriterijus, tačiau tai nėra produkcinės parengties sertifikavimas. Ištaisytos penkios kanoninės
serverio klaidos; **29 likusios aiškiai nurodytos kaip
neįgyvendintos pamokos aprėptyje**.

- **Patikrinta** reiškia, kad į repozitoriją įtrauktas testas apima šį veikimą ir buvo sėkmingas toliau nurodytoje
  aplinkoje.
- **Mokoma** reiškia, kad pamokoje taisyklė paaiškinama, tačiau kurso pavyzdžiuose nėra jai
  vykdomojo paviršiaus. Priežastis nurodyta.
- **NEPATIKRINTA** reiškia, kad patikra nebuvo vykdoma, nurodant priežastį.
- Spraga matricoje pažymėta „OK“ reiškia, kad atliktas santraukoje rekomenduotas veiksmas, o jo fikstūra arba testas buvo sėkmingas. Tai nepatvirtina kiekvieno
  kurso įgyvendinimo.
  aplinkoje.

## Aplinka

| Įrankis | Naudota versija | Repozitorijos tikslinė versija |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (komponavimo įrenginyje nepasiekiama; tiksli pataisa NEPATIKRINTA) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Pirminės sistemos atitiktis | `@modelcontextprotocol/conformance@0.2.0-alpha.12` versija `c37eec8` | Žr. [atitikties versijos prisegimą](#open-decisions-and-defaults) |

Visi vietiniai paleidimai atlikti „Windows 11“ aplinkoje. Paketai buvo atkuriami naudojant vidinį veidrodį, todėl
viešos npm arba PyPI saugyklos atkūrimas NEPATIKRINTAS.

Pirmiau aprašyta vietinė aplinka skiriasi nuo
[stebėtų „GitHub Actions“ paleidimų](#observed-github-actions). Nuotoliniai
[datuoti stebėjimai](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
naudojo tą patį Python klientą, be kredencialų ar įrankių iškvietimų.

## 10 skyriaus atkūrimas

| Komanda | Rezultatas |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testai sėkmingi, įskaitant localhost/127.0.0.1 Origin priėmimą ir išorinio Origin atmetimą |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testai sėkmingi |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 sėkmingi |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 sėkmingų |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 sėkmingi |

Visos penkios komandos pakartotinai paleistos gruodžio 5 d., atlikus nuotolinio stebėjimo pakeitimus.
Pakeitus loopback Origin, pakartotinai paleisti 3.17 protokolo testai ir abu pirminės sistemos
serverių paleidimai: pamokos serveris turi 29 žinomas, 0 netikėtų ir 0 pasenusių
bazinių patikrų, o atskaitinė fikstūra sėkmingai įvykdo visus 37 privalomus scenarijus
be bazinių patikrų. Išplėstinis migracijos testų rinkinys taip pat sėkmingai įvykdė **25 testus,
21 potestį**; ; penkiuose stebėjimo testuose naudojami tik loopback arba užfiksuoti kadrai.

3.18 HTTP parengties patikra per pirmą šaltą paleidimą nebepasibaigia dėl skirtojo laiko. Pataisa yra
faile [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ir nė vienas teiginys nebuvo susilpnintas.

### Pavyzdinė CI ir kalbų testų seka

Pavyzdžių vykdyklė yra [`samples_ci.py`](../../../.github/scripts/samples_ci.py), valdoma
pagal [`samples.json`](../../../.github/samples.json). Jos vienetiniai testai sėkmingi (55 sėkmingi,
įskaitant neprisijungus vykdomo migracijos testų rinkinio parinkimą, kai pasikeičia nuotolinė fiksacija).
Tai atskirų testų rinkinių rezultatai, o ne viso kurso sėkmės rodiklis.

| Ekosistema | Rezultatas | Nevykdyta ir kodėl |
| --- | --- | --- |
| npm (TypeScript) | Sėkmingai | Nėra |
| pip (Python) | Sėkmingai | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEPATIKRINTA (reikalinga AI Toolkit priegloba). 05 modulio testų rinkinio komanda sėkminga (33 sėkmingi), bet jo CI diegimas NEPATIKRINTAS, nes veidrodžio versijos atsilieka `openai==3.61.0`, tai pirminės sistemos Dependabot versijos prisegimas |
| NuGet (.NET) | Sėkmingai | Nėra |
| Maven (Java) | Sėkmingai | Nėra |
| Cargo (Rust) | Sėkmingai | `03-llm-client` ir `06-http-streaming` HTTP serveriui reikalingas C kompiliatorius, skirtas `ring`/`aws-lc-sys`; šiame įrenginyje NEPATIKRINTA |
| Pirminės sistemos atitiktis | Vėlesni vietiniai paleidimai: sėkmingi visi 32 privalomi kliento scenarijai (402 patikros); sėkmingi visi 37 privalomi fikstūros serverio scenarijai; abu neigiami kontroliniai testai nepavyko tiksliai taip, kaip tikėtasi; kanoninis serveris turi 29 žinomas, 0 netikėtų ir 0 pasenusių klaidų | Ankstesni „GitHub Actions“ paleidimai, atlikti `def2bac38` apėmė tik serverius ir 34 kanonines klaidas; jie nepatvirtina vėlesnio papildymo |

Paprasta `pytest` komanda `05-AdvancedTopics` rinkdavo laboratorijų aplankus
rekursyviai, todėl `client.py` ir `server.py` pavadinimai sutampa.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) dabar apriboja rinkimą
modulio testų rinkiniu, atitinkančiu CI komandą. Laboratorijos turi atskiras savo
`unittest` komandas.

### Stebėti „GitHub Actions“ paleidimai

Atitikties [paleidimas](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
sėkmingai baigtas **2026-12-05 01:58:02 UTC** adresu
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Žurnaluose nurodyta:

- Kanoninis serveris: 34 bazinės žinomos klaidos, 0 netikėtų, 0 pasenusių.
- Fikstūros serveris: nepavykusių privalomų patikrų nėra.
- Neigiama fikstūra: išėjimo kodas 1 gautas tiksliai atliekant tris tikėtus versijų patikrinimus.

Pavyzdinis [CI paleidimas](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
tos pačios redakcijos atveju sėkmingai baigtas **2026-12-05 02:08:12 UTC**:
visi **58 darbai** buvo sėkmingi (parinktis ir 57 pavyzdiniai darbai). Tai apima
TypeScript autentifikavimo testus, wire tvarkykles, Python/.NET kontraktus ir Java/Rust testų rinkinius.
Darbo eiga veikė `ubuntu-24.04`; sėkmingai baigti penki 3.20 pamokos kalbų darbai, įskaitant
naujus neprisijungus vykdomus nuotolinio stebėjimo testus. Tai darbo eigos užduočių
rezultatai, o ne viso kurso testų atvejų sėkmės rodiklis.

Šie paleidimai pakeičia ankstesnius įrodymus, pateiktus `da9ffd081`, įskaitant ataskaitoje buvusią
ankstesnę išlygą dėl laukiančios Linux patikros. Jie patvirtina tik nurodytą redakciją;
nei eilėje laukianti užduotis, nei ankstesnės redakcijos sėkmė nepatvirtina naujesnio pakeitimo.

### Atitikties papildymas, gruodžio 5 d.

Naujieji [kliento patikros vartai](../.github/conformance/README.md#sdk-client-and-negative-client)
neturi nesėkmių bazinio sąrašo. Sėkmingi visi 32 privalomi scenarijai, įskaitant
neigiamus leidėjo atvejus, apimties išplėtimą, metaduomenis, antraščių atspindėjimą ir MRTR.
Septyni papildomi informaciniai scenarijai aiškiai nurodyti kaip šios
tvarkyklės nepalaikomi, o jų pirminės sistemos klaidos išsaugotos atskirai.

Klientas, kuriam trūksta metaduomenų, patiria nesėkmę tik
`request-metadata:sep-2575-client-populates-meta`. Septyni vykdyklės testai apima
trūkstamus rezultatus, netikėtus sėkmingus rezultatus ir netinkamas klaidas. Du tikro šliuzo testai
apima pataisytą prenumeratos srautą ir tapatybės metaduomenis. Visi penki 10 skyriaus
komandų užfiksuoti sėkmingų rezultatų skaičiai išliko ir po pakeitimų.

Kanoninių bazinių klaidų skaičius sumažėjo nuo 34 iki 29, pataisius buferizuotus klausymosi
atsakymus, pridėjus replikos versijos metaduomenis ir 3.17 HTTP kalbų realizacijose leidus
tik loopback kilmės adresus.
Kiekvienas likęs įrašas pažymėtas `not implemented in lesson scope`;
dviejų įrankių krepšelio pavyzdys nepateikia šių pirminės sistemos fikstūros galimybių.
Atskirai atskaitinė fikstūra sėkmingai įvykdo visus 37 privalomus serverio scenarijus
be bazinių patikrų. Šis fikstūros rezultatas nepatvirtina pamokos pavyzdžio.

Prisegtam `json-schema-ref-no-deref` kliento imitatoriui reikia aiškiai
pasirinkti senesnį gyvavimo ciklą. Jo sėkmė įrodo saugų `$ref` apdorojimą, o ne liepos wire
palaikymą. Tvarkyklė šią išimtį užfiksuoja kartu su kitais wire įrodymais.

## Atnaujinta spragų matrica

Kiekvienoje eilutėje išlaikyta santraukoje vartota srities formuluotė. Santraukos eilučių numeriai nurodo
audituotą pakeitimą.

| Specifikacijos sritis | Buvo | Dabar | Įrodymai | Likusi spraga arba kliūtis |
| --- | --- | --- | --- | --- |
| Šiuolaikinis užklausos apvalkalas ir versijų klaidos | GERAI | GERAI | Anotuotas apvalkalas, pateiktas [pirmame serverio](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) patikrinime `-32022` su `supported`/`requested` | Nėra |
| Ar klientas pirmiausia turi atlikti aptikimą? | NETEISINGA | GERAI | [Inspektorius](../03-GettingStarted/13-mcp-inspector/README.md) dabar teigia „šis klientas pirmiausia atlieka aptikimą“ ir pateikia dvi tinkamas pirmąsias užklausas; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) siunčia `tools/list` kaip pirmą šiuolaikinę užklausą penkiomis kalbomis | Nėra |
| Tapatybės laukai ir autentifikavimas | NESUDERINTA | GERAI | [Saugumas](../02-Security/README.md) ir [Pagrindinės sąvokos](../01-CoreConcepts/README.md) sutaria: tapatybė yra REKOMENDUOJAMA, o pavyzdys – įprasta praktika. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Nėra |
| Stdio suderinamumas ir atsarginis veikimas | PAVIRŠUTINIŠKA | GERAI | Užfiksuoti lygiaverčiai mazgai [3.20 pamokoje](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testai, įskaitant nuotolinio stebėjimo apsaugas) ir TypeScript, C#, Rust bei Java perkėlimus. Leidimų klaidos atskirtos nuo atsarginio veikimo | Nuotoliniai stebėjimai nepatvirtina priglobtos liepos versijos palaikymo |
| Seansų nėra; serverio išduodamos rankenos | GERAI | GERAI | „Claim ticket“ formuluotė [3.17](../03-GettingStarted/17-stateless-core/README.md); skambinančiajam B atmetama skambinančiojo A rankena [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nėra |
| Privalomos HTTP antraštės ir pasenęs GET | GERAI | GERAI | Neigiami antraščių atvejai pakartotinai naudojami [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), įskaitant `test_tools_list_without_mcp_name_passes` | Nėra |
| Pasirinktinių parametrų atspindėjimas ir šliuzo politika | PAVIRUTINIŠKA | GERAI | [Šliuzo laboratorija](../05-AdvancedTopics/mcp-gateway-policy/README.md): anotuotas neslaptas `region`, galiojančios/ir negaliojančios anotacijos, turinio neatitikimas; Python (44 testai) ir [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Pasirenkama APIM politika netaikoma veikiančiam šliuzui (NEPATIKRINTA; mokamų išteklių nėra) |
| Prarastas SSE atsakymas, pakartotiniai bandymai | PAVIRUTINIŠKA | GERAI | Šliuzo prarasto atsakymo testai (naujas užklausos ID nepakartoja įrašo); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realaus laiko sekimo įrašai](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realaus laiko sekimui naudojami atmintyje esantys transportai |
| Prenumeratos ir užklausų pranešimai | PAVIRUTINIŠKA | GERAI | [3.19 pamoka](../03-GettingStarted/19-subscriptions/README.md): patvirtinimas, filtras, prenumeratos ID, uždarymas ir pakartotinis klausymasis, `test_graceful_close_then_relisten_and_refetch`; [wire įrašymo priemonė](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | tik Python |
| Talpyklos laukai ir stabili įrankių tvarka | GERAI | GERAI | 3.17 patikros; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Nėra |
| Privati talpykla, puslapiavimas, raginimų talpyklos ekonomika | PAVIRUTINIŠKA | GERAI | [Talpyklos laboratorija](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: šaltų/šiltų/ir pasibaigusio galiojimo skaitiklių, skirtingų žymeklių, skambinančiojo pakeitimo, vieno `listChanged` negaliojimo panaikinimo; MRTR niekada netalpinamas į talpyklą, raginimo prefikso stabilumas matuojamas atskirai); [TypeScript perkėlimas](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Raginimo prefikso stabilumas matuojamas baitais, o ne teikėjo talpyklos pataikymais |
| Išteklių ir rezervuotos srities klaidos | Gerai | Gerai | Greita klaidų nuoroda [2026-07-28 vadove](../01-CoreConcepts/mcp-2026-07-28.md) apima `-32021`, seną serverį `-32002` ir rezervuotą intervalą | Nėra |
| Pašalinti metodai ir nebenaudojamas Logging | Gerai | Gerai | Žurnalo lygio pastaba informacinėje kortelėje; `ping` ir `logging/setLevel` grąžinimas `404` su `-32601` į [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nėra |
| Pėdsakų perdavimas per MCP šuolį | SEKLUS | Gerai | W3C `traceparent`/`tracestate`/`baggage` teiginiai šliuzo testuose; susieti pėdsakai tarp dviejų procesų [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Eksportavimo priemonės veikia nėra |
| MRTR ir `resultType` | Gerai | Gerai | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) atmeta nežinomą reikšmę, o sąlygą „nėra reiškia pilną“ taiko tik ankstesniems lygiaverčiams dalyviams | Nėra |
| URL režimo elicitation | SEKLUS | Gerai | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): tikslus paskirties adresas, sutikimas, išankstinio gavimo nėra, kadruose nėra paslapčių, pakartotinis bandymas rezultatui gauti, nėra `elicitation/complete`; Java lygiavertiškumas [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Naršyklė nepaleidžiama; paskirties adresas yra loopback aplinkos paruoštukas |
| Šaknys/Atranka kaip suderinamumo sąvokos | Gerai | Gerai | [3.14](../03-GettingStarted/14-sampling/README.md) išsaugo URL ir peradresavimą; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) pirmiausia pateikia aiškius argumentus; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) yra „Tiesiogiai iškviesti modelį“ | Nėra |
| Bendras plėtinių suderinimo mechanizmas | SEKLUS | Gerai | Ta pati užklausa su plėtiniu ir be jo, naudojant [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ir [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA nepalaikymo atsarginis variantas | Nėra |
| Plėtinio leidimo politika | PASENĘ | Gerai | Experimental, Beta ir Stable, taip pat paketo, perdavimo protokolo ir pagrindinės programos palaikymas, nurodyti [2026-07-28 vadove](../01-CoreConcepts/mcp-2026-07-28.md) | Nėra |
| Async Tasks | SEKLUS | Gerai | [Tasks praktiniai bandymai](../05-AdvancedTopics/mcp-tasks/README.md): pasirenkamas įjungimas, vykdymas iškart ar kaip užduotis, paleidimas iš naujo, apklausos su atsitiktiniu delsos svyravimu, `tasks/update`, galutinis rezultatas, atšaukimo ketinimas, neteisingas iškvietėjas; Python (21 testas) ir C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks specifikacija užfiksuota ties `ext-tasks@cc9aaac`; nėra TypeScript arba Rust Tasks praktinių bandymų |
| MCP Apps | Gerai | Gerai | Palyginimas su pagrindine programa be sąsajos, pateiktas [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nėra |
| Įmonės valdomas autentifikavimas ir M2M plėtinys | TRŪKSTA | Gerai | [Pasirenkamas įmonės modulis](../05-AdvancedTopics/mcp-enterprise-auth/README.md): septyni HTTP transkriptai, Python (33 testai) ir TypeScript (13); trys skirtingos auditorijos, netinkamos auditorijos atmetimas ir nepalaikymo atsarginis variantas | Tik vietiniai išdavėjai: tikras Entra ir Okta, SAML teiginiai ir aplinkos paruoštuko `server/discover` NEPATVIRTINTI |
| Įgūdžiai, serverio kortelės, įvykiai | TRŪKSTA | Gerai | [Palyginimo puslapis](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) su etapu ir data; vienas ribotos apimties pasirenkamas modulis, kuriame yra [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testų); kortelių ir įgūdžių patikros [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Įgūdžiai testuojami tik pagrindinės programos pusėje |
| OAuth, išteklių metaduomenys, CIMD/DCR | Gerai | Gerai | Registravimo tvarka nurodyta [Saugumas](../02-Security/README.md); DCR atsarginio varianto testas paliktas | Nėra |
| RFC 9207 supainiojimo patikros | Gerai | Gerai | Pamokoje pateikiama nuoroda į `flow.test.ts` atvejį ir įvardijami trys išdavėjai | Nėra |
| Apimtys ir aukštesnio lygio autentifikavimas | SEKLUS | Gerai | Apimčių sąjunga, ribotas pakartotinių bandymų skaičius, atsisakymas išsaugo esamą prieigą: šliuzo aukštesnio lygio autentifikavimo testai | Nėra PKCE naršyklės srauto (NEPATVIRTINTA) |
| Atnaujinimo žetonai ir išdavėjo aptikimas pagal kelią | SEKLUS | Gerai | Išdavėjo aptikimo pagal kelią tvarka ir atmestas atnaujinimo žetonas įmonės testuose; nė vienas iš jų neišplečia prieigos | Nėra |
| Žetonų perdavimas, pavaduotojo problema, SSRF, identifikatoriaus vagystė | Gerai | Gerai | „Būsenos identifikatoriaus užvaldymas“ šiuolaikiniams galiniams taškams, nurodytas [Saugumas](../02-Security/README.md) | Nėra |
| Įrankių užnuodijimas, įrankio išvesties įterpimas, tiekimo grandinė | SEKLUS | Gerai | Neprisijungus veikianti patikra [aptikti prieš pasitikint](../06-CommunityContributions/discover-vs-trust/README.md): pakeitus aprašą būtinas naujas patvirtinimas, išvestis lieka duomenimis; įrankių projektavimo patikros | Nėra |
| Registras/aptikimas/publikavimas | SEKLUS | Gerai | Vietinis `server.json` patvirtinta pagal fiksuotą schemą; paketo tapatybė suderinta su vardų sritimi; viešas pateikimas neatliekamas | Nėra |
| Inspector, sutartys ir regresijos testai | SEKLUS | Gerai | [`conformance.yml`](../../../.github/workflows/conformance.yml) dabar apima 32 privalomus SDK kliento scenarijus ir 37 privalomus aplinkos paruoštuko serverio scenarijus, išsaugotus perdavimo protokolo įrašus ir tikslaus gedimo neigiamus valdiklius abiem vaidmenims; [tolesni rezultatai](#conformance-follow-up-december-5) | Kanoniniame serveryje išlieka 29 patikros, pažymėtos `not implemented in lesson scope`; švarus aplinkos paruoštuko rezultatas nėra jo sertifikavimas. Vienas pirminis kliento imitavimo objektas aiškiai pažymėtas kaip pasenęs; šios tvarkyklės nepalaikomi septyni informaciniai scenarijai. Inspector 2.17.0 lieka NEPATVIRTINTAS |
| Mastelio didinimas, serverless ir kaina/delsa | SEKLUS | Gerai | [Dviejų replikų praktinis bandymas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): atskiri procesai, bendra saugykla, pakeista replika, delsa ir susieti pėdsakai (7 testai) | ACA diegimas yra pasirenkamas modulis, jis nevykdomas (NEPATVIRTINTA; mokama) |
| Įrankių projektavimas ir struktūrizuoti rezultatai | SEKLUS | Gerai | [Įrankių projektavimas](../08-BestPractices/tool-design/README.md) (37 testai): masyvo ir skaliarinės išvestys, schemos klaida, ribotos apimties kompozicija, tik vietinis naudojimas `$ref` | Modelio įrankio pasirinkimui naudojamas deterministinis pakaitinis objektas, o ne veikiantis modelis |
| Tuščias puslapiavimo žymeklis | Gerai | Gerai | Tušti ir praleisti žymekliai tikrinami atskirai [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nėra |
| Perėjimas tarp kalbų | NESUDERINTA | Gerai | Vienas [bendras perdavimo protokolo transkriptas](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kortelės](../../../03-GettingStarted/20-migrate-legacy-peer/cards) kiekvienai kalbai; [galimybių matrica](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) su [datomis pažymėtomis Learn ekrano kopijomis](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ir numatomu nepalaikomu šiuolaikiniu patikrinimu | Go ir Ruby pateikiami tik kaip informacinės pastabos; Foundry priglobtos versijos lieka NEPATVIRTINTOS |
| Pagalbinės medžiagos rengėjams gairės ir įrodymų aktualumas | PASENĘ | Gerai | [AGENTS.md](../AGENTS.md) naudoja 00–12, C# 2.4.1 eilutę ir aiškią pakeitimo taisyklę | Nėra |

## Normatyvinio kontrolinio sąrašo aprėptis

| Kontrolinio sąrašo punktas | Pamoka | Testas | Rezultatas |
| --- | --- | --- | --- |
| M1 Nėra seansų; identifikatoriai nėra autorizavimo priemonė | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Saugumas](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (skambinantysis B negavo prieigos prie skambinančiojo A identifikatoriaus); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Išbandyta |
| M2 Nėra inicializavimo; kiekvienai užklausai taikomas `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [pirmasis serveris](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Išbandyta |
| M3 `server/discover`; stdio patikros taisyklės | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ir prievadai | Išbandyta |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Išbandyta (Python) |
| M5 Nėra `ping`/`logging/setLevel`; kiekvienai užklausai taikomas `logLevel` | [2026-07-28 vadovas](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Išbandyta |
| M6 Tasks pasirenkamas įjungimas; gauti/atnaujinti/atšaukti | [Tasks praktiniai bandymai](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Išbandyta |
| M7 MRTR `input_required`, naujas ID, nepermatoma susieta būsena | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Išbandyta |
| M8 `resultType`; nežinoma reikšmė atmetama; nėra taikoma tik senesniems lygiaverčiams dalyviams | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Išbandyta |
| M9 Nėra SSE tęsimo; naujas ID; programos lygmens pakartojimų sauga | [Šliuzo praktiniai bandymai](../05-AdvancedTopics/mcp-gateway-policy/README.md), [pagalbiniai procesai](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Išbandyta |
| m1 Plėtinių suderinimas | [Tasks praktiniai bandymai](../05-AdvancedTopics/mcp-tasks/README.md), [Beta pasirenkamas modulis](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Išbandyta |
| m2 W3C pėdsakų raktai `_meta` | [Šliuzo praktiniai bandymai](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dvi replika](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Išbandyta |
| m3 Deterministinė `tools/list` tvarka | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Išbandyta |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ne prisijungimo duomenys | [Šliuzo praktiniai bandymai](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Išbandyta |
| m5 `ttlMs`/`cacheScope`; privačios talpyklos; TTL nėra apklausų dažnis | [Talpyklos praktiniai bandymai](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Išbandyta |
| m6 Trūkstamas išteklius `-32602`; priimti seną `-32002` | [2026-07-28 vadovą](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` išbandyta; priimti `-32002` mokoma (nėra seno išteklių serverio aplinkos paruoštuko) |
| m7 RFC 9207 `iss` | [Saugumas](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; įmonės testai | Išbandyta |
| m8 DCR `application_type` | [Saugumas](../02-Security/README.md), [įmonės transkriptas 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR testas; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Išbandyta |
| m9 Prisijungimo duomenys susieti su išdavėju | [Saugumas](../02-Security/README.md) | `flow.test.ts`; įmonės Python ir TypeScript testai | Išbandyta |
| m10 JSON Schema 2020-12; bet kokia JSON reikšmė; nėra tinklo `$ref`; apribota kompozicija | [Įrankių projektavimas](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 išvesties schemos testai | Išbandyta |
| m11 Ne `elicitation/complete`; URL režimas jautriai įvesčiai | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Išbandyta |
| m12 Klaidų paskirstymas | [2026-07-28 vadovas](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` šliuzas, `-32021` Užduotys, `-32022` 3.17 | Išbandyta; mokoma „niekada neišvesti `-32002` arba `-32042`“ |
| D1 Šaknys, ėminių ėmimas, protokolo registravimas | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Pakeitimai išbandyti: aiškus atsisakymas naudoti rankenėlę `test_advanced.py`; kiekvienai užklausai `logLevel` po [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Pakeitimai išbandyti; mokoma 2027-07-28 tinkamumo data, bet nežadama, kad funkcija bus pašalinta |
| D2 Senasis HTTP+SSE | [2026-07-28 vadovas](../01-CoreConcepts/mcp-2026-07-28.md) | Senasis paprastasis `404` po `05-AdvancedTopics/tests/conftest.py` | Išbandyta |
| D3 Ėminių ėmimas `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Nėra | Mokoma: dabartinis pavyzdys nesiunčia Sampling |
| D4 Tik suderinamumui skirtas DCR | [Saugumas](../02-Security/README.md) | DCR atsarginio varianto testas paliktas | Išbandyta |
| PR 2710 skaitinės ribos | [2026-07-28 vadovas](../01-CoreConcepts/mcp-2026-07-28.md) | Nėra | Mokoma: schemų generatoriaus pataisa, neturinti vykdymo aplinkos paviršiaus |
| SEP-2596 gyvavimo ciklas, SEP-1850 procesas | [2026-07-28 vadovas](../01-CoreConcepts/mcp-2026-07-28.md) | Nėra | Mokoma kaip procesas, o ne RPC |
| SEP-2207 atnaujinimo žetonai | [Pasirenkama įmonėms](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Atnaujinimo žetono atsisakymo testas | Išbandyta |
| SEP-2350 aprėpties kaupimas | [Šliuzo laboratorinis darbas](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Pakopinio autentifikavimo testai | Išbandyta |
| SEP-2351 AS metaduomenų tvarka | [Pasirenkama įmonėms](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Išbandytas leidėjas su keliu | Išbandyta |
| PR 2463 sąrašas = leidžiamų elementų rinkinys, gali būti tuščias | [2026-07-28 vadovas](../01-CoreConcepts/mcp-2026-07-28.md), [spartinančiosios atmintinės laboratorinis darbas](../04-PracticalImplementation/caching/README.md) | Skambinančiojo pakeitimas `test_caching.py` | Mokoma; išbandomi kiekvieno skambinančiojo sąrašai, bet ne tuščias leidžiamų elementų sąrašas |
| Puslapiavimas: tuščias žymeklis, viena aprėptis, atsitiktinis/atsako laukimas | [Puslapiavimas](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Išbandyta |
| Atšaukimas ir HTTP įrėminimas | [Protokolo funkcijos](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tuščias) | Išbandyta |
| SSE veikimo palaikymo pranešimai, `X-Accel-Buffering: no` | [Protokolo funkcijos](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Išbandyta |
| stdio veikimo trukmė, išjungimas, užklausų ID unikalumas | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realiuoju laiku](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin uždarymo testai; užklausos ID testas [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Išbandyta |
| Formose nėra paslapčių; Roots jų neužtikrina; užbaigimai apriboti iki 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Paslapčių kadre testai `test_url_mode.py` | Formos išbandytos; mokoma 100 riba (jokiame kurso pavyzdyje neįgyvendinamas užbaigimas) |
| SEP-2484 yra SEP vartai | [Atitikties README](../.github/conformance/README.md) | Nėra | Mokoma |
| Plėtinys: Apps (Stabilus) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Esamas Apps pagrindinės programos projektas | Mokoma lyginant su pagrindine programa be naudotojo sąsajos |
| Plėtinys: EMA, kliento kredencialai (Stabilus) | [Pasirenkama įmonėms](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Išbandyta (vietiniai leidėjai) |
| Plėtinys: Tasks (Beta) | [Tasks laboratorinis darbas](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` yra užduoties ID; atšaukimas nereiškia užbaigimo | Išbandyta |
| Plėtinys: Skills, Server Cards, Events (Beta) | [Palyginimo puslapis](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Išbandyta (pasirenkamas) |
| Eksperimentinis plėtinys | [Palyginimo puslapis](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Nėra | Mokoma: fiksuoti versijas, tik pasirenkamos temos |

## Pakeitimų suvestinė

| Trumpa skiltis | Elementas | Kas pasikeitė | Failai | Testai | Rezultatas |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Spraga 1: privatus spartinimas | Dviejų subjektų spartinančiosios atmintinės klientas; vienas `listChanged` negaliojimo įvykis; MRTR niekada nesaugomas spartinančiojoje atmintinėje | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Pavyko |
| §1, §6.2 | Spraga 2: klausymasis ir atkūrimas | 3.19 pamoka su dviem užfiksuotais srautais, pakartotiniu klausymusi ir operacijos raktu | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Pavyko |
| §1, §6.3 | Spraga 3: patvarios Tasks | Tasks laboratorinis darbas su Python ir C# (2.4.1 Tasks paketas) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Pavyko |
| §1, §6.5 | Spraga 4: šliuzas | `x-mcp-header` atspindėjimas, autentifikuota politika, pakopinis autentifikavimas ir W3C pėdsakas | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Pavyko |
| §1, §6.7 | Spraga 5: migravimo vartai | 3.20 pamoka su užfiksuotais lygiaverčiais mazgais penkiomis kalbomis | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Pavyko |
| §2 | SDK migravimo kortelės | TypeScript, Python, C#, Rust ir Java kortelės; Go/Ruby nuorodos pastaba; pakopų ir įrankių pastabos | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 3.20 pamokų rinkiniai | Pavyko |
| §2, §4 | C# 2.4.1 | Po regresijos vykdymų fiksuotos versijos pakeistos iš 2.4.0; pridėtas Tasks paketas | `.csproj` failai moduliuose 03–05 | NuGet testų rinkiniai | Pavyko |
| §3 | Spragų matricos eilutės | Visos 36 eilutės dabar pažymėtos „Gerai“ su likusiomis pastabomis | Žr. [spragų matricą](#updated-gap-matrix) | Kaip nurodyta | Pavyko |
| §4 | 3.18 parengties patikra | Patikra laukia tikro atsakymo; nė vienas teiginys nesušvelnintas | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 vykdymas | Pavyko |
| §4 | Java ir Rust atitiktis | Tik pagrindinė Java 3.17/3.18 pavyzdiniai duomenys ir Java 3.20 seno lygiaverčio mazgo perkėlimas; Rust 3.17 su Discover pasirinkimu | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven ir Cargo testų rinkiniai | Pavyko |
| §4 | Priglobimo išlygos | Foundry puslapiuose nurodyta, kad priglobto galinio punkto versija nėra patvirtinta | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nėra (proza) | Atlikta |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Pašalintos senosios naršymo etiketės, URL palikti; perrašyti gyvavimo ciklo sakiniai | Pamokų README failai | Nėra (proza) | Atlikta |
| §5 | Realaus laiko funkcijos ir šalutiniai procesai | „Paklausti dar kartą vėliau“, „pranešti, kai pasikeis“, „pranešti, kaip sekasi“ pateikta greta, po vieną kiekvieno nesėkmės seką | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Pavyko |
| §6.4 | Sutikimas naudoti URL režimą | Formos ir URL režimas, tikslus tikslas, sutikimas, išankstinio gavimo nebuvimas, pakartotinis bandymas rezultatui gauti | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Pavyko |
| §6.6 | Discover nereiškia pasitikėjimo | Registras, Server Cards, `server/discover` ir `tools/list` palyginta; vietinis `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Pavyko |
| §6.8 | Pasirenkama įmonėms | Naudotojo delegavimas, M2M, EMA ID-JAG, trys auditorijos, atsarginis variantas | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Pavyko |
| §6.9 | Dvi replikos | Atskiri procesai, bendra saugykla, pakeista replika, delsa ir pėdsakai | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Pavyko; ACA NEPATVIRTINTA |
| §3 | Įrankių projektavimas | Struktūrizuoti rezultatai ir schemų sauga | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Pavyko |
| §3 | Beta plėtiniai | Palyginimas su etapų žymomis ir vienu pasirenkamu Events elementu | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Pavyko |
| §3, §7 | Atitikties vartai | Fiksuoti kliento ir serverio testų rinkiniai; neigiami valdikliai; srautinis perdavimas/tapatybės/kilmės taisymas kanoniniame serveryje | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [šliuzas](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 kliento scenarijai, 37 fiktyvaus serverio scenarijai, abu neigiami valdikliai ir šliuzo regresijos testai | Fiktyvus serveris testus atlieka be klaidų; pamokos pavyzdyje palikti 29 aiškiai apibrėžti baziniai patikrinimai |
| §7 Vėliau | Datomis pažymėti nuotoliniai stebėjimai | Užfiksuota, kad liepos mėnesio Discover patikra buvo atmesta, o nepriklausomai pasirinktas senasis ryšys suderėjo dėl 2025-06-18 versijos; jokių kredencialų ar įrankių iškvietimų | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Penki `RemoteObservationTests` 25 testų migravimo rinkinyje; tik vietiniai lygiaverčiai mazgai ir išsaugoti kadrai | Pavyko; neteigiama, kad nuotolinis liepos mėnesio palaikymas yra užtikrintas |
| §8 | Aprėptis | Susietas kiekvienas kontrolinio sąrašo punktas | Žr. [aprėptį](#coverage-of-the-normative-checklist) | Kaip nurodyta | Atlikta |
| §0.7 | Pagalbinė informacija prisidedantiesiems | 00–12 apimtis, SDK lentelė su datomis, pakeitimo taisyklė | [AGENTS.md](../AGENTS.md), [pakeitimų žurnalas](../changelog.md) | Nėra (proza) | Atlikta |
| §10 | Testų rinkinio pataisa | Paprastas `pytest` modulyje 05 vykdo tik modulio testų rinkinį | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 sėkmingi | Pavyko |

## Veiksmų plano apibrėžti užbaigimo kriterijai

| Etapas | Užbaigimo kriterijus | Būsena |
| --- | --- | --- |
| Dabar | Besimokančiojo kelyje neteigiama, kad visada vyksta rankos paspaudimas ar pirmasis iškvietimas | Įvykdyta: perrašytos Inspector ir kliento pamokos; bendras nuorašas siunčia `tools/list` pirmą |
| Dabar | Spartinančiosios atmintinės testas nepraeina, jei raktai naudojami skirtingiems subjektams | Įvykdyta: `test_caching.py` skaidymo ir skambinančiojo pakeitimo testai |
| Dabar | CI nurodo tikslią ankstesnės versijos, revizijos ir scenarijaus reikšmę; dėl neigiamo fiktyvaus elemento užduotis nepavyksta | Įvykdyta: `conformance.yml` fiksuojama versija, revizija ir reikalavimų rinkinys; `broken_server.py` nepavyksta `sep-2575`. [GitHub Actions įrodymai](#observed-github-actions) nurodytoje revizijoje |
| Dabar | .NET pataisa įvertinta | Įvykdyta: peržiūrėta 2.4.1 versija, atnaujintos fiksuotos versijos |
| Toliau | Užfiksuoti du atskiri srautai | Įvykdyta: 3.19 laidų įrašytuvas |
| Toliau | Užduotis išlieka paleidus klientą iš naujo; Tasks nenaudojamos neįjungus šios funkcijos | Įvykdyta: `test_tasks.py` |
| Toliau | Antraštės/turinio nuoseklumas ir tapatybė patikrinti | Įvykdyta: šliuzo testai |
| Toliau | Nė vienam testui nereikia gamybinės aplinkos prisijungimo duomenų | Įvykdyta: naudojami tik vietiniai išdavėjai, grįžtamojo ryšio sąsajos mazgai ir nekintantys duomenys |
| Vėliau | Galimybių matrica su įrodymais arba kiekvieno langelio priežastimi, kodėl jis NEPATIKRINTAS | Įvykdyta: [galimybių matrica](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Vėliau | Nuotoliniai stebėjimai su datomis | Įvykdyta viešajam Learn galiniam taškui: [UTC laiko žymomis pažymėti kadrai ir atkūrimo instrukcijos](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) atskiria numatomą nepalaikomą liepos bandymą nuo 2025-06-18 katalogo. Foundry ir interaktyvieji prieglobos mazgai lieka NEPATIKRINTI |
| Vėliau | Po publikavimo dar kartą patikrinti Beta plėtinius ir 2027 m. kovo tikslą | Atidėta, kol bus stabili versija su žyma, kaip reikalaujama užduoties apraše |

### Įgyvendinimo priėmimo kriterijų suderinimas

Dabar etapo serverio dūmų testas neapėmė visos §3 rekomendacijos. Tolesniame darbe pateikiamas
scenarijus suprantantis SDK klientas, visi 32 privalomi kliento
scenarijai, atskira kliento CI užduotis ir išsaugoti rezultatai. Atitikties
[apribojimai](../.github/conformance/README.md#read-the-results-with-care)
vis dar atskiria visų fikstūrų aprėptį nuo kanoninio serverio testų rinkinio ir
nepalaikomus informacinius scenarijus nuo privalomų nesėkmių.

Anksčiau nebaigti įgyvendinimo įrašai buvo suderinti su atitinkamais pakeitimais
ir vykdymo įrodymais. Vertimų sekimas naudotojo prašymu neįtrauktas,
nes vertimai generuojami automatiškai.

## Neišspręsti sprendimai ir numatytosios reikšmės

Prižiūrėtojai turėtų patvirtinti šias numatytąsias reikšmes.

1. **Privalomas sąveikumo patikros etapas:** Python ir TypeScript. Kanoninis
   atitikties tikslas – 3.17 pamokos Python serveris.
2. **Garantuojami plėtiniai:** Apps (Stabilus) ir Tasks (Beta). Visa kita yra
   pasirenkama.
3. **Mokamas diegimas debesijoje:** pasirenkamas dalykas, o ne vertinamas rezultatas.
4. **Negarantuojama kiekvieno langelio veikla:** „Java“ plėtinių apribojimai, dvi priglobtos aplinkos
   išlygos ir trūkstamas Go modulis nurodyti galimybių matricoje.
5. **Atitikties versijos fiksavimas:** užduoties apraše nurodyta v0.1.16 versija, kuri išleista dar iki liepos
   reikalavimų rinkinio. Patikros etapas fiksuoja versiją `0.2.0-alpha.12` ties `c37eec8` kuria
   `--requirements 2026-07-28`. Pakeiskite ją pirmuoju stabiliu leidimu, kuriame
   yra liepos reikalavimų rinkinys.

### Prižiūrėtojų pastabos

- TypeScript, C# ir Rust `Auto` grįžta prie `initialize` po stdio
  `-32010`. Laboratoriniai darbai apsaugo nuo tokio pabloginimo; ši apsauga yra praktinė priemonė, o ne
  specifikacijos taisyklė. Kol kas nepranešta apie jokią problemą aukštesnio lygio projekte.
- Vidinis npm tarpinis serveris rodomas kai kurių užrakinimo failų `resolved` URL adresuose.
- Aspire ir Foundry pavyzdžiai vis dar tranzityviai įtraukia senesnius MCP paketus.
- `openai==3.61.0` (aukštesnio lygio Dependabot fiksuota versija) nebuvo pasiekiama komponavimo įrenginio
  veidrodyje; 05 modulio CI diegimo nepavyko pakartoti vietoje.
- markdownlint (numatytosios taisyklės) nerodo naujų taisyklių pažeidimų, palyginti su baziniu
  pakeitimu, išskyrus eilutės ilgį (MD013 – esamą bazinį pažeidimą) ir vieną MD034 pažeidimą faile
  `08-BestPractices/tool-design/README.md`. Šis nepažymėtas el. pašto adresas paliktas tyčia:
  `test_lesson_readme_lists_every_fixture_request` tikrinama, ar README faile
  pažodžiui yra kiekviena fikstūros užklausa.

## NEPATIKRINTI elementai

| Elementas | Priežastis |
| --- | --- |
| Vietiniai Windows vykdymai su Python 3.13.17 | Vietoje buvo prieinama tik 3.13.14 versija; stebima Linux darbo eiga sukonfigūruota naudoti 3.13.17 |
| Viešieji npm ir PyPI paketų atkūrimai | Paketai buvo atkuriami naudojant vidinį veidrodį |
| Informaciniai kliento patikros scenarijai | Septyni neįgyvendinti plėtinio/atvejai po leidimo paliekami kaip nepalaikomi ir nevertinami liepą. Privalomi scenarijai išbandomi |
| Inspector 2.17.0 | Reikalinga interaktyvi naršyklės sesija |
| APIM strategija | Nepritaikyta; reikėtų mokamo šliuzo |
| ACA diegimas su dviem replikomis | Pasirenkamas mokamas dalykas |
| Tikra Entra arba Okta, SAML, PKCE naršyklės srautas | Pagal sumanymą naudojami tik vietiniai išdavėjai |
| Vietiniai Windows Rust pavyzdžiai, kuriems reikia C kompiliatoriaus | Vietiniame įrenginyje nėra kompiliatoriaus; atitinkamos pavyzdžių CI užduotys nurodytoje versijoje sėkmingai veikė Linux aplinkoje |
| 10 modulio AI Toolkit prieglobos integracija | Jo pavyzdžio CI užduotis be interneto ryšio sėkmingai veikė; tai nepatikrina tikrosios AI Toolkit prieglobos aplinkos |
| Priglobtos Foundry versijos ir sąveika su interaktyviąja priegloba | Nuotolinis stebėjimas su data apima tik viešąjį Learn galinį tašką ir Python SDK klientą; nebuvo naudojamas joks nuomotojo galinis taškas, tikri prisijungimo duomenys, Inspector ar VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` iš tikro lygiaverčio mazgo | Rinkinyje tiesiogiai naudojamas SDK; joks užfiksuotas lygiavertis mazgas nesiunčia šių klaidų, todėl joms apdoroti naudojamas transporto pakaitalas |
| Tasks specifikacija už `ext-tasks@cc9aaac` | Beta plėtinys gali keistis |
| TypeScript arba Rust Tasks; Rust 3.18; ne Python prenumeratos | Neįtraukiama į užduoties apraše reikalaujamas kalbas |

## Tolesni vertimo darbai

Naudotojo prašymu neįtraukta: vertimai generuojami automatiškai.
Jokie išversti failai ar vertimo konfigūracija nebuvo pakeisti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->