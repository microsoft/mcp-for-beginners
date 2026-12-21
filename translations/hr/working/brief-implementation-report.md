# Izvješće o provedbi: analiza nedostataka u produkciji

Ova lekcija cilja na [specifikaciju MCP-a od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Datum izvješća:** 2026-12-05.
**Sažetak:** „MCP za početnike: gdje trenutačni tečaj ne doseže produkcijsku razinu”,
revidirano `063e064` prema stabilnoj reviziji 2026-07-28.
**Osnova grane:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Opseg:** Izvori na engleskom u modulima 00–12, korijenski dokumenti i CI. Nijedna datoteka u
`translations/` ni `translated_images/` nije izmijenjena.

> [!NOTE]
> Ovo izvješće zamjenjuje izjave o otvorenim nedostacima u
> [inventaru migracije od 2026-07-28](mcp-2026-07-28-migration.md) ondje gdje se ta dva dokumenta
> ne podudaraju. Taj je inventar ostavljen nepromijenjen kao povijest revizije s datumom.

## Kako čitati rezultate

**Nedostajući klijentski/poslužiteljski preduvjet sada je implementiran.** Usklađivanje plana
provedeno 5. prosinca pokazalo je da je izvorni preduvjet testirao samo poslužitelje. Naknadna izmjena
dodaje svih 32 obvezna uzvodna klijentska scenarija i negativni klijent, uz
sačuvane dokaze. Svih 36 redaka matrice ima status OK prema nastavnim/kriterijima
u nastavku, što nije potvrda spremnosti za produkciju. Popravljeno je pet kanonskih
pogrešaka poslužitelja; **29 ih je izričito označeno kao ne
implementirane u opsegu lekcije**.

- **Testirano** znači da je provjereni test obuhvatio ponašanje i prošao u
  okruženju navedenom u nastavku.
- **Objašnjeno** znači da lekcija objašnjava pravilo, ali nijedan primjer tečaja nema
  izvršivu površinu za njega. Naveden je razlog.
- **NEPROVJERENO** znači provjeru koja nije pokrenuta, uz navedeni razlog.
- Status OK u matrici nedostataka znači da je preporučena radnja iz sažetka
  provedena te da je njezina testna konfiguracija ili test prošao. To ne potvrđuje svaku
  implementaciju u tečaju.

## Okruženje

| Alat | Korištena verzija | Cilj repozitorija |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (nije dostupan na računalu za izgradnju; NEPROVJERENO za točnu zakrpu) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Uzvodna provjera sukladnosti | `@modelcontextprotocol/conformance@0.2.0-alpha.12` na `c37eec8` | Pogledajte [zabilježenu verziju sukladnosti](#open-decisions-and-defaults) |

Sva lokalna pokretanja provedena su u sustavu Windows 11. Paketi su dohvaćeni putem internog zrcala, stoga
javno dohvaćanje s npm-a ili PyPI-ja NIJE PROVJERENO.

Gore navedeno lokalno okruženje razlikuje se od
[zabilježenih izvođenja GitHub Actionsa](#observed-github-actions).
[Datirane udaljene provjere](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
upotrebljavale su istog Python klijenta, bez vjerodajnica i poziva alata.

## Reprodukcija odjeljka 10

| Naredba | Rezultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testova uspješno, uključujući prihvaćanje Origin vrijednosti localhost/127.0.0.1 i odbijanje Origin vrijednosti s vanjskog podrijetla |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testova uspješno |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 uspješno |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 uspješno |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 uspješno |

Svih pet naredbi ponovno je pokrenuto 5. prosinca nakon izmjena udaljenih provjera.
Nakon izmjene loopback Origin vrijednosti ponovno su pokrenuti testovi protokola 3.17 i oba uzvodna
pokretanja poslužitelja: nastavni poslužitelj ima 29 poznatih, 0 neočekivanih i 0 zastarjelih
provjera osnovne linije, a referentna testna konfiguracija prolazi svih 37 obveznih scenarija
bez osnovne linije. Prošireni paket migracije zasebno je prošao **25 testova,
21 podtest**; njegovih pet testova provjera upotrebljava samo loopback ili zamrznute okvire.

Sonda spremnosti HTTP-a 3.18 više ne istječe pri prvom hladnom pokretanju. Popravak je
u [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
nijedna tvrdnja nije oslabljena.

### Primjeri CI-ja i jezični paketi

Izvršitelj primjera je [`samples_ci.py`](../../../.github/scripts/samples_ci.py), a pokreće ga
. Njegovi jedinični testovi prolaze [`samples.json`](../../../.github/samples.json). (55 uspješnih,
uključujući odabir izvanmrežnog paketa migracije kada se promijeni udaljeno snimanje).
To su rezultati pojedinačnih paketa, a ne prolaznost cijelog tečaja.

| Ekosustav | Rezultat | Nije pokrenuto i razlog |
| --- | --- | --- |
| npm (TypeScript) | Prolaz | Nema |
| pip (Python) | Prolaz | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEPROVJERENO (potreban je domaćin AI Toolkita). Naredba paketa modula 05 prolazi (33 uspješna), no instalacija CI-ja NIJE PROVJERENA jer zrcalo kasni `openai==3.61.0`, uzvodna oznaka Dependabota |
| NuGet (.NET) | Prolaz | Nema |
| Maven (Java) | Prolaz | Nema |
| Cargo (Rust) | Prolaz | `03-llm-client` a `06-http-streaming` HTTP poslužitelju za `ring`/`aws-lc-sys`je potreban C prevoditelj; NIJE PROVJERENO na ovom računalu |
| Uzvodna provjera sukladnosti | Naknadna lokalna pokretanja: prolaze 32 obvezna klijentska scenarija (402 provjere); prolazi 37 obveznih scenarija poslužitelja testne konfiguracije; obje negativne kontrole padaju točno prema očekivanjima; kanonski poslužitelj ima 29 poznatih, 0 neočekivanih i 0 zastarjelih pogrešaka | Raniji GitHub Actions na `def2bac38` obuhvatio je samo poslužitelje i 34 kanonske pogreške; ne potvrđuje naknadnu izmjenu |

Običan `pytest` u `05-AdvancedTopics` služio je za prikupljanje mapa laboratorijskih vježbi
rekurzivno, pri čemu se nazivi `client.py` i `server.py` preklapaju.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) sada ograničava to
na paket modula, kao u CI naredbi. Laboratorijske vježbe zadržavaju vlastite
`unittest` naredbe.

### Zabilježeni GitHub Actions

Pokretanje [provjere sukladnosti](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
uspješno je dovršeno **2026-12-05 u 01:58:02 UTC** za
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Njegovi zapisnici pokazuju:

- Kanonski poslužitelj: 34 poznate pogreške u osnovnoj liniji, 0 neočekivanih, 0 zastarjelih.
- Poslužitelj testne konfiguracije: nijedna obvezna provjera nije pala.
- Negativna testna konfiguracija: izlazni kod 1 točno za tri očekivane provjere verzije.

Pokretanje [primjera CI-ja](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
za istu reviziju uspješno je dovršeno **2026-12-05 u 02:08:12 UTC**:
svih **58 zadataka** uspjelo je (odabir i 57 oglednih zadataka). To uključuje
TypeScript testove autentikacije, upravljačke programe wire protokola, Python/ugovore za .NET i/Rust pakete.
Tijek rada izvršen je na `ubuntu-24.04`; pet jezičnih zadataka lekcije 3.20, uključujući
nove testove izvanmrežnih provjera udaljenog ponašanja, uspješno prošlo. To su rezultati
zadataka tijeka rada, a ne prolaznost testnih slučajeva cijelog tečaja.

Ova pokretanja zamjenjuju ranije dokaze na `da9ffd081`, uključujući prethodnu napomenu izvješća o
Linux provjeri na čekanju. Potvrđuju samo navedenu reviziju;
ni zadatak u redu čekanja ni uspjeh ranije revizije ne potvrđuju noviju predaju.

### Naknadna provjera sukladnosti, 5. prosinca

Novi [klijentski preduvjet](../.github/conformance/README.md#sdk-client-and-negative-client)
nema osnovnu liniju pogrešaka. Prolaze sva 32 obvezna scenarija, uključujući
negativne slučajeve izdavatelja, podizanje razine opsega, metapodatke, zrcaljenje zaglavlja i MRTR.
Sedam dodatnih informativnih scenarija izričito nije podržano ovim
upravljačkim programom, a njihove uzvodne pogreške zadržane su zasebno.

Klijent s nedostajućim metapodacima pada samo na
`request-metadata:sep-2575-client-populates-meta`. Sedam testova izvršitelja obuhvaća
nedostajuće rezultate, neočekivane uspjehe i pogrešne pogreške. Dva testa sa stvarnim pristupnikom
obuhvaćaju popravljeni tok pretplate i metapodatke identiteta. Svih pet naredbi iz §10
zadržava zabilježene brojke uspješnih testova nakon izmjena.

Kanonska osnovna linija smanjila se s 34 na 29 nakon popravka međuspremnjenih odgovora listen
i dodavanja metapodataka verzije replike te dopuštanja Origin vrijednosti samo s loopbackom
u jezičnim HTTP priključcima 3.17.
Svaka preostala stavka označena je kao `not implemented in lesson scope`;
primjer košarice s dva alata ne izlaže te mogućnosti uzvodne testne konfiguracije.
Zasebno, puna referentna testna konfiguracija prolazi svih 37 obveznih scenarija poslužitelja
bez osnovne linije. Taj rezultat testne konfiguracije ne potvrđuje ogledni primjer lekcije.

Prikvačeni `json-schema-ref-no-deref` klijentski mock zahtijeva izričit odabir
starijeg životnog ciklusa. Njegov prolaz dokazuje sigurno `$ref` rukovanje, a ne podršku za srpanjski wire protokol
. Upravljački program bilježi tu iznimku uz ostale dokaze o wire protokolu.

## Ažurirana matrica nedostataka

Svaki redak zadržava formulaciju sažetka za to područje. Brojevi redaka u sažetku odnose se
na revidiranu predaju.

| Područje specifikacije | Prije | Sada | Dokazi | Preostalo ili zapreka |
| --- | --- | --- | --- | --- |
| Suvremeni omot zahtjeva i pogreške verzije | OK | OK | Označeni omot u [prvom poslužitelju](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) provjere `-32022` s `supported`/`requested` | Nema |
| Mora li klijent prvi otkriti? | NETOČNO | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) sada kaže „ovaj klijent prvi otkriva” i prikazuje dva valjana prva zahtjeva; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) šalje `tools/list` kao prvi suvremeni zahtjev u pet jezika | Nema |
| Polja identiteta nasuprot autentikaciji | NEDOSLJEDNO | OK | [Security](../02-Security/README.md) i [Core Concepts](../01-CoreConcepts/README.md) slažu se: identitet je SHOULD i konvencija oglednog primjera. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Nema |
| Kompatibilnost stdio i rezervni način rada | POVRŠNO | OK | Zamrznuti ravnopravni sustavi u [lekciji 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testova, uključujući zaštitne provjere udaljenog ponašanja) te priključke za TypeScript, C#, Rust i Java. Pogreške dopuštenja odvojene su od rezervnog načina rada | Udaljena opažanja ne potvrđuju podršku srpanjskog izdanja na hostiranom okruženju |
| Nema sesija; ručke koje izdaje poslužitelj | OK | OK | Formulacija „ticket za preuzimanje zahtjeva” u [3.17](../03-GettingStarted/17-stateless-core/README.md); ručka pozivatelja A odbijena je pozivatelju B u [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nema |
| Obvezna HTTP zaglavlja i zastarjeli GET | OK | OK | Negativni slučajevi zaglavlja ponovno upotrijebljeni u [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), uključujući `test_tools_list_without_mcp_name_passes` | Nema |
| Zrcaljenje prilagođenih parametara i pravila pristupnika | POVRŠNO | OK | [Laboratorijska vježba pristupnika](../05-AdvancedTopics/mcp-gateway-policy/README.md): označeno, bez tajni `region`, valjane/i nevaljane napomene, nepodudaranje tijela; Python (44 testa) i [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Neobavezno pravilo APIM-a nije primijenjeno na aktivni pristupnik (NEPROVJERENO; nema plaćenih resursa) |
| Izgubljeni SSE odgovor, ponovni pokušaji | POVRŠNO | OK | Testovi izgubljenog odgovora pristupnika (novi ID zahtjeva ne ponavlja zapisivanje); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [trase u stvarnom vremenu](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Trase u stvarnom vremenu koriste transportne mehanizme u memoriji |
| Pretplate nasuprot obavijestima o zahtjevu | POVRŠNO | OK | [Lekcija 3.19](../03-GettingStarted/19-subscriptions/README.md): potvrda, filtar, ID pretplate, prekid i ponovno slušanje, `test_graceful_close_then_relisten_and_refetch`; [snimač wire prometa](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | samo za Python |
| Polja predmemorije i stabilan redoslijed alata | OK | OK | provjere 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Nema |
| Privatna predmemorija, straničenje, ekonomika predmemorije upita | POVRŠNO | OK | [Laboratorijska vježba predmemoriranja](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: hladna/topla/istekla brojanja, različiti pokazivači, promjena pozivatelja, jedno `listChanged` poništavanje valjanosti, MRTR se nikad ne predmemorira, stabilnost prefiksa upita mjeri se zasebno); [Priključak za TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilnost prefiksa upita mjeri se u bajtovima, a ne u pogocima predmemorije davatelja usluge |
| Pogreške resursa i rezerviranog raspona | U REDU | U REDU | Brzi pregled pogrešaka u [vodiču od 28. 7. 2026.](../01-CoreConcepts/mcp-2026-07-28.md) obuhvaća `-32021`, stari poslužitelj `-32002` i rezervirani raspon | Nema |
| Uklonjene metode i zastarjelo bilježenje | U REDU | U REDU | Napomena o razinama zapisivanja na referentnoj kartici; `ping` i `logging/setLevel` povratak `404` s `-32601` u [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nema |
| Prosljeđivanje tragova na MCP skoku | POVRŠNO | U REDU | W3C `traceparent`/`tracestate`/`baggage` tvrdnje u testovima pristupnika; korelirani tragovi između dvaju procesa u [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Ne pokreće se pozadinski izvoznik |
| MRTR i `resultType` | U REDU | U REDU | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) odbacuje nepoznatu vrijednost i ograničava značenje „izostanak znači potpuno” na ranije ravnopravne sustave | Nema |
| Elicitation u URL načinu rada | POVRŠNO | U REDU | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): točno odredište, pristanak, bez prethodnog dohvaćanja, bez tajne u okvirima, ponovni pokušaj za ishod, bez `elicitation/complete`; paritet s Javom [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Ne pokreće se preglednik; odredište je povratna petlja u testnoj konfiguraciji |
| Korijeni/Uzorkovanje kao koncepti kompatibilnosti | U REDU | U REDU | [3.14](../03-GettingStarted/14-sampling/README.md) zadržava svoj URL i preusmjeravanje; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) najprije navodi izričite argumente; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) je „Izravno pozivanje modela” | Nema |
| Općenito pregovaranje o proširenjima | POVRŠNO | U REDU | Isti zahtjev s proširenjem i bez njega u [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) i [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); zamjenski postupak EMA-e za nepodržavanje | Nema |
| Pravila izdavanja proširenja | ZASTARJELO | U REDU | Eksperimentalno, Beta i Stabilno te podrška za paket, protokol i host u [vodiču od 28. 7. 2026.](../01-CoreConcepts/mcp-2026-07-28.md) | Nema |
| Asinkroni zadaci | POVRŠNO | U REDU | [Laboratorijska vježba Tasks](../05-AdvancedTopics/mcp-tasks/README.md): uključivanje po izboru, trenutačno naspram zadatka, ponovno pokretanje, anketiranje s nasumičnim odmakom, `tasks/update`, konačni rezultat, namjera otkazivanja, pogrešan pozivatelj; Python (21 test) i C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Specifikacija Tasks prikvačena je na `ext-tasks@cc9aaac`; nema laboratorijske vježbe Tasks za TypeScript ni Rust |
| MCP Apps | U REDU | U REDU | Usporedba s hostom bez sučelja u [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nema |
| Proširenje za upravljanu autentifikaciju i M2M u poduzećima | NEDOSTAJE | U REDU | [Izborna tema za poduzeća](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sedam HTTP transkripata, Python (33 testa) i TypeScript (13); tri različite ciljane skupine, odbijanje pogrešne ciljane skupine i zamjenski postupak za nepodržavanje | Samo lokalni izdavatelji: stvarni Entra i Okta, SAML tvrdnje i fixtureov `server/discover` NISU PROVJERENI |
| Vještine, kartice poslužitelja, događaji | NEDOSTAJE | U REDU | [Stranica za usporedbu](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) s fazom i datumom; jedna ograničena izborna tema u [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testova); provjere kartica i vještina u [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Vještine se testiraju samo na strani hosta |
| OAuth, metapodaci resursa, CIMD/DCR | U REDU | U REDU | Redoslijed registracije naveden je u [Sigurnost](../02-Security/README.md); zadržan je test zamjenskog postupka za DCR | Nema |
| Provjere zabune u RFC-u 9207 | U REDU | U REDU | Lekcija vodi do `flow.test.ts` slučaja i navodi tri izdavatelja | Nema |
| Opsezi i pojačana autentifikacija | POVRŠNO | U REDU | Unija opsega, ograničeni ponovni pokušaji, odbijanje zadržava postojeći pristup: testovi pojačane autentifikacije pristupnika | Nema tijeka preglednika s PKCE-om (NIJE PROVJERENO) |
| Žetoni za osvježavanje i otkrivanje izdavatelja na temelju putanje | POVRŠNO | U REDU | Redoslijed otkrivanja izdavatelja s putanjom i odbijeni žeton za osvježavanje u testovima za poduzeća; nijedno ne proširuje pristup | Nema |
| Prosljeđivanje žetona, zamjenik, SSRF, krađa ručice | U REDU | U REDU | „Otmica ručice stanja” za moderne krajnje točke u [Sigurnost](../02-Security/README.md) | Nema |
| Trovanje alata, umetnuti izlaz alata, lanac opskrbe | POVRŠNO | U REDU | Izvanmrežni prolaz u [otkrij-naspram-vjeruj](../06-CommunityContributions/discover-vs-trust/README.md): promijenjeni opis zahtijeva novo odobrenje, izlaz ostaje podatak; provjere dizajna alata | Nema |
| Registar/otkrivanje/objavljivanje | POVRŠNO | U REDU | Lokalno `server.json` provjereno prema prikvačenoj shemi; identitet paketa i imenski prostor usklađeni; nema javnog podnošenja | Nema |
| Inspector, ugovori i regresija | POVRŠNO | U REDU | [`conformance.yml`](../../../.github/workflows/conformance.yml) sada uključuje 32 obvezna scenarija SDK klijenta i 37 obveznih scenarija poslužitelja fixturea, sa sačuvanim zapisima protokola i negativnim kontrolama s točnim pogreškama za obje uloge; [rezultati naknadne provjere](#conformance-follow-up-december-5) | Kanonski poslužitelj zadržava 29 provjera označenih `not implemented in lesson scope`; čisti rezultat fixturea ne potvrđuje sukladnost. Jedan uzvodni lažni klijent izričito je naslijeđen; sedam informativnih scenarija ovaj upravljački program ne podržava. Inspector 2.17.0 i dalje NIJE PROVJEREN |
| Horizontalno skaliranje, bez poslužitelja i troškovi/latencija | POVRŠNO | U REDU | [Laboratorijska vježba s dvije replike](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): zasebni procesi, zajednička pohrana, ponovno uključena replika, latencija i korelirani tragovi (7 testova) | Uvođenje ACA-e izborno je i ne provodi se (NIJE PROVJERENO; uz naknadu) |
| Dizajn alata i strukturirani rezultati | POVRŠNO | U REDU | [Dizajn alata](../08-BestPractices/tool-design/README.md) (37 testova): izlazi polja i skalarne vrijednosti, pogreška sheme, ograničena kompozicija, samo lokalno `$ref` | Odabir alata modela koristi deterministički lažni objekt, a ne aktivni model |
| Prazan pokazivač stranice | U REDU | U REDU | Prazni i izostavljeni pokazivači testiraju se zasebno u [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nema |
| Migracija između jezika | NEDOSLJEDNO | U REDU | Jedan [zajednički transkript protokola](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kartice](../../../03-GettingStarted/20-migrate-legacy-peer/cards) po jeziku; [matrica mogućnosti](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) s [datiranim snimkama zaslona Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) i očekivanim nepodržanim modernim ispitivanjem | Go i Ruby samo su referentne bilješke; hostane revizije Foundryja i dalje NISU PROVJERENE |
| Upute za suradnike i ažurnost dokaza | ZASTARJELO | U REDU | [AGENTS.md](../AGENTS.md) koristi 00–12, redak C# 2.4.1 i izričito pravilo zamjene | Nema |

## Pokrivenost normativnog kontrolnog popisa

| Stavka kontrolnog popisa | Lekcija | Test | Rezultat |
| --- | --- | --- | --- |
| M1 Nema sesija; ručice nisu ovlaštenje | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sigurnost](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (pozivatelju B uskraćena je ručica pozivatelja A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testirano |
| M2 Nema initialize; po zahtjevu `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [prvi poslužitelj](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testirano |
| M3 `server/discover`; pravila ispitivanja stdio sučelja | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) i priključci | Testirano |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testirano (Python) |
| M5 Nema `ping`/`logging/setLevel`; po zahtjevu `logLevel` | [vodič od 28. 7. 2026.](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testirano |
| M6 Tasks se uključuje po izboru; dohvaćanje/ažuriranje/otkazivanje | [Laboratorijska vježba Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testirano |
| M7 MRTR `input_required`, novi ID, neprozirno ograničeno stanje | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testirano |
| M8 `resultType`; nepoznato se odbacuje; izostanak samo za starije ravnopravne sustave | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testirano |
| M9 Nema nastavka SSE-a; novi ID; sigurnost ponovne reprodukcije na razini aplikacije | [Laboratorijska vježba pristupnika](../05-AdvancedTopics/mcp-gateway-policy/README.md), [prateći procesi](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testirano |
| m1 Pregovaranje o proširenjima | [Laboratorijska vježba Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [Beta izborna tema](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testirano |
| m2 Ključevi praćenja W3C-a u `_meta` | [Laboratorijska vježba pristupnika](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dvije replike](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testirano |
| m3 Deterministički `tools/list` redoslijed | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testirano |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ne vjerodajnice | [Laboratorijska vježba pristupnika](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testirano |
| m5 `ttlMs`/`cacheScope`; privatne predmemorije; TTL nije anketiranje | [Laboratorijska vježba predmemoriranja](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testirano |
| m6 Nedostaje resurs `-32602`; prihvati staru verziju `-32002` | [vodič od 28. 7. 2026.](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testirano; prihvaćanje `-32002` obrađuje se u nastavi (nema fixturea starog poslužitelja resursa) |
| m7 RFC 9207 `iss` | [Sigurnost](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; testovi za poduzeća | Testirano |
| m8 DCR `application_type` | [Sigurnost](../02-Security/README.md), [transkript za poduzeća 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR-a; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testirano |
| m9 Vjerodajnice su vezane uz izdavatelja | [Sigurnost](../02-Security/README.md) | `flow.test.ts`; Python i TypeScript testovi za poduzeća | Testirano |
| m10 JSON Schema 2020-12; bilo koja JSON vrijednost; bez mreže `$ref`; ograničena kompozicija | [Dizajn alata](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testovi izlazne sheme 3.20 | Testirano |
| m11 Ne `elicitation/complete`; način rada s URL-om za osjetljiv unos | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testirano |
| m12 Raspodjela pogrešaka | [vodič od 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` pristupnik, `-32021` zadaci, `-32022` 3.17 | Testirano; poučava se „nikad ne emitirati `-32002` niti `-32042`” |
| D1 Korijeni, uzorkovanje, bilježenje protokola | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Testirane zamjene: izričito odbijanje rukovatelja u `test_advanced.py`; po zahtjevu `logLevel` u [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Zamjene su testirane; poučava se datum prihvatljivosti 2027-07-28, a ne obećanje uklanjanja |
| D2 Stari HTTP+SSE | [vodič od 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | naslijeđeni goli `404` u `05-AdvancedTopics/tests/conftest.py` | Testirano |
| D3 Uzorkovanje `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Nema | Poučava se: trenutačno nijedan uzorak ne šalje Sampling |
| D4 Kompatibilnost samo za DCR | [Sigurnost](../02-Security/README.md) | Zadržan je rezervni test DCR-a | Testirano |
| PR 2710 numerička ograničenja | [vodič od 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nema | Poučava se: ispravak generatora sheme bez površine izvođenja |
| Životni ciklus SEP-2596, proces SEP-1850 | [vodič od 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nema | Poučava se kao proces, a ne kao RPC-ovi |
| Tokeni za osvježavanje SEP-2207 | [Izborni sadržaj za poduzeća](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Odbijen test tokena za osvježavanje | Testirano |
| Akumulacija opsega SEP-2350 | [Vježba s pristupnikom](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testovi pojačane provjere | Testirano |
| Redoslijed metapodataka AS-a SEP-2351 | [Izborni sadržaj za poduzeća](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test izdavatelja s putanjom | Testirano |
| PR 2463 popis = autorizirani skup, može biti prazan | [vodič od 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [vježba predmemoriranja](../04-PracticalImplementation/caching/README.md) | Promjena pozivatelja u `test_caching.py` | Poučava se; provjeravaju se popisi po pozivatelju, ali ne i prazan autorizirani popis |
| Paginacija: prazan pokazivač, jedan opseg, nasumično kašnjenje/eksponencijalno čekanje | [Paginacija](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testirano |
| Otkazivanje i uokvirivanje HTTP-a | [Značajke protokola](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` prazan) | Testirano |
| SSE poruke za održavanje veze, `X-Accel-Buffering: no` | [Značajke protokola](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testirano |
| trajanje stdio-a, gašenje, jedinstvenost ID-a zahtjeva | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [u stvarnom vremenu](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testovi zatvaranja stdin-a; test ID-a zahtjeva u [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testirano |
| U obrascima nema tajni; Roots ne provodi ograničenja; dovršavanja ograničena na 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testovi tajni u okviru u `test_url_mode.py` | Obrasci su testirani; ograničenje od 100 se poučava (nijedan ogledni primjer tečaja ne implementira dovršavanje) |
| SEP-2484 je uvjet SEP-a | [README o sukladnosti](../.github/conformance/README.md) | Nema | Poučava se |
| Proširenje: Apps (Stabilno) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Postojeći projekt glavnog računala Apps | Poučava se usporedbom s glavnim računalom bez sučelja |
| Proširenje: EMA, vjerodajnice klijenta (Stabilno) | [Izborni sadržaj za poduzeća](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testirano (lokalni izdavatelji) |
| Proširenje: Tasks (Beta) | [Vježba Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` je ID zadatka; cancel ne znači dovršetak | Testirano |
| Proširenje: Skills, Server Cards, Events (Beta) | [Stranica za usporedbu](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testirano (izborno) |
| Proširenje: Experimental | [Stranica za usporedbu](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Nema | Poučava se: zaključajte revizije, samo izborni sadržaji |

## Sažetak promjena

| Kratki odjeljak | Stavka | Što se promijenilo | Datoteke | Testovi | Rezultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Nedostatak 1: privatno predmemoriranje | Klijent predmemorije s dva principal-a; jedno `listChanged` poništavanje; MRTR se nikad ne predmemorira | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Prolaz |
| §1, §6.2 | Nedostatak 2: slušanje i oporavak | Lekcija 3.19 s dva snimljena toka, ponovnim slušanjem i ključem operacije | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Prolaz |
| §1, §6.3 | Nedostatak 3: trajni Tasks | Vježba Tasks u Pythonu i C-u# (paket Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Prolaz |
| §1, §6.5 | Nedostatak 4: pristupnik | `x-mcp-header` zrcaljenje, autentificirana pravila, pojačana provjera i praćenje W3C-a | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Prolaz |
| §1, §6.7 | Nedostatak 5: migracijski uvjet | Lekcija 3.20 sa zamrznutim ravnopravnim klijentima na pet jezika | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Prolaz |
| §2 | Kartice za migraciju SDK-a | Kartice za TypeScript, Python, C#, Rust i Java; Go/referentna napomena za Ruby; napomene o razinama i alatima | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | paketi testova lekcije 3.20 | Prolaz |
| §2, §4 | C# 2.4.1 | Verzije su pomaknute s 2.4.0 nakon regresijskih pokretanja; dodan je paket Tasks | `.csproj` datoteke u modulima 03–05 | paketi testova NuGet | Prolaz |
| §3 | redci matrice nedostataka | Svih 36 redaka sada je OK uz napomene o preostalim stavkama | Pogledajte [matricu nedostataka](#updated-gap-matrix) | Kako je navedeno | Prolaz |
| §4 | Sonda spremnosti 3.18 | Sonda čeka stvarni odgovor; nijedna tvrdnja nije oslabljena | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Pokretanje §10 | Prolaz |
| §4 | Usklađenost Java i Rust | Java 3.17 samo s jezgrom/učvršćenja 3.18 i prijenos starog ravnopravnog klijenta Java 3.20; Rust 3.17 s odabirom Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | paketi testova Maven i Cargo | Prolaz |
| §4 | Napomene o hostingu | Stranice Foundry navode da revizija krajnje točke s hostingom nije potvrđena | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nema (proza) | Gotovo |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Uklonjene su stare navigacijske oznake, URL-ovi su zadržani; preoblikovane su rečenice o životnom ciklusu | README-ovi lekcija | Nema (proza) | Gotovo |
| §5 | U stvarnom vremenu i sporedni procesi | „Pitaj ponovno kasnije”, „javi mi kad se promijeni”, „javi mi kako napreduje” usporedno, po jedan trag pogreške za svaki | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Prolaz |
| §6.4 | Pristanak za način rada s URL-om | Način rada s obrascem nasuprot načinu rada s URL-om, točno odredište, pristanak, bez prethodnog dohvaćanja, ponovni pokušaj za ishod | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Prolaz |
| §6.6 | Discover nije povjerenje | Registar, Server Cards, `server/discover` i `tools/list` uspoređeni; lokalni `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Prolaz |
| §6.8 | Izborni sadržaj za poduzeća | Delegiranje korisnika, M2M, EMA ID-JAG, tri publike, rezervna mogućnost | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Prolaz |
| §6.9 | Dvije replike | Zasebni procesi, zajednička pohrana, ponovno korištena replika, latencija i tragovi | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Prolaz; ACA NEPROVJERENO |
| §3 | Dizajn alata | Strukturirani rezultati i sigurnost sheme | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Prolaz |
| §3 | Beta proširenja | Usporedba s oznakama faze i jedno izborno sadržajno poglavlje o Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Prolaz |
| §3, §7 | Uvjet sukladnosti | Zaključani paketi testova klijenta i poslužitelja; negativne kontrole; strujanje/identitet/popravak izvora u kanonskom poslužitelju | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [pristupnik](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scenarija klijenta, 37 scenarija poslužitelja za testne podatke, obje negativne kontrole i regresijski testovi pristupnika | Testni podaci prolaze bez poteškoća; ogledni primjer lekcije zadržava 29 izričito ograničenih osnovnih provjera |
| §7 Kasnije | Datirana udaljena opažanja | Zabilježeno odbijeno otkrivanje u srpnju i neovisno odabrana naslijeđena veza koja je pregovarala 2025-06-18; bez vjerodajnica ili poziva alata | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Pet `RemoteObservationTests` u migracijskom paketu od 25 testova; samo lokalni ravnopravni klijenti i zadržani okviri | Prolaz; nema tvrdnje o podršci za srpanj na udaljenoj strani |
| §8 | Pokrivenost | Svaka stavka kontrolnog popisa mapirana | Pogledajte [pokrivenost](#coverage-of-the-normative-checklist) | Kako je navedeno | Gotovo |
| §0.7 | Smjernice za suradnike | Opseg 00–12, datirana tablica SDK-ova, pravilo nadjačavanja | [AGENTS.md](../AGENTS.md), [dnevnik promjena](../changelog.md) | Nema (proza) | Gotovo |
| §10 | Ispravak zbirke | Goli `pytest` u modulu 05 pokreće samo paket testova modula | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 uspješna | Prolaz |

## Definicije dovršenosti plana razvoja

| Faza | Definicija dovršenosti | Status |
| --- | --- | --- |
| Sada | Na putu polaznika nema tvrdnje o univerzalnom rukovanju vezom ni o prvom pozivu | Ispunjeno: prerađene su lekcije Inspector i client; zajednički prijepis šalje `tools/list` prvi |
| Sada | Test predmemorije ne prolazi ako se ključevi koriste među principalima | Ispunjeno: `test_caching.py` testovi particioniranja i promjene pozivatelja |
| Sada | CI navodi točnu uzvodnu verziju, reviziju i scenarij; negativna učvršćena postavka uzrokuje neuspjeh zadatka | Ispunjeno: `conformance.yml` zaključava verziju, reviziju i skup zahtjeva; `broken_server.py` ne prolazi `sep-2575`. [dokazi GitHub Actions](#observed-github-actions) u navedenoj reviziji |
| Sada | procijenjena zakrpa za .NET | Ispunjeno: pregledan 2.4.1 i ažurirane fiksirane verzije |
| Sljedeće | Zabilježena su dva odvojena toka | Ispunjeno: snimač žičnog protokola 3.19 |
| Sljedeće | Zadatak preživljava ponovno pokretanje klijenta; zadaci se ne koriste bez izričite aktivacije | Ispunjeno: `test_tasks.py` |
| Sljedeće | Zaglavlje/usklađenost tijela i identitet provjereni | Ispunjeno: testovi pristupnika |
| Sljedeće | Nijedan test ne treba vjerodajnice za produkciju | Ispunjeno: samo lokalni izdavatelji, lokalni ravnopravni čvorovi i zamrznuti podaci |
| Kasnije | Matrica mogućnosti s dokazima ili razlogom NEPROVJERENO za svaku ćeliju | Ispunjeno: [matrica mogućnosti](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Kasnije | Datirana udaljena opažanja | Ispunjeno za javnu krajnju točku Learn: [vremenske oznake u UTC-u i reprodukcija](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) razdvajaju očekivanu nepodržanu srpanjsku provjeru od kataloga od 2025-06-18. Foundry i interaktivni hostovi ostaju NEPROVJERENI |
| Kasnije | Ponovno provjeriti proširenja Beta i cilj za ožujak 2027. nakon objave | Odgođeno dok ne postoji označena stabilna revizija, kako se zahtijeva u sažetku |

### Usklađena prihvaćenost implementacije

Poslužiteljski testni prag za fazu Now nije obuhvaćao cijelu preporuku iz §3. Naknadni rad
daje klijentski SDK koji uvažava scenarije, svih 32 obavezna klijentska
scenarija, zaseban klijentski CI posao i sačuvane rezultate. Ograničenja usklađenosti
[ograničenja usklađenosti](../.github/conformance/README.md#read-the-results-with-care)
i dalje razdvajaju pokrivenost cijelim skupom ispitnih podataka od kanonskog poslužitelja za skup testova te
nepodržane informativne scenarije od obaveznih neuspjeha.

Prethodno otvorene stavke implementacije usklađene su s pripadajućim commitovima
i dokazima izvršavanja. Praćenje prijevoda isključeno je na korisnikov zahtjev
jer se prijevodi generiraju automatski.

## Otvorene odluke i zadane postavke

Održavatelji bi trebali potvrditi ove zadane postavke.

1. **Obavezni prag interoperabilnosti:** Python i TypeScript. Kanonski
   cilj usklađenosti jest poslužitelj za lekciju 3.17 u Pythonu.
2. **Zajamčena proširenja:** Apps (stabilna) i Tasks (Beta). Sve ostalo je
   izborno.
3. **Plaćena implementacija u oblaku:** izborni dodatak, a ne ishod koji se ocjenjuje.
4. **Nema jamstva za svaku ćeliju:** Ograničenja proširenja za Javu, dvije napomene o hostingu
   i nedostajući modul za Go navedeni su u matrici mogućnosti.
5. **Fiksna verzija za usklađenost:** u sažetku je navedena verzija v0.1.16, koja prethodi srpanjskom
   kontrolna točka fiksira verziju `0.2.0-alpha.12` na `c37eec8` s
   `--requirements 2026-07-28`. Zamijenite je prvim stabilnim izdanjem koje uključuje srpanjski skup zahtjeva.
   zahtjeva.

### Napomene za održavatelje

- TypeScript, C# i Rust `Auto` vraćaju se na `initialize` nakon stdio
  `-32010`. Laboratorijske vježbe štite od takvog snižavanja razine; ta zaštita je praksa, a ne pravilo
  specifikacije. Još nije prijavljen nijedan problem uzvodno.
- Interni npm proxy pojavljuje se u URL-ovima nekih datoteka lock `resolved` .
- Primjeri za Aspire i Foundry i dalje tranzitivno povlače starije MCP pakete.
- `openai==3.61.0` (fiksirana verzija putem uzvodnog Dependabota) nije bila na zrcalnom poslužitelju računala za izgradnju
  ; instalaciju CI-ja modula 05 nije bilo moguće lokalno reproducirati.
- markdownlint (zadana pravila) ne pokazuju nove prijave pravila u usporedbi s osnovnim
  commitom, osim duljine retka (MD013, koja je već bila prisutna u osnovnoj verziji) i jednog MD034 u
  `08-BestPractices/tool-design/README.md`. Ta je nezaštićena adresa e-pošte namjerno ostavljena:
  `test_lesson_readme_lists_every_fixture_request` provjerava sadrži li README
  svaki zahtjev za ispitnim podacima doslovno.

## NEPROVJERENE stavke

| Stavka | Razlog |
| --- | --- |
| Lokalna izvođenja u sustavu Windows na Pythonu 3.13.17 | Lokalno je bila dostupna samo verzija 3.13.14; opaženi tijek rada za Linux konfiguriran je za 3.13.17 |
| Javna vraćanja paketa s npm-a i PyPI-ja | Paketi su se vraćali s internog zrcalnog poslužitelja |
| Informativni scenariji na klijentskom pragu | Sedam neimplementiranih slučajeva proširenja/nakon izdanja zadržano je kao nepodržano, a ne boduje se za srpanj. Obavezni scenariji prolaze testiranje |
| Inspector 2.17.0 | Zahtijeva interaktivnu sesiju preglednika |
| Pravilo APIM-a | Nije primijenjeno; bio bi potreban plaćeni pristupnik |
| Implementacija ACA-a s dvije replike | Neobavezni plaćeni dodatak |
| Stvarni Entra ili Okta, SAML, tijek preglednika PKCE | Po dizajnu samo lokalni izdavatelji |
| Lokalni primjeri za Rust u sustavu Windows kojima je potreban C prevoditelj | Na lokalnom računalu nema prevoditelja; njihovi ogledni CI poslovi prošli su na Linuxu pri navedenoj reviziji |
| Integracija hosta AI Toolkita u modulu 10 | Njegov ogledni CI posao u izvanmrežnom načinu prošao je; time se ne testira stvarni host AI Toolkita |
| Implementacije hostanog Foundryja i interoperabilnost s interaktivnim hostom | Datirano udaljeno opažanje obuhvaća samo javnu krajnju točku Learn i klijenta SDK-a za Python; nije korištena krajnja točka korisničkog prostora, stvarna vjerodajnica, Inspector ni VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` od stvarnog ravnopravnog čvora | Skup testova izravno koristi SDK; nijedan zamrznuti ravnopravni čvor ne šalje te pogreške, pa ih obuhvaća transportna zamjena |
| Specifikacija za Tasks izvan `ext-tasks@cc9aaac` | Proširenje Beta može se promijeniti |
| Tasks za TypeScript ili Rust; Rust 3.18; pretplate koje nisu za Python | Izvan obaveznih jezika navedenih u sažetku |

## Naknadni rad na prijevodu

Isključeno na korisnikov zahtjev: prijevodi se generiraju automatski.
Nijedna prevedena datoteka ni konfiguracija prijevoda nije mijenjana.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->