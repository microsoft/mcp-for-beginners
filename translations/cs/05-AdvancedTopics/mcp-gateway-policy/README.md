# Zásady brány: autorizujte požadavek, který brána skutečně předává

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mnohá nasazení MCP umísťují před server bránu. Brána směruje provoz,
omezuje jeho rychlost a autorizuje jej, často bez parsování JSON. Od verze
2026-07-28 klienti HTTP kopírují metodu JSON-RPC, název nástroje nebo prostředku
a vybrané argumenty nástroje do hlaviček HTTP, aby to brány mohly dělat
jednoduše a levně. Tyto hlavičky obsahují tvrzení klienta, nikoli fakta. V této úloze
vytvoříte bránu, která ověří, že se hlavičky shodují s tělem, ověří
token a poté autorizuje na základě tokenu a těla, které předává dál, nikdy ne
jen na základě hlavičky.

Představte si recepci v kancelářské budově. Na návštěvnické nálepce máte „3. patro,
schůzka se Samem.“ Ochranka ověří, že nálepka odpovídá rezervaci v
návštěvní knize, zkontroluje váš průkaz totožnosti a rozhodne podle rezervace a
průkazu. Pokud nálepka neodpovídá rezervaci, pošle vás zpět na recepci; samotná
nálepka vám nikdy neotevře dveře.

## Cíle výuky

- Ověřte `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, a `Mcp-Param-*`
  podle těla JSON-RPC a při neshodě požadavek odmítněte s HTTP 400 a `-32020`.
- Označte necitlivý argument nástroje pomocí `x-mcp-header`a rozpoznávejte
  anotace, které specifikace zakazuje.
- Oddělte ověřování (podpisu, vydavatele, příjemce a platnosti) od
  autorizace (rozsahů oprávnění)a prokažte, že mapované hlavičky nikdy neudělují přístup.
- Vraťte `403 insufficient_scope` výzvu a poté proveďte omezený krok zvýšení oprávnění, který
  vyžádá sjednocení rozsahů a ošetří případ, kdy uživatel odmítne.
- Přeneste kontext trasování W3C `traceparent`, `tracestate`a `baggage` přes spojení MCP k
  navazujícímu poskytovateli a cestou odstraňte citlivá metadata.
- Zopakujte zápis, jehož odpověď se ztratila, s novým ID požadavku a stejným
  klíčem operace, aby se zápis provedl pouze jednou.

## Předpoklady

Dokončete lekce [Pozdrav MCP chráněný pomocí OAuth](../mcp-oauth2-demo/README.md),
[Směrování požadavků na nástroje MCP](../mcp-routing/README.md)a
[Bezstavové požadavky a explicitní identifikátory](../../03-GettingStarted/17-stateless-core/README.md).
Ukázka [autorizace CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
představuje kontroly hlaviček a RFC 9207, na které tato úloha navazuje.

| Jazyk | Prostředí | Připnutá verze SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Řešení v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` a `@modelcontextprotocol/client` 2.4.0 | [Řešení v TypeScriptu](solution/typescript/README.md) |

Nepotřebujete cloudové předplatné, skutečného poskytovatele identity ani produkční
přihlašovací údaje. Vše běží na `127.0.0.1` s místním vydavatelem, jehož podepisovací
klíč je záměrně veřejný, proto ho nikdy znovu nepoužívejte. Zásady Azure API Management
na konci této lekce jsou volitelnou, netestovanou rozšiřující částí.

## Průběh požadavku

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

Každé řešení má stejné čtyři části:

