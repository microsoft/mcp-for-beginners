# Ukážkový príklad autorizácie CIMD

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Voliteľné pokročilé cvičenie. Odhadovaný čas:** 60–120 minút bez času na nastavenie,
sťahovanie, konfiguráciu poskytovateľa a zriaďovanie cloudových zdrojov. Najprv dokončite
[lekciu o zabezpečení](../../README.md), [lekciu o jednoduchej autentifikácii](../../../03-GettingStarted/11-simple-auth/README.md),
a [lekciu o OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Toto cvičenie vyžaduje kompatibilného externého poskytovateľa autorizácie a verejný
koncový bod HTTPS; lokálne testy ich nevyžadujú.
Pojmy z [pokročilej časti](../../README.md#terms-for-the-advanced-references)
vysvetľujú JWT, PKCE a súvisiace koncepty autorizácie.

Táto ukážka v jazyku TypeScript porovnáva dva spôsoby, ktorými môže klient OAuth získať identitu
pred prístupom k chránenému serveru MCP:

- **Dokumenty metadát ID klienta (CIMD)** používajú ako
  `client_id`stabilnú adresu URL HTTPS. Ide o uprednostňovaný mechanizmus pre klientov a autorizačné
  servery, medzi ktorými predtým neexistoval vzťah.
- **Dynamická registrácia klienta (DCR)** požiada autorizačný server o vygenerovanie
  nepriehľadného ID klienta za behu. MCP `2026-07-28` zachováva DCR iba kvôli spätnej
  kompatibilite.

Ukážka používa stabilnú verziu MCP TypeScript SDK v2 a bezstavový
model požiadaviek `2026-07-28` MCP. Je určená pre externý autorizačný server OAuth 2.1/OpenID Connect,
napríklad Auth0. Server MCP je server prostriedkov: overuje prístupové tokeny, ale používateľov neautentifikuje ani nevydáva
tokeny.
Server

**Použité komponenty:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
server TypeScript/klient/core **2.4.0**, adaptér Node **2.1.2**, a adaptér Express
The server rejects legacy traffic; test clients pin the **2.0.2**. revíziu namiesto povolenia automatického záložného režimu pre staršie verzie. Riaďte sa
požiadavkami na autorizáciu
[a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
osvedčenými bezpečnostnými postupmi [.](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Ciele vzdelávania

Po dokončení tejto ukážky budete vedieť:

- Vysvetliť, prečo sa pri nových klientoch MCP uprednostňuje CIMD pred DCR.
- Publikovať platný dokument CIMD pre verejného natívneho klienta.
- Nakonfigurovať server prostriedkov MCP na zisťovanie OAuth a overovanie JWT.
- Vyskúšať CIMD a DCR s tým istým serverom MCP a autorizačným serverom.
- Vynucovať rozsah OAuth v nástroji MCP.
- Určiť, ktoré zodpovednosti prináležia klientovi, serveru prostriedkov a
  autorizačnému serveru.

## Architektúra

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Autorizačný server vyberá a overuje registračný mechanizmus.
Server MCP vidí iba výsledné overené `client_id` tvrdenie. Adresa URL HTTPS
s cestou má tvar identifikátora CIMD; nedokazuje však, že poskytovateľ
overil dokument metadát. Nepriehľadné ID samo osebe nedokazuje použitie DCR, pretože
aj vopred zaregistrovaný klient môže používať nepriehľadné ID; voliteľné
`DCR_CLIENT_ID_PREFIX` nastavenie poskytuje tip špecifický pre daného poskytovateľa na účely ukážky.

## Poradie registrácie

Klienti MCP, ktorí podporujú všetky mechanizmy, by mali používať toto poradie:

1. Ak sú už k dispozícii informácie o vopred zaregistrovanom klientovi, použite ich.
2. Použite CIMD, keď ho autorizačný server oznamuje.
   `client_id_metadata_document_supported: true`.
3. DCR použite iba ako záložnú možnosť, keď server oznamuje
   `registration_endpoint`.
4. Požiadajte používateľa o informácie o vopred zaregistrovanom klientovi, ak nie je k dispozícii žiadna z vyššie uvedených možností.
   Dostupné.

## Štruktúra projektu

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Požiadavky

- Node.js **26.14.0 LTS** alebo novší. Skripty používajú `--env-file` a `--import`.
- autorizačný server OAuth 2.1/OpenID Connect, ktorý podporuje:
  - Tok autorizačného kódu s PKCE S256.
  - Metadáta chránených prostriedkov OAuth a indikátory prostriedkov.
  - Prístupové tokeny JWT a koncový bod JWKS.
  - CIMD a prípadne aj DCR, ak chcete porovnať starší záložný mechanizmus.
- MCP Inspector **2.18.0** alebo iného výslovne moderného klienta MCP `2026-07-28` .
- Verejná adresa URL HTTPS pre dokument CIMD. Na cvičenie je vhodný vývojový tunel
  ; v produkcii použite stabilnú doménu.

## Inštalácia a testovanie

V koreňovom adresári úložiska prejdite do adresára s ukážkou:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

V PowerShelli použite `cd 02-Security\samples\cimd-dcr-auth` namiesto toho. Potom spustite:

```bash
npm ci
npm run build
npm test
```

Testy používajú dočasné lokálne podpisové kľúče, testovacieho vydavateľa dostupného cez loopback a
rovnakú aplikáciu HTTP a overovač JWT, ktoré používa `npm start`. Nepotrebujú účet u
autorizačného servera. Úspešné spustenie sa skončí bez zlyhaných testov.
Testy pokrývajú:

- Tvar dokumentu CIMD a obmedzenia adries URL.
- Správne rozlišovanie adries URL a nepriehľadných ID klientov.
- Spracovanie požiadaviek a odpovedí DCR.
- Odmietnutie nezabezpečených koncových bodov DCR, ktoré nepoužívajú loopback.
- Overovanie podpisu JWT, vydavateľa, publika, platnosti, ID klienta a rozsahu.
- Zisťovanie a oba nástroje cez skutočné HTTP bez hlavičiek handshake ani relácie.
- `resultType`súkromné pokyny pre cache, povinné hlavičky HTTP a `-32022` chyby.
- Kontroly hostiteľa/a originu, spracovanie Bearer, odmietnutie tokenu a HTTP `403` dodatočné vyžiadanie rozsahu.
- Výmena autorizačného kódu S256 s `resource` RFC 8707 a povereniami viazanými na vydavateľa
  pomocou oficiálneho klienta SDK. Prípravok simuluje súhlas používateľa;
  nejde o test interaktívneho prihlásenia v prehliadači ani u skutočného poskytovateľa.
- Kontroly RFC 9207 pred výmenou kódu vrátane prítomnej `iss` bez
  oznámenia a chýbajúcej `iss` v prípade, že je podpora oznámená.
- Nová registrácia po výbere iného autorizačného servera.

Prípravok nenačítava verejnú adresu URL CIMD ani neimplementuje produkčný
autorizačný server. Verejné hosťovanie dokumentu cez HTTPS a súhlas vášho poskytovateľa,
overovanie CIMD, pravidlá pre obnovovacie tokeny a konfiguráciu panela
treba naďalej overiť manuálne.

### Integrácia s Inspectorom

Nastavte `INSPECTOR_CLI` na absolútnu cestu ku vstupnému bodu CLI nainštalovaného alebo zo zdrojového kódu zostaveného Inspectora
2.18.0 a potom spustite:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Tým sa spustia izolované služby loopback, vykoná sa skutočný Inspector s
`--transport http --protocol-era modern --connect-timeout 15000`, vypíšu sa
nástroje, oba sa zavolajú s overeným testovacím JWT a všetko sa ukončí.
Nepoužíva sa pritom uložený stav OAuth.

## Konfigurácia autorizačného servera

Presné názvy ovládacích prvkov sa líšia podľa poskytovateľa. Nakonfigurujte tieto možnosti:

1. Vytvorte server API alebo prostriedkov, ktorého identifikátor sa presne zhoduje s adresou URL MCP
   vrátane `/mcp`, napríklad `http://127.0.0.1:3001/mcp`.
2. Používajte prístupové tokeny RS256 a zahrňte tvrdenie `client_id` alebo `azp` .
3. Pridajte oprávnenie alebo rozsah `tool:greet` .
4. Povoľte tok autorizačného kódu s PKCE S256 pre verejných natívnych klientov.
5. Povoľte dokumenty metadát ID klienta.
6. Iba na porovnanie povoľte dynamickú registráciu klienta.
7. Zaistite, aby metadáta autorizačného servera oznamovali:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` keď je povolené DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` keď odpovede
     obsahujú RFC 9207 `iss`

### Príklad s Auth0

V Auth0 povoľte registráciu dokumentov metadát ID klienta, registráciu dynamických
aplikácií OIDC a kompatibilitu s parametrom prostriedku. Vytvorte API,
ktorého identifikátor je presná adresa URL MCP, a pridajte `tool:greet` oprávnenie.
Povoľte testovaciemu používateľovi a klientom tretích strán žiadať o toto oprávnenie.

Panely poskytovateľov a dostupnosť funkcií sa časom menia. Pred použitím týchto
nastavení mimo tohto cvičenia si pozrite dokumentáciu poskytovateľa.

## Konfigurácia ukážky

Vytvorte `.env` z príkladu:

```powershell
Copy-Item .env.example .env
```

V shelloch kompatibilných s bash:

```bash
cp .env.example .env
```

Nastavte tieto hodnoty:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Dôležité podrobnosti:

- `AUTHORIZATION_SERVER_ISSUER` sa musí presne zhodovať s hodnotou `issuer` v zistených metadátach
  autorizačného servera vrátane prípadného koncového lomítka.
- `MCP_SERVER_URL` sa musí zhodovať s publikom prístupového tokenu.
- `CLIENT_METADATA_URL` musí používať HTTPS, obsahovať cestu, ktorá nie je koreňová, a byť
  verejnou adresou URL, na ktorej je dostupná trasa metadát. Reťazce dotazu a fragmenty sa
  odmietajú, aby trasa a `client_id` zostali totožné.
- `OAUTH_REDIRECT_URIS` je zoznam povolených hodnôt oddelených čiarkami. Predvolenou hodnotou je spätné volanie
  MCP Inspector na loopback adrese.
- `DCR_CLIENT_ID_PREFIX` je voliteľné a závisí od poskytovateľa. Ak
  váš poskytovateľ nemá spoľahlivú predponu DCR, nechajte pole prázdne.

## Publikovanie dokumentu CIMD

Spustite tunel, ktorý presmeruje jeho verejný pôvod HTTPS na `127.0.0.1:3001`.
Nastavte `CLIENT_METADATA_URL` na tento pôvod s pripojeným `/client-metadata.json`a potom spustite:

```bash
npm run build
npm start
```

Overte oba dokumenty na zisťovanie:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Koncový bod stavu vracia `{"status":"ok"}`; koncové body metadát vracajú
JSON. Skontrolujte `client_id` v metadátach klienta a identifikátor prostriedku
v metadátach chráneného prostriedku a porovnajte ich s nakonfigurovanými adresami URL.

Hodnota `client_id` vrátená verejnou adresou URL HTTPS metadát sa musí s touto adresou URL
zhodovať bajt po bajte. Autorizačný server musí pred vydaním tokenu overiť dokument a
jeho URI presmerovania.

> [!NOTE]
> V tejto ukážke sú dokument klienta a server prostriedkov MCP umiestnené v jednom procese,
> aby bolo cvičenie jednoduchšie. V produkcii klient MCP vlastní a hosťuje svoj dokument CIMD
> nezávisle od servera prostriedkov.

## Porovnanie CIMD a DCR

Spustite MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Použite Streamable HTTP a pripojte sa k `http://127.0.0.1:3001/mcp`.
Použite Inspector 2.18.0 v **modernom** režime protokolu; nevyberajte automatický
záložný režim pre staršie verzie. Ak register ešte nezverejnil verziu 2.18.0, použite
[oficiálny zdroj vydania](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namiesto staršej verzie Inspectora.

### CIMD (Uprednostňované)

1. Zadajte verejné `CLIENT_METADATA_URL` ako ID klienta OAuth.
2. Požiadajte o `tool:greet` a všetky rozsahy identity, ktoré vyžaduje váš poskytovateľ.
3. Dokončite prihlásenie a udeľte súhlas.
4. Zavolajte `registration-info`. Výsledkom je `mechanism: "cimd"`.
5. Zavolajte `greet` s `{"name":"Ada"}`. Pri použití `tool:greet`je textovým výsledkom
   `Hello, Ada.` Bez tohto rozsahu server namiesto toho vyzve na jeho udelenie.

### DCR (Záložná možnosť na zaistenie kompatibility)

1. Vymažte uložený stav OAuth v Inspectore.
2. Ponechajte ID klienta OAuth prázdne, aby Inspector mohol použiť oznámené
   `registration_endpoint`.
3. Dokončite prihlásenie a udeľte súhlas.
4. Zavolajte `registration-info`.
5. Ak sa `DCR_CLIENT_ID_PREFIX` zhoduje s ID, ktoré generuje poskytovateľ, nástroj
   vráti `mechanism: "dcr"`; inak správne vráti
   `opaque-client-id`.

Požiadavku na registráciu môžete predviesť aj priamo:

```bash
npm run build
npm run register:dcr
```

Pomocný nástroj vypíše vrátené ID klienta, nikdy však nevypíše tajný kľúč klienta.
Každý vrátený tajný kľúč považujte za citlivý údaj a uložte ho do vhodného úložiska tajných údajov.

## Riešenie problémov

- **Chýba premenná prostredia:** Skontrolujte `.env` v porovnaní s `.env.example` a reštartujte server. Pri žiadosti o pomoc nezdieľajte tokeny ani tajné kľúče.
  Nesúlad vydavateľa alebo publika
- **Porovnajte nakonfigurovaného vydavateľa presne,:** vrátane koncového lomítka, s metadátami poskytovateľa. Publikum tokenu
  sa musí zhodovať s
  , vrátane `MCP_SERVER_URL`. `/mcp`.
- **Nedostatočný rozsah:** Požiadajte poskytovateľa o `tool:greet` a získajte
  nový token pred volaním `greet`.
- **CIMD sa nenačítava:** Overte, či je verejná adresa URL HTTPS metadát
  dostupná poskytovateľovi a presne sa zhoduje s vrátenou hodnotou `client_id`.
  . Podpora a nastavenia súhlasu sa líšia podľa poskytovateľa.
- **Balík Inspector nie je dostupný:** Použite oficiálne vydanie zo zdrojového kódu, na ktoré odkazuje
  vyššie; lokálna testovacia sada Inspector nevyžaduje.

Po dokončení zastavte server pomocou Ctrl+C a ukončite vývojový tunel.

## Nástroje

| Nástroj | Požadovaný rozsah | Účel |
| --- | --- | --- |
| `registration-info` | Overený klient | Nahlásiť typ ID klienta |
| `greet` | `tool:greet` | Predviesť autorizáciu jednotlivých nástrojov |

## Bezpečnostné poznámky

- Overujte podpisy JWT pomocou koncového bodu JWKS autorizačného servera.
- Vyžadujte presnú zhodu vydavateľa a publika.
- Vyžadujte tvrdenia o platnosti a ID klienta.
- Nikdy neprijímajte token vydaný pre iný prostriedok.
- Nikdy nepreposielajte token MCP následnému rozhraniu API.
- Poverenia DCR vždy viažte na vydavateľa, ktorý ich vytvoril.
- Tokeny a registrácie identifikujte podľa vydavateľa; pri zmene
  autorizačného servera sa znovu zaregistrujte. Pred výmenou kódu porovnajte každú prípadnú prítomnú hodnotu
  `iss` presne s vydavateľom zaznamenaným pred presmerovaním, aj keď nebola
  oznámená. Odmietnite chýbajúcu hodnotu `iss` v prípade, že metadáta oznamujú podporu.
- Overujte identifikátory URI presmerovania CIMD presnou zhodou.
- Pri načítavaní adries URL CIMD autorizačným serverom uplatňujte ochranu pred SSRF.
- Vynucujte politiku pre rozlíšené adresy a presmerovania pri OAuth/načítavaní CIMD s obmedzenou veľkosťou
  odpovedí/a časovými limitmi a s obmedzeným odchádzajúcim sieťovým prenosom. Toto lokálne laboratórne cvičenie kontroluje
  nakonfigurované schémy koncových bodov a identitu vydavateľa, nie všeobecné pravidlá ochrany pred SSRF
  pre ľubovoľné verejné metadáta.
- Mimo vývojového prostredia používajte pre autorizačné koncové body a koncové body metadát HTTPS
  .
- DCR neodvodzujte z nepriehľadného ID klienta, pokiaľ poskytovateľ nezdokumentoval
  spoľahlivú konvenciu identifikátorov.

## Aktuálne správanie protokolu

Každá požiadavka obsahuje vyhradenú verziu protokolu, informácie o klientovi a možnosti
v `_meta`. HTTP navyše vyžaduje `MCP-Protocol-Version`, `Mcp-Method`,
a `Mcp-Name` pre `tools/call`. Súprava SDK tieto polia dopĺňa a overuje.
Používajte `server/discover`, nie `initialize`; požiadavky GET a DELETE vracajú `405`.
Server overuje `Host` a prípadný `Origin`, overuje každý JWT a
vyžaduje `greet` s `403 insufficient_scope` pred vyvolaním, keď je to potrebné.
`registration-info` stále funguje aj s overeným tokenom, ktorému chýba `tool:greet`.

Súprava SDK odosiela `resultType: "complete"` a predvolene nastavuje ukladateľné výsledky zisťovania/zoznamu
na `ttlMs: 0`, `cacheScope: "private"`. Táto ukážka sprístupňuje iba nástroje
: neimplementuje zdroje, výzvy, odbery ani interakcie MRTR.
Pokyny k MRTR, explicitným stavovým úchytom, izolácii súborového systému a zaznamenávaniu každej požiadavky
nájdete v [kontrolnom zozname modulu](../../README.md#secure-the-current-request-model).

### Poznámky k staršiemu protokolu

[Roots, Sampling, Logging a DCR sú zastarané, nie odstránené](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Voliteľný pomocník DCR porovnáva mechanizmy registrácie; neumožňuje
obsluhu staršieho protokolu MCP. Pri nových klientoch uprednostnite CIMD alebo predbežnú registráciu.

## Referencie

- [Špecifikácia autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Registrácia klientov MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Osvedčené bezpečnostné postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Príručka autorizácie pre MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Dynamická registrácia klientov OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Návrh dokumentu OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Poďakovanie

Prístup založený na porovnaní vedľa seba čerpal inšpiráciu z
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Táto
ukážka je pôvodná implementácia nezávislá od poskytovateľa, vytvorená s použitím oficiálnej
súpravy MCP TypeScript SDK v2 pre tento študijný program.

## Čo ste sa naučili

Lokálny server overuje tokeny pri každej požiadavke a vyžaduje `tool:greet`
pre `greet`. CIMD a DCR slúžia na identifikáciu alebo registráciu klienta; ani jedno
nenahrádza overovanie tokenov ani autorizáciu vykonávanú serverom prostriedku.

## Pokračujte vo svojej ceste

**Predchádzajúce:** [bezpečnostná lekcia](../../README.md) a
[lekcia o OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Nasledujúce:** [zabezpečenie Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->