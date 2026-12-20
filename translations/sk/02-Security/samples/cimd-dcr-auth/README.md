# Ukážka autorizácie CIMD

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Voliteľné pokročilé laboratórne cvičenie. Odhadovaný čas:** 60–120 minút, bez započítania nastavenia,
sťahovania, konfigurácie poskytovateľa a prípravy cloudového prostredia. Absolvujte
[lekciu o zabezpečení](../../README.md), [jednoduché overovanie](../../../03-GettingStarted/11-simple-auth/README.md),
a [lekciu OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) najprv.
Toto laboratórne cvičenie vyžaduje kompatibilného externého poskytovateľa autorizácie a verejne dostupný
koncový bod HTTPS; lokálne testy ho nevyžadujú.
Tieto [pokročilé pojmy](../../README.md#terms-for-the-advanced-references)
definujú JWT, PKCE a súvisiace pojmy z oblasti autorizácie.

Tento príklad v TypeScript porovnáva dva spôsoby, ako môže OAuth klient získať identitu
pred prístupom k chránenému MCP serveru:

- **Client ID Metadata Documents (CIMD)** využívajú stabilnú HTTPS URL ako
  `client_id`. Toto je preferovaný mechanizmus pre klientov a autorizačné
  servery, ktoré nemajú predchádzajúci vzťah.
- **Dynamická registrácia klienta (DCR)** žiada autorizačný server, aby za behu
  vygeneroval nepriehľadné client ID. MCP `2026-07-28` ponecháva DCR iba
  pre spätnú kompatibilitu.

Ukážka používa stabilné MCP TypeScript SDK v2 a bezstavový
MCP `2026-07-28` model požiadaviek. Je navrhnutá pre externý autorizačný server OAuth 2.1/OpenID
Connect, napríklad Auth0. Server MCP je zdrojový
server: overuje prístupové tokeny, ale neautentifikuje používateľov ani nevydáva
tokeny.

**Cieľ:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
server v TypeScripte/klient/jadro **2.4.0**, adaptér pre Node **2.1.2**, a
adaptér Express **2.0.2**. Server odmieta zastaranú prevádzku; testovací klienti majú pripnutú
revíziu namiesto povolenia automatického záložného režimu pre staršie verzie. Dodržiavajte
[požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [osvedčené postupy zabezpečenia](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Ciele učenia

Po dokončení tohto príkladu budete schopní:

- Vysvetliť, prečo je CIMD preferované oproti DCR pre nových MCP klientov.
- Publikovať platný CIMD dokument pre verejného natívneho klienta.
- Nakonfigurovať MCP resource server pre OAuth discovery a validáciu JWT.
- Vyskúšať CIMD a DCR s tým istým MCP serverom a autorizačným serverom.
- Presadzovať OAuth scope v nástroji MCP.
- Určiť, ktoré zodpovednosti patria klientovi, resource serveru a
  autorizačnému serveru.

## Architektúra

```mermaid
flowchart LR
    Client[MCP inšpektor alebo klient]
    CIMD[HTTPS klientský metadátový dokument]
    AS[OAuth autorizačný server]
    MCP[MCP server zdrojov]

    Client -->|CIMD: URL client_id| AS
    AS -->|načítať a overiť| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|prístupový token| Client
    Client -->|Bearer token a MCP požiadavka| MCP
    MCP -->|zistiť kľúče a overiť token| AS
```

Autorizačný server vyberá a overuje mechanizmus registrácie.
MCP server vidí iba výsledné overené `client_id` tvrdenie. URL HTTPS
s cestou má tvar identifikátora CIMD; nedokazuje, že poskytovateľ
overil dokument metadát. Nepriehľadné ID nestačí na preukázanie DCR, pretože aj
vopred zaregistrovaný klient môže používať nepriehľadné ID; voliteľné
`DCR_CLIENT_ID_PREFIX` nastavenie poskytuje ukážkový tip špecifický pre daného poskytovateľa.

## Priorita registrácie

MCP klienti, ktorí podporujú všetky mechanizmy, by mali použiť tento poradie:

1. Používajte predregistrované informácie o klientovi, keď už sú k dispozícii.
2. Používajte CIMD, keď autorizačný server oznamuje
   `client_id_metadata_document_supported: true`.
3. Používajte DCR iba ako záložnú možnosť, keď server oznamuje
   `registration_endpoint`.
4. Požiadajte používateľa o predregistrované informácie o klientovi, keď nie je dostupné
   nič z vyššie uvedeného.

## Rozloženie projektu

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

## Predpoklady

- Node.js **26.14.0 LTS** alebo novšiu verziu. Skripty používajú `--env-file` a `--import`.
- Autorizačný server OAuth 2.1/OpenID Connect, ktorý podporuje:
  - Tok autorizačného kódu s PKCE S256.
  - Metadáta chráneného prostriedku OAuth a indikátory prostriedkov.
  - Prístupové tokeny JWT a koncový bod JWKS.
  - CIMD a tiež DCR, ak chcete porovnať starší záložný variant.
- MCP Inspector **2.18.0** alebo iného výslovne moderného MCP `2026-07-28` klienta.
- Verejná HTTPS URL adresa dokumentu CIMD. Vývojový tunel je vhodný
  na laboratórne cvičenie; v produkcii použite stabilnú doménu.

## Inštalácia a testovanie

Z koreňového adresára repozitára prejdite do adresára so vzorom:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

V PowerShelli použite `cd 02-Security\samples\cimd-dcr-auth` namiesto toho. Potom spustite:

```bash
npm ci
npm run build
npm test
```

Testy používajú dočasné lokálne kľúče na podpisovanie, testovacieho vydavateľa na loopback rozhraní a
tú istú HTTP aplikáciu a overovač JWT, ktoré používa `npm start`. Nepotrebujú účet na autorizačnom serveri.
Úspešné spustenie sa skončí bez neúspešných testov.
Testy pokrývajú:

- Štruktúra dokumentu CIMD a obmedzenia URL.
- Správne rozlišovanie URL a nepriehľadných ID klientov.
- Spracovanie požiadaviek a odpovedí DCR.
- Odmietanie nezabezpečených koncových bodov DCR mimo slučky spätnej väzby.
- Overovanie podpisu JWT, vydavateľa, publika, platnosti, ID klienta a rozsahov.
- Objavovanie a oba nástroje cez skutočné HTTP, bez hlavičiek handshake ani relácie.
- `resultType`, súkromné pokyny pre cache, požadované hlavičky HTTP a `-32022` chyby.
- Host/kontroly Origin, parsovanie Bearer, odmietanie tokenov a HTTP `403` dodatočné zvýšenie rozsahu.
- Výmena autorizačného kódu S256 s RFC 8707 `resource` a povereniami viazanými na vydavateľa
  pomocou oficiálneho klienta SDK. Testovacia pomôcka simuluje súhlas používateľa;
  nejde o test interaktívneho prehliadača ani prihlasovania k skutočnému poskytovateľovi.
- Kontroly RFC 9207 pred výmenou kódu vrátane prítomného `iss` bez
  oznámenia a chýbajúceho `iss` pri deklarovanej podpore.
- Nová registrácia po výbere iného autorizačného servera.

Testovacia zostava nenačítava verejnú URL adresu CIMD ani neimplementuje produkčný
autorizačný server. Verejné hostovanie dokumentov cez HTTPS a súhlas vášho poskytovateľa,
validácia CIMD, politika obnovovacích tokenov a konfigurácia ovládacieho panela si stále vyžadujú
manuálne overenie.

### Integrácia inšpektora

Nastavte `INSPECTOR_CLI` na absolútnu cestu k nainštalovanému alebo zo zdrojových kódov zostavenému vstupnému bodu CLI nástroja Inspector
2.18.0 a potom spustite:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Tento postup spustí izolované služby loopback a skutočný Inspector s
`--transport http --protocol-era modern --connect-timeout 15000`, vypíše zoznam
nástrojov, zavolá oba nástroje pomocou overeného testovacieho JWT a všetko ukončí.
Nepoužíva váš uložený stav OAuth.

## Konfigurácia autorizačného servera

Presné názvy ovládacích prvkov sa líšia podľa poskytovateľa. Nakonfigurujte tieto schopnosti:

1. Vytvorte API alebo server prostriedkov, ktorého identifikátor sa presne zhoduje s vaším MCP
   URL vrátane `/mcp`, napríklad `http://127.0.0.1:3001/mcp`.
2. Používajte prístupové tokeny RS256 a zahrňte `client_id` alebo `azp` claim.
3. Pridajte `tool:greet` povolenie alebo rozsah.
4. Povoľte tok autorizačného kódu so S256 PKCE pre verejných natívnych klientov.
5. Povoľte dokumenty metadát Client ID.
6. Iba na účely porovnania povoľte Dynamic Client Registration.
7. Zabezpečte, aby metadáta autorizačného servera uvádzali:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` keď je DCR povolená
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` keď odpovede
     zahŕňajú RFC 9207 `iss`

### Príklad Auth0

Pre Auth0 povolte registráciu Client ID Metadata Document, OIDC Dynamic
Application Registration a kompatibilitu s Resource Parameter. Vytvorte API,
ktorého identifikátor je presná MCP URL a pridajte oprávnenie `tool:greet`.
Umožnite testovaciemu používateľovi a tretím stranám vyžiadať toto oprávnenie.

Ovládacie panely poskytovateľov a dostupnosť funkcií sa v priebehu času menia. Skontrolujte
dokumentáciu poskytovateľa pred použitím týchto nastavení mimo tohto labu.

## Konfigurácia príkladu

Vytvorte `.env` z príkladu:

```powershell
Copy-Item .env.example .env
```

V bash-kompatibilných shelloch:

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

Dôležité detaily:

- `AUTHORIZATION_SERVER_ISSUER` sa musí presne zhodovať s `issuer` v objavených
  metadátach autorizačného servera, vrátane prípadnej koncovej lomky.
- `MCP_SERVER_URL` musí zodpovedať publiku prístupového tokenu.
- `CLIENT_METADATA_URL` musí používať HTTPS, musí obsahovať ne-koreňovú cestu a byť
  verejnou URL, ktorá podáva metadata route. Query stringy a fragmenty sú
  odmietané, aby cesta a `client_id` zostali identické.
- `OAUTH_REDIRECT_URIS` je zoznam povolených adries oddelených čiarkami. Predvolené je
  MCP Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` je voliteľný a špecifický pre poskytovateľa. Nechajte prázdny, keď
  váš poskytovateľ nemá spoľahlivý DCR prefix.

## Publikujte CIMD dokument

Spustite tunel, ktorý smeruje svoju verejnú HTTPS pôvodnú adresu na `127.0.0.1:3001`.
Nastavte `CLIENT_METADATA_URL` na tento pôvod plus `/client-metadata.json`, potom spustite:

```bash
npm run build
npm start
```

Overte obe discovery dokumenty:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Koncový bod stavu vracia `{"status":"ok"}`; koncové body metadát vracajú
JSON. Skontrolujte `client_id` v metadátach klienta a identifikátor prostriedku
v metadátach chráneného prostriedku a porovnajte ich s nakonfigurovanými adresami URL.

`client_id` vrátený verejnou HTTPS metadata URL musí byť byty za bytom
totožný s touto URL. Autorizačný server musí overiť dokument a
jeho redirect URI pred vydaním tokenu.

> [!NOTE]
> Príklad hostuje klientsky dokument a MCP resource server v jednom procese
> aby bol lab malý. V produkcii MCP klient spravuje a hostuje svoj CIMD
> dokument nezávisle od resource servera.

## Porovnanie CIMD a DCR

Spustite MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Použite Streamable HTTP a pripojte sa k `http://127.0.0.1:3001/mcp`.
Použite Inspector 2.18.0 v **modernom** režime protokolu; nevyberajte automatický
návrat k staršej verzii. Ak register nezverejnil verziu 2.18.0, použite
[oficiálny zdroj vydania](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namiesto použitia staršej verzie Inspectora.

### CIMD (preferované)

1. Zadajte verejné `CLIENT_METADATA_URL` ako ID klienta OAuth.
2. Požiadajte o `tool:greet` a všetky rozsahy identity požadované vaším poskytovateľom.
3. Dokončite prihlásenie a udelenie súhlasu.
4. Zavolajte `registration-info`. Uvádza `mechanism: "cimd"`.
5. Zavolajte `greet` s `{"name":"Ada"}`. S `tool:greet`, výsledkom jeho textu je
   `Hello, Ada.` Bez tohto rozsahu server namiesto toho vyzve na overenie požiadavky.

### DCR (Spätná kompatibilita)

1. Vymažte uložený OAuth stav v Inspectore.
2. Nechajte OAuth Client ID prázdne, aby mohol Inspector použiť inzerovaný
   `registration_endpoint`.
3. Dokončite prihlásenie a súhlas.
4. Zavolajte `registration-info`.
5. Ak `DCR_CLIENT_ID_PREFIX` zodpovedá generovaným ID poskytovateľa, nástroj
   hlási `mechanism: "dcr"`; inak správne hlási
   `opaque-client-id`.

Môžete tiež priamo demonštrovať požiadavku na registráciu:

```bash
npm run build
npm run register:dcr
```

Pomocník vytlačí vrátené client ID, ale nikdy nevytlačí klientský tajný kľúč.
Zaobchádzajte s akýmkoľvek vráteným tajomstvom ako s citlivým údajom a ukladajte ho do správneho úložiska tajomstiev.

## Riešenie problémov

- **Chýba premenná prostredia:** Skontrolujte `.env` voči `.env.example` a
  a reštartujte server. Pri žiadosti o pomoc nezdieľajte tokeny ani tajné údaje.
- **Nesúlad vydavateľa alebo publika:** Presne porovnajte nakonfigurovaného vydavateľa,
  vrátane koncovej lomky, s metadátami poskytovateľa. Publikum tokenu
  sa musí zhodovať `MCP_SERVER_URL`, vrátane `/mcp`.
- **Nedostatočný rozsah oprávnení:** Požiadajte `tool:greet` od poskytovateľa a získajte
  nový token pred zavolaním `greet`.
- **CIMD sa nenačítava:** Overte, či je verejná adresa URL metadát HTTPS
  dostupná poskytovateľovi a presne zodpovedá údajom, ktoré vrátil `client_id`.
  Podpora poskytovateľov a nastavenia súhlasu sa líšia.
- **Balík Inspector nie je k dispozícii:** Použite oficiálne vydanie zdrojového kódu, na ktoré odkazuje
  vyššie; lokálna testovacia súprava Inspector nevyžaduje.

Po dokončení zastavte server stlačením Ctrl+C a zastavte vývojový tunel.

## Nástroje

| Nástroj | Požadovaný scope | Účel |
| --- | --- | --- |
| `registration-info` | Overený klient | Hlási typ client ID |
| `greet` | `tool:greet` | Demonštrácia autorizácie pre nástroj |

## Bezpečnostné poznámky

- Overujte podpisy JWT prostredníctvom koncového bodu JWKS autorizačného servera.
- Vyžadujte presnú zhodu vydavateľa a publika.
- Vyžadujte nároky na expiráciu a ID klienta.
- Nikdy neprijímajte token vydaný pre iný zdroj.
- Nikdy nepreposielajte token MCP nadväzujúcemu API.
- Ponechajte poverenia DCR naviazané na vydavateľa, ktorý ich vytvoril.
- Tokeny a registrácie kľúčujte podľa vydavateľa; pri zmene
  autorizačných serverov. Pred výmenou kódu porovnajte každú prítomnú hodnotu
  `iss` presne s vydavateľom zaznamenaným pred presmerovaním, aj keď nebola
  deklarovaná. Odmietnite chýbajúci parameter `iss` keď metadáta deklarujú podporu.
- Overujte URI presmerovania CIMD presnou zhodou.
- Pri načítavaní adries URL CIMD autorizačným serverom uplatňujte ochranu proti SSRF.
- Vynucujte pravidlá pre adresy po rozlíšení a presmerovania pre načítavanie OAuth/CIMD, obmedzené
  veľkosti odpovedí/časové limity a obmedzený odchádzajúci sieťový prenos. Toto lokálne laboratórne prostredie overuje
  schémy nakonfigurovaných koncových bodov a identitu vydavateľa, nie všeobecnú ochranu proti SSRF
  pre ľubovoľné verejné metadáta.
- Používajte HTTPS pre koncové body autorizácie a metadát mimo loopbacku pri
  vývoji.
- Nevyvodzujte podporu DCR z nepriehľadného ID klienta, pokiaľ poskytovateľ nedokumentuje spoľahlivú
  konvenciu identifikátorov.

## Aktuálne správanie rozhrania

Každá požiadavka obsahuje vyhradenú verziu protokolu, informácie o klientovi a možnosti
v `_meta`. HTTP navyše vyžaduje `MCP-Protocol-Version`, `Mcp-Method`,
a `Mcp-Name` pre `tools/call`. SDK tieto polia poskytuje a overuje.
Používajte `server/discover`, nie `initialize`; požiadavky GET a DELETE vracajú `405`.
Server overuje `Host` a tiež prítomnosť `Origin`, overí každý JWT a
vyzýva `greet` pomocou `403 insufficient_scope` pred vyvolaním, keď je to potrebné.
`registration-info` naďalej funguje aj s overeným tokenom, ktorému chýba `tool:greet`.

SDK emituje `resultType: "complete"` a predvolene nastavuje výsledky zisťovania/zoznamu
ukladateľné do vyrovnávacej pamäte na `ttlMs: 0`, `cacheScope: "private"`. Táto ukážka ponúka nástroje
iba: nie sú implementované zdroje, prompty, odbery ani interakcie MRTR.
Informácie o explicitných identifikátoroch stavu, izolácii súborového systému a protokolovaní jednotlivých požiadaviek pre MRTR
nájdete v [kontrolnom zozname modulu](../../README.md#secure-the-current-request-model).

### Staršie poznámky

[Roots, Sampling, Logging a DCR sú zastarané, nie odstránené](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Voliteľný pomocník DCR porovnáva mechanizmy registrácie; neumožňuje
obsluhovať starší protokol MCP. Pre nových klientov uprednostnite CIMD alebo predbežnú registráciu.

## Referencie

- [MCP autorizácia špecifikácia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP registrácia klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP bezpečnostné osvedčené praktiky](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 príručka autorizácie](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth dynamická registrácia klienta (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document návrh](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Poďakovanie

Prístup vzdelávania vedľa seba bol inšpirovaný
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Tento
príklad je originálna, poskytovateľsky neutrálna implementácia vytvorená s oficiálnym
MCP TypeScript SDK v2 pre tento učebný plán.

## Čo ste sa naučili

Lokálny server overuje tokeny pri každej požiadavke a vyžaduje `tool:greet`
pre `greet`. CIMD a DCR sú spôsoby identifikácie alebo registrácie klienta; žiadny z nich
nenahrádza overovanie tokenov ani autorizáciu serverom zdrojov.

## Pokračujte vo svojej ceste

**Predchádzajúce:** [Lekcia o zabezpečení](../../README.md) a
[Lekcia o OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Nasledujúce:** [Zabezpečenie Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->