# Zásady brány: autorizujte požiadavku, ktorú brána skutočne preposiela

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mnohé nasadenia MCP umiestňujú pred server bránu. Brána smeruje
obmedzuje počet požiadaviek a autorizuje prenosy, často bez analýzy JSON. Od
2026-07-28 klienti HTTP kopírujú metódu JSON-RPC, názov nástroja alebo zdroja
a vybrané argumenty nástroja do hlavičiek HTTP, aby to brány mohli robiť
efektívne. Tieto hlavičky sú tvrdenia klienta, nie fakty. V tomto laboratórnom cvičení
vytvoríte bránu, ktorá overí, či sa hlavičky zhodujú s telom, autentifikuje
token a potom autorizuje na základe tokenu a tela, ktoré preposiela, nikdy nie iba
na základe hlavičky.

Predstavte si recepciu v kancelárskej budove. Na návštevníckej nálepke máte napísané „3. poschodie,
stretnutie so Samom.“ Strážnik skontroluje, či sa nálepka zhoduje s rezerváciou v
knihe návštev, skontroluje váš preukaz totožnosti a rozhodne sa na základe rezervácie a
preukazu totožnosti. Ak sa údaje na nálepke nezhodujú s rezerváciou, pošlú vás späť na recepciu,
a samotná nálepka nikdy neotvorí dvere.

## Ciele vzdelávania

- Skontrolovať `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, a `Mcp-Param-*`
  porovnať s telom JSON-RPC a pri nesúlade odmietnuť požiadavku s HTTP 400 a `-32020`.
- Označiť `x-mcp-header`, a rozpoznať
  anotácie, ktoré špecifikácia zakazuje.
- Oddeliť autentifikáciu (podpis, vydavateľ, publikum, platnosť) od
  autorizácie (rozsahy), a preukázať, že premietnuté hlavičky nikdy neudeľujú prístup.
- Vrátiť `403 insufficient_scope` výzvu a potom vykonať ohraničené zvýšenie oprávnení, ktoré
  vyžiada zjednotenie rozsahov a spracuje prípad, keď používateľ odmietne.
- Preniesť kontext `traceparent`, `tracestate`, a `baggage` cez spojenie MCP k
  poskytovateľovi v následnom systéme a cestou odstrániť citlivé údaje.
- Zopakovať zápis, pri ktorom sa stratila odpoveď, s novým ID požiadavky a rovnakým
  kľúčom operácie, aby sa zápis vykonal iba raz.

## Predpoklady

Dokončite [uvítacie MCP správy chránené protokolom OAuth](../mcp-oauth2-demo/README.md),
[Smerovanie požiadaviek nástrojov MCP](../mcp-routing/README.md), a
[požiadavky bez stavu a explicitné identifikátory](../../03-GettingStarted/17-stateless-core/README.md).
Ukážka [autorizácie CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
predstavuje kontroly hlavičiek a RFC 9207, na ktorých táto lekcia stavia.

| Jazyk | Prostredie | Pripnutá súprava SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` a `@modelcontextprotocol/client` 2.4.0 | [Riešenie v TypeScripte](solution/typescript/README.md) |

Nepotrebujete cloudové predplatné, skutočného poskytovateľa identity ani produkčné
poverenia. Všetko beží na `127.0.0.1` s lokálnym vydavateľom, ktorého podpisovací
kľúč je zámerne verejný, preto ho nikdy nepoužívajte znova. Zásady Azure API Management
na konci tejto lekcie sú voliteľným, netestovaným doplnkom.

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

Každé riešenie má rovnaké štyri časti:

| Časť | Python | TypeScript | Čo robí |
| --- | --- | --- | --- |
| Brána | `gateway.py` | `src/gateway.ts` | Overuje, autentifikuje, autorizuje, zaznamenáva rozsah a preposiela presné bajty, ktoré skontrolovala. |
| Server MCP | `server.py` | `src/server.ts` | Poskytuje `get_forecast(region)` a `book_slot(operation_key, region, slot)`, opätovne kontroluje rozsahy a volá poskytovateľa. |
| Hostiteľský klient | `client.py` | `src/client.ts` | Zrkadlí hlavičky, zvyšuje oprávnenia, šíri kontext trasovania a bezpečne opakuje požiadavky pri strate odpovedí. |
| Vydavateľ laboratória | `tokens.py` | `src/tokens.ts` | Vydáva a overuje tokeny HS256 a vykonáva simulovanú výmenu súhlasu a kódu. |

## Spustenie laboratórneho cvičenia

V adresári [`solution/python`](solution/python/README.md), nainštalujte pripnutú súpravu SDK a
spustite hostiteľského klienta. Spustia sa poskytovateľ, server MCP a brána
na voľných portoch rozhrania loopback.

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

| Výstup | Čo zobrazuje |
| --- | --- |
| `tools/list` | Žiadny z nástrojov nie je vylúčený, takže obe `x-mcp-header` anotácie sú platné. |
| `same_trace` | Rozsah servera zdieľa ID trasovania hostiteľa. |
| `provider hop` | Hostiteľ odoslal `tenant=contoso,user.email=alice@example.com`. K poskytovateľovi sa dostal iba `tenant` člen zo zoznamu povolených. |
| `step-up consent` | Token mal `forecast:read`. Výzva `book_slot` požadovala `slots:book`, a klient požiadal o zjednotenie oboch. |
| `book_slot` | Brána zahodila prvú odpoveď po potvrdení rezervácie. Pri opakovaní sa použilo nové ID požiadavky a rovnaký kľúč operácie, takže úložisko prehralo rezerváciu namiesto vytvorenia druhej. |

Riešenie v TypeScripte obsahuje iba testy. V adresári
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Porovnanie smerovacích hlavičiek s telom

Klient Streamable HTTP odosiela tieto hlavičky pri každom POST. Brána ich môže
prečítať bez analýzy JSON, preto musí najprv overiť, či sú pravdivé.

| Hlavička | Zdroj v tele | Povinné pri |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Každej požiadavke |
| `Mcp-Method` | `method` | Každej požiadavke |
| `Mcp-Name` | `params.name` | `tools/call` a `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metóda, ktorá nič nepomenúva, napríklad `tools/list` alebo `server/discover`, nemá žiadne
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
skôr, než čokoľvek prepošle. Ide o rovnaké negatívne prípady, ktoré
[bezpečnostná ukážka verzie 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
odosiela svojmu serveru:

| Zmena platnej požiadavky | Výsledok | Test v Pythone |
| --- | --- | --- |
| Odstrániť `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Odoslať `Mcp-Method: tools/list` s `tools/call` telom | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Odoslať `tools/call` bez `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Odoslať `resources/read` s `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Odstrániť `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Odoslať `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` s `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Platná `tools/list` požiadavka vyššie bez `Mcp-Name`, je
`test_tools_list_without_mcp_name_passes`.

Pri `resources/read`, `Mcp-Name` obsahuje URI, napríklad
`Mcp-Name: forecast://regions`. Hodnota, ktorú nemožno preniesť ako obyčajné ASCII, používa
zástupný symbol `=?base64?...?=` a brána ju pred porovnaním dekóduje.

Brána vykonáva kontroly v pevnom poradí a každé zlyhanie zastaví
požiadavku skôr, než sa čokoľvek prepošle:

1. Odmietnuť požiadavku z prehliadača `Origin` (403), telo bez formátu JSON (415)alebo telo väčšie než
   64 KB (413).
2. Autentifikovať token nositeľa (401).
3. Analyzovať jednu požiadavku JSON-RPC (`-32700` alebo `-32600`).
4. Odmietnuť opakovanú smerovaciu hlavičku, chýbajúce `MCP-Protocol-Version`
   (`-32020`)alebo verziu, ktorú brána nepodporuje (`-32022`).
5. Skontrolovať `Mcp-Method` a `Mcp-Name` porovnať s telom (`-32020`).
6. Vyhľadať nástroj alebo metódu v zásadách brány. Všetko, čo v nich nie je uvedené, bude
   403 `access_denied`.
7. Skontrolovať každú hlavičku `Mcp-Param-*` vzhľadom na argumenty nástroja (`-32020`).
8. Skontrolovať rozsahy (403 `insufficient_scope`).
9. Zaznamenať rozsah brány a preposlať overené bajty.

Ak sa hlavička nezhoduje s telom, vráti sa HTTP 400 a chyba JSON-RPC,
napríklad:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Zrkadlenie necitlivého argumentu pomocou `Mcp-Param-Region`

Server môže požiadať klientov, aby skopírovali argument nástroja do `Mcp-Param-{Name}`
hlavičky. Oblasť predpovede nie je tajná, preto ju server v Pythone anotuje:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` potom vráti túto schému vlastnosti a klient pri každom volaní odošle
`Mcp-Param-Region: north` :

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Špecifikácia označuje anotáciu za neplatnú, ak je jej hodnota prázdna, nie je
tokenom podľa RFC 9110 alebo sa bez ohľadu na veľkosť písmen opakuje iný prípad anotácie. Neplatná je
aj pri `number`, `object`alebo `array` parametri, prípadne pri vlastnosti
dosiahnutej cez `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
alebo `$ref`. Klienti musia nástroj s neplatnou anotáciou odstrániť zo svojho
zoznamu nástrojov. Súprava SDK Python ide ešte ďalej a odmietne nástroj zaregistrovať.

> [!IMPORTANT]
> Proxy servery, nástroje na vyvažovanie záťaže a protokoly môžu vidieť hodnoty hlavičiek. Nikdy neanotujte
> heslo, kľúč API, token ani osobné údaje. Špecifikácia uvádza, že servery
> **BY NEMALI** to robiť.

Brána tiež preposiela hlavičku `Mcp-Param-*` ktorú nerozpoznáva, ako to vyžaduje
špecifikácia, no táto hlavička nikdy nemení rozhodnutie podľa zásad.

## Najprv autentifikujte, potom autorizujte na základe tela

Brána vykonáva dve samostatné kontroly a test pokrýva každé zlyhanie
osobitne.

**Autentifikácia** odpovedá na otázku „Kto volá?“ Brána overuje
podpis, `iss`, `aud`a `exp`. Token od iného vydavateľa zlyhá, aj
keď obsahuje všetky rozsahy; token vydaný pre iný prostriedok zlyhá
pretože publikum musí byť URL tejto brány. V oboch prípadoch sa vráti 401 `invalid_token`.
Požiadavka bez tokenu vráti 401 bez kódu chyby, spolu s `scope` a
`resource_metadata` aby klient vedel, odkiaľ začať:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizácia** odpovedá na otázku „Môže tento volajúci vykonať požiadavku v tele?“ Brána
číta názov nástroja z tela (po potvrdení, že sa hlavičky zhodujú s ním,) a
vyhľadá požadovaný rozsah. `slots:admin` zahŕňa `slots:book`, pretože
servery musia zohľadňovať hierarchie rozsahov. Chýbajúci rozsah vyvolá jedinú
výzvu, ktorá uvádza všetky rozsahy potrebné pre operáciu:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Premietnuté hlavičky nikdy neautorizujú. Požiadavka, ktorej hlavičky uvádzajú
`get_forecast` zatiaľ čo telo volá `book_slot` zlyhá pri kontrole hlavičiek skôr, než sa spustí
akákoľvek logika rozsahov. Identita volajúceho pochádza iba z nároku v tokene `sub`
. Brána ignoruje `clientInfo` a preposiela iba zoznam povolených
hlavičiek, takže hlavička ako `X-User: admin` sa k serveru nikdy nedostane.

Server MCP opätovne overuje ten istý token a kontroluje rozsahy, takže požiadavka,
ktorá obíde bránu, stále nemôže vykonať nič nad rámec povolený tokenom. Keď
server volá poskytovateľa, použije vlastné poverenie, nikdy nie token používateľa.

## Zvýšenie oprávnení pri chýbajúcom rozsahu

Keď hostiteľ dostane `403 insufficient_scope`, vykoná tieto kroky:

1. Načíta `scope` z výzvy.
2. Požiada o zjednotenie rozsahov, o ktoré žiadal predtým, a rozsahov uvedených vo výzve.
   V Pythone to vykoná `union_scopes()` z `mcp.client.auth.utils` .
3. Spustí proces súhlasu. Vydavateľ laboratória zavolá spätnú funkciu súhlasu, ktorú môže test nastaviť
   na schválenie, odmietnutie alebo udelenie iba niektorých rozsahov.
4. Overuje `iss` v autorizačnej odpovedi voči zaznamenanému vydavateľovi
   pred výmenou kódu (RFC 9207).
5. Zopakuje pôvodnú požiadavku raz s novým tokenom a novým ID požiadavky.

Klient povoľuje jeden krok zvýšenia oprávnení pre každý server a operáciu. Ak používateľ
odmietne, klient vyvolá `StepUpDeclined`, ponechá si existujúci token a
pri danej operácii už znova nevyzve na autorizáciu. Volania, ktoré už starý token
umožňoval, budú naďalej fungovať. Ak vydavateľ udelí iba niektoré z rozsahov oprávnení, opakovaná požiadavka
opäť zlyhá a klient sa zastaví, namiesto toho, aby sa opakoval v slučke.

> [!NOTE]
> Laboratórny vydavateľ nepodporuje presmerovanie v prehliadači, PKCE, zisťovanie ani registráciu
> klienta. Zobrazuje iba logiku súhlasu, zjednotenia `iss`a opakovania. Použite
> ukážku autorizácie [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> alebo skutočného poskytovateľa identity, ak potrebujete celý tok autorizačného kódu.

## Prenos sledovania cez skok MCP

Hostiteľ vkladá kontext sledovania W3C do požiadavky `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Každý skok začína podradený rozsah so zhodným ID sledovania a novým ID rozsahu:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Rozsahy brány a servera sú súrodenci, pretože brána odovzdáva
telo bez zmien, takže `_meta.traceparent` stále označuje rozsah hostiteľa. Ak by mal byť rodičom servera
rozsah brány, musela by brána prepísať telo, ktoré práve
overila.

Pri skoku k poskytovateľovi server odosiela sledovanie v štandardných hlavičkách HTTP. Odovzdáva
iba `tracestate` ak je `traceparent` rozparsované, a ponecháva iba
povolené kľúče batožiny. Odstraňuje vlastnosti členov oddelené bodkočiarkami,
pretože zoznam povolených kľúčov tieto vlastnosti nepovoľuje. Tým sa zahodia
`user.email` ako samostatný člen aj ako vlastnosť v `tenant`. Chybne naformátovaný
`traceparent` nespôsobí zlyhanie volania. Server začne nové sledovanie a zahodí
`tracestate`, ako vyžaduje W3C Trace Context.

## Opakovanie požiadavky po strate odpovede bez druhého vedľajšieho účinku

Dňa 2026-07-28 sa pri poruche prúdu odpovede stratí prebiehajúca požiadavka. Neexistuje
opakovanie `Last-Event-ID` . Klient musí požiadavku odoslať znova s novým
ID požiadavky, preto musí vaša aplikácia zaistiť bezpečné opakovanie.

Testovacia brána odovzdá volanie `book_slot` a umožní potvrdiť rezerváciu,
potom však vráti prázdny prúd udalostí. Klient nevidí odpoveď a vyvolá
`ResponseLost`. Potom odošle rovnaké argumenty vrátane rovnakého
`operation_key`, ale pod novým ID JSON-RPC. Úložisko rezervácií je indexované podľa volajúceho
a kľúča operácie, takže vráti prvú rezerváciu s `replayed: true`
namiesto vytvorenia ďalšej. Zodpovedajúci test ukazuje, že nový kľúč by vytvoril
dve rezervácie, a ďalší test ukazuje, že opätovné použitie kľúča s odlišnými argumentmi zlyhá.

> [!TIP]
> Vygenerujte kľúč operácie raz pre každý zámer používateľa, pred prvým
> pokusom, a použite ho znova pri každom opakovaní tohto zámeru.

## Normatívne požiadavky a postup v laboratórnej ukážke

| Pravidlo | Úroveň | Zdroj | Dôkaz v laboratórnej ukážke |
| --- | --- | --- | --- |
| Odosielajte `Mcp-Method` v každej požiadavke a `Mcp-Name` v `tools/call`, `resources/read`, a `prompts/get` | POVINNÉ | [Štandardné hlavičky požiadavky](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Testy smerovania |
| Chýbajúcu alebo nezhodnú hlavičku smerovania odmietnite s kódom 400 a `-32020` | MUSÍ | [Overenie serverom](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testy smerovania |
| Sprostredkovateľ, ktorý sa spolieha na zrkadlené hlavičky, odmieta chýbajúcu alebo staršiu verziu | MAL BY | [Overenie serverom](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testy verzií |
| Servery môžu pridávať anotácie k parametrom; klienti ich zrkadlia a vyraďujú nástroje s neplatnými anotáciami | MÔŽE / MUSÍ | [Vlastné hlavičky z parametrov nástroja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testy |
| Nepridávajte anotácie k citlivým parametrom | NEMAL BY | [Nástroje: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` je jediná anotovaná hodnota |
| Overujte hodnoty hlavičiek voči telu; odovzdávajte nerozpoznané `Mcp-Param-*` hlavičky | MUSÍ | [Správanie servera pri vlastných hlavičkách](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testy |
| Overte hlavičku `Origin` a neplatnú odmietnite s kódom 403 | MUSÍ | [Zabezpečenie a koncový bod](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test pôvodu |
| Overte cieľovú skupinu tokenu; neplatný alebo expirovaný token odmietnite s kódom 401 | MUSÍ | [Spracovanie tokenu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Testy overovania |
| Neposielajte token klienta ďalej do nadradeného rozhrania API | NESMIE | [Bezpečnostné aspekty](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test poverení poskytovateľa |
| Vráťte kód 403 s `insufficient_scope`, `scope`a `resource_metadata`, pričom v jednej výzve uveďte všetky potrebné rozsahy oprávnení | MAL BY | [Chyby nedostatočných oprávnení za behu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Testy rozsahov oprávnení |
| Zohľadnite hierarchie rozsahov oprávnení | MUSÍ | [Tok zvýšenia oprávnení](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Vyžiadajte zjednotenie rozsahov oprávnení, opakujte najviac niekoľkokrát a sledujte počet pokusov | MAL BY | [Tok zvýšenia oprávnení](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Testy zvýšenia oprávnení |
| Overte prítomnosť `iss` pred výmenou kódu | MUSÍ | [Overenie autorizačnej odpovede](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Testy RFC 9207 |
| Ak je prítomný `traceparent`, `tracestate`, a `baggage` dodržiavajte formáty W3C | MUSÍ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Testy sledovania |
| Znovu odošlite požiadavku z poškodeného prúdu s novým ID požiadavky | MUSÍ | [Položka 9 v zázname zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Testy stratených odpovedí |
| Zakážte neznáme nástroje, povoľte zoznam odovzdávaných hlavičiek, filtrujte batožinu a používajte kľúč operácie | Postup | Táto laboratórna ukážka | Všetky skupiny testov |

## Priradenie kontrol k Azure API Management (voliteľné)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) znázorňuje tie isté kontroly ako pravidlá Azure API
Management podľa
[Konfigurácia hranice APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Používa `validate-jwt` na overenie, parsuje telo pomocou
`preserveContent: true`, porovnáva `Mcp-Method`, `Mcp-Name`a
`Mcp-Param-Region` s telom, kontroluje rozsahy oprávnení z overeného tokenu a
odovzdáva požiadavku pomocou `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` je netestovaná voliteľná ukážka. Nebola nasadená ani spustená. Otestujte
> ju v inštancii API Management, ktorá nie je určená na produkčné použitie, skôr než sa na ňu spoľahnete. Testy v
> Pythone a TypeScripte určujú referenčné správanie.

## Rozdiely v SDK, ktoré si všimnete

- **Neplatné anotácie:** Python vyvolá `InvalidSignature` pri registrácii
  nástroja. TypeScript 2.4.0 zaznamená upozornenie, ale aj tak ho zaregistruje, preto
  test TypeScriptu kontroluje vlastný skener anotácií brány.
- **Kontroly smerovania:** Metóda `classify_inbound_request()` Pythonu `Mcp-Name`.
  V TypeScript SDK sú kontroly prítomnosti a názvu interné, preto ich
  `src/gateway.ts` vykonáva samostatne.
- **Výzva pri chýbajúcom tokene:** Obe testovacie brány neodosielajú chybový kód, keď
  token chýba, ako odporúča oddiel 3.1 normy RFC 6750. Vlastná
  metóda `requireBearerAuth` TypeScript SDK pridáva `invalid_token`.
- **Topológia:** Python spúšťa bránu, server a poskytovateľa ako tri poslucháče
  na rozhraní loopback. TypeScript spúšťa na rozhraní loopback iba bránu a volá
  server a poskytovateľa v rámci procesu.

## Overenie správania

Python má 44 testov v `test_gateway.py`, TypeScript má 27 testov v
`test/gateway.test.ts`. Testy sú offline a používajú dočasné porty loopback.

| Kritérium | Test v Pythone | Test v TypeScripte |
| --- | --- | --- |
| Platná požiadavka bez `Mcp-Name` prejde | `test_tools_list_without_mcp_name_passes` | „zoznam/nástrojov bez Mcp-Name prejde“ |
| `Mcp-Name` je URI na `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Neprevzaté |
| Chýbajúci alebo nezhodný `Mcp-Method` má za následok kód 400 a `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „chýbajúci Mcp-Method sa odmietne s kódom 400 a -32020“, „Mcp-Method, ktorý nesúhlasí s telom, sa odmietne“ |
| Chýbajúci alebo nezhodný `Mcp-Name` sa odmietne a neodovzdá ďalej | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name, ktorý nesúhlasí s telom, sa odmietne a neodovzdá ďalej“, „volanie nástroja/bez Mcp-Name sa odmietne a neodovzdá ďalej“ |
| Kontroluje sa verzia protokolu | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „chýbajúca verzia protokolu znamená -32020 a staršia verzia -32022“ |
| Opakované hlavičky, `Origin`a GET sa odmietnu | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „opakovaná hlavička smerovania sa odmietne“ |
| Platná `Mcp-Param-Region` anotácia sa zrkadlí a overuje | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „uvedená schéma obsahuje x-mcp-header a klient SDK ju zrkadlí“ |
| Neplatná anotácia sa odmietne | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „platné a neplatné anotácie x-mcp-header“ |
| Nezhoda hlavičky/a tela alebo chýbajúca `Mcp-Param` hlavička sa odmietne | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „hlavička Region, ktorá nesúhlasí s telom, sa odmietne a neodovzdá ďalej“, „chýbajúca hlavička Region sa odmietne“ |
| Nerozpoznaná `Mcp-Param` hlavička sa odovzdá ďalej a nič nepovoľuje | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Neprevzaté |
| Overovanie: chýbajúci token, vydavateľ, cieľová skupina, platnosť, podpis | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „chýbajúci token vráti kód 401 s metadátami zdroja a bez chybového kódu“, „token od nesprávneho vydavateľa vráti kód 401 aj v prípade všetkých rozsahov oprávnení“, „token pre iný zdroj vráti kód 401“, „expirovaný token vráti kód 401“ |
| Autorizácia: rozsahy oprávnení sa kontrolujú oddelene od vydavateľa | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „chýbajúci rozsah oprávnení vráti kód 403 insufficient_scope s rozsahom oprávnení, o ktorý treba požiadať“ |
| Odvodené hlavičky a `clientInfo` neoprávňujú | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „odvodené hlavičky neoprávňujú: hlavičky označujú povolený nástroj, telo iný“, „identita sa určuje z tokenu, nie z clientInfo ani z hlavičky“ |
| Server opätovne kontroluje rozsahy oprávnení | `test_server_rechecks_scope_when_gateway_bypassed` | „server opätovne kontroluje rozsahy oprávnení, keď sa obíde brána“ |
| Zvýšenie oprávnení: výzva, súhlas, zjednotenie, jedno opakovanie | `test_step_up_challenge_consent_union_and_single_retry` | „výzva, súhlas, zjednotenie rozsahov oprávnení a jedno opakovanie“ |
| Odmietnutie zvýšenia oprávnení zachová existujúci prístup a nevytvorí slučku | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „odmietnutie zachová existujúci prístup a nevytvorí slučku“ |
| Počet opakovaní pri zvýšení oprávnení je obmedzený | `test_step_up_bounded_when_issuer_grants_subset` | „počet opakovaní je obmedzený, keď vydavateľ udelí iba podmnožinu“ |
| RFC 9207 `iss` sa overuje pred výmenou kódu | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: nesprávne alebo chýbajúce iss zastaví tok pred výmenou tokenu“ |
| Rovnaké ID sledovania a správne nadradené prepojenia k poskytovateľovi | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „rovnaké ID sledovania, nové ID rozsahov, tracestate zachovaný, citlivá batožina zahodená“ |
| `tracestate` zachované, citlivá batožina zahodená, token používateľa sa neodovzdáva ďalej | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „rovnaké ID sledovania, nové ID rozsahov, tracestate zachovaný, citlivá batožina zahodená“ |
| Chybne naformátovaný `traceparent` začne nové sledovanie | `test_malformed_traceparent_starts_new_trace_not_rejected` | „chybne naformátovaný traceparent začne nové sledovanie namiesto toho, aby volanie zlyhalo“ |
| Stratená odpoveď: nové ID, rovnaký kľúč, jeden vedľajší účinok, bez `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „nové ID požiadavky, rovnaký kľúč operácie, jedna rezervácia“ |
| Stratená odpoveď bez zostávajúceho opakovania vyvolá `ResponseLost` | `test_fresh_key_retry_would_double_book` | „Stratená odpoveď sa prejaví ako ResponseLost po vyčerpaní počtu opakovaní“ |
| Nový kľúč vytvorí dve rezervácie a opätovne použitý kľúč s novými argumentmi zlyhá | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nie je implementované |
| Zdokumentovaný výstup ukážky sa zhoduje | `test_documented_demo_output` | Nevzťahuje sa |

## Čo toto laboratórne cvičenie nepokrýva

- Skutočného poskytovateľa identity, presmerovania v prehliadači, PKCE, zisťovanie údajov o autorizačnom serveri,
  registráciu klienta a obnovovacie tokeny.
- Súpravu SDK a exportér OpenTelemetry. Toto laboratórne cvičenie zaznamenáva rozsahy v pamäti, aby testy
  ich mohli overiť.
- Ukladanie odpovedí do vyrovnávacej pamäte na bráne. Skontrolujte hlavičku každého výsledku `cacheScope` skôr, než ho
  uloží do vyrovnávacej pamäte zdieľaný sprostredkovateľ.
- Rozšírenie Tasks, obmedzovanie počtu požiadaviek a správa kľúčov v produkčnom prostredí.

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
- Postupy v tomto laboratórnom cvičení vychádzajú z `02-Security/samples/cimd-dcr-auth` v tomto
  repozitári bez toho, aby ho menili.
- [Prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  a [záznamu zmien z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)a
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Späť na [lekcie Rozšírené témy](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->