| Část | Python | TypeScript | Funkce |
| --- | --- | --- | --- |
| Brána | `gateway.py` | `src/gateway.ts` | Ověřuje, autentizuje a autorizuje, zaznamenává úsek trasování a předává přesně ty bajty, které zkontrolovala. |
| Server MCP | `server.py` | `src/server.ts` | Zpřístupňuje `get_forecast(region)` a `book_slot(operation_key, region, slot)`, znovu kontroluje rozsahy oprávnění a volá poskytovatele. |
| Klient hostitele | `client.py` | `src/client.ts` | Zrcadlí hlavičky, zvyšuje rozsahy oprávnění, propaguje kontext trasování a bezpečně opakuje požadavky se ztracenými odpověďmi. |
| Vydavatel pro úlohu | `tokens.py` | `src/tokens.ts` | Vydává a ověřuje tokeny HS256 a simuluje souhlas a výměnu kódu. |

## Spuštění úlohy

Ve složce [`solution/python`](solution/python/README.md)nainstalujte připnutou verzi SDK a
spusťte klienta hostitele. Spustí poskytovatele, server MCP a bránu
na volných portech loopback rozhraní.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Očekávaný výstup:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Výstup | Co ukazuje |
| --- | --- |
| `tools/list` | Žádný z nástrojů není vyloučen, takže obě `x-mcp-header` anotace jsou platné. |
| `same_trace` | Úsek trasování serveru sdílí ID trasování hostitele. |
| `provider hop` | Hostitel odeslal `tenant=contoso,user.email=alice@example.com`. K poskytovateli se dostal pouze člen uvedený na `tenant` seznamu povolených. |
| `step-up consent` | Token měl `forecast:read`. `book_slot` Výzva požadovala `slots:book`a klient si vyžádal sjednocení obou rozsahů. |
| `book_slot` | Brána zahodila první odpověď poté, co byla rezervace potvrzena. Opakovaný požadavek použil nové ID požadavku a stejný klíč operace, takže úložiště vrátilo uloženou rezervaci místo vytvoření druhé. |

Řešení v TypeScriptu obsahuje pouze testy. Ve složce
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Porovnejte směrovací hlavičky s tělem

Klient Streamable HTTP odesílá tyto hlavičky u každého požadavku POST. Brána je může
číst bez parsování JSON, proto musí nejprve ověřit, že jsou pravdivé.

| Hlavička | Zdroj v těle | Povinná při |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Každém požadavku |
| `Mcp-Method` | `method` | Každém požadavku |
| `Mcp-Name` | `params.name` | `tools/call` a `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metoda, která nic nepojmenovává, například `tools/list` nebo `server/discover`, nemá žádný
`Mcp-Name`a brána ji přijme:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Začněte platným požadavkem a změňte jednu věc; brána jej odmítne
ještě před předáním dál. Jde o stejné negativní případy, které
[bezpečnostní ukázka verze 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
odesílá svému serveru:

| Změna platného požadavku | Výsledek | Test Pythonu |
| --- | --- | --- |
| Odeberte `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Odešlete `Mcp-Method: tools/list` s `tools/call` tělem | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Odešlete `tools/call` bez `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Odešlete `resources/read` s `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Odeberte `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Odešlete `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` s `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Platný `tools/list` požadavek výše bez `Mcp-Name`je
`test_tools_list_without_mcp_name_passes`.

U `resources/read`, `Mcp-Name` obsahuje URI, například
`Mcp-Name: forecast://regions`. Hodnota, kterou nelze přenést jako prosté ASCII, používá
zástupnou hodnotu `=?base64?...?=` a brána ji před porovnáním dekóduje.

Brána provádí kontroly v pevném pořadí a každé selhání zastaví
požadavek ještě před předáním dál:

1. Odmítnutí požadavku z prohlížeče `Origin` (403), těla, které není ve formátu JSON (415), nebo těla většího než
   64 KB (413).
2. Ověření bearer tokenu (401).
3. Parsování jednoho požadavku JSON-RPC (`-32700` nebo `-32600`).
4. Odmítnutí opakované směrovací hlavičky, chybějícího `MCP-Protocol-Version`
   (`-32020`)nebo verze, kterou brána nepodporuje (`-32022`).
