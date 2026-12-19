# Gatewayházirend: a gateway által ténylegesen továbbított kérés engedélyezése

> Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Számos MCP-telepítésben a szerver előtt gateway működik. A gateway irányítja,
korlátozza a forgalom sebességét és engedélyezi azt, gyakran a JSON elemzése nélkül. Mivel
2026-07-28 óta a HTTP-kliensek a JSON-RPC-metódust, az eszköz vagy erőforrás nevét,
valamint a kiválasztott eszközargumentumokat HTTP-fejlécekbe másolják, hogy a gatewayek
ezt kis költséggel elvégezhessék. Ezek a fejlécek az ügyfél állításai, nem tények. Ebben a laborban
olyan gatewayt építesz, amely ellenőrzi, hogy a fejlécek egyeznek-e a törzzsel, hitelesíti a
tokent, majd az általa továbbított token és törzs alapján engedélyezi a kérést, soha nem
kizárólag egy fejléc alapján.

Képzelj el egy irodaház recepcióját. A látogatói matricádon ez áll: „3. emelet,
találkozó Sammel.” Az őr ellenőrzi, hogy a matrica egyezik-e a látogatói naplóban
szereplő foglalással, ellenőrzi a személyi igazolványodat, majd a foglalás és az igazolvány
alapján dönt. Ha a matrica nem egyezik a foglalással, visszaküldenek a recepcióhoz,
és egy matrica önmagában soha nem nyit ki egy ajtót.

## Tanulási célok

- Ellenőrizd a `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`és a `Mcp-Param-*`
  értékét a JSON-RPC-törzzsel összevetve, és HTTP 400-as hibával utasítsd el az eltérést, valamint `-32020`.
- Jelölj meg egy nem titkos eszközargumentumot ezzel: `x-mcp-header`, és ismerd fel azokat a
  annotációkat, amelyeket a specifikáció tilt.
- Tartsd külön a hitelesítést (aláírás, kibocsátó, célközönség, lejárat) az engedélyezéstől
  engedélyezés (hatókörök); és bizonyítsd be, hogy a leképezett fejlécek soha nem adnak hozzáférést.
- Adj vissza egy `403 insufficient_scope` kihívást, majd hajts végre egy korlátozott lépésemelést, amely
  a hatókörök unióját kéri, és kezeli azt az esetet, ha a felhasználó elutasítja.
- Vidd tovább a W3C `traceparent`, `tracestate`és `baggage` értékét az MCP-kapcsolaton keresztül egy
  háttérszolgáltatóhoz, és útközben távolítsd el az érzékeny adatokat.
- Próbálj újra egy olyan írási műveletet, amelynek válasza elveszett: használj új kérésazonosítót és ugyanazt a
  műveleti kulcsot, hogy az írás csak egyszer történjen meg.

## Előfeltételek

Végezd el ezeket: [OAuth-védelemmel ellátott MCP-köszöntés](../mcp-oauth2-demo/README.md),
[MCP-eszközkérések útválasztása](../mcp-routing/README.md), valamint
[Állapot nélküli kérések és explicit kezelők](../../03-GettingStarted/17-stateless-core/README.md).
A [CIMD-hitelesítési példa](../../02-Security/samples/cimd-dcr-auth/README.md)
bemutatja azokat a fejléc- és RFC 9207-ellenőrzéseket, amelyekre ez a labor épül.

| Nyelv | Futtatókörnyezet | Rögzített SDK-verzió | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` és `@modelcontextprotocol/client` 2.4.0 | [TypeScript-megoldás](solution/typescript/README.md) |

Nincs szükséged felhő-előfizetésre, valódi identitásszolgáltatóra vagy éles
hitelesítő adatokra. Minden helyben fut, a `127.0.0.1` paranccsal, egy helyi kibocsátóval, amelynek aláírókulcsa szándékosan nyilvános, ezért soha ne használd újra. Az Azure API Management-házirend
a lecke végén opcionális, nem tesztelt választható feladat.
Az Azure API Management-házirend a lecke végén opcionális, nem tesztelt választható feladat.

## A kérés útja

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Minden megoldás ugyanazt a négy részt tartalmazza:

| Rész | Python | TypeScript | Működés |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Ellenőrzi, hitelesíti és engedélyezi a kérést, rögzít egy nyomkövetési szakaszt, majd pontosan az ellenőrzött bájtokat továbbítja. |
| MCP-szerver | `server.py` | `src/server.ts` | Közzéteszi a következőket: `get_forecast(region)` és `book_slot(operation_key, region, slot)`, újra ellenőrzi a hatóköröket, és meghívja a szolgáltatót. |
| Gazdaügyfél | `client.py` | `src/client.ts` | Tükrözi a fejléceket, szükség esetén kiterjeszti a hatóköröket, továbbítja a nyomkövetési kontextust, és biztonságosan újrapróbálkozik az elveszett válaszokkal. |
| Labor kibocsátója | `tokens.py` | `src/tokens.ts` | HS256-tokeneket állít elő és ellenőriz, továbbá szimulált hozzájárulást és kódcserét futtat. |

## A labor futtatása

A következő könyvtárból: [`solution/python`](solution/python/README.md), telepítsd a rögzített SDK-verziót, majd
futtasd a gazdaügyfelet. Elindítja a szolgáltatót, az MCP-szervert és a gatewayt
szabad loopback-portokon.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Várt kimenet:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Kimenet | Mit mutat |
| --- | --- |
| `tools/list` | Egyik eszköz sincs kizárva, ezért mindkét `x-mcp-header` annotáció érvényes. |
| `same_trace` | A szerver nyomkövetési szakaszának azonos a trace ID-ja a gazdagépével. |
| `provider hop` | A gazda ezt küldte: `tenant=contoso,user.email=alice@example.com`. Csak az engedélyezési listán szereplő `tenant` tag jutott el a szolgáltatóhoz. |
| `step-up consent` | A token ezt tartalmazta: `forecast:read`. A `book_slot` kihívás ezt kérte: `slots:book`, az ügyfél pedig a kettő unióját kérte. |
| `book_slot` | A gateway a foglalás véglegesítése után eldobta az első választ. Az újrapróbálkozás új kérésazonosítót használt, de ugyanazt a műveleti kulcsot, így az adattár visszajátszotta a foglalást ahelyett, hogy egy másodikat hozott volna létre. |

A TypeScript-megoldás csak teszteket tartalmaz. Innen:
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Ellenőrizd az útválasztási fejléceket a törzzsel összevetve

A Streamable HTTP-ügyfél minden POST-kérésnél elküldi ezeket a fejléceket. A gateway
JSON elemzése nélkül is elolvashatja őket, ezért először ellenőriznie kell, hogy igazak-e.

| Fejléc | Törzs forrása | Kötelező |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Minden kérésnél |
| `Mcp-Method` | `method` | Minden kérésnél |
| `Mcp-Name` | `params.name` | `tools/call` és `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Egy olyan metódusnak, amely nem nevez meg semmit, például `tools/list` vagy `server/discover`, nincs
`Mcp-Name`, ezért a gateway elfogadja:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Indulj ki egy érvényes kérésből, módosíts meg benne egy dolgot, és a gateway elutasítja
még azelőtt, hogy bármit továbbítana. Ezek ugyanazok a negatív esetek, amelyeket a
[2.x biztonsági példa](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
küld a szerverének:

| Módosítás az érvényes kérésen | Eredmény | Python-teszt |
| --- | --- | --- |
| Távolítsd el ezt: `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Küldd el ezt: `Mcp-Method: tools/list` ezzel: `tools/call` törzzsel | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Küldd el ezt: `tools/call` nélkül `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Küldd el ezt: `resources/read` ezzel: `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Távolítsd el ezt: `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Küldd el ezt: `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ezzel: `data.supported` | `test_older_protocol_version_rejected_400_32022` |

A fent bemutatott érvényes `tools/list` kérés, `Mcp-Name`nélkül,
`test_tools_list_without_mcp_name_passes`.

érvényes. `resources/read`, `Mcp-Name` A
`Mcp-Name: forecast://regions`például egy URI-t tartalmaz. Az olyan érték, amely nem továbbítható egyszerű ASCII-ként, a
következőt használja: `=?base64?...?=` helyőrző; a gateway pedig dekódolja, mielőtt összehasonlítaná.

A gateway rögzített sorrendben végzi az ellenőrzéseket, és minden hiba megállítja a
kérést, mielőtt bármit továbbítana:

1. Utasítsd el a böngészőből érkező kérést `Origin` (403)(403), a nem JSON formátumú törzset (415)(415), illetve a következő méretnél nagyobb törzset:
   64 KB (413).
2. Hitelesítsd a bearer tokent (401).
3. Elemezz egyetlen JSON-RPC-kérést (`-32700` vagy `-32600`).
4. Utasítsd el az ismétlődő útválasztási fejlécet, a hiányzó `MCP-Protocol-Version`
   (`-32020`)értéket, illetve a gateway által nem támogatott verziót (`-32022`).
5. Ellenőrizd a `Mcp-Method` és a `Mcp-Name` értékét a törzzsel összevetve (`-32020`).
6. Keresd meg az eszközt vagy metódust a gateway házirendjében. A fel nem sorolt elemeket utasítsd el.
   403 `access_denied`.
7. Ellenőrizd az egyes `Mcp-Param-*` fejléceket az eszközargumentumokkal összevetve (`-32020`).
8. Ellenőrizd a hatóköröket (403 `insufficient_scope`).
9. Rögzíts egy gateway-nyomkövetési szakaszt, és továbbítsd az ellenőrzött bájtokat.

Ha egy fejléc nem egyezik a törzzsel, a válasz HTTP 400 és egy JSON-RPC-hiba,
például:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Nem titkos argumentum tükrözése a következővel: `Mcp-Param-Region`

A szerver kérheti az ügyfelektől, hogy másoljanak egy eszközargumentumot egy `Mcp-Param-{Name}`
fejlécbe. Az előrejelzés régiója nem titkos, ezért a Python-szerver ezzel az annotációval látja el:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` majd visszaadja ezt a tulajdonságsémát, az ügyfél pedig minden hívásnál elküldi ezt:
`Mcp-Param-Region: north` minden hívással:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

A specifikáció érvénytelennek minősíti az annotációt, ha az értéke üres, nem
RFC 9110 szerinti token, vagy kis- és nagybetűket figyelmen kívül hagyva megismétel egy másik annotációt. Szintén
érvénytelen a `number`, `object`paraméteren vagy `array` paraméteren, illetve egy olyan tulajdonságon,
amelyhez ezen keresztül jutunk el: `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
vagy `$ref`. Az ügyfeleknek el kell távolítaniuk az érvénytelen annotációval rendelkező eszközt az
eszközlistájukból. A Python SDK ennél is szigorúbb: megtagadja az eszköz regisztrálását.

> [!IMPORTANT]
> A proxyk, a terheléselosztók és a naplók látják a fejlécértékeket. Soha ne láss el annotációval
> jelszót, API-kulcsot, tokent vagy személyes adatot. A specifikáció szerint a szervereknek
> **NEM KELLENE** ezt tenniük.

A gateway egy általa fel nem ismert `Mcp-Param-*` fejlécet is továbbít, ahogyan azt a
specifikáció előírja, de ez a fejléc soha nem befolyásolja a házirenddel kapcsolatos döntést.

## Hitelesíts, majd a törzs alapján engedélyezz

A gateway két külön ellenőrzést végez, és mindkét hibára külön
teszt vonatkozik.

**A hitelesítés** arra ad választ, hogy „Ki hívja ezt?” A gateway ellenőrzi a
aláírást, `iss`, `aud`értéket és `exp`értéket. Egy másik kibocsátótól származó token akkor is sikertelen,
ha az összes hatókört tartalmazza; egy másik erőforráshoz kiadott token pedig azért sikertelen,
mert a célközönségnek ennek a gatewaynek az URL-jének kell lennie. Mindkettő 401-es választ kap. `invalid_token`.
A token nélküli kérés 401-es választ kap hibakód nélkül, valamint a következőt: `scope` és
`resource_metadata` , hogy az ügyfél tudja, hol kezdje:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Az engedélyezés** arra ad választ, hogy „Megteheti-e ez a hívó, amit a törzs kér?” A gateway
kiolvassa az eszköz nevét a törzsből, (miután megerősítette, hogy a fejlécek egyeznek vele,) és
megkeresi a szükséges hatókört. `slots:admin` magában foglalja a `slots:book`értéket, mert
a szervereknek figyelembe kell venniük a hatókör-hierarchiákat. Hiányzó hatókör esetén egyetlen
kihívás érkezik, amely felsorolja a művelethez szükséges összes hatókört:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

A leképezett fejlécek soha nem adnak engedélyt. Ha egy kérés fejlécei ezt nevezik meg:
`get_forecast` miközben a törzs ezt hívja meg: `book_slot` , a kérés meghiúsul a fejléc ellenőrzésén, még azelőtt, hogy
bármilyen hatókör-ellenőrzés lefutna. A hívó személyazonossága kizárólag a token `sub`
állításából származik. A gateway figyelmen kívül hagyja a `clientInfo` fejléceket, és csak az engedélyezési listán szereplő
fejléceket továbbítja, ezért egy olyan fejléc, mint például a `X-User: admin` , soha nem jut el a szerverhez.

Az MCP-szerver újra ellenőrzi ugyanazt a tokent és a hatóköröket, ezért egy olyan kérés,
amely megkerüli a gatewayt, akkor sem tehet többet annál, mint amit a token engedélyez. Amikor a
szerver meghívja a szolgáltatót, a saját hitelesítő adatát használja, soha nem a felhasználó tokenjét.

## Lépj szintet, ha hiányzik egy hatókör

Amikor a gazda ezt kapja: `403 insufficient_scope`, a következőket teszi:

1. Kiolvassa a `scope` értéket a kihívásból.
2. Kéri a korábban igényelt hatókörök és a kihívásban szereplő
   hatókörök unióját. Pythonban a `union_scopes()` a `mcp.client.auth.utils` modulból végzi ezt.
3. Végrehajtja a hozzájárulási folyamatot. A labor kibocsátója egy olyan hozzájárulási visszahívást hív meg, amelyet a teszt
   beállíthat jóváhagyásra, elutasításra vagy csak néhány hatókör megadására.
4. Ellenőrzi `iss` az engedélyezési válaszban a rögzített issuerrel szemben
   mielőtt beváltaná a kódot (RFC 9207).
5. Az eredeti kérést egyszer újrapróbálja az új tokennel és új kérésazonosítóval.

A kliens kiszolgálónként és műveletenként egyetlen magasabb szintű engedélyezési lépést engedélyez. Ha a felhasználó
elutasítja, a kliens hibát jelez `StepUpDeclined`, megtartja a meglévő tokenjét, és
nem kérdez rá újra az adott műveletnél. A régi token által már
engedélyezett hívások továbbra is működnek. Ha az issuer csak a hatókörök egy részét adja meg, az újrapróbálkozás
ismét sikertelen, és a kliens leáll ahelyett, hogy ciklusba kerülne.

> [!NOTE]
> A labor issuer nem támogat böngészős átirányítást, PKCE-t, felderítést vagy kliens
> regisztrációt. Csak a hozzájárulást, az egyesítést, `iss`és az újrapróbálkozási logikát mutatja be. Használd a
> z [CIMD engedélyezési mintát](../../02-Security/samples/cimd-dcr-auth/README.md)
> vagy egy valódi identitásszolgáltatót a teljes engedélyezési kódfolyamhoz.

## Nyomkövetés továbbvitele az MCP-ugráson

A gazdagép W3C trace contextet helyez el a kérés `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Minden ugrás gyermek span-t indít ugyanazzal a trace ID-val és új span ID-val:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Az átjáró és a kiszolgáló spanjei testvérek, mert az átjáró változatlanul továbbítja a
törzset, ezért a `_meta.traceparent` továbbra is a gazdagép spanjére hivatkozik. Ahhoz, hogy az
átjáró legyen a kiszolgáló szülője, át kellene írnia az imént
ellenőrzött törzset.

A szolgáltató felé vezető ugrásnál a kiszolgáló szabványos HTTP-fejlécekben küldi a nyomkövetést. Csak akkor továbbítja a
z `tracestate` értékét, ha `traceparent` az értelmezése sikeres, és csak az
engedélyezőlistán szereplő baggage kulcsokat tartja meg. Eltávolítja a pontosvesszővel elválasztott tagtulajdonságokat,
mert a kulcsok engedélyezőlistája nem engedélyezi ezeket a tulajdonságokat. Ez eltávolítja a
`user.email` értékét külön tagként és a(z) `tenant`tulajdonságaként is. A hibás
`traceparent` nem hiúsítja meg a hívást. A kiszolgáló új trace-t indít, és eldobja a
`tracestate`mezőt, ahogy azt a W3C Trace Context előírja.

## Elveszett válasz újrapróbálása második mellékhatás nélkül

2026-07-28-án egy hibás válaszfolyam elveszíti a folyamatban lévő kérést. Nincs
z `Last-Event-ID` újraküldés. A kliensnek újra el kell küldenie a kérést új
kérésazonosítóval, ezért az alkalmazásnak biztonságossá kell tennie az újrapróbálást.

A tesztátjáró továbbít egy `book_slot` hívást, engedi véglegesíteni a foglalást, majd
üres eseményfolyamot ad vissza. A kliens nem kap választ, és hibát jelez:
`ResponseLost`. Ezután ugyanazokkal az argumentumokkal, köztük ugyanazzal a
`operation_key`értékkel küldi el ismét a kérést, de új JSON-RPC-azonosítóval. A foglalási tároló a hívó
és a műveletkulcs alapján indexel, ezért az első foglalást adja vissza a(z) `replayed: true`
helyett, hogy újra foglalna. Egy megfelelő teszt mutatja, hogy új kulccsal kétszer foglalna, egy másik pedig azt, hogy egy kulcs eltérő argumentumokkal való újrafelhasználása hibát okoz.
A műveletkulcsot felhasználói szándékonként egyszer, az első próbálkozás előtt hozd létre, és használd újra az adott szándék minden újrapróbálásánál.

> [!TIP]
> A műveletkulcsot felhasználói szándékonként egyszer, az első
> próbálkozás előtt hozd létre, és használd újra az adott szándék minden újrapróbálásánál.

## Normatív követelmények és laborbeli gyakorlat

| Szabály | Szint | Forrás | Laborbeli bizonyíték |
| --- | --- | --- | --- |
| Küldj `Mcp-Method` minden kérésben, és `Mcp-Name` a(z) `tools/call`, `resources/read`fejlécben, valamint `prompts/get` | KÖTELEZŐ | [Szabványos kérésfejlécek](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Útválasztási tesztek |
| Hiányzó vagy nem egyező útválasztási fejléc esetén a kérés elutasítása 400-as hibával és `-32020` | KELL | [Kiszolgálói ellenőrzés](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Útválasztási tesztek |
| A tükrözött fejlécekre támaszkodó köztes elem elutasítja a hiányzó vagy régebbi verziót | JAVASOLT | [Kiszolgálói ellenőrzés](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Verziótesztek |
| A kiszolgálók megjegyzéseket fűzhetnek a paraméterekhez; a kliensek tükrözik ezeket, és elhagyják az érvénytelen megjegyzésekkel ellátott eszközöket | MEGENGEDETT / KELL | [Egyéni fejlécek az eszközparaméterekből](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tesztek |
| Ne fűzz megjegyzést érzékeny paraméterekhez | NEM JAVASOLT | [Eszközök: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` az egyetlen megjegyzéssel ellátott érték |
| A fejlécértékek ellenőrzése a törzzsel szemben; az ismeretlen `Mcp-Param-*` fejlécek továbbítása | KELL | [Kiszolgálói viselkedés egyéni fejlécek esetén](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tesztek |
| A(z) `Origin` fejléc ellenőrzése, és érvénytelen érték esetén 403-as hibával való elutasítása | KELL | [Biztonság és végpont](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-teszt |
| A token célközönségének ellenőrzése; érvénytelen vagy lejárt token esetén 401 visszaadása | KELL | [Tokenkezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Hitelesítési tesztek |
| Ne továbbítsd az ügyfél tokenjét a háttér-API-nak | TILOS | [Biztonsági megfontolások](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Szolgáltatói hitelesítő adat tesztje |
| 403 visszaadása a(z) `insufficient_scope`, `scope`és `resource_metadata`értékekkel, az összes szükséges hatókör egyetlen kihívásban való felsorolásával | JAVASOLT | [Futtatásidejű, elégtelen hatókörre vonatkozó hibák](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Hatókörtesztek |
| A hatókör-hierarchiák figyelembevétele | KELL | [Magasabb szintű engedélyezési folyamat](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` teszt |
| A hatókörök egyesítésének kérése, legfeljebb néhányszori újrapróbálkozás, és a próbálkozások nyomon követése | JAVASOLT | [Magasabb szintű engedélyezési folyamat](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Magasabb szintű engedélyezési tesztek |
| A jelen lévő `iss` ellenőrzése a kód beváltása előtt | KELL | [Engedélyezési válasz ellenőrzése](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 tesztek |
| Ha jelen van, a(z) `traceparent`, `tracestate`értéket, valamint a `baggage` W3C-formátumok követését | KELL | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Nyomkövetési tesztek |
| Hibás adatfolyamból származó kérés újbóli kiadása új kérésazonosítóval | KELL | [Változásnapló 9. eleme](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Elveszett válasz tesztjei |
| Ismeretlen eszközök tiltása, a továbbított fejlécek engedélyezőlistázása, a baggage szűrése és műveletkulcs használata | Gyakorlat | Ez a labor | Minden tesztcsoport |

## Ellenőrzések leképezése az Azure API Managementre (választható)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) ugyanazokat az ellenőrzéseket vázolja fel egy Azure API
Management-szabályzatként, az alábbiak szerint:
[Az APIM-határ konfigurálása](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Hitelesítéshez a `validate-jwt` értéket használja, a törzset a(z)
`preserveContent: true`segítségével értelmezi, összehasonlítja a(z) `Mcp-Method`, `Mcp-Name`értéket, és a
`Mcp-Param-Region` törzzsel, ellenőrzi az érvényesített token hatóköreit, majd
a kérést a(z) `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` segítségével továbbítja. Ez egy nem tesztelt választható feladat. Nem lett telepítve vagy futtatva. Teszteld
> nem éles API Management-példányban, mielőtt erre támaszkodnál. A
> Python- és TypeScript-tesztek jelentik a referencia-viselkedést.

## Az SDK-k közötti észrevehető különbségek

- **Érvénytelen megjegyzések:** A Python hibát jelez `InvalidSignature` az eszköz
  regisztrálásakor. A TypeScript 2.4.0 figyelmeztetést naplóz, és ettől függetlenül regisztrálja, ezért a
  TypeScript-teszt az átjáró saját megjegyzésvizsgálóját ellenőrzi.
- **Útválasztási ellenőrzések:** A Python `classify_inbound_request()` ellenőrzi `Mcp-Name`.
  A TypeScript SDK belsőleg kezeli a jelenlét- és névellenőrzéseket, ezért
  `src/gateway.ts` ezeket maga végzi el.
- **Hiányzó tokenre adott kihívás:** Mindkét laborátjáró nem küld hibakódot, ha hiányzik a
  token, az RFC 6750 3.1. szakaszának ajánlása szerint. A TypeScript SDK saját
  megvalósítása `requireBearerAuth` hozzáadja `invalid_token`.
- **Topológia:** A Python az átjárót, a kiszolgálót és a szolgáltatót három
  visszacsatolási figyelőként futtatja. A TypeScript csak az átjárót futtatja visszacsatoláson, és a
  kiszolgálót és a szolgáltatót folyamaton belül hívja.

## A viselkedés ellenőrzése

A Python 44 teszttel rendelkezik a(z) `test_gateway.py`fájlban, a TypeScript pedig 27 teszttel a(z)
`test/gateway.test.ts`fájlban. A tesztek offline módon futnak, és ideiglenes visszacsatolási portokat használnak.

| Kritérium | Python-teszt | TypeScript-teszt |
| --- | --- | --- |
| Érvényes kérés, amelyben nincs `Mcp-Name` sikeres | `test_tools_list_without_mcp_name_passes` | „tools/Mcp-Name nélküli listázás sikeres” |
| `Mcp-Name` az URI a(z) `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Nincs átültetve |
| Hiányzó vagy nem egyező `Mcp-Method` 400-as hibát eredményez, és `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „a hiányzó Mcp-Method elutasítása 400-as hibával és -32020-szal”, „a törzzsel nem egyező Mcp-Method elutasítása” |
| Hiányzó vagy nem egyező `Mcp-Name` elutasításra kerül, és nem továbbítják | `test_missing_mcp_name_on_tools_call_rejected` | „a törzzsel nem egyező Mcp-Name elutasításra kerül és nem továbbítják”, „egy tools/Mcp-Name nélküli hívása elutasításra kerül és nem továbbítják” |
| A protokollverzió ellenőrzése | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „a hiányzó protokollverzió -32020, a régebbi pedig -32022” |
| Az ismétlődő fejlécek, a `Origin`fejléc és a GET elutasítása | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „az ismétlődő útválasztási fejléc elutasításra kerül” |
| Az érvényes `Mcp-Param-Region` megjegyzés tükrözése és ellenőrzése | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „a felsorolt séma x-mcp-header értéket tartalmaz, és az SDK-kliens tükrözi azt” |
| Érvénytelen megjegyzés elutasítása | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „érvényes és érvénytelen x-mcp-header megjegyzések” |
| Egy fejléc/és a törzs eltérése vagy egy `Mcp-Param` fejléc hiánya elutasításhoz vezet | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „a törzzsel nem egyező Region fejléc elutasításra kerül és nem továbbítják”, „a hiányzó Region fejléc elutasításra kerül” |
| Egy ismeretlen `Mcp-Param` fejléc továbbításra kerül, de nem ad engedélyt | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Nincs átültetve |
| Hitelesítés: hiányzó token, issuer, célközönség, lejárat, aláírás | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „hiányzó token esetén 401 érkezik erőforrás-metaadatokkal és hibakód nélkül”, „nem megfelelő issuerű token esetén 401 érkezik még az összes hatókör megléte mellett is”, „másik erőforráshoz tartozó token esetén 401”, „lejárt token esetén 401” |
| Engedélyezés: hatókörök, az issuertől elkülönítve | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „hiányzó hatókör esetén 403 érkezik insufficient_scope a kérendő hatókörrel” |
| A leképezett fejlécek és a `clientInfo` nem adnak engedélyt | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „a leképezett fejlécek nem adnak engedélyt: a fejlécek egy megengedett eszközt neveznek meg, a törzs egy másikat”, „az identitás forrása a token, nem a clientInfo vagy egy fejléc” |
| A kiszolgáló ismét ellenőrzi a hatóköröket | `test_server_rechecks_scope_when_gateway_bypassed` | „a kiszolgáló ismét ellenőrzi a hatóköröket az átjáró megkerülésekor” |
| Magasabb szintű engedélyezés: kihívás, hozzájárulás, egyesítés, egy újrapróbálás | `test_step_up_challenge_consent_union_and_single_retry` | „kihívás, hozzájárulás, hatókörök egyesítése és egy újrapróbálás” |
| A magasabb szintű engedélyezés elutasítása megtartja a meglévő hozzáférést, és nem indít ciklust | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „az elutasítás megtartja a meglévő hozzáférést, és nem indít ciklust” |
| A magasabb szintű engedélyezés újrapróbálkozásai korlátozottak | `test_step_up_bounded_when_issuer_grants_subset` | „az újrapróbálkozások korlátozottak, ha az issuer csak a hatókörök egy részét adja meg” |
| RFC 9207 `iss` ellenőrzése a kód beváltása előtt | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: hibás vagy hiányzó iss esetén leáll a tokenváltás előtt” |
| Azonos trace ID és helyes szülőkapcsolatok a szolgáltató felé | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „azonos trace ID, új span ID-k, megőrzött tracestate, eldobott érzékeny baggage” |
| `tracestate` megőrzött tracestate, eldobott érzékeny baggage, a felhasználói token nincs továbbítva | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „azonos trace ID, új span ID-k, megőrzött tracestate, eldobott érzékeny baggage” |
| Egy hibás `traceparent` új trace-t indít | `test_malformed_traceparent_starts_new_trace_not_rejected` | „a hibás traceparent új trace-t indít a hívás meghiúsítása helyett” |
| Elveszett válasz: új azonosító, azonos kulcs, egyetlen mellékhatás, nincs `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „új kérésazonosító, azonos műveletkulcs, egy foglalás” |
| A további újrapróbálkozás nélkül maradó elveszett válasz hibát vált ki `ResponseLost` | `test_fresh_key_retry_would_double_book` | „Ha elfogynak az újrapróbálkozások, az elveszett válasz ResponseLost hibaként jelenik meg” |
| Az új kulcs kétszer foglal le, az új argumentumokkal újrahasznált kulcs pedig hibát okoz | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nincs átültetve |
| A dokumentált demókimenet egyezik | `test_documented_demo_output` | Nem alkalmazható |

## Amit ez a labor nem fed le

- Valódi identitásszolgáltató, böngészőátirányítások, PKCE, engedélyezési kiszolgáló
  felderítése, kliensregisztráció és frissítőtokenek.
- OpenTelemetry SDK és exportáló. A labor memóriában rögzíti a trace-eket, így a tesztek
  ellenőrizhetik őket.
- Válaszok gyorsítótárazása az átjárónál. Ellenőrizd az egyes eredmények `cacheScope` értékét, mielőtt egy
  közös köztes réteg gyorsítótárazná őket.
- A Tasks bővítmény, a sebességkorlátozás és az éles környezethez szükséges kulcskezelés.

## Források eredete

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, valamint
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (elutasít egy érvénytelen `x-mcp-header` értéket a regisztrációkor) és
  `src/mcp/client/auth/utils.py` (`union_scopes` valamint
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) és
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- A labor mintái követik `02-Security/samples/cimd-dcr-auth` ebben a
  adattárban, annak módosítása nélkül.
- [Streamable HTTP-átvitel](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Engedélyezés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  és a [2026-07-28-i változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), valamint
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Vissza a [Haladó témák leckéi](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->