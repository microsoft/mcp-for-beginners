# Képességmátrix: mit bizonyít az egyes nyelvek esetében

Ez a lecke a következőre vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez az oldal megmutatja, hogy mely MCP- `2026-07-28` viselkedéseket igazolja ez a kurzus az egyes
nyelveken, és hogyan. Minden cella az alábbiak egyike:

- **Tesztelt**: a mintaprojekt CI-jében egy teszt gyakorolja a viselkedést, és a
  megfelelő okból meghiúsul. A cella megnevezi a tesztet.
- **Várhatóan nem támogatott**: a rögzített SDK nem kínálja ezt a funkciót. Ez
  ismert korlát, nem hiba.
- **Nincs megvalósítva**: a kurzus nem tartalmaz mintát ehhez a pároshoz. A cella megadja az
  okot.
- **NEM ELLENŐRZÖTT**: van hozzá minta vagy kódrészlet, de ebben a tárolóban egyetlen teszt sem
  hajtja végre a viselkedést. A cella megadja az okot.

A Go csak referenciaként szerepel. A kurzusnak nincs Go-oktatási anyaga, ezért egyetlen Go-cella sincs
kiértékelve. Lásd a [Go- és Ruby-referenciajegyzeteket](cards/reference-go-ruby.md).

Utoljára ellenőrizve: 2026-12-05, az alábbi rögzített verziókkal: [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 Node-adapterrel 2.1.2, C# 2.4.1, Java
2.2.0 és Rust `rmcp` 3.12.1. Minden „Tesztelt” cella sikeresen teljesült egy helyi mintaprojekt-CI
futtatásban 2026-12-04-én és 2026-12-05-én.

> [!IMPORTANT]
> Ez a mátrix nem garantálja az összes cellát. A Java 2.2.0 modern API-ja nem támogatja a Tasks funkciót,
> két hosztolt Foundry-végpont nem igazolja a protokollverziót, a
> kurzusnak pedig nincs Go-modulja. Ezt az oldalt csak egy címkével ellátott stabil
> MCP-verzió alapján szabad újraalapozni.

## Alapprotokoll

| Viselkedés | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| Kilenc lépésből álló közös protokoll-tranzkript: felfedezés, `_meta`, `-32022`, `tools/list` az első modern kérésként, opcionális identitás | Tesztelt: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) a következővel: `solution/python` | Tesztelt: `npm test` a következővel fut `test_transcript.py` a következő ellen: `solution/typescript` | Tesztelt: `test_transcript.py` a következő ellen: `solution/dotnet` | Tesztelt: `test_transcript.py` a következő ellen: `solution/java` | Tesztelt: `test_transcript.py` a következő ellen: `solution/rust` | Csak referencia |
| Állapot nélküli fogantyúk, amelyek replikák között a hívóhoz vannak kötve (M1) | Tesztelt: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Tesztelt: ugyanaz a szkript fut a következőn keresztül: `npm test` | Tesztelt: ugyanaz a szkript a következő ellen: `solution/dotnet` | Tesztelt: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Tesztelt: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Csak referencia |
| Kérésenkénti verzióellenőrzés stdión (M2) | Tesztelt: `17 test_protocol.py` | Tesztelt, megjelölt kerülőmegoldással: az SDK 2.4.0 `serveStdio` csak az első kérést ellenőrzi. Lásd a [TypeScript-kártyát](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Tesztelt: `17 test_protocol.py` | Tesztelt: `17 test_protocol.py` | Tesztelt: `17 test_protocol.py` | Csak referencia |
| Az SDK-kliens rögzíti a verziót (`ProtocolVersion`, nullázható strukturált kimenet, annotált tartalom) | Tesztelt: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Tesztelt: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Tesztelt: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEM ELLENŐRZÖTT: a Java-kártya a modern klienst mutatja, de csak a kiszolgáló és az URL-kliens rendelkezik tesztekkel | Tesztelt: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Csak referencia |
| Visszaállás régebbi partnerre, a csendes visszaminősítés megakadályozása, nem támogatott kontra sikertelen (3.20. lecke) | Tesztelt: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 teszt, köztük dátummal ellátott távoli bizonyíték-ellenőrzésekkel | Tesztelt: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` esetek, köztük olyan jogosultsági hiba, amely soha nem vált ki visszaminősítést, és hibás `structuredContent` | Tesztelt: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 ellenőrzés; az SDK visszaáll egy stdio- `-32010` próbahiba esetén, ezért a labor burkolója elutasítja ezt | Tesztelt: [`solution/java`](solution/java/README.md), 19 JUnit-teszt az SDK 2.2.0 modern API-ján; nincs automatikus visszaállás, ezért a visszaminősítést kifejezetten engedélyezni kell, és a szigorú kliens hangosan hibát jelez | Tesztelt: [`solution/rust`](solution/rust/README.md), 13 `cargo test` esetek; `Discover` elutasítja `-32010`, `Auto` visszaáll | Csak referencia |
| Felsőbb szintű megfelelőség, `0.2.0-alpha.12` itt: `c37eec8` | Tesztelt: 32 kötelező SDK-kliensforgatókönyv és negatív kontroll mindkét szerepkörhöz itt: [`conformance.yml`](../../../../.github/workflows/conformance.yml). A referencia-fikstúra 37/kötelező kiszolgálói forgatókönyvet teljesít alapérték nélkül; ez nem tanúsítja a kanonikus kosárkiszolgálót, amely továbbra is 29, „ `not implemented in lesson scope`. [” címkéjű ellenőrzést tartalmaz. Az egyik kliensharness-mock kifejezetten régi](../../.github/conformance/README.md#sdk-client-and-negative-client) | Nincs megvalósítva: tervezési okból csak egy kanonikus nyelv | Nincs megvalósítva: tervezési okból csak egy kanonikus nyelv | Nincs megvalósítva: tervezési okból csak egy kanonikus nyelv | Nincs megvalósítva: tervezési okból csak egy kanonikus nyelv | Csak referencia |

## Interakciós minták

| Viselkedés | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, friss kérésazonosító, átlátszatlan, kötött állapot (M7) | Tesztelt: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Tesztelt: `npm test` fut `18 test_protocol.py` | Tesztelt: `18 test_protocol.py` a következő ellen: `solution/dotnet` | Nincs megvalósítva: a Java 3.18-as minta csak URL-módú kliens | Nincs megvalósítva: nincs Rust 3.18-as minta; a [Rust-kártya](cards/rust.md) megnevezi az MRTR-t ismerő válaszadattípusokat | Csak referencia |
| Ismeretlen `resultType` elutasítva; a hiányzó érték csak a korábbi partnereknél jelenti azt, hogy a folyamat befejeződött (M8) | Tesztelt: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Nincs megvalósítva | Nincs megvalósítva | Tesztelt: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) átír egy `resultType` | Nincs megvalósítva | Csak referencia |
| URL-módú adatbekérés: pontos cél, hozzájárulás, előzetes lekérés nélkül, újrapróbálkozás az eredményért (m11) | Tesztelt: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Nincs megvalósítva | Nincs megvalósítva | Tesztelt (kliensparitás): `UrlClientTest` és `parity_check.py` | Nincs megvalósítva | Csak referencia |
| `subscriptions/listen`: nyugtázás, szűrő, újrafigyelés, visszajátszás nélkül; előrehaladás a hívás adatfolyamán (M4, M9) | Tesztelt: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nincs megvalósítva: a feladatkiírás TypeScriptet vagy Pythont kér | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| Privát gyorsítótár az engedélyezési kontextusok között; `listChanged` egyszer érvénytelenít (m5) | Tesztelt: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Tesztelt: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |

## Bővítmények

| Viselkedés | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) szöveges tartalékmegoldással | Nincs megvalósítva | Tesztelt: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| Tasks (Béta): opcionális bekapcsolás, lekérdezés, `tasks/update`, megszakítás, hívókötés, újraindítás (M6) | Tesztelt: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Nincs megvalósítva | Tesztelt: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) a következővel `ModelContextProtocol.Extensions.Tasks` | Várhatóan nem támogatott: a Java SDK 2.2.0 modern API-ja nem támogatja a Tasks funkciót | Nincs megvalósítva | Csak referencia |
| Bővítmény-egyeztetés a bővítménnyel és anélkül (m1) | Tesztelt: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Nincs megvalósítva | Tesztelt: `SelfTest.cs` | Várhatóan nem támogatott: nincs olyan Java-bővítmény, amely ezt gyakorolná | Nincs megvalósítva | Csak referencia |
| Események (Béta) választható | Tesztelt: `test_events.py` | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| Vállalati felügyelt engedélyezés és klienshitelesítő adatok (Stabil) | Tesztelt: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tesztelt: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), csak az alapszerződés | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |

## Átvitel, átjáró és engedélyezés

| Viselkedés | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` egyezzen a törzzsel; `400` a következővel `-32020` (m4) | Tesztelt: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Tesztelt: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| A leképezett fejlécek soha nem adnak engedélyt; hatókör-megtagadás és magasabb hitelesítési szint kérése | Tesztelt: `test_gateway.py` | Tesztelt: `gateway.test.ts` | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| W3C trace context az átviteli láncon keresztül (m2) | Tesztelt: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tesztelt: `gateway.test.ts` | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| RFC 9207 `iss` ellenőrzés a tokenkérés előtt (m7) | Tesztelt: `test_gateway.py` magasabb hitelesítési szintet kérő tesztek; `test_enterprise_auth.py` | Tesztelt: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |
| Először CIMD, kompatibilitási tartalékként DCR (D4, m8) | Tesztelt: `test_enterprise_auth.py` regisztrációs tesztek | Tesztelt: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Nincs megvalósítva | Nincs megvalósítva | Nincs megvalósítva | Csak referencia |

## Távoli megfigyelések

Ekkor: **2026-12-05 01:47 UTC-kor**, a Python `mcp==2.3.0` megfigyelte a nyilvános Microsoft
Learn-végpontot. A [dátummal ellátott rögzítések és reprodukciós lépések](remote-observations/README.md)
elkülönítik a sikertelen modern próbát a kifejezetten kiválasztott régi kapcsolattól.

| Távoli viselkedés | Bizonyíték és állapot |
| --- | --- |
| Júliusi `server/discover` | Megfigyelés szerint nem támogatott: a HTTP 200 választörzse ezt tartalmazta: `-32601`. A szigorú kliens elutasította a visszaminősítést; a júliusi támogatás nem igazolódott. |
| Régi inicializálás és katalóguslistázás | Megfigyelés szerint: egy külön kapcsolat egyeztetett a következőről: **2025-06-18** és három nyilvános eszközt listázott. Egyetlen eszközt sem hívtak meg. |
| Engedélyezés, feliratkozások, bővítmények és eszközvégrehajtás | NEM ELLENŐRZÖTT: csak metaadatok; a hirdetett képességeket nem próbálták ki. |
| Foundry Toolbox hosztolt végpontjai | NEM ELLENŐRZÖTT: nem használtak projektvégpontot vagy hitelesítő adatokat. [3.16](../16-foundry-toolbox/README.md) és [5.x Foundry Toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) továbbra is fenntartásokkal kezelendők; klienseik a CI-ben helyi fikstúrákat használnak. |
| Inspector, VS Code és más interaktív hosztok | E megfigyelés alapján NEM ELLENŐRZÖTT: a Python SDK-kliensét használja, nem ezeket a hosztokat. |

A helyi `RemoteObservationTests` ezeket a rögzítéseket ellenőrzi anélkül, hogy kapcsolatba lépne vele
Microsoft Learn, beleértve egy negatív állítást is, amely önmagában nem bizonyítja a júliusi
támogatást. Egy hosztolt végpont az SDK-jától és ezektől a pillanatfelvételektől függetlenül is változhat; ne emelj egy megfigyelést protokollgaranciává.
A hosztolt végpont az SDK-jától és ezektől a pillanatfelvételektől függetlenül is változhat; ne emelj egy megfigyelést protokollgaranciává.

## Az oldal frissítése

1. Csak olyan teszt alapján adj hozzá vagy módosíts egy cellát, amelyet a minta CI futtat, vagy egy megjelölt
   UNVERIFIED indokkal.
2. Jegyezd fel az ellenőrzés dátumát és az SDK-k rögzített verzióit.
3. Ha egy SDK olyan funkciót ad hozzá, amelyet **várhatóan nem támogatottként tartottak számon**, módosítsd a cellát
   csak akkor, ha egy teszt sikeres.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->