5. Kontrola hodnot `Mcp-Method` a `Mcp-Name` podle těla (`-32020`).
6. Vyhledání nástroje nebo metody v zásadách brány. Vše, co v nich není uvedeno, bude
   403 `access_denied`.
7. Kontrola každé `Mcp-Param-*` hlavičky podle argumentů nástroje (`-32020`).
8. Kontrola rozsahů oprávnění (403 `insufficient_scope`).
9. Záznam úseku trasování brány a předání ověřených bajtů.

Pokud hlavička neodpovídá tělu, vrátí se HTTP 400 a chyba JSON-RPC,
například:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Zrcadlení necitlivého argumentu pomocí `Mcp-Param-Region`

Server může požádat klienty, aby zkopírovali argument nástroje do `Mcp-Param-{Name}`
hlavičky. Oblast předpovědi počasí není citlivá, proto ji server Python označí anotací:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` poté vrátí toto schéma vlastnosti a klient při každém volání odešle
`Mcp-Param-Region: north` :

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Specifikace považuje anotaci za neplatnou, pokud je její hodnota prázdná, není
tokenem RFC 9110 nebo se bez ohledu na velikost písmen opakuje v jiné anotaci. Neplatná je také
u `number`, `object`nebo `array` parametru nebo u vlastnosti
dosažené prostřednictvím `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
nebo `$ref`. Klienti musí nástroj s neplatnou anotací ze svého seznamu nástrojů vynechat.
SDK pro Python jde ještě dál a odmítne nástroj zaregistrovat.

> [!IMPORTANT]
> Proxy servery, nástroje pro vyvažování zátěže a protokoly mohou vidět hodnoty hlaviček. Nikdy neanotujte
> heslo, klíč API, token ani osobní údaje. Specifikace uvádí, že servery
> **NEMĚLY** to dělat.

Brána také předává `Mcp-Param-*` hlavičku, kterou nerozpozná, jak vyžaduje
specifikace, tato hlavička však nikdy neovlivní rozhodnutí podle zásad.

## Nejprve autentizujte, pak autorizujte podle těla

Brána provádí dvě samostatné kontroly a pro každé jejich selhání existuje
vlastní test.

**Autentizace** odpovídá na otázku „Kdo volá?“ Brána ověří
podpis, `iss`, `aud`a `exp`. Token od jiného vydavatele selže, i
když obsahuje všechny rozsahy oprávnění; selže také token vydaný pro jiný prostředek,
protože příjemcem musí být URL této brány. Oba případy vrátí 401 `invalid_token`.
Požadavek bez tokenu vrátí 401 bez kódu chyby a také `scope` a
`resource_metadata` aby klient věděl, kde začít:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizace** odpovídá na otázku „Smí tento volající provést to, co požaduje tělo?“ Brána
přečte název nástroje z těla (poté, co ověří shodu s hlavičkami,) a
vyhledá požadovaný rozsah oprávnění. `slots:admin` zahrnuje `slots:book`, protože
servery musí zohledňovat hierarchie rozsahů oprávnění. Chybějící rozsah vyvolá jedinou
výzvu, která uvádí všechny rozsahy potřebné pro danou operaci:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Mapované hlavičky nikdy neautorizují. Požadavek, jehož hlavičky uvádějí
`get_forecast` zatímco tělo volá `book_slot` selže při kontrole hlaviček dříve, než se
spustí jakákoli logika rozsahů oprávnění. Identita volajícího pochází výhradně z nároku `sub`
v tokenu. Brána ignoruje `clientInfo` a předává dál pouze hlavičky uvedené na seznamu povolených,
takže hlavička, jako je `X-User: admin` se k serveru nikdy nedostane.

Server MCP znovu ověří stejný token a znovu zkontroluje rozsahy oprávnění, takže požadavek,
který obejde bránu, stejně nemůže provést nic nad rámec oprávnění tokenu. Když
server volá poskytovatele, používá vlastní přihlašovací údaje, nikdy token uživatele.

