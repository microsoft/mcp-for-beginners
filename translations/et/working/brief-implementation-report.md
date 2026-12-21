# Tootmiskõlblikkuse lõhe ülevaade: rakendusaruanne

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Aruande kuupäev:** 2026-12-05.
**Ülevaade:** „MCP algajatele: kus praegune kursus jääb tootmisküpsusest puudu“,
auditeeritud `063e064` stabiilse versiooni 2026-07-28 alusel.
**Harupõhi:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Ulatus:** Ingliskeelsed allikad moodulites 00–12, juurdokumendid ja CI. Ühtegi faili kataloogis
`translations/` ega kataloogis `translated_images/` ei muudetud.

> [!NOTE]
> See aruanne asendab lahtised puudujääkide kirjeldused dokumendis
> [2026-07-28 migratsiooni inventuur](mcp-2026-07-28-migration.md) seal, kus need kaks
> on vastuolus. Inventuur jäetakse muutmata dateeritud auditi ajaloona alles.

## Tulemuste lugemine

**Puuduv kliendi/serveri kontrollvärav on nüüd rakendatud.** Plaani kooskõlastamine
5. detsembril tuvastas, et algne kontrollvärav testis ainult servereid. Järeltegevus
lisab kõik 32 nõutud ülesvoolu kliendistsenaariumi ja negatiivse kliendi, säilitades
tõendid. Kõik 36 maatriksi rida on õppekeskkonna/kriteeriumide
alusel korras, kuid see ei tõenda tootmisküpsust. Parandati viis kanoonilist
serveri tõrget; **29 on sõnaselgelt märgitud kui
õppetunni ulatuses rakendamata**.

- **Testitud** tähendab, et sissekinnitatud test kontrollib käitumist ja läbis testi
  allpool kirjeldatud keskkonnas.
- **Õpetatud** tähendab, et õppetund selgitab reeglit, kuid kursuse näidisel pole selle jaoks
  käivitatavat osa. Põhjus on esitatud.
- **KONTROLLIMATA** tähendab käitamata kontrolli koos põhjusega.
- Puudujääkide maatriksi olek OK tähendab, et ülevaates soovitatud tegevus
  tehti ja selle fixture või test läbis kontrolli. See ei tõenda kõigi kursuse
  teostuste korrektsust.

## Keskkond

| Tööriist | Kasutatud versioon | Hoidla sihtversioon |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ehitusmasinas pole saadaval; täpse paiga kohta KONTROLLIMATA) |
| `mcp` (Pythoni SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Ülesvoolu vastavus | `@modelcontextprotocol/conformance@0.2.0-alpha.12` versioonil `c37eec8` | Vt [vastavuse fikseeritud versioon](#open-decisions-and-defaults) |

Kõik kohalikud käivitused tehti Windows 11-s. Paketid taastati sisemise peegli kaudu, seega
avalik npm-i või PyPI kaudu taastamine on KONTROLLIMATA.

Ülaltoodud kohalik keskkond erineb
[vaadeldud GitHub Actionsi käivitustest](#observed-github-actions).
[Dateeritud kaugvaatlused](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
kasutasid sama Pythoni klienti, ilma mandaatide või tööriistakutseteta.

## Jaotise 10 taasesitus

| Käsk | Tulemus |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testi korras, sealhulgas localhost/127.0.0.1 päritolu aktsepteerimine ja välise päritolu tagasilükkamine |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testi korras |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 läbitud |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 läbitud |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 läbitud |

Kõik viis käsku käivitati 5. detsembril pärast kaugvaatluste muudatusi uuesti.
Pärast loopback-päritolu muudatust käivitati uuesti protokolli 3.17 testid ja mõlemad ülesvoolu
serveri käivitused: õppetunni serveril on 29 teadaolevat, 0 ootamatut ja 0 aegunud
baaskontrolli ning võrdlus-fixture läbib kõik 37 nõutud stsenaariumi
ilma baasjooneta. Laiendatud migratsioonitesti komplekt läbis eraldi **25 testi,
21 alamtesti**; ; selle viis vaatlustesti kasutavad ainult loopbacki või külmutatud kaadreid.

HTTP-valmiduskontroll 3.18 ei aegu enam külma esimese käivituse korral. Parandus
asub failis [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ühtegi väidet ei nõrgendatud.

### Näidis-CI ja keelte testikomplektid

Näidiskäivitaja on [`samples_ci.py`](../../../.github/scripts/samples_ci.py), seda juhib
fail [`samples.json`](../../../.github/samples.json). Selle enda ühiktestid läbivad kontrolli (55 korras,
sealhulgas võrguühenduseta migratsioonitestide komplekti valimine kaugjäädvustuse muutumisel).
Need on iga testikomplekti tulemused, mitte kogu kursuse läbimismäär.

| Ökosüsteem | Tulemus | Käivitamata, põhjus |
| --- | --- | --- |
| npm (TypeScript) | Läbitud | Puudub |
| pip (Python) | Läbitud | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` KONTROLLIMATA (vajab AI Toolkiti hosti). Mooduli 05 testikomplekti käsk läbib kontrolli (33 läbitud), kuid selle CI-paigaldus on KONTROLLIMATA, sest peegel on ajast maha jäänud `openai==3.61.0`, üks ülesvoolu Dependaboti fikseeritud versioon |
| NuGet (.NET) | Läbitud | Puudub |
| Maven (Java) | Läbitud | Puudub |
| Cargo (Rust) | Läbitud | `03-llm-client` ja `06-http-streaming` HTTP-server vajab C-kompilaatorit `ring`/`aws-lc-sys`; selles masinas KONTROLLIMATA |
| Ülesvoolu vastavus | Kohalikud järelkäivitused: 32 nõutud kliendistsenaariumi läbisid kontrolli (402 kontrolli); 37 nõutud fixture-serveri stsenaariumi läbisid kontrolli; mõlemad negatiivsed kontrollid ebaõnnestusid täpselt ootuspäraselt; kanoonilisel serveril on 29 teadaolevat, 0 ootamatut ja 0 aegunud tõrget | Varasemad GitHub Actionsi käivitused aadressil `def2bac38` hõlmasid ainult servereid ja 34 kanoonilist tõrget; need ei kinnita järeltegevust |

Lihtne `pytest` käsk `05-AdvancedTopics` kasutas labori kataloogide
rekursiivseks läbikäimiseks, kus nimed `client.py` ja `server.py` põrkuvad.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) piirab nüüd läbikäigu
mooduli testikomplektiga, kooskõlas CI-käsuga. Laboritel on oma
`unittest` käsud.

### Vaadeldud GitHub Actionsi käivitused

Vastavuse [käivitus](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
lõppes edukalt **2026-12-05 kell 01:58:02 UTC** tulemusega
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Logidest selgub:

- Kanooniline server: 34 baasjoonele lisatud teadaolevat tõrget, 0 ootamatut, 0 aegunud.
- Fixture-server: ükski nõutud kontroll ei ebaõnnestunud.
- Negatiivne fixture: väljumiskood 1 täpselt kolme oodatud versioonikontrolli puhul.

Sama versiooni [näidis-CI käivitus](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
lõppes edukalt **2026-12-05 kell 02:08:12 UTC**:
kõik **58 tööd** õnnestusid (valik koos 57 näidistööga). See hõlmab
TypeScripti autentimisteste, juhtmekihi draivereid, Pythoni/.NET-i lepinguid ja Java/Rust testiüksusi.
Töövoog käivitati `ubuntu-24.04`; läbisid viis õppetunni 3.20 keeletööd, sealhulgas
uued võrguühenduseta kaugvaatluste testid. Need on töövoo tööde
tulemused, mitte kogu kursuse testjuhtude läbimismäär.

Need käivitused asendavad varasemaid tõendeid aadressil `da9ffd081`, sealhulgas aruandes esitatud
varasema Linuxi kontrolli ooteloleku märkuse. Need kinnitavad ainult nimetatud versiooni;
järjekorras olev töö ega varasema versiooni edukas tulemus ei kinnita uuemat sissekannet.

### Vastavuse järelkontroll, 5. detsember

Uuel [kliendi kontrollväraval](../.github/conformance/README.md#sdk-client-and-negative-client)
puudub tõrgete baasjoon. Kõik 32 nõutud stsenaariumi läbivad kontrolli, sealhulgas
väljastaja negatiivsed juhud, ulatuse astmeline suurendamine, metaandmed, päise peegeldamine ja MRTR.
Selle draiveri puhul pole seitse täiendavat teabestsenaariumi sõnaselgelt toetatud;
nende ülesvoolu tõrked säilitatakse eraldi.

Metaandmete puudumisega klient ebaõnnestub ainult
`request-metadata:sep-2575-client-populates-meta`. Seitse käivitajatesti katavad
puuduvad tulemused, ootamatud õnnestumised ja valed tõrked. Kaks päris lüüsi testi
katavad parandatud tellimusvoogu ja identiteedimetaandmeid. Kõigi viie jaotise 10
käsu registreeritud läbimiste arvud säilivad pärast muudatusi.

Kanoonilise baasjoone tõrgete arv vähenes 34-lt 29-le, kui parandati puhverdatud kuulamis
vastused, lisati replika versiooni metaandmed ja lubati protokolli 3.17 HTTP-keeleversioonides
ainult loopback-päritolud.
Iga allesjäänud kirje on märgitud `not implemented in lesson scope`;
kahe tööriistaga korvinäidis ei paku neid ülesvoolu fixture'i võimalusi.
Eraldi läbib täielik võrdlus-fixture kõik 37 nõutud serveristsenaariumi
ilma baasjooneta. Fixture'i tulemus ei tõenda õppetunni näidise korrektsust.

Fikseeritud versiooniga `json-schema-ref-no-deref` kliendi mock nõuab sõnaselgelt
valitud vanemat elutsüklit. Selle läbimine tõendab turvalist `$ref` käsitlemist, mitte juulikuu juhtmeprotokolli
tuge. Draiver salvestab selle erandi koos muude juhtmeprotokolli tõenditega.

## Uuendatud puudujääkide maatriks

Iga rida säilitab ülevaates kasutatud valdkonna sõnastuse. Ülevaates toodud reanumbrid viitavad
auditeeritud sissekandele.

| Spetsifikatsiooni valdkond | Varem | Nüüd | Tõendid | Allesjäänud probleem või takistus |
| --- | --- | --- | --- | --- |
| Kaasaegne päringukest ja versioonivead | OK | OK | Kommenteeritud päringukest failis [esimene server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontrollid `-32022` abil `supported`/`requested` | Puudub |
| Kas klient peab esmalt avastama? | VALE | OK | [Inspektor](../03-GettingStarted/13-mcp-inspector/README.md) ütleb nüüd „see klient avastab esmalt“ ja näitab kahte kehtivat esimest päringut; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) saadab `tools/list` esimese kaasaegse päringuna viies keeles | Puudub |
| Identiteediväljad ja autentimine | VASTUOLULINE | OK | [Turvalisus](../02-Security/README.md) ja [Põhimõisted](../01-CoreConcepts/README.md) on ühel meelel: identiteet on SHOULD-soovitus ja näidiskonventsioon. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Puudub |
| Stdio ühilduvus ja varuvariant | PEALISKAUDNE | OK | Külmutatud vastaspooled failis [õppetund 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testi, sealhulgas kaugvaatluste kaitsemeetmed) ning TypeScripti, C,#, Rusti ja Java pordid. Õiguste vead hoitakse varuvariandi kasutamisest eraldi | Kaugvaatlused ei tõenda juulikuu hostitud toe olemasolu |
| Seansse pole; serveri väljastatud tunnused | OK | OK | „Nõude pileti“ sõnastus failis [3.17](../03-GettingStarted/17-stateless-core/README.md); helistaja A tunnus keelatakse helistajale B failis [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Puudub |
| Nõutud HTTP-päised ja aegunud GET | OK | OK | Negatiivsete päiste juhtumeid kasutatakse uuesti failis [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), sealhulgas `test_tools_list_without_mcp_name_passes` | Puudub |
| Kohandatud parameetrite peegeldamine ja lüüsi poliitika | PEALISKAUDNE | OK | [Lüüsilabor](../05-AdvancedTopics/mcp-gateway-policy/README.md): kommenteeritud mittesalajane `region`, kehtivad/ja kehtetud annotatsioonid, keha mittevastavus; Python (44 testi) ja [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Valikulist APIM-i poliitikat ei rakendata aktiivses lüüsis (KONTROLLIMATA; tasulisi ressursse pole) |
| Serveri saadetud SSE-vastus kadus, korduskatsed | PEALISKAUDNE | OK | Lüüsi kadunud vastuse testid (uus päringu ID ei korda kirjutustoimingut); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [reaalajas jäljed](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Reaalajas jäljed kasutavad mälusiseseid transpordikihte |
| Tellimused ja päringu teavitused | PEALISKAUDNE | OK | [Õppetund 3.19](../03-GettingStarted/19-subscriptions/README.md): kinnitus, filter, tellimuse ID, katkestamine ja uuesti kuulamine, `test_graceful_close_then_relisten_and_refetch`; [juhtmekihi salvesti](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | ainult Python |
| Vahemälu väljad ja stabiilne tööriistade järjestus | OK | OK | 3.17 kontrollid; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Puudub |
| Privaatne vahemälu, lehekülgede kaupa laadimine, prompt-vahemälu ökonoomika | PEALISKAUDNE | OK | [Vahemälulabor](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: külma/sooja/ja aegunud tabamuste arv, erinevad kursorid, helistaja vahetus, üks `listChanged` kehtetuks tunnistamine, MRTR-i ei salvestata kunagi vahemällu, prompti prefiksi stabiilsust mõõdetakse eraldi); [TypeScripti port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompti prefiksi stabiilsust mõõdetakse baitides, mitte teenusepakkuja vahemälu tabamustena |
| Ressursi- ja reserveeritud vead | OK | OK | Vigade kiirviide dokumendis [2026-07-28 juhendis](../01-CoreConcepts/mcp-2026-07-28.md) käsitleb `-32021`, vana serveri `-32002` ja reserveeritud vahemikku | Puudub |
| Eemaldatud meetodid ja aegunud logimine | OK | OK | Viide logitasemele teatmekaardil; `ping` ja `logging/setLevel` tagastamine `404` koos `-32601` asukohas [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Puudub |
| Jälgede levitamine MCP-hüppel | PEALISKAUDNE | OK | W3C `traceparent`/`tracestate`/`baggage` lüüsitestide väited; korreleeritud jäljed kahe protsessi vahel [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Eksporditaustaprogrammi ei käivitata |
| MRTR ja `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) lükkab tundmatu väärtuse tagasi ja piirab väite „puudumine tähendab täielikkust” varasemate partneritega | Puudub |
| URL-režiimis päringute esitamine | PEALISKAUDNE | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): täpne sihtkoht, nõusolek, eellaadimise puudumine, kaadrites pole saladusi, tulemuse korduspäring, puudub `elicitation/complete`; Java pariteet [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Brauserit ei käivitata; sihtkoht on loopback-testseade |
| Juured/Valimivõtt kui ühilduvuskontseptsioonid | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) säilitab URL-i ja ümbersuunamise; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) esitab selgesõnalised argumendid; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) on „Kutsu mudel otse välja” | Puudub |
| Üldine laienduse läbirääkimine | PEALISKAUDNE | OK | Sama päring laiendusega ja ilma selleta asukohas [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ja [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA mittetoetamise varuvariant | Puudub |
| Laienduse väljalaskepoliitika | AEGUNUD | OK | Eksperimentaalne, beeta ja stabiilne ning paketi-, juhtme- ja hostipoolne tugi dokumendis [2026-07-28 juhendis](../01-CoreConcepts/mcp-2026-07-28.md) | Puudub |
| Asünkroonsed ülesanded | PEALISKAUDNE | OK | [Ülesannete labor](../05-AdvancedTopics/mcp-tasks/README.md): vabatahtlik lubamine, kohene päring või ülesanne, taaskäivitus, intervalliga päring koos juhusliku viivitusega, `tasks/update`, lõpptulemus, tühistamiskavatsus, vale kutsuja; Python (21 testi) ja C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Ülesannete spetsifikatsioon fikseeritud versiooniga asukohas `ext-tasks@cc9aaac`; TypeScripti ega Rusti ülesannete laborit pole |
| MCP rakendused | OK | OK | Hosti võrdlus ilma kasutajaliideseta asukohas [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Puudub |
| Ettevõtte hallatav autentimine ja M2M-laiendus | PUUDUB | OK | [Ettevõtte valikmoodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md): seitse HTTP-transkripti, Python (33 testi) ja TypeScript (13); kolm eri sihtrühma, vale sihtrühma tagasilükkamine ja mittetoetamise varuvariant | Ainult kohalikud väljastajad: päris Entra ja Okta, SAML-väited ning testseadme `server/discover` on KINNITAMATA |
| Oskused, serverikaardid, sündmused | PUUDUB | OK | [Võrdlusleht](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) etapi ja kuupäevaga; üks piiratud valikmoodul asukohas [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testi); kaartide ja oskuste kontrollid asukohas [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Oskusi testitakse ainult hosti poolel |
| OAuth, ressursi metaandmed, CIMD/DCR | OK | OK | Registreerimise järjekord on kirjas asukohas [Turvalisus](../02-Security/README.md); DCR-i varuvariandi test on alles jäetud | Puudub |
| RFC 9207 segiajamise kontrollid | OK | OK | Õppetund seostab `flow.test.ts` juhtumi ja nimetab kolm väljastajat | Puudub |
| Ulatused ja tugevam autentimine | PEALISKAUDNE | OK | Ulatused ühendatakse, korduskatsed on piiratud, keeldumine säilitab olemasoleva juurdepääsu: lüüsi tugevama autentimise testid | PKCE brauserivoogu pole (KINNITAMATA) |
| Värskendustõendid ja teepõhine väljastaja tuvastamine | PEALISKAUDNE | OK | Teepõhise väljastaja tuvastamise järjekord ja keeldutud värskendustõend ettevõtte testides; kumbki ei laienda juurdepääsu | Puudub |
| Tõendi edastamine, asenduskasutus, SSRF, käepideme vargus | OK | OK | „Olekukäepideme kaaperdamine” tänapäevaste lõpp-punktide puhul asukohas [Turvalisus](../02-Security/README.md) | Puudub |
| Tööriista mürgitamine, sisestatud tööriistaväljund, tarneahel | PEALISKAUDNE | OK | Võrguühenduseta värav asukohas [avasta-vs-usaldus](../06-CommunityContributions/discover-vs-trust/README.md): muudetud kirjeldus nõuab uut heakskiitu, väljund jääb andmeteks; tööriistadisaini kontrollid | Puudub |
| Registri/avastamine/avaldamine | PEALISKAUDNE | OK | Kohalik `server.json` valideeritud fikseeritud skeemi alusel; paketi identiteet ja nimeruum kooskõlastatud; avalikku esitamist pole | Puudub |
| Inspektor, lepingud ja regressioon | PEALISKAUDNE | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) sisaldab nüüd 32 nõutavat SDK kliendi stsenaariumi ja 37 nõutavat testserveri stsenaariumi, säilitatud juhtmekirjeid ning mõlema rolli täpse veaga negatiivseid kontrolle; [järeltestide tulemused](#conformance-follow-up-december-5) | Kanooniline server säilitab 29 kontrolli, mille sildiks on `not implemented in lesson scope`; testseadme puhas tulemus ei tõenda selle vastavust. Üks ülesvoolu kliendi testasendus on selgesõnaliselt pärandversioon; see draiver ei toeta seitset teabestsenaariumi. Inspector 2.17.0 jääb KINNITAMATA |
| Mastaapimine, serverita lahendused ja kulud/latentsus | PEALISKAUDNE | OK | [Kahe koopia labor](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): eraldi protsessid, jagatud andmesalv, taaskasutatud koopia, latentsus ja korreleeritud jäljed (7 testi) | ACA juurutus on valikuline valikmoodul, seda ei käivitata (KINNITAMATA; tasuline) |
| Tööriistade disain ja struktureeritud tulemused | PEALISKAUDNE | OK | [Tööriistade disain](../08-BestPractices/tool-design/README.md) (37 testi): massiivi- ja skalaarväljundid, skeemiviga, piiratud kompositsioon, ainult kohalik `$ref` | Mudeli tööriistavalik kasutab deterministlikku testasendust, mitte pärismudelit |
| Tühi lehekülgede kursori väärtus | OK | OK | Tühje ja puuduvad kursori väärtusi testitakse eraldi asukohas [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Puudub |
| Keeleülene migratsioon | VASTUOLULINE | OK | Üks [jagatud juhtmetranskripti](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kaart](../../../03-GettingStarted/20-migrate-legacy-peer/cards) keele kohta; [võimekusmaatriks](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) koos [kuupäevastatud Learn-i jäädvustustega](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ja eeldatavalt toetamata tänapäevase proovipäringuga | Go ja Ruby on ainult võrdlusmärkused; Foundry majutatud versioonid jäävad KINNITAMATA |
| Kaastööliste juhised ja tõendite ajakohasus | AEGUNUD | OK | [AGENTS.md](../AGENTS.md) kasutab vahemikku 00–12, C# 2.4.1 rida ja selgesõnalist asendamisreeglit | Puudub |

## Normatiivse kontrollnimekirja katvus

| Kontrollnimekirja punkt | Õppetund | Test | Tulemus |
| --- | --- | --- | --- |
| M1 Seansse pole; käepidemed ei anna autoriseerimist | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Turvalisus](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (kutsujale B keelatakse kutsuja A käepideme kasutamine); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testitud |
| M2 Initsialiseerimist pole; iga päringu `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [esimene server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testitud |
| M3 `server/discover`; stdio-proovi reeglid | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ja pordid | Testitud |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testitud (Python) |
| M5 Puudub `ping`/`logging/setLevel`; iga päringu `logLevel` | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testitud |
| M6 Ülesanded lubatakse vabatahtlikult; hanki/uuendus/tühista | [Ülesannete labor](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testitud |
| M7 MRTR `input_required`, uus ID, läbipaistmatu seotud olek | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testitud |
| M8 `resultType`; tundmatu lükatakse tagasi; puuduv kehtib ainult vanemate partnerite puhul | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testitud |
| M9 SSE jätkamist pole; uus ID; rakenduse tasemel kordusesituse ohutus | [Lüüsi labor](../05-AdvancedTopics/mcp-gateway-policy/README.md), [külgprotsessid](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testitud |
| m1 Laienduse läbirääkimine | [Ülesannete labor](../05-AdvancedTopics/mcp-tasks/README.md), [Beeta valikmoodul](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testitud |
| m2 W3C jäljevõtmed asukohas `_meta` | [Lüüsi labor](../05-AdvancedTopics/mcp-gateway-policy/README.md), [kaks koopiat](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testitud |
| m3 Deterministlik `tools/list` järjekord | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testitud |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; mitte mandaadid | [Lüüsi labor](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testitud |
| m5 `ttlMs`/`cacheScope`; privaatsed vahemälud; TTL ei ole päringute ajastamine | [Vahemällu salvestamise labor](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testitud |
| m6 Puuduv ressurss `-32602`; aktsepteeri vana `-32002` | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testitud; aktsepteerimine `-32002` on õpetatud (vana ressursiserveri testseadet pole) |
| m7 RFC 9207 `iss` | [Turvalisus](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; ettevõtte testid | Testitud |
| m8 DCR `application_type` | [Turvalisus](../02-Security/README.md), [ettevõtte transkript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testitud |
| m9 Väljastajapõhiselt seotud mandaadid | [Turvalisus](../02-Security/README.md) | `flow.test.ts`; ettevõtte Python- ja TypeScripti testid | Testitud |
| m10 JSON Schema 2020-12; mis tahes JSON-väärtus; võrguta `$ref`; piiratud kompositsioon | [Tööriistade kujundus](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 väljundskeemi testid | Testitud |
| m11 Ei `elicitation/complete`; URL-režiim tundliku sisendi jaoks | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testitud |
| m12 Vigade jaotus | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` lüüs, `-32021` ülesanded, `-32022` 3.17 | Testitud; õpetatakse „ära kunagi väljasta `-32002` ega `-32042`“ |
| D1 Juured, proovivõtt, protokolli logimine | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Asendused testitud: selgesõnaline käepideme keelamine jaotises `test_advanced.py`; päringupõhine `logLevel` jaotises [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Asendused testitud; 2027-07-28 sobivuskuupäeva õpetatakse, kuid eemaldamist ei lubata |
| D2 Vana HTTP+SSE | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md) | Pärandvormingus tühi `404` jaotises `05-AdvancedTopics/tests/conftest.py` | Testitud |
| D3 Proovivõtt `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Puudub | Õpetatakse: praegu ei saada proovivõtuga ühtegi näidist |
| D4 DCR ainult ühilduvuse tagamiseks | [Turve](../02-Security/README.md) | DCR-i varuvariandi test alles hoitud | Testitud |
| PR 2710 arvulised piirid | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md) | Puudub | Õpetatakse: skeemigeneraatori parandus, millel pole käitusaegset mõju |
| SEP-2596 elutsükkel, SEP-1850 protsess | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md) | Puudub | Õpetatakse protsessina, mitte RPC-dena |
| SEP-2207 värskendustõendid | [Ettevõttekasutuse valikmoodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Värskendustõendi test tagasi lükatud | Testitud |
| SEP-2350 ulatuse kogumine | [Lüüsi labor](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Täiendava kontrolli testid | Testitud |
| SEP-2351 AS-i metaandmete järjestus | [Ettevõttekasutuse valikmoodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Väljastaja teekonna test | Testitud |
| PR 2463 loend = lubatud kogum, võib olla tühi | [2026-07-28 juhend](../01-CoreConcepts/mcp-2026-07-28.md), [vahemälu labor](../04-PracticalImplementation/caching/README.md) | Helistaja vahetamine jaotises `test_caching.py` | Õpetatakse; helistajapõhiseid loendeid katsetatakse, tühi lubatud loend mitte |
| Lehekülgede kaupa laadimine: tühi kursor, üks ulatus, juhuslikkus/viivitusega kordus | [Lehekülgede kaupa laadimine](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testitud |
| Tühistamine ja HTTP raamimine | [Protokolli funktsioonid](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tühi) | Testitud |
| SSE ühenduse elushoidmise päringud, `X-Accel-Buffering: no` | [Protokolli funktsioonid](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testitud |
| stdio elutsükkel, sulgemine, päringu-ID kordumatus | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [reaalajas](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-i sulgemise testid; päringu-ID test jaotises [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testitud |
| Vormidel pole saladusi; Roots ei kehtesta piiranguid; täitmised on piiratud 100-ga | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Raami sisestatud saladuste testid jaotises `test_url_mode.py` | Vorme testitakse; 100 piirangut õpetatakse (ükski kursuse näidis ei rakenda täitmist) |
| SEP-2484 on SEP-i kontrollvärav | [Vastavuse README](../.github/conformance/README.md) | Puudub | Õpetatakse |
| Laiendus: Apps (Stabiilne) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Olemasolev Appsi hostprojekt | Õpetatakse UI-ta hosti võrdlusega |
| Laiendus: EMA, Client Credentials (Stabiilne) | [Ettevõttekasutuse valikmoodul](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testitud (kohalikud väljastajad) |
| Laiendus: Tasks (Beeta) | [Tasksi labor](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` on ülesande ID; tühistamine ei tähenda lõpetamist | Testitud |
| Laiendus: Skills, Server Cards, Events (Beeta) | [Võrdlusleht](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testitud (valikmoodul) |
| Laiendus: eksperimentaalne | [Võrdlusleht](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Puudub | Õpetatakse: kinnita revisjonid, ainult valikmoodulid |

## Muudatuste kokkuvõte

| Lühike jaotis | Üksus | Mis muutus | Failid | Testid | Tulemus |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lünk 1: privaatne vahemällu salvestamine | Kahe põhiisikuga vahemäluklient; üks `listChanged` kehtetuks tunnistamine; MRTR-i ei salvestata kunagi vahemällu | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Läbitud |
| §1, §6.2 | Lünk 2: kuula ja taastu | Õppetund 3.19 kahe salvestatud voo, uuesti kuulamise ja toimingu võtmega | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Läbitud |
| §1, §6.3 | Lünk 3: püsivad Tasks-ülesanded | Tasksi labor Pythonis ja C-s# (2.4.1 Tasksi pakett) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Läbitud |
| §1, §6.5 | Lünk 4: lüüs | `x-mcp-header` peegeldamine, autentitud poliitika, täiendav kontroll ja W3C jälg | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Läbitud |
| §1, §6.7 | Lünk 5: migreerimise kontrollvärav | Õppetund 3.20 viie keele külmutatud partneritega | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Läbitud |
| §2 | SDK migreerimiskaardid | TypeScripti, Pythoni, C#, Rusti ja Java kaardid; Go/Ruby viitemärkus; taseme- ja tööriistamärkused | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Õppetunni 3.20 testikomplektid | Läbitud |
| §2, §4 | C# 2.4.1 | Pärast regressioonikäivitusi viidi kinnitused versioonilt 2.4.0 edasi; lisati Tasksi pakett | `.csproj` failid moodulites 03–05 | NuGeti testikomplektid | Läbitud |
| §3 | Lünga maatriksi read | Kõik 36 rida on nüüd korras, alles on märkused lahendamata küsimuste kohta | Vt [lünga maatriksit](#updated-gap-matrix) | Nagu loetletud | Läbitud |
| §4 | 3.18 valmisoleku kontroll | Kontroll ootab päris vastust; ühtegi väidet pole nõrgendatud | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 käivitamine | Läbitud |
| §4 | Java ja Rusti samaväärsus | Ainult põhifunktsioonidega Java 3.17/3.18 testandmestikud ja Java 3.20 vana partneri port; Rust 3.17 Discoveri valikuga | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maveni ja Cargo testikomplektid | Läbitud |
| §4 | Majutatud teenuse märkused | Foundry lehtedel on kirjas, et majutatud lõpp-punkti revisjoni pole tõendatud | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Puudub (proosa) | Valmis |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Vanad navigeerimissildid eemaldati, URL-id jäeti alles; elutsüklilaused kirjutati ümber | Õppetunni README-failid | Puudub (proosa) | Valmis |
| §5 | Reaalajas funktsioonid ja kõrvalprotsessid | „Küsi hiljem uuesti“, „anna teada, kui see muutub“, „anna teada, kuidas läheb“ kõrvuti; igaühe kohta üks tõrkejälg | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Läbitud |
| §6.4 | Nõusolek URL-režiimis | Vormi- ja URL-režiim, täpne sihtkoht, nõusolek, eelpäringute puudumine, tulemuse korduspäring | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Läbitud |
| §6.6 | Discover ei tähenda usaldust | Register, Server Cards `server/discover` ja `tools/list` võrdluses; kohalik `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Läbitud |
| §6.8 | Ettevõttekasutuse valikmoodul | Kasutaja delegeerimine, M2M, EMA ID-JAG, kolm sihtrühma, varuvariant | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Läbitud |
| §6.9 | Kaks koopiat | Eraldi protsessid, ühine salvestus, taaskasutatud koopia, latentsus ja jäljed | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Läbitud; ACA KONTROLLIMATA |
| §3 | Tööriistade kujundus | Struktureeritud tulemused ja skeemi turvalisus | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Läbitud |
| §3 | Beetalaiendused | Etappidega märgistatud võrdlus ja üks Events-valikmoodul | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Läbitud |
| §3, §7 | Vastavuse kontrollvärav | Kinnitatud kliendi- ja serveritestikomplektid; negatiivsed kontrollid; voogedastus/identiteedi/päritolu parandamine kanoonilises serveris | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [lüüs](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 kliendistsenaariumi, 37 testserveri stsenaariumi, mõlemad negatiivsed kontrollid ja lüüsi regressioonitestid | Testserveri testid läbivad puhtalt; õppetunni näidises on alles 29 selgesõnaliselt määratletud baastaseme kontrolli |
| §7 Hiljem | Kuupäevaga kaugvaatlused | Salvestati juuli avastuskontrolli tagasilükkamine ja eraldi valitud pärandühendus, millel lepiti kokku versioon 2025-06-18; mandaate ega tööriistakutseid ei kasutatud | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Viis `RemoteObservationTests` 25 testiga migreerimiskomplektis; ainult kohalikud partnerid ja alles hoitud raamid | Läbitud; juuli kaugtoe kohta väiteid ei esitata |
| §8 | Hõlmatus | Iga kontroll-loendi üksus on vastendatud | Vt [hõlmatust](#coverage-of-the-normative-checklist) | Nagu loetletud | Valmis |
| §0.7 | Kaastööjuhised | 00–12 ulatus, kuupäevastatud SDK tabel, asendamise reegel | [AGENTS.md](../AGENTS.md), [muudatuste logi](../changelog.md) | Puudub (proosa) | Valmis |
| §10 | Kogumi parandus | Tühi `pytest` moodulis 05 käivitab ainult mooduli testikomplekti | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 läbitud | Läbitud |

## Tegevuskava valmiskriteeriumid

| Etapp | Valmiskriteerium | Olek |
| --- | --- | --- |
| Praegu | Õppija teekonnal ei väideta, et alati toimub käepigistus või et esimene kutse kindlasti õnnestub | Täidetud: Inspector- ja kliendiõppetunnid kirjutati ümber; ühine transkript saadab `tools/list` esimese |
| Praegu | Vahemälu test nurjub, kui võtmed põhiisikute vahel ristuvad | Täidetud: `test_caching.py` partitsiooni- ja helistaja vahetamise testid |
| Praegu | CI määrab täpselt ülesvoolu versiooni, revisjoni ja stsenaariumi; negatiivne testandmestik paneb töö nurjuma | Täidetud: `conformance.yml` kinnitab versiooni, revisjoni ja nõuete kogumi; `broken_server.py` nurjub `sep-2575`. [GitHub Actionsi tõendid](#observed-github-actions) märgitud revisjonis |
| Praegu | .NET-i paik hinnatud | Täidetud: 2.4.1 üle vaadatud ja versioonipiirangud uuendatud |
| Järgmisena | Kaks eraldi voogu jäädvustatud | Täidetud: 3.19 juhtmesalvesti |
| Järgmisena | Ülesanne säilib kliendi taaskäivitamisel; ülesandeid ei kasutata ilma selgesõnalise lubamiseta | Täidetud: `test_tasks.py` |
| Järgmisena | Päise/sisu kooskõla ja identiteet kontrollitud | Täidetud: lüüsi testid |
| Järgmisena | Ükski test ei vaja tootmiskeskkonna mandaate | Täidetud: ainult kohalikud väljastajad, loopback-partnerid ja külmutatud andmed |
| Hiljem | Võimekuste maatriks tõenditega või iga lahtri kohta põhjendus UNVERIFIED | Täidetud: [võimekuste maatriks](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Hiljem | Kuupäevaga kaugvaatlused | Avaliku Learn-lõpp-punkti puhul täidetud: [UTC-ajamärgisega kaadrid ja taasesitus](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) eristavad eeldatavalt toetamata juulikuist kontrolli 2025-06-18 kataloogist. Foundry ja interaktiivsed hostid jäävad olekusse UNVERIFIED |
| Hiljem | Kontrollida Beta laiendusi ja 2027. aasta märtsi sihti pärast avaldamist | Lükatud edasi, kuni on olemas märgistatud stabiilne versioon, nagu ülesanne nõuab |

### Rakenduse vastuvõtukriteeriumide kooskõlastamine

Praeguse etapi serveri suitsutestide värav ei olnud kogu §3 soovitus.
Järeltegevus pakub stsenaariumiteadliku SDK kliendi ja kõik 32 nõutavat kliendi
stsenaariumi, eraldi kliendi CI-töö ja säilitatud tulemused.
[vastavuspiirangud](../.github/conformance/README.md#read-the-results-with-care)
eristavad endiselt täielikku testandmestiku katvust kanoonilisest korvserverist ning
toetamata teabesenaariume nõutavatest tõrgetest.

Varem avatud rakenduskirjed kooskõlastati nende commit'ide
ja käivitustõenditega. Tõlgete jälgimine jäetakse kasutaja soovil välja,
sest tõlked luuakse automaatselt.

## Lahendamata otsused ja vaikeväärtused

Hooldajad peaksid need vaikeväärtused kinnitama.

1. **Nõutav koostalitlusvõime värav:** Python ja TypeScript. Kanooniline
   vastavuse siht on õppetüki 3.17 Pythoni server.
2. **Garanteeritud laiendused:** Apps (Stabiilne) ja Tasks (Beeta). Kõik muu on
   valikuline.
3. **Tasuline pilve juurutus:** valikuline valik, mitte hinnatav tulemus.
4. **Kõigi lahtrite kohta ei anta lubadust:** Java laienduste piirangud, kaks majutatud
   märkust ja puuduv Go moodul on kirjas võimekuste maatriksis.
5. **Vastavuse versioonipiirang:** Ülesandes nimetati versiooni v0.1.16, mis eelnes juuli
   nõuete kogumile. Värav kasutab versiooni `0.2.0-alpha.12` versioonil `c37eec8` koos
   `--requirements 2026-07-28`. Asenda see esimese stabiilse väljalaskega, mis
   sisaldab juuli nõuete kogumit.

### Hooldaja märkused

- TypeScript, C# ja Rust `Auto` langevad tagasi kasutama `initialize` pärast stdio
  `-32010`. Laborid kaitsevad selle madalama taseme variandi vastu; see kaitse on harjutus, mitte spetsifikatsiooni reegel. Ühtegi upstreami probleemi pole veel esitatud.
  Seda alandamist takistavad laborid; see kaitse on praktika, mitte spetsifikatsiooni reegel. Ühtegi upstreami probleemi pole veel esitatud.
- Sisemine npm-puhverserver esineb mõne lock-faili `resolved` URL-ides.
- Aspire'i ja Foundry näidised tõmbavad endiselt transitiivselt vanemaid MCP-pakette.
- `openai==3.61.0` (upstreami Dependaboti versioonipiirang) polnud ehitusmasina
  peeglis; mooduli 05 CI-installi ei saanud kohapeal korrata.
- markdownlint (vaikereeglid) ei näita baastasemega võrreldes uusi reeglirikkumisi, välja arvatud rea pikkus
  MD013, olemasolev baastase (ja üks MD034 failis) ja üks MD034 failis
  `08-BestPractices/tool-design/README.md`. Seda paljast e-posti aadressi hoitakse meelega:
  `test_lesson_readme_lists_every_fixture_request` kontrollib, et README
  sisaldab iga testandmestiku päringut täpselt sõna-sõnalt.

## UNVERIFIED üksused

| Üksus | Põhjus |
| --- | --- |
| Kohalikud Windowsi käitused Python 3.13.17-ga | Kohapeal oli saadaval ainult 3.13.14; vaadeldud Linuxi töövoog on seadistatud versioonile 3.13.17 |
| Avalikud npm-i ja PyPI taastamised | Taastamisel kasutati sisemist peeglit |
| Kliendivärava teabesenaariumid | Seitse rakendamata laienduse/väljalaskejärgset juhtumit säilitatakse toetamata juhtudena, neid ei arvestata juuli punktiarvestuses. Nõutud stsenaariume testitakse |
| Inspector 2.17.0 | Nõuab interaktiivset brauseriseanssi |
| APIM-i poliitika | Ei rakendatud; vajaks tasulist lüüsi |
| ACA kahe replikaga juurutus | Valikuline tasuline valik |
| Päris Entra või Okta, SAML, PKCE brauserivoog | Kavandatult ainult kohalikud väljastajad |
| Kohalikud Windowsi Rusti näidised, mis vajavad C-kompilaatorit | Kohalikus masinas pole kompilaatorit; nende näidiste CI-tööd läbisid määratud revisjoniga Linuxis |
| Mooduli 10 AI Toolkit hosti integreerimine | Selle võrguühenduseta näidise CI-töö läbis; see ei katseta päris AI Toolkit hosti |
| Foundry majutatud revisjonid ja koostalitlus interaktiivse hostiga | Kuupäevaga kaugvaatlus hõlmab ainult avalikku Learn-lõpp-punkti ja Pythoni SDK klienti; kasutusel polnud tenant-lõpp-punkti, päris mandaati, Inspectorit ega VS Code'i |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` päris partnerilt | Testikomplekt kasutab otse SDK-d; ükski külmutatud partner ei saada neid vigu, seega katab neid stub-transport |
| Tasks-i spetsifikatsioonist kaugemale `ext-tasks@cc9aaac` | Beeta laiendus võib muutuda |
| TypeScripti või Rusti Tasks; Rust 3.18; mitte-Pythoni tellimused | Ülesandes nõutud keeltest väljaspool |

## Tõlgete järeltegevus

Kasutaja soovil välja jäetud: tõlked luuakse automaatselt.
Tõlgitud faile ega tõlkekonfiguratsiooni ei muudetud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->