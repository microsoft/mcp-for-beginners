# Politika brány: autorizujte požiadavku, ktorú brána skutočne preposiela

> Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mnohé nasadenia MCP umiestňujú pred server bránu. Brána smeruje
obmedzuje rýchlosť a autorizuje prevádzku, často bez parsovania JSON. Od
2026-07-28 klienti HTTP kopírujú metódu JSON-RPC, názov nástroja alebo zdroja
a vybrané argumenty nástroja do hlavičiek HTTP, aby to brány mohli robiť
jednoducho. Tieto hlavičky sú tvrdenia klienta, nie fakty. V tomto laboratórnom cvičení
vytvoríte bránu, ktorá overí, že hlavičky zodpovedajú telu, overí
token a potom autorizuje na základe tokenu a tela, ktoré preposiela, nikdy nie
iba na základe hlavičky.

Predstavte si recepciu kancelárskej budovy. Na návštevníckej nálepke máte „3. poschodie,
stretnutie so Samom.“ Strážnik skontroluje, či sa nálepka zhoduje s rezerváciou v
knihe návštev, skontroluje váš preukaz totožnosti a rozhodne na základe rezervácie a
preukazu totožnosti. Ak sa nálepka nezhoduje s rezerváciou, pošlú vás späť na recepciu
a samotná nálepka nikdy neotvorí dvere.

## Ciele vzdelávania

- Skontrolujte `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`a `Mcp-Param-*`
  voči telu JSON-RPC a pri nezhode požiadavku odmietnite s HTTP 400 a `-32020`.
- Označte neosobný argument nástroja pomocou `x-mcp-header`a rozpoznajte
  anotácie, ktoré špecifikácia zakazuje.
- Oddeľte autentifikáciu (podpis, vydavateľa, publikum, platnosť) od
  autorizácie (rozsahov oprávnení)a dokážte, že premietnuté hlavičky nikdy neudeľujú prístup.
- Vráťte `403 insufficient_scope` výzvu a potom vykonajte ohraničený proces zvýšenia oprávnení, ktorý
  požiada o zjednotenie rozsahov oprávnení a zvládne prípad, keď používateľ odmietne.
- Preneste kontext `traceparent`, `tracestate`a `baggage` cez preskok MCP k
  nadväzujúcemu poskytovateľovi a cestou odstráňte citlivé údaje.
- Zopakujte zápis, ktorého odpoveď sa stratila, s novým ID požiadavky a rovnakým
  kľúčom operácie, aby sa zápis vykonal iba raz.

## Predpoklady

Dokončite [Uvítanie MCP chránené protokolom OAuth](../mcp-oauth2-demo/README.md),
[Smerovanie požiadaviek nástrojov MCP](../mcp-routing/README.md)a
[Bezstavové požiadavky a explicitné identifikátory](../../03-GettingStarted/17-stateless-core/README.md).
Ukážka [autorizácie CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
predstavuje kontroly hlavičiek a RFC 9207, na ktorých toto laboratórne cvičenie stavia.

| Jazyk | Runtime | Pripnutá súprava SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` a `@modelcontextprotocol/client` 2.4.0 | [Riešenie v TypeScript](solution/typescript/README.md) |

Nepotrebujete cloudové predplatné, skutočného poskytovateľa identity ani produkčné
prihlasovacie údaje. Všetko sa spúšťa `127.0.0.1` s lokálnym vydavateľom, ktorého podpisovací
kľúč je zámerne verejný, preto ho nikdy nepoužívajte opakovane. Politika Azure API Management
na konci tejto lekcie je voliteľným, neotestovaným doplnkom.

## Priebeh požiadavky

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

Každé riešenie pozostáva z tých istých štyroch častí:

| Časť | Python | TypeScript | Čo robí |
| --- | --- | --- | --- |
| Brána | `gateway.py` | `src/gateway.ts` | Overuje, autentifikuje, autorizuje, zaznamená rozsah a preposiela presné bajty, ktoré skontrolovala. |
| Server MCP | `server.py` | `src/server.ts` | Poskytuje `get_forecast(region)` a `book_slot(operation_key, region, slot)`, opätovne kontroluje rozsahy oprávnení a volá poskytovateľa. |
| Klient hostiteľa | `client.py` | `src/client.ts` | Zrkadlí hlavičky, zvyšuje rozsahy oprávnení, šíri kontext trasovania a bezpečne opakuje požiadavky pri stratených odpovediach. |
| Vydavateľ laboratória | `tokens.py` | `src/tokens.ts` | Vydáva a overuje tokeny HS256 a simuluje súhlas a výmenu kódu. |

## Spustenie laboratórneho cvičenia

V adresári [`solution/python`](solution/python/README.md)nainštalujte pripnutú súpravu SDK a
spustite klienta hostiteľa. Spustí poskytovateľa, server MCP a bránu
na voľných portoch loopback.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Očakávaný výstup:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Výstup | Čo ukazuje |
| --- | --- |
| `tools/list` | Žiadny z nástrojov nie je vylúčený, takže obe `x-mcp-header` anotácie sú platné. |
| `same_trace` | Rozsah servera zdieľa ID trasovania hostiteľa. |
| `provider hop` | Hostiteľ odoslal `tenant=contoso,user.email=alice@example.com`. K poskytovateľovi sa dostal iba `tenant` povolený člen. |
| `step-up consent` | Token mal `forecast:read`. Výzva `book_slot` požadovala `slots:book`, a klient požiadal o ich zjednotenie. |
| `book_slot` | Brána zahodila prvú odpoveď po potvrdení rezervácie. Opakovaná požiadavka použila nové ID požiadavky a rovnaký kľúč operácie, takže úložisko prehralo rezerváciu namiesto vytvorenia druhej. |

Riešenie v TypeScripte obsahuje iba testy. V adresári
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kontrola smerovacích hlavičiek voči telu

Klient Streamable HTTP odosiela tieto hlavičky pri každej požiadavke POST. Brána ich môže
čítať bez parsovania JSON, preto musí najprv overiť, že sú pravdivé.

| Hlavička | Zdroj v tele | Povinná pri |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Každej požiadavke |
| `Mcp-Method` | `method` | Každej požiadavke |
| `Mcp-Name` | `params.name` | `tools/call` a `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metóda, ktorá nič nepomenúva, napríklad `tools/list` alebo `server/discover`, nemá
`Mcp-Name`, a brána ju prijme:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Začnite platnou požiadavkou a zmeňte jednu vec; brána ju odmietne
ešte pred preposlaním čohokoľvek. Ide o tie isté negatívne prípady, ktoré
[bezpečnostná ukážka verzie 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
odosiela na svoj server:

| Zmena platnej požiadavky | Výsledok | Test v Pythone |
| --- | --- | --- |
| Odstráňte `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Odošlite `Mcp-Method: tools/list` s `tools/call` telom | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Odošlite `tools/call` bez `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Odošlite `resources/read` s `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Odstráňte `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Odošlite `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` s `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Platná `tools/list` požiadavka uvedená vyššie, bez `Mcp-Name`, je
`test_tools_list_without_mcp_name_passes`.

Pri `resources/read`, `Mcp-Name` prenáša URI, napríklad
`Mcp-Name: forecast://regions`. Hodnota, ktorú nemožno preniesť ako obyčajné ASCII, používa
zástupnú hodnotu `=?base64?...?=` a brána ju pred porovnaním dekóduje.

Brána vykonáva kontroly v pevnom poradí a každé zlyhanie zastaví
požiadavku ešte pred jej preposlaním:

1. Odmietnite požiadavku z prehliadača `Origin` (403), telo, ktoré nie je vo formáte JSON (415), alebo telo väčšie ako
   64 KB (413).
2. Autentifikujte nosný token (401).
3. Parsujte jednu požiadavku JSON-RPC (`-32700` alebo `-32600`).
4. Odmietnite opakovanú smerovaciu hlavičku, chýbajúcu `MCP-Protocol-Version`
   (`-32020`)alebo verziu, ktorú brána nepodporuje (`-32022`).
5. Skontrolujte `Mcp-Method` a `Mcp-Name` voči telu (`-32020`).
6. Vyhľadajte nástroj alebo metódu v politike brány. Všetko, čo v nej nie je uvedené, bude
   403 `access_denied`.
7. Skontrolujte každú `Mcp-Param-*` hlavičku voči argumentom nástroja (`-32020`).
8. Skontrolujte rozsahy oprávnení (403 `insufficient_scope`).
9. Zaznamenajte rozsah brány a prepošlite overené bajty.

Ak hlavička nesúhlasí s telom, vráti sa HTTP 400 a chyba JSON-RPC,
napríklad:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Zrkadlenie neosobného argumentu pomocou `Mcp-Param-Region`

Server môže od klientov požadovať, aby skopírovali argument nástroja do `Mcp-Param-{Name}`
hlavičky. Oblasť predpovede nie je tajná, preto ju server v Pythone anotuje:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` potom vráti túto schému vlastnosti a klient odošle
`Mcp-Param-Region: north` pri každom volaní:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Špecifikácia považuje anotáciu za neplatnú, ak je jej hodnota prázdna, nie je
tokenom RFC 9110 alebo sa zhoduje s inou anotáciou bez ohľadu na veľkosť písmen. Neplatná je
aj pri `number`, `object`alebo `array` parametri, ani pri vlastnosti
dosiahnutej cez `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
alebo `$ref`. Klienti musia neplatne anotovaný nástroj odstrániť zo svojho
zoznamu nástrojov. Súprava SDK v Pythone zachádza ešte ďalej a odmietne nástroj zaregistrovať.

> [!IMPORTANT]
> Proxy servery, nástroje na vyvažovanie záťaže a protokoly môžu vidieť hodnoty hlavičiek. Nikdy neanotujte
> heslo, kľúč API, token ani osobné údaje. Špecifikácia uvádza, že servery
> **BY NEMALI** takto postupovať.

Brána tiež preposiela hlavičku `Mcp-Param-*` ktorú nepozná, ako to vyžaduje
špecifikácia, táto hlavička však nikdy nemení rozhodnutie o politike.

## Najprv autentifikácia, potom autorizácia na základe tela

Brána vykonáva dve samostatné kontroly a test pokrýva každé zlyhanie
osobitne.

**Autentifikácia** odpovedá na otázku „Kto volá?“ Brána overuje
podpis, `iss`, `aud`a `exp`. Token od iného vydavateľa zlyhá, aj
keď obsahuje všetky rozsahy oprávnení, a token vydaný pre iný zdroj zlyhá,
pretože publikum musí byť URL tejto brány. Obe požiadavky dostanú 401 `invalid_token`.
Požiadavka bez tokenu dostane 401 bez kódu chyby, spolu s `scope` a
`resource_metadata` aby klient vedel, kde začať:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizácia** odpovedá na otázku „Môže tento volajúci urobiť to, čo požaduje telo?“ Brána
prečíta názov nástroja z tela (po potvrdení, že sa hlavičky zhodujú) a
vyhľadá požadovaný rozsah oprávnení. `slots:admin` zahŕňa `slots:book`, pretože
servery musia zohľadňovať hierarchiu rozsahov oprávnení. Chýbajúci rozsah oprávnení vyvolá jedinú
výzvu, v ktorej sú uvedené všetky rozsahy potrebné pre operáciu:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Premietnuté hlavičky nikdy neoprávňujú. Požiadavka, ktorej hlavičky uvádzajú
`get_forecast` zatiaľ čo telo volá `book_slot` zlyhá pri kontrole hlavičiek ešte predtým, než sa spustí
akákoľvek logika rozsahov oprávnení. Identita volajúceho pochádza výlučne z nároku `sub`
tokenu. Brána ignoruje `clientInfo` a preposiela iba zoznam povolených
hlavičiek, takže hlavička ako `X-User: admin` sa nikdy nedostane na server.

Server MCP opätovne overuje ten istý token a znovu kontroluje rozsahy oprávnení, takže požiadavka
obchádzajúca bránu stále nemôže vykonať viac, než povoľuje jej token. Keď
server volá poskytovateľa, používa vlastné poverenie, nikdy nie token používateľa.

## Zvýšenie oprávnení pri chýbajúcom rozsahu

Keď hostiteľ dostane `403 insufficient_scope`, postupuje takto:

1. Prečíta `scope` z výzvy.
2. Požiada o zjednotenie rozsahov oprávnení, o ktoré žiadal predtým, a rozsahov uvedených vo výzve.
   V Pythone to vykonáva `union_scopes()` z `mcp.client.auth.utils` .
3. Vykoná súhlas. Vydavateľ v laboratórnom cvičení zavolá funkciu spätného volania pre súhlas, ktorú môže test nastaviť
   na schválenie, odmietnutie alebo udelenie iba niektorých rozsahov oprávnení.
4. Overuje `iss` v autorizačnej odpovedi oproti zaznamenanému vydavateľovi
   pred výmenou kódu (RFC 9207).
5. Zopakuje pôvodnú požiadavku raz s novým tokenom a novým ID požiadavky.

Klient povolí jeden dodatočný krok autorizácie pre každý server a operáciu. Ak používateľ
odmietne, klient vyvolá `StepUpDeclined`, ponechá si existujúci token a
pre danú operáciu už znova nezobrazí výzvu. Volania, ktoré už povolil starý token,
budú naďalej fungovať. Ak vydavateľ udelí len niektoré rozsahy, opakovaná požiadavka
opäť zlyhá a klient sa zastaví namiesto toho, aby vytvoril slučku.

> [!NOTE]
> Laboratórny vydavateľ nepodporuje presmerovanie v prehliadači, PKCE, zisťovanie ani registráciu
> klienta. Zobrazuje iba súhlas, zjednotenie `iss`a logiku opakovania. Použite
> ukážku autorizácie CIMD [Ukážka autorizácie CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> alebo skutočného poskytovateľa identity na kompletný tok autorizačného kódu.

## Prenos stopy cez prechod MCP

Hostiteľ vloží do požiadavky kontext stopy W3C `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Každý prechod vytvorí podradený rozsah s rovnakým ID stopy a novým ID rozsahu:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Rozsahy brány a servera sú súrodenci, pretože brána preposiela telo
bez zmeny, takže `_meta.traceparent` stále označuje rozsah hostiteľa. Aby sa z
brány stal nadradený rozsah servera, musela by prepísať telo, ktoré práve
overila.

Pri prechode k poskytovateľovi server odošle stopu v štandardných hlavičkách HTTP. Preposiela
iba vtedy, keď je `tracestate` rozparsovaný, a ponechá iba `traceparent` povolené kľúče batožiny. Odstraňuje vlastnosti členov oddelené bodkočiarkami,
pretože zoznam povolených kľúčov tieto vlastnosti nepovoľuje. Tým sa zahodí
ako samostatný člen aj ako vlastnosť na
`user.email` . Chybne naformátovaný `tenant`nespôsobí zlyhanie volania. Server začne novú stopu a zahodí
`traceparent` , ako vyžaduje W3C Trace Context.
`tracestate`Opakovanie požiadavky po strate odpovede bez druhého vedľajšieho účinku

## Dňa 2026-07-28 sa pri porušení toku odpovede stratí prebiehajúca požiadavka. Neexistuje

žiadne
opakovanie. Klient musí požiadavku odoslať znova s novým `Last-Event-ID` ID požiadavky, preto musí vaša aplikácia zabezpečiť bezpečné opakovanie.
Testovacia brána prepošle volanie

a nechá rezerváciu potvrdiť, potom `book_slot` vráti prázdny tok udalostí. Klient nevidí odpoveď a vyvolá
. Potom odošle rovnaké argumenty vrátane rovnakého
`ResponseLost`pod novým ID JSON-RPC. Úložisko rezervácií používa ako kľúč volajúceho
`operation_key`a kľúč operácie, takže vráti prvú rezerváciu s
namiesto vytvorenia ďalšej rezervácie. Zodpovedajúci test ukazuje, že s novým kľúčom by sa rezervácia `replayed: true`
vytvorila dvakrát, a ďalší test ukazuje, že opätovné použitie kľúča s inými argumentmi zlyhá.
Kľúč operácie vytvorte raz pre každý zámer používateľa, pred prvým

> [!TIP]
> pokusom, a použite ho znova pri každom opakovaní daného zámeru.
> Normatívne požiadavky a postupy laboratória

## Pravidlo

| Úroveň | Zdroj | Dôkazy z laboratória | Odosielajte |
| --- | --- | --- | --- |
| pri každej požiadavke a `Mcp-Method` pri `Mcp-Name` a `tools/call`, `resources/read`POVINNÉ `prompts/get` | Štandardné hlavičky požiadavky | [SEP-2243](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (Testy smerovania) | Odmietnite chýbajúcu alebo nezhodujúcu sa hlavičku smerovania so stavom 400 a |
| MUSÍ `-32020` | Overovanie na serveri | [Testy smerovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Sprostredkovateľ, ktorý sa spolieha na zrkadlené hlavičky, odmietne chýbajúcu alebo staršiu verziu |
| MAL BY | Overovanie na serveri | [Testy verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Servery MÔŽU anotovať parametre; klienti ich zrkadlia a zahadzujú nástroje s neplatnými anotáciami |
| MÔŽE | MUSÍ / Vlastné hlavičky z parametrov nástroja | [SEP-2243](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (testy) | `Mcp-Param` Neanotujte citlivé parametre |
| NEMAL BY | Nástroje: | [je jediná anotovaná hodnota `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` Overujte hodnoty hlavičiek podľa tela; preposielajte nerozpoznané |
| hlavičky `Mcp-Param-*` MUSÍ | Správanie servera pri vlastných hlavičkách | [testy](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` Overte hlavičku |
| a pri neplatnej hodnote ju odmietnite so stavom 403 `Origin` MUSÍ | Zabezpečenie a koncový bod | [Test pôvodu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Overte cieľovú skupinu tokenu; pri neplatnom alebo exspirovanom tokene vráťte stav 401 |
| MUSÍ | Spracovanie tokenu | [Testy autentifikácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Neposielajte token klienta ďalej do nadradeného API |
| NESMIE | Bezpečnostné hľadiská | [Test prihlasovacích údajov poskytovateľa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Vráťte stav 403 s |
| a `insufficient_scope`, `scope`, pričom všetky potrebné rozsahy uveďte v jednej výzve `resource_metadata`MAL BY | Chyby nedostatočných rozsahov za behu | [Testy rozsahov](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Zohľadnite hierarchie rozsahov |
| MUSÍ | Tok dodatočnej autorizácie | [test](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` Požiadajte o zjednotenie rozsahov, opakujte najviac niekoľkokrát a sledujte počet pokusov |
| MAL BY | Tok dodatočnej autorizácie | [Testy dodatočnej autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Overte prítomnú hodnotu |
| pred výmenou kódu `iss` MUSÍ | Overenie autorizačnej odpovede | [SEP-2468](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (Testy RFC 9207) | Ak je prítomný |
| a `traceparent`, `tracestate`musia zodpovedať formátom W3C `baggage` MUSÍ | SEP-414 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Testy stôp) | Znova odošlite požiadavku z poškodeného toku s novým ID požiadavky |
| MUSÍ | Položka 9 zoznamu zmien | [SEP-2575](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (Testy stratených odpovedí) | Odmietajte neznáme nástroje, povoľujte preposielané hlavičky podľa zoznamu, filtrujte batožinu a používajte kľúč operácie |
| Postup | Toto laboratórium | Všetky skupiny testov | Mapovanie kontrol na Azure API Management |

## voliteľné (zobrazuje rovnaké kontroly ako náčrt politiky Azure API)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Management, podľa
Konfigurácia hranice APIM
[Používa](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
na autentifikáciu, parsuje telo pomocou `validate-jwt` , porovnáva
`preserveContent: true`a `Mcp-Method`, `Mcp-Name`s telom, kontroluje rozsahy z overeného tokenu a
`Mcp-Param-Region` preposiela požiadavku pomocou
je voliteľná možnosť, ktorá nebola testovaná. Nebola nasadená ani spustená. Otestujte `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ju v neinštancii API Management pred nasadením do produkcie. Testy
> v jazykoch Python a TypeScript predstavujú referenčné správanie.
> Rozdiely medzi súpravami SDK, ktoré si všimnete

## Neplatné anotácie

- **Python vyvolá:** pri registrácii `InvalidSignature` nástroja. TypeScript 2.4.0 zaznamená upozornenie a aj tak ho zaregistruje, preto
  test TypeScriptu kontroluje vlastný skener anotácií brány.
  Kontroly smerovania
- **Pythonov:** kontroluje `classify_inbound_request()` Súprava SDK TypeScript interne vykonáva kontroly prítomnosti a názvu, takže `Mcp-Name`.
  ich vykonáva sama.
  `src/gateway.ts` Výzva pri chýbajúcom tokene
- **Obe laboratórne brány neposielajú chybový kód, keď chýba:** token, ako odporúča oddiel 3.1 RFC 6750. Vlastný
  prvok TypeScript SDK
  pridáva `requireBearerAuth` Topológia `invalid_token`.
- **Python spúšťa bránu, server a poskytovateľa ako tri:** slučkové poslucháče. TypeScript spúšťa na slučkovom rozhraní iba bránu a volá
  server aj poskytovateľa v rámci procesu.
  Overenie správania

## Python má 44 testov v súbore

, a TypeScript má 27 testov v súbore `test_gateway.py`. Testy sú offline a používajú dočasné porty slučkového rozhrania.
`test/gateway.test.ts`Kritérium

| Test v Pythone | Test v TypeScripte | Platná požiadavka bez |
| --- | --- | --- |
| prejde `Mcp-Name` „zoznam nástrojov bez Mcp-Name prejde“ | `test_tools_list_without_mcp_name_passes` | je URI v/Neprevzaté |
| `Mcp-Name` Chýbajúca alebo nezhodujúca sa hodnota `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | vráti 400 a |
| „chýbajúca hodnota Mcp-Method sa odmietne so stavom 400 a -32020“, „Mcp-Method, ktorá sa nezhoduje s telom, sa odmietne“ `Mcp-Method` Chýbajúca alebo nezhodujúca sa hodnota `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | sa odmietne a neprepošle |
| „Mcp-Name, ktorá sa nezhoduje s telom, sa odmietne a neprepošle“, „volanie tools `Mcp-Name` bez Mcp-Name sa odmietne a neprepošle“ | `test_missing_mcp_name_on_tools_call_rejected` | Kontroluje sa verzia protokolu/„chýbajúca verzia protokolu je -32020 a staršia verzia je -32022“ |
| Opakované hlavičky, | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | a GET sa odmietnu |
| „opakovaná hlavička smerovania sa odmietne“ `Origin`Platná | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | anotácia sa zrkadlí a overuje |
| „uvedená schéma obsahuje x-mcp-header a klient SDK ju zrkadlí“ `Mcp-Param-Region` Neplatná anotácia sa odmietne | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „platné a neplatné anotácie x-mcp-header“ |
| Nezhoda hlavičky | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | s telom alebo chýbajúca |
| hlavička sa odmietne/„hlavička Region, ktorá sa nezhoduje s telom, sa odmietne a neprepošle“, „chýbajúca hlavička Region sa odmietne“ `Mcp-Param` Nerozpoznaná | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | hlavička sa prepošle a nič nepovoľuje |
| Neprevzaté `Mcp-Param` Autentifikácia: chýbajúci token, vydavateľ, cieľová skupina, platnosť, podpis | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | „pri chýbajúcom tokene sa vráti 401 s metadátami prostriedku a bez chybového kódu“, „token od nesprávneho vydavateľa vráti 401 aj so všetkými rozsahmi“, „token pre iný prostriedok vráti 401“, „exspirovaný token vráti 401“ |
| Autorizácia: rozsahy oddelené od vydavateľa | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „chýbajúci rozsah vráti 403 |
| s rozsahom, o ktorý treba požiadať“ | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | Premietnuté hlavičky a insufficient_scope neoprávňujú |
| „premietnuté hlavičky neoprávňujú: hlavičky označujú povolený nástroj, telo označuje iný“, „identita pochádza z tokenu, nie z clientInfo ani z hlavičky“ `clientInfo` Server opätovne kontroluje rozsahy | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „server opätovne kontroluje rozsahy, keď sa obíde brána“ |
| Dodatočná autorizácia: výzva, súhlas, zjednotenie, jedno opakovanie | `test_server_rechecks_scope_when_gateway_bypassed` | „výzva, súhlas, zjednotenie rozsahov a jedno opakovanie“ |
| Odmietnutie dodatočnej autorizácie zachová existujúci prístup a nevytvorí slučku | `test_step_up_challenge_consent_union_and_single_retry` | „odmietnutie zachová existujúci prístup a nevytvorí slučku“ |
| Počet opakovaní dodatočnej autorizácie je obmedzený | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „počet opakovaní je obmedzený, keď vydavateľ udelí iba podmnožinu“ |
| RFC 9207 | `test_step_up_bounded_when_issuer_grants_subset` | sa overuje pred výmenou kódu |
| „RFC 9207: nesprávna alebo chýbajúca hodnota iss zastaví proces pred výmenou tokenu“ `iss` Rovnaké ID stopy a správne nadradené prepojenia k poskytovateľovi | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „rovnaké ID stopy, nové ID rozsahov, tracestate zachovaný, citlivá batožina zahodená“ |
| zachovaná, citlivá batožina zahodená, token používateľa nepreposlaný | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „rovnaké ID stopy, nové ID rozsahov, tracestate zachovaný, citlivá batožina zahodená“ |
| `tracestate` Chybne naformátovaný | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | začne novú stopu |
| „chybne naformátovaný traceparent začne novú stopu namiesto toho, aby zlyhalo volanie“ `traceparent` Stratená odpoveď: nové ID, rovnaký kľúč, jeden vedľajší účinok, bez | `test_malformed_traceparent_starts_new_trace_not_rejected` | „nové ID požiadavky, rovnaký kľúč operácie, jedna rezervácia“ |
| „nové ID požiadavky, rovnaký kľúč operácie, jedna rezervácia“ `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „nové ID požiadavky, rovnaký kľúč operácie, jedna rezervácia“ |
| Stratená odpoveď bez zostávajúcich opakovaných pokusov vyvolá `ResponseLost` | `test_fresh_key_retry_would_double_book` | "Stratená odpoveď sa po vyčerpaní opakovaných pokusov prejaví ako ResponseLost" |
| Nový kľúč vytvorí dve rezervácie a opätovné použitie kľúča s novými argumentmi zlyhá | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Neprevedené |
| Zdokumentovaný výstup ukážky sa zhoduje | `test_documented_demo_output` | Nevzťahuje sa |

## Čo toto laboratórium nepokrýva

- Skutočný poskytovateľ identity, presmerovania v prehliadači, PKCE, zisťovanie autorizačného servera,
  registrácia klienta a obnovovacie tokeny.
- Súprava SDK a exportér OpenTelemetry. Laboratórium zaznamenáva spany v pamäti, aby ich testy
  mohli overiť.
- Ukladanie odpovedí do vyrovnávacej pamäte na bráne. Skontrolujte hlavičku každého výsledku `cacheScope` skôr, než
  ho zdieľaný sprostredkovateľ uloží do vyrovnávacej pamäte.
- Rozšírenie Tasks, obmedzovanie miery požiadaviek a správa kľúčov v produkčnom prostredí.

## Pôvod zdrojov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, a
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (odmieta neplatný `x-mcp-header` pri registrácii) a
  `src/mcp/client/auth/utils.py` (`union_scopes` a
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) a
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Postupy laboratória vychádzajú z `02-Security/samples/cimd-dcr-auth` v tomto
  repozitári bez toho, aby ho menili.
- [Prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  a [záznam zmien z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), a
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Vráťte sa k [lekciám o pokročilých témach](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->