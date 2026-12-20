# Galimybių matrica: ką įrodo kiekviena kalba

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šiame puslapyje parodyta, kuriuos MCP `2026-07-28` veikimo aspektus šis kursas įrodo kiekvienoje
kalboje ir kaip. Kiekvienas langelis atitinka vieną iš šių kategorijų:

- **Patikrinta**: pavyzdinė CI patikra tikrina veikimo aspektą ir nepraeina
  dėl tinkamos priežasties. Langelis nurodo patikrą.
- **Numatoma, kad nepalaikoma**: prisegtoje SDK nėra šios funkcijos. Tai
  žinomas apribojimas, ne klaida.
- **Neįgyvendinta**: kurse nėra šios poros pavyzdžio. Langelis nurodo
  priežastį.
- **NEPATIKRINTA**: yra pavyzdys arba fragmentas, bet nė viena šios saugyklos patikra
  nevykdo šio veikimo aspekto. Langelis nurodo priežastį.

Go yra tik informacinis stulpelis. Go kurso nėra, todėl nė vienas Go langelis
nevertinamas. Žr. [Go ir Ruby informacines pastabas](cards/reference-go-ruby.md).

Paskutinį kartą tikrinta 2026-12-05 pagal versijas, nurodytas faile [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 su Node adapteriu 2.1.2, C# 2.4.1, Java
2.2.0 ir Rust `rmcp` 3.12.1. Visi „Patikrinta“ langeliai sėkmingai praėjo vietinį pavyzdinės CI
vykdymą 2026-12-04 ir 2026-12-05.

> [!IMPORTANT]
> Ši matrica negarantuoja kiekvieno langelio. Java 2.2.0 šiuolaikinė API nepalaiko Tasks,
> du nuotoliniai Foundry galiniai taškai nepatvirtina protokolo versijos, o
> kursas neturi Go modulio. Iš naujo įvertinkite šį puslapį tik pagal pažymėtą stabilią
> MCP versiją.

## Pagrindinis protokolas

| Veikimo aspektas | Python | TypeScript | C# | Java | Rust | Go (informacinis) |
| --- | --- | --- | --- | --- | --- | --- |
| Bendras devynių žingsnių protokolo žurnalas: aptikimas, `_meta`, `-32022`, `tools/list` kaip pirmoji šiuolaikinė užklausa, tapatybė pasirenkama | Patikrinta: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) pagal `solution/python` | Patikrinta: `npm test` vykdoma `test_transcript.py` pagal `solution/typescript` | Patikrinta: `test_transcript.py` pagal `solution/dotnet` | Patikrinta: `test_transcript.py` pagal `solution/java` | Patikrinta: `test_transcript.py` pagal `solution/rust` | Tik informacinė |
| Būsenos žymos be būsenos susiejamos su iškvietėju per kopijas (M1) | Patikrinta: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Patikrinta: tas pats scenarijus per `npm test` | Patikrinta: tas pats scenarijus pagal `solution/dotnet` | Patikrinta: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Patikrinta: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Tik informacinė |
| Kiekvienos užklausos versijos patikra per stdio (M2) | Patikrinta: `17 test_protocol.py` | Patikrinta su pažymėtu sprendimo būdu: SDK 2.4.0 `serveStdio` tikrina tik pirmą užklausą. Žr. [TypeScript kortelę](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Patikrinta: `17 test_protocol.py` | Patikrinta: `17 test_protocol.py` | Patikrinta: `17 test_protocol.py` | Tik informacinė |
| SDK klientas prisega versiją (`ProtocolVersion`, nulinę struktūruotą išvestį, anotuotą turinį) | Patikrinta: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Patikrinta: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Patikrinta: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEPATIKRINTA: Java kortelėje pateiktas šiuolaikinis klientas, bet patikros yra tik serveriui ir URL klientui | Patikrinta: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Tik informacinė |
| Atsarginis veikimas su sena lygiaverte sistema, tylaus versijos pažeminimo apsauga, nepalaikoma ir nesėkminga būsena (3.20 pamoka) | Patikrinta: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 patikrų, įskaitant datuotų nuotolinių įrodymų patikras | Patikrinta: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` atvejai, įskaitant leidimo klaidą, dėl kurios niekada nepažeminama versija, ir netinkamą `structuredContent` | Patikrinta: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 patikros; SDK atsarginį variantą pasirenka įvykus stdio `-32010` zondavimo klaidai, todėl laboratorijos apvalkalas jo atsisako | Patikrinta: [`solution/java`](solution/java/README.md), 19 JUnit patikrų su SDK 2.2.0 šiuolaikine API; automatinio atsarginio varianto nėra, todėl versijos pažeminimas pasirenkamas aiškiai, o griežtas klientas apie klaidą praneša tiesiai | Patikrinta: [`solution/rust`](solution/rust/README.md), 13 `cargo test` atvejai; `Discover` atsisako `-32010`, `Auto` pasirenka atsarginį variantą | Tik informacinė |
| Aukštesniojo lygmens atitiktis, `0.2.0-alpha.12` ties `c37eec8` | 32 privalomi SDK kliento scenarijai ir neigiamos abiejų vaidmenų kontrolės priemonės faile [`conformance.yml`](../../../../.github/workflows/conformance.yml). Informacinė fikstūra išlaiko 37/37 privalomus serverio scenarijus be pradinės būsenos; tai nepatvirtina kanoninio rinkinio serverio, kuriame išlieka 29 patikros, pažymėtos `not implemented in lesson scope`. [Vienas kliento testų aplinkos imitatorius aiškiai naudoja senąją versiją](../../.github/conformance/README.md#sdk-client-and-negative-client) | Neįgyvendinta: sąmoningai pasirinkta viena kanoninė kalba | Neįgyvendinta: sąmoningai pasirinkta viena kanoninė kalba | Neįgyvendinta: sąmoningai pasirinkta viena kanoninė kalba | Neįgyvendinta: sąmoningai pasirinkta viena kanoninė kalba | Tik informacinė |

## Sąveikos šablonai

| Veikimo aspektas | Python | TypeScript | C# | Java | Rust | Go (informacinis) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, naujas užklausos ID, nepermatoma susieta būsena (M7) | Patikrinta: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Patikrinta: `npm test` vykdoma `18 test_protocol.py` | Patikrinta: `18 test_protocol.py` pagal `solution/dotnet` | Neįgyvendinta: Java 3.18 pavyzdyje pateiktas tik URL režimo klientas | Neįgyvendinta: nėra Rust 3.18 pavyzdžio; [Rust kortelėje](cards/rust.md) nurodyti MRTR suprantantys atsakymo tipai | Tik informacinė |
| Nežinomas `resultType` atmetamas; ankstesnėms lygiavertėms sistemoms jo nebuvimas reiškia, kad operacija baigta (M8) | Patikrinta: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Neįgyvendinta | Neįgyvendinta | Patikrinta: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) perrašo vieną `resultType` | Neįgyvendinta | Tik informacinė |
| URL režimo elicituojimas: tikslus tikslas, sutikimas, jokio išankstinio gavimo, pakartotinis bandymas rezultatui gauti (m11) | Patikrinta: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Neįgyvendinta | Neįgyvendinta | Patikrinta (klientų atitiktis): `UrlClientTest` ir `parity_check.py` | Neįgyvendinta | Tik informacinė |
| `subscriptions/listen`: patvirtinimas, filtras, pakartotinis klausymasis, pakartotinio atkūrimo nėra; eiga iškvietimo sraute (M4, M9) | Patikrinta: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Neįgyvendinta: užduotyje prašoma TS arba Python | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| Privati talpykla tarp autorizavimo kontekstų; `listChanged` panaikinama vieną kartą (m5) | Patikrinta: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Patikrinta: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |

## Plėtiniai

| Veikimo aspektas | Python | TypeScript | C# | Java | Rust | Go (informacinis) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabili) su tekstiniu atsarginiu variantu | Neįgyvendinta | Patikrinta: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| Tasks (Beta): pasirenkamas įjungimas, apklausa, `tasks/update`, atšaukimas, susiejimas su iškvietėju, paleidimas iš naujo (M6) | Patikrinta: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Neįgyvendinta | Patikrinta: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) su `ModelContextProtocol.Extensions.Tasks` | Numatoma, kad nepalaikoma: Java SDK 2.2.0 šiuolaikinė API nepalaiko Tasks | Neįgyvendinta | Tik informacinė |
| Plėtinio derybos su plėtiniu ir be jo (m1) | Patikrinta: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Neįgyvendinta | Patikrinta: `SelfTest.cs` | Numatoma, kad nepalaikoma: nėra Java plėtinio veikimo patikrų | Neįgyvendinta | Tik informacinė |
| Įvykiai (Beta) pasirenkama | Patikrinta: `test_events.py` | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| Įmonės valdomas autorizavimas ir kliento kredencialai (Stabili) | Patikrinta: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Patikrinta: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), tik pagrindinė sutartis | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |

## Transportas, šliuzas ir autorizavimas

| Veikimo aspektas | Python | TypeScript | C# | Java | Rust | Go (informacinis) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` atitinka turinį; `400` su `-32020` (m4) | Patikrinta: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Patikrinta: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| Perduotos antraštės nesuteikia autorizavimo; apimties atmetimas ir papildomas autentifikavimas | Patikrinta: `test_gateway.py` | Patikrinta: `gateway.test.ts` | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| W3C sekimo kontekstas per visą šuolį (m2) | Patikrinta: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Patikrinta: `gateway.test.ts` | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| RFC 9207 `iss` patikra prieš užklausą dėl prieigos rakto (m7) | Patikrinta: `test_gateway.py` papildomo autentifikavimo patikros; `test_enterprise_auth.py` | Patikrinta: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |
| Pirmiausia CIMD, DCR – kaip suderinamumo atsarginis variantas (D4, m8) | Patikrinta: `test_enterprise_auth.py` registravimo patikros | Patikrinta: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Neįgyvendinta | Neįgyvendinta | Neįgyvendinta | Tik informacinė |

## Nuotoliniai stebėjimai

2026-12-05 **01:47 UTC**, Python `mcp==2.3.0` stebėjo viešąjį Microsoft
Learn galinį tašką. Šios [datuotos fiksacijos ir atkūrimo instrukcijos](remote-observations/README.md)
atskiria nepavykusią šiuolaikinę patikrą nuo aiškiai pasirinkto senojo ryšio.

| Nuotolinis veikimas | Įrodymai ir būsena |
| --- | --- |
| Liepos mėn. `server/discover` | Pastebėta, kad nepalaikoma: HTTP 200 atsakyme buvo `-32601`. Griežtas klientas atsisakė pažeminti versiją; liepos mėnesio palaikymas nepatvirtintas. |
| Senasis inicijavimas ir katalogo sąrašo gavimas | Pastebėta: atskirame ryšyje suderinta **2025-06-18** ir pateikti trys viešieji įrankiai. Įrankis nebuvo iškviestas. |
| Autorizavimas, prenumeratos, plėtiniai ir įrankių vykdymas | NEPATIKRINTA: tik metaduomenys; skelbiamos galimybės nebuvo išbandytos. |
| Nuotoliniai Foundry Toolbox galiniai taškai | NEPATIKRINTA: nenaudotas joks projekto galinis taškas ar kredencialai. [3.16](../16-foundry-toolbox/README.md) ir [5.x Foundry Toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) išlieka su savo išlygomis; CI klientai naudoja vietines fikstūras. |
| Inspector, VS Code ir kitos interaktyvios aplinkos | Šiuo stebėjimu NEPATIKRINTA: naudojamas Python SDK klientas, o ne tos aplinkos. |

Vietinė `RemoteObservationTests` patikrina šias fiksacijas nesusisiekdama su
Microsoft Learn, įskaitant neigiamą teiginį, kuris nepatvirtina liepos
palaikymo. Priglobtas galinis punktas gali keistis nepriklausomai nuo jo SDK ar šių
momentinių kopijų; nepaverskite stebėjimo protokolo garantija.

## Kaip atnaujinti šį puslapį

1. Pridėkite arba pakeiskite lentelės langelį tik atlikę testą, kurį vykdo pavyzdinė CI, arba pateikę aiškiai nurodytą
   UNVERIFIED priežastį.
2. Užrašykite datą ir patikrintus SDK versijų fiksavimo nustatymus.
3. Jei SDK prideda funkciją, kuri buvo laikoma **nepalaikoma**, pakeiskite langelį
   tik po to, kai testas sėkmingai įvykdomas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->