## Zvyšte oprávnění, pokud chybí rozsah

Když hostitel obdrží `403 insufficient_scope`, provede následující:

1. Přečte `scope` z výzvy.
2. Vyžádá si sjednocení rozsahů, o které žádal dříve, a rozsahů uvedených ve výzvě.
   V Pythonu to provádí `union_scopes()` z `mcp.client.auth.utils` .
3. Spustí proces souhlasu. Vydavatel pro úlohu zavolá zpětné volání souhlasu, které test může nastavit
   tak, aby souhlasilo, odmítlo požadavek nebo udělilo jen některé rozsahy oprávnění.
4. Ověřuje `iss` v autorizační odpovědi vůči zaznamenanému vydavateli
   před výměnou kódu (RFC 9207).
5. Jednou zopakuje původní požadavek s novým tokenem a novým ID požadavku.

Klient povoluje jeden krok zvýšení oprávnění pro každý server a operaci. Pokud uživatel
odmítne, klient vyvolá `StepUpDeclined`, ponechá si stávající token a
u dané operace už znovu nezobrazí výzvu. Volání, která už starý token povolil,
budou dál fungovat. Pokud vydavatel udělí jen některé z rozsahů oprávnění, opakovaný požadavek
znovu selže a klient se zastaví, místo aby pokračoval ve smyčce.

> [!NOTE]
> Laboratorní vydavatel nemá přesměrování v prohlížeči, PKCE, zjišťování ani registraci
> klienta. Ukazuje pouze logiku souhlasu, sjednocení rozsahů oprávnění, `iss`a opakování požadavku. Pro úplný tok autorizačního kódu použijte
> ukázku [autorizace CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> nebo skutečného poskytovatele identity.

## Přenesení trasování přes skok MCP

Hostitel vkládá do požadavku kontext trasování W3C `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Každý skok zahájí podřízený rozsah se stejným ID trasování a novým ID rozsahu:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Rozsahy brány a serveru jsou sourozenecké, protože brána předává tělo beze změny, takže
stále označuje rozsah hostitele. Aby byl `_meta.traceparent` rozsah brány rodičem serveru, musela by brána přepsat tělo, které právě
ověřila.
Na skoku k poskytovateli server posílá trasování ve standardních hlavičkách HTTP. Předává

je
pouze tehdy, když jsou `tracestate` analyzované, a ponechává pouze `traceparent` klíče metadat, které jsou na seznamu povolených. Odstraňuje vlastnosti členů oddělené středníkem,
protože seznam povolených klíčů tato oprávnění nepovoluje. Tím se zahodí
jak samostatný člen, tak vlastnost v rámci
`user.email` . Neplatný `tenant`nezpůsobí selhání volání. Server zahájí nové trasování a zahodí
`traceparent` , jak vyžaduje W3C Trace Context.
`tracestate`Opakování požadavku po ztrátě odpovědi bez druhého vedlejšího účinku

## Dne 2026-07-28 dojde kvůli poškozenému proudu odpovědi ke ztrátě probíhajícího požadavku. Neexistuje

žádné
opakované přehrání. Klient musí požadavek odeslat znovu s novým `Last-Event-ID` ID požadavku, takže vaše aplikace musí zajistit, aby bylo opakování bezpečné.
Testovací brána předá volání

, umožní potvrzení rezervace a `book_slot` pak vrátí prázdný proud událostí. Klient neobdrží odpověď a vyvolá
. Poté odešle stejné argumenty, včetně stejného
`ResponseLost`, ale pod novým ID JSON-RPC. Úložiště rezervací je indexováno podle volajícího
`operation_key`a klíče operace, takže vrátí první rezervaci s
místo toho, aby vytvořilo další. Odpovídající test ukazuje, že nový klíč by vytvořil `replayed: true`
dvě rezervace, a další test ukazuje, že opětovné použití klíče s odlišnými argumenty selže.
Vygenerujte klíč operace jednou pro každý uživatelský záměr, ještě před prvním

> [!TIP]
> pokusem, a při každém opakování tohoto záměru ho použijte znovu.
> Normativní požadavky a praxe v laboratoři

## Pravidlo

| Úroveň | Zdroj | Důkazy z laboratoře | Odesílejte |
| --- | --- | --- | --- |
| v každém požadavku a `Mcp-Method` v `Mcp-Name` a `tools/call`, `resources/read`POVINNÉ `prompts/get` | Standardní hlavičky požadavku | [SEP-2243](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (Testy směrování) | Při chybějící nebo neodpovídající hlavičce směrování vraťte 400 a |
| MUSÍ `-32020` | Ověření na serveru | [Testy směrování](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Zprostředkovatel, který se spoléhá na zrcadlené hlavičky, odmítá chybějící nebo starší verzi |
| MĚL BY | Ověření na serveru | [Testy verzí](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Servery mohou anotovat parametry; klienti je zrcadlí a nástroje s neplatnými anotacemi vyřazují |
| MŮŽE | MUSÍ / Vlastní hlavičky z parametrů nástroje | [SEP-2243](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (testy) | `Mcp-Param` Neanotujte citlivé parametry |
| NEMĚL BY | Nástroje: | [je jediná anotovaná hodnota `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` Ověřujte hodnoty hlaviček podle těla; nepředávejte nerozpoznané |
| hlavičky `Mcp-Param-*` MUSÍ | Chování serveru u vlastních hlaviček | [testy](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` Ověřte hlavičku |
| a neplatnou odmítněte kódem 403 `Origin` MUSÍ | Zabezpečení a koncový bod | [Test původu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Ověřte cílovou skupinu tokenu; neplatný nebo prošlý token musí vrátit 401 |
| MUSÍ | Zpracování tokenů | [Testy ověřování](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Nepředávejte token klienta navazujícímu rozhraní API |
| NESMÍ | Aspekty zabezpečení | [Test přihlašovacích údajů poskytovatele](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Vraťte 403 s |
| a `insufficient_scope`, `scope`, přičemž v jedné výzvě uveďte všechny požadované rozsahy oprávnění `resource_metadata`MĚL BY | Chyby běhového prostředí při nedostatečném rozsahu oprávnění | [Testy rozsahů oprávnění](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Zohledněte hierarchie rozsahů oprávnění |
| MUSÍ | Tok zvýšení oprávnění | [test](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` Požádejte o sjednocení rozsahů oprávnění, opakujte požadavek nejvýše několikrát a evidujte pokusy |
| MĚL BY | Tok zvýšení oprávnění | [Testy zvýšení oprávnění](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Před výměnou kódu ověřte přítomnost |
| MUSÍ `iss` Ověření autorizační odpovědi | SEP-2468 | [Testy RFC 9207](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (Pokud jsou přítomné,) | a |
| musí odpovídat formátům W3C `traceparent`, `tracestate`MUSÍ `baggage` SEP-414 | Testy trasování | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Znovu odešlete požadavek z poškozeného proudu s novým ID požadavku) | MUSÍ |
| Položka 9 changelogu | SEP-2575 | [Testy zahozených odpovědí](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (Odmítněte neznámé nástroje, povolujte předávané hlavičky jen ze seznamu, filtrujte metadata a používejte klíč operace) | Postup |
| Tato laboratoř | Všechny skupiny testů | Namapování kontrol na Azure API Management | volitelné |

## nastiňuje tytéž kontroly jako zásadu Azure API (Management podle)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Konfigurace hranice APIM
. Používá
[k ověřování, analyzuje tělo pomocí](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
, porovnává `validate-jwt` a
`preserveContent: true`s tělem, kontroluje rozsahy oprávnění ve validovaném tokenu a `Mcp-Method`, `Mcp-Name`předává požadavek pomocí
`Mcp-Param-Region` je volitelná možnost, která nebyla otestována. Nebyla nasazena ani spuštěna. Než se na ni spolehnete, otestujte
ji v instanci API Managementu, která není produkční. Referenční chování určují testy v Pythonu a TypeScriptu. `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` Rozdíly mezi SDK, kterých si všimnete
> Neplatné anotace
> Python při registraci nástroje vyvolá

## . TypeScript 2.4.0 zaznamená upozornění a přesto nástroj zaregistruje, takže test

- **TypeScriptu kontroluje vlastní skener anotací brány.:** Kontroly směrování `InvalidSignature` Pythoní
  kontroluje
  . TypeScript SDK interně provádí kontroly přítomnosti a názvu, takže
- **je provádí samo.:** Výzva při chybějícím tokenu `classify_inbound_request()` Obě laboratorní brány neodesílají žádný chybový kód, když `Mcp-Name`.
  chybí token, jak doporučuje oddíl 3.1 RFC 6750. Vlastní
  `src/gateway.ts` modul TypeScript SDK
- **přidává:** Topologie
  Python spouští bránu, server a poskytovatele jako tři naslouchající procesy na loopbacku. TypeScript spouští na loopbacku pouze bránu a volá
  server a poskytovatele v rámci procesu. `requireBearerAuth` Ověření chování `invalid_token`.
- **Python obsahuje 44 testů v:** a TypeScript 27 testů v
  . Testy jsou offline a používají dočasné porty loopbacku.
  Kritérium

## Test v Pythonu

Test v TypeScriptu `test_gateway.py`Platný požadavek bez
`test/gateway.test.ts`projde

| „výpis nástrojů bez Mcp-Name projde“ | je URI v | Nepřevedeno |
| --- | --- | --- |
| Chybějící nebo neodpovídající `Mcp-Name` vrátí 400 a | `test_tools_list_without_mcp_name_passes` | „chybějící Mcp-Method je odmítnuta kódem 400 a -32020“, „Mcp-Method, která nesouhlasí s tělem, je odmítnuta“/Chybějící nebo neodpovídající |
| `Mcp-Name` je odmítnuta a nepředává se dál `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | „Mcp-Name, která nesouhlasí s tělem, je odmítnuta a nepředává se dál“, „volání tools |
| bez Mcp-Name je odmítnuto a nepředává se dál“ `Mcp-Method` Ověřuje se verze protokolu `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „chybějící verze protokolu vrací -32020 a starší verze -32022“ |
| Opakované hlavičky, `Mcp-Name` a GET jsou odmítnuty | `test_missing_mcp_name_on_tools_call_rejected` | „opakovaná hlavička směrování je odmítnuta“/Platná |
| anotace se zrcadlí a ověřuje | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „uvedené schéma obsahuje x-mcp-header a klient SDK ji zrcadlí“ |
| Neplatná anotace je odmítnuta `Origin`„platné a neplatné anotace x-mcp-header“ | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | Neshoda mezi hlavičkou |
| a tělem nebo chybějící `Mcp-Param-Region` hlavička je odmítnuta | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „hlavička Region, která nesouhlasí s tělem, je odmítnuta a nepředává se dál“, „chybějící hlavička Region je odmítnuta“ |
| Nerozpoznaná | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | hlavička se předává dál, ale nic nepovoluje |
| Nepřevedeno/Ověřování: chybějící token, vydavatel, cílová skupina, platnost, podpis `Mcp-Param` „chybějící token vrací 401 s metadaty prostředku a bez chybového kódu“, „token od nesprávného vydavatele vrací 401 i se všemi rozsahy oprávnění“, „token pro jiný prostředek vrací 401“, „prošlý token vrací 401“ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | Autorizace: rozsahy oprávnění oddělené od vydavatele |
| „chybějící rozsah oprávnění vrací 403 `Mcp-Param` s požadovaným rozsahem oprávnění“ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Odvozené hlavičky a |
| neautorizují | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „odvozené hlavičky neautorizují: hlavičky označují povolený nástroj, tělo jiný“, „identita pochází z tokenu, nikoli z clientInfo nebo hlavičky“ |
| Server znovu ověřuje rozsahy oprávnění | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „server znovu ověří rozsahy oprávnění, když se obejde brána“ insufficient_scope Zvýšení oprávnění: výzva, souhlas, sjednocení, jedno opakování |
| „výzva, souhlas, sjednocení rozsahů oprávnění a jedno opakování“ `clientInfo` Odmítnutí zvýšení oprávnění zachová stávající přístup a nezpůsobí smyčku | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „odmítnutí zachová stávající přístup a nezpůsobí smyčku“ |
| Počet opakování při zvýšení oprávnění je omezen | `test_server_rechecks_scope_when_gateway_bypassed` | „počet opakování je omezen, když vydavatel udělí jen podmnožinu“ |
| RFC 9207 | `test_step_up_challenge_consent_union_and_single_retry` | se ověřuje před výměnou kódu |
| „RFC 9207: nesprávná nebo chybějící iss zastaví tok před výměnou tokenu“ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | Stejné ID trasování a správné rodičovské vazby k poskytovateli |
| „stejné ID trasování, nová ID rozsahů, zachovaný tracestate, zahozena citlivá metadata“ | `test_step_up_bounded_when_issuer_grants_subset` | zachováno, citlivá metadata zahozena, uživatelský token se nepředává dál |
| „stejné ID trasování, nová ID rozsahů, zachovaný tracestate, zahozena citlivá metadata“ `iss` Neplatný | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | zahájí nové trasování |
| „neplatný traceparent zahájí nové trasování, místo aby volání selhalo“ | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | Zahozená odpověď: nové ID, stejný klíč, jeden vedlejší účinek, žádné |
| `tracestate` „nové ID požadavku, stejný klíč operace, jedna rezervace“ | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „nové ID požadavku, stejný klíč operace, jedna rezervace“ |
| Rozsah oprávnění `traceparent` nedostatečný | `test_malformed_traceparent_starts_new_trace_not_rejected` | „nové ID požadavku, stejný klíč operace, jedna rezervace“ |
| Zahozená odpověď: nové ID, stejný klíč, jeden vedlejší účinek, žádné `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „nové ID požadavku, stejný klíč operace, jedna rezervace“ |
| Ztracená odpověď bez zbývajících pokusů o opakování vyvolá `ResponseLost` | `test_fresh_key_retry_would_double_book` | „ztracená odpověď se po vyčerpání počtu opakování projeví jako ResponseLost“ |
| Nový klíč provede rezervaci dvakrát a opětovné použití klíče s novými argumenty skončí chybou | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nepřeneseno |
| Zdokumentovaný výstup ukázky se shoduje | `test_documented_demo_output` | Není relevantní |

## Co tento praktický úkol nepokrývá

- Skutečný poskytovatel identity, přesměrování v prohlížeči, PKCE a autorizační server
  jeho zjišťování, registrace klienta a obnovovací tokeny.
- Sada SDK a exportér OpenTelemetry. Praktický úkol zaznamenává spany do paměti, takže testy
  je mohou ověřovat.
- Ukládání odpovědí do mezipaměti na bráně. U každého výsledku zkontrolujte `cacheScope` ještě než
  sdílený prostředník odpověď uloží do mezipaměti.
- Rozšíření Tasks, omezení rychlosti a správa produkčních klíčů.

## Původ zdrojů

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`a
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (odmítá neplatný `x-mcp-header` při registraci) a
  `src/mcp/client/auth/utils.py` (`union_scopes` a
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) a
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Vzory v tomto praktickém úkolu vycházejí z `02-Security/samples/cimd-dcr-auth` v tomto
  úložišti, aniž by ho měnily.
- [Přenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  a [záznam změn z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)a
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Zpět k [lekcím Pokročilá témata](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->