# Ukázka autorizace CIMD

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Volitelné pokročilé laboratorní cvičení. Odhadovaná doba:** 60–120 minut, bez započítání nastavení,
stahování, konfigurace poskytovatele a zřizování cloudových prostředků. Nejprve absolvujte
[lekci o zabezpečení](../../README.md), [jednoduché ověřování](../../../03-GettingStarted/11-simple-auth/README.md),
a [lekci o OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) nejprve.
Toto cvičení vyžaduje kompatibilního externího poskytovatele autorizace a veřejný
koncový bod HTTPS; místní testy jej nevyžadují.
Pokročilé [pojmy](../../README.md#terms-for-the-advanced-references)
definují JWT, PKCE a související koncepty autorizace.

Tento příklad v TypeScriptu porovnává dva způsoby, jak klient OAuth může získat identitu
před přístupem k chráněnému MCP serveru:

- **Client ID Metadata Documents (CIMD)** používají stabilní HTTPS URL jako
  `client_id`. Toto je preferovaný mechanismus pro klienty a autorizační
  servery, které nemají předchozí vztah.
- **Dynamic Client Registration (DCR)** žádá autorizační server o vytvoření
  neprůhledného client ID za běhu. MCP `2026-07-28` zachovává DCR pouze pro zpětnou
  kompatibilitu.

Ukázka používá stabilní MCP TypeScript SDK v2 a bezstavový
MCP `2026-07-28` model požadavků. Je navržen pro externí autorizační server OAuth 2.1/OpenID
Connect, například Auth0. Server MCP je server prostředků
server: ověřuje přístupové tokeny, ale neověřuje uživatele ani nevydává
tokeny.

**Cíl:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
server TypeScriptu/klient/jádro **2.4.0**, Node adaptér **2.1.2**, a Express
adaptér **2.0.2**. Server odmítá provoz se zastaralým protokolem; testovací klienti pevně nastavují
revizi namísto povolení automatického návratu ke starší verzi. Dodržujte
[požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [osvědčené postupy zabezpečení](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Výukové cíle

Po dokončení tohoto příkladu budete schopni:

- Vysvětlit, proč je CIMD preferováno před DCR pro nové MCP klienty.
- Publikovat platný CIMD dokument pro veřejného nativního klienta.
- Nakonfigurovat MCP resource server pro OAuth discovery a validaci JWT.
- Vyzkoušet CIMD a DCR se stejným MCP serverem a autorizačním serverem.
- Vynutit OAuth scope v MCP nástroji.
- Identifikovat, které odpovědnosti patří klientovi, resource serveru a
  autorizačnímu serveru.

## Architektura

```mermaid
flowchart LR
    Client[Inspektor MCP nebo klient]
    CIMD[Dokument metadat klienta HTTPS]
    AS[OAuth autorizační server]
    MCP[MCP server zdrojů]

    Client -->|CIMD: URL client_id| AS
    AS -->|načíst a ověřit| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|přístupový token| Client
    Client -->|Bearer token a požadavek MCP| MCP
    MCP -->|nalézt klíče a ověřit token| AS
```

Autorizační server volí a ověřuje mechanismus registrace.
Server MCP vidí pouze výsledné ověřené `client_id` tvrzení. Adresa URL HTTPS
s cestou má tvar identifikátoru CIMD; nedokazuje, že poskytovatel
ověřil dokument metadat. Neprůhledné ID nestačí k prokázání DCR, protože také
předregistrovaný klient může používat neprůhledné ID; volitelné
`DCR_CLIENT_ID_PREFIX` nastavení poskytuje nápovědu k ukázce specifickou pro daného poskytovatele.

## Priorita registrace

MCP klienti, kteří podporují všechny mechanismy, by měli používat tento pořádek:

1. Použijte předregistrované informace o klientovi, pokud jsou již dostupné.
2. Použijte CIMD, pokud autorizační server inzeruje
   `client_id_metadata_document_supported: true`.
3. Použijte DCR jen jako záložní možnost, když server inzeruje
   `registration_endpoint`.
4. Požádejte uživatele o předregistrované informace o klientovi, pokud žádná z výše uvedených možností není
   dostupná.

## Rozložení projektu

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

## Požadavky

- Node.js **26.14.0 LTS** nebo novější. Skripty používají `--env-file` a `--import`.
- Server OAuth 2.1/OpenID Connect, který podporuje:
  - Tok autorizačního kódu s PKCE S256.
  - Metadata OAuth Protected Resource a indikátory prostředků.
  - Přístupové tokeny JWT a koncový bod JWKS.
  - CIMD a také DCR, pokud chcete porovnat zastaralou záložní možnost.
- MCP Inspector **2.18.0** nebo jiného výslovně moderního MCP `2026-07-28` klienta.
- Veřejná HTTPS URL adresa dokumentu CIMD. Vývojový tunel je vhodný
  pro laboratoř; v produkci použijte stabilní doménu.

## Instalace a testování

V kořenovém adresáři úložiště přejděte do adresáře se vzorovým příkladem:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

V PowerShellu použijte `cd 02-Security\samples\cimd-dcr-auth` místo toho. Poté spusťte:

```bash
npm ci
npm run build
npm test
```

Testy používají dočasné místní podpisové klíče, testovacího vydavatele běžícího na loopbacku a
stejnou HTTP aplikaci a ověřovač JWT, které používá `npm start`. Nepotřebují účet u autorizačního serveru
Úspěšné spuštění skončí bez neúspěšných testů.
Testy pokrývají:

- Tvar dokumentu CIMD a omezení URL.
- Správné rozlišení URL a neprůhledných ID klientů.
- Zpracování požadavků a odpovědí DCR.
- Odmítání nezabezpečených koncových bodů DCR mimo loopback.
- Ověřování podpisu JWT, vydavatele, publika, expirace, ID klienta a rozsahu oprávnění.
- Zjišťování a oba nástroje přes skutečné HTTP, bez hlaviček handshake ani relace.
- `resultType`, nápovědy pro soukromé ukládání do mezipaměti, povinné hlavičky HTTP a `-32022` chyby.
- Host/kontroly Origin, parsování Bearer, odmítání tokenů a HTTP `403` navýšení rozsahu oprávnění.
- Výměna autorizačního kódu S256 podle RFC 8707 `resource` a svázané s vydavatelem
  přihlašovacími údaji s využitím oficiálního klienta SDK. Testovací prostředí simuluje souhlas uživatele;
  nejde o test přihlášení prostřednictvím interaktivního prohlížeče ani ke skutečnému poskytovateli.
- Kontroly RFC 9207 před výměnou kódu, včetně přítomného `iss` bez
  oznámení a chybějícího `iss` v případě, že je podpora deklarována.
- Nová registrace po výběru jiného autorizačního serveru.

Tato testovací fixture nestahuje veřejnou adresu URL CIMD ani neimplementuje produkční
autorizační server. Veřejné hostování dokumentu přes HTTPS a souhlas vašeho poskytovatele,
validace CIMD, zásady obnovovacích tokenů a konfiguraci dashboardu je stále třeba
ověřit ručně.

### Integrace inspektoru

Nastavte `INSPECTOR_CLI` na absolutní cestu ke vstupnímu bodu CLI nainstalovaného nebo ze zdrojových kódů sestaveného Inspectoru
verze 2.18.0 a poté spusťte:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Tento postup spustí izolované služby na loopbacku, spustí skutečný Inspector s
`--transport http --protocol-era modern --connect-timeout 15000`, vypíše
nástroje, zavolá oba nástroje s ověřeným testovacím JWT a vše vypne.
Nepoužívá váš uložený stav OAuth.

## Konfigurace autorizačního serveru

Přesné názvy ovládání se liší podle poskytovatele. Nakonfigurujte tyto schopnosti:

1. Vytvořte API nebo server prostředků, jehož identifikátor přesně odpovídá vašemu MCP
   URL, včetně `/mcp`, například `http://127.0.0.1:3001/mcp`.
2. Používejte přístupové tokeny RS256 a zahrňte `client_id` nebo `azp` claim.
3. Přidejte `tool:greet` oprávnění nebo rozsah.
4. Povolte tok autorizačního kódu s PKCE S256 pro veřejné nativní klienty.
5. Povolte dokumenty metadat ID klienta.
6. Pouze pro účely porovnání povolte dynamickou registraci klientů.
7. Zajistěte, aby metadata autorizačního serveru uváděla:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` je-li povolena DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` když odpovědi
     obsahují RFC 9207 `iss`

### Příklad Auth0

Pro Auth0 povolte registraci Client ID Metadata Document, OIDC Dynamic
Application Registration a kompatibilitu s Resource Parameter. Vytvořte API,
jehož identifikátor je přesná MCP URL, a přidejte oprávnění `tool:greet`.
Umožněte testovacímu uživateli a třetím klientům požádat o toto oprávnění.

Dashboardy poskytovatelů a dostupnost funkcí se časem mění. Před použitím těchto nastavení mimo tuto laboratoř si ověřte
dokumentaci poskytovatele.

## Konfigurace příkladu

Vytvořte `.env` z příkladu:

```powershell
Copy-Item .env.example .env
```

V shellech kompatibilních s bashem:

```bash
cp .env.example .env
```

Nastavte tyto hodnoty:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Důležité detaily:

- `AUTHORIZATION_SERVER_ISSUER` musí přesně odpovídat hodnotě `issuer` v
  objevených meta datech autorizačního serveru, včetně případného koncového lomítka.
- `MCP_SERVER_URL` musí odpovídat publiku přístupového tokenu.
- `CLIENT_METADATA_URL` musí používat HTTPS, obsahovat ne-kořenovou cestu a být
  veřejnou URL, která slouží metadatovou trasu. Dotazy a fragmenty jsou
  odmítnuty, aby trasa a `client_id` zůstaly shodné.
- `OAUTH_REDIRECT_URIS` je seznam povolených URI oddělených čárkou. Výchozí je MCP
  Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` je volitelné a specifické pro poskytovatele. Nechte prázdné, pokud
  váš poskytovatel nemá spolehlivý DCR prefix.

## Publikujte CIMD dokument

Spusťte tunel, který přeposílá svou veřejnou HTTPS originu na `127.0.0.1:3001`.
Nastavte `CLIENT_METADATA_URL` na tuto originu plus `/client-metadata.json`, poté spusťte:

```bash
npm run build
npm start
```

Ověřte oba discovery dokumenty:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Endpoint kontroly stavu vrací `{"status":"ok"}`; endpointy metadat vracejí
JSON. Zkontrolujte `client_id` v metadatech klienta a identifikátor prostředku
v metadatech chráněného prostředku a porovnejte je s nakonfigurovanými adresami URL.

`client_id` vrácený veřejnou HTTPS metadata URL musí být byte-for-byte
identický s touto URL. Autorizační server musí validovat dokument a
jeho redirect URI před vydáním tokenu.

> [!NOTE]
> Tento příklad hostí klientský dokument i MCP resource server v jednom procesu,
> aby byla laboratoř malá. V produkci MCP klient vlastní a hostí svůj CIMD
> dokument nezávisle na resource serveru.

## Porovnání CIMD a DCR

Spusťte MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Použijte Streamable HTTP a připojte se k `http://127.0.0.1:3001/mcp`.
Použijte Inspector 2.18.0 v **moderním** režimu protokolu; nevybírejte automatický
návrat k zastaralé verzi. Pokud registr dosud nezveřejnil verzi 2.18.0, použijte
[oficiální zdroj vydání](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namísto použití starší verze Inspectoru.

### CIMD (preferováno)

1. Zadejte veřejný `CLIENT_METADATA_URL` jako ID klienta OAuth.
2. Vyžádejte si `tool:greet` a také případné rozsahy identity vyžadované vaším poskytovatelem.
3. Dokončete přihlášení a udělení souhlasu.
4. Zavolejte `registration-info`. Vrací `mechanism: "cimd"`.
5. Zavolejte `greet` s `{"name":"Ada"}`. S `tool:greet`, jeho textovým výsledkem je
   `Hello, Ada.` Bez tohoto rozsahu server místo toho vyžaduje ověření požadavku.

### DCR (fallback kompatibility)

1. Vymažte uložený OAuth stav v Inspectoru.
2. Nechte OAuth Client ID prázdné, aby Inspector mohl použít inzerovaný
   `registration_endpoint`.
3. Dokončete přihlášení a souhlas.
4. Zavolejte `registration-info`.
5. Pokud `DCR_CLIENT_ID_PREFIX` odpovídá generovaným ID poskytovatele, nástroj
   oznámí `mechanism: "dcr"`; jinak správně oznámí
   `opaque-client-id`.

Můžete také přímo demonstrovat registrační požadavek:

```bash
npm run build
npm run register:dcr
```

Pomocník vypisuje vrácené client ID, ale nikdy nevypisuje client secret.
Jakýkoliv vrácený secret považujte za citlivý a ukládejte ho ve vhodném úložišti tajemství.

## Řešení problémů

- **Chybějící proměnná prostředí:** Zkontrolujte `.env` vůči `.env.example` a
  a restartujte server. Při žádosti o pomoc nesdílejte tokeny ani tajné údaje.
- **Neshoda vydavatele nebo publika:** Porovnejte přesně nakonfigurovaného vydavatele,
  včetně koncového lomítka, s metadaty poskytovatele. Publikum tokenu
  se musí shodovat `MCP_SERVER_URL`, včetně `/mcp`.
- **Nedostatečný rozsah oprávnění:** Vyžádejte si `tool:greet` od poskytovatele a získejte
  nový token před voláním `greet`.
- **CIMD se nenačítá:** Ověřte, že veřejná HTTPS URL metadat je
  dostupná poskytovateli a přesně odpovídá vrácené hodnotě `client_id`.
  Podpora poskytovatelů a nastavení souhlasu se liší.
- **Balíček Inspector není k dispozici:** Použijte oficiální vydání zdrojového kódu, na které je odkaz
  výše; místní testovací sada Inspector nevyžaduje.

Po dokončení zastavte server stisknutím Ctrl+C a ukončete vývojový tunel.

## Nástroje

| Nástroj | Požadovaný scope | Účel |
| --- | --- | --- |
| `registration-info` | Ověřený klient | Reportuje typ client ID |
| `greet` | `tool:greet` | Demonstruje autorizaci podle nástroje |

## Bezpečnostní poznámky

- Ověřujte podpisy JWT prostřednictvím endpointu JWKS autorizačního serveru.
- Vyžadujte přesnou shodu hodnot issuer a audience.
- Vyžadujte claimy pro expiraci a ID klienta.
- Nikdy nepřijímejte token vydaný pro jiný prostředek.
- Nikdy nepředávejte token MCP navazujícímu API.
- Ponechte přihlašovací údaje DCR svázané s issuerem, který je vytvořil.
- Klíčujte tokeny a registrace podle issueru; při změně znovu registrujte
  autorizační servery. Před výměnou kódu porovnejte všechny případné hodnoty
  `iss` přesně s issuerem zaznamenaným před přesměrováním, i když nebyla
  inzerována. Odmítněte chybějící `iss` pokud metadata inzerují podporu.
- Ověřujte URI přesměrování CIMD přesnou shodou.
- Při načítání URL CIMD autorizačním serverem uplatňujte ochranu proti SSRF.
- Vynucujte zásady pro vyřešené adresy a přesměrování při stahování OAuth/CIMD, s omezením
  velikostí odpovědí/časových limitů a omezeného odchozího síťového provozu. Tato místní laboratoř kontroluje
  schémata nakonfigurovaných endpointů a identitu issueru, nikoli obecnou zásadu ochrany proti SSRF
  pro libovolná veřejná metadata.
- Používejte HTTPS pro autorizační a metadata endpointy mimo
  prostředí lokálního vývoje.
- Nevyvozujte použití DCR z neprůhledného ID klienta, pokud poskytovatel neuvádí
  spolehlivou konvenci identifikátorů.

## Aktuální chování připojení

Každý požadavek obsahuje vyhrazenou verzi protokolu, informace o klientovi a jeho schopnosti
v `_meta`. HTTP navíc vyžaduje `MCP-Protocol-Version`, `Mcp-Method`,
a `Mcp-Name` pro `tools/call`. SDK tato pole poskytuje a ověřuje.
Používejte `server/discover`, nikoli `initialize`; GET a DELETE vracejí `405`.
Server ověřuje `Host` a případnou přítomnost `Origin`, ověřuje každý JWT a
vyzývá `greet` pomocí `403 insufficient_scope` před spuštěním, když je to potřeba.
`registration-info` stále funguje s ověřeným tokenem, kterému chybí `tool:greet`.

SDK vydává `resultType: "complete"` a u výsledků cacheovatelného zjišťování/list
nastavuje na `ttlMs: 0`, `cacheScope: "private"`. Tato ukázka nabízí nástroje
pouze: nejsou implementovány zdroje, prompty, odběry ani interakce MRTR.
Pokyny k MRTR, explicitním správcům stavu, izolaci systému souborů a protokolování jednotlivých požadavků
naleznete v [kontrolním seznamu modulu](../../README.md#secure-the-current-request-model).

### Starší poznámky

[Roots, Sampling, Logging a DCR jsou zastaralé, nikoli odstraněné](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Volitelný pomocník DCR porovnává mechanismy registrace; neumožňuje
obsluhu staršího protokolu MCP. U nových klientů upřednostňujte CIMD nebo předběžnou registraci.

## Odkazy

- [Specifikace MCP autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Registrace MCP klientů](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Bezpečnostní nejlepší postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Průvodce autorizací MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Poděkování

Přístup vedle sebe byl inspirován
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Tento
příklad je originální, poskytovatelsky neutrální implementací vyvinutou s oficiálním
MCP TypeScript SDK v2 pro tento kurz.

## Co jste se naučili

Místní server při každém požadavku ověřuje tokeny a vyžaduje `tool:greet`
pro `greet`.
CIMD a DCR slouží k identifikaci nebo registraci klienta; ani jedno nenahrazuje ověřování tokenů ani autorizaci ze strany serveru prostředků.

## Pokračujte ve své cestě

**Předchozí:** [Lekce zabezpečení](../../README.md) a
[Lekce OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Další:** [Zabezpečení Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->