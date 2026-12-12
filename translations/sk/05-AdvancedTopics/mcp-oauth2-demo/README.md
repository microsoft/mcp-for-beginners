# Pozdrav MCP chránený protokolom OAuth

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
a MCP Java SDK 2.2.0. Verziu Spring Boot nájdete v súbore [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**3. fáza · Stredne pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na prípravu,
sťahovanie a zriaďovanie cloudových zdrojov. Najprv dokončite [Modul 02 o zabezpečení](../../02-Security/README.md)
a [jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md).

OAuth umožňuje klientovi získať prístupový token pre chránený prostriedok. V tomto prípade je
prostriedkom koncový bod MCP a cieľová skupina tokenu identifikuje tento
koncový bod. Tento príklad používa grant prihlasovacích údajov klienta pre program, ktorý koná
vo vlastnom mene; neukazuje prihlásenie používateľa.
Prístupový token je JSON Web Token (JWT): podpísaná množina nárokov vrátane
vydavateľa, zamýšľanej cieľovej skupiny a oprávnení. Rozsah označuje oprávnenie,
o ktoré klient žiada.

Pojem **vydavateľ** označuje autorizačný server, ktorý vydáva token. Pojem
**token typu bearer** označuje token, ktorý klient predkladá na prístup k určenému prostriedku,
preto ho uchovávajte v tajnosti. Metadáta chráneného prostriedku klientovi oznamujú, ktorý
prostriedok je chránený a kde nájde jeho autorizačný server.

> [!WARNING]
> Toto je ukážka na učenie pre lokálnu komunikáciu medzi strojmi, nie produkčný poskytovateľ
> identít. Klienti a tokeny sa ukladajú v pamäti a podpisovacie kľúče sa menia
> pri spustení. Nikdy nenasadzujte zdieľané tajomstvo klienta ani tajomstvo uložené v zdrojovom kóde.

## Čo sa naučíte

- Vydať prístupový token pomocou grantu OAuth na prihlasovacie údaje klienta.
- Zistiť metadáta chráneného prostriedku pomocou RFC 9728.
- Vyžiadať token pre prostriedok MCP pomocou parametra `resource` . podľa RFC 8707
- Overiť vydavateľa, cieľovú skupinu a rozsah JWT pri `mcp.access` požiadavkách MCP.
- Zavolať skutočný nástroj MCP pomocou oficiálneho SDK a overovania pomocou tokenu typu bearer.

Nástroj `hello` MCP je dostupný na adrese `/mcp`. Nepoužíva sa žiadna relácia ani úvodné
podanie ruky. SDK dodáva metadáta a hlavičky HTTP pre každú požiadavku.

## Nastavenie

Otvorte PowerShell v adresári `05-AdvancedTopics\mcp-oauth2-demo`. Nastavte premennú
`OAUTH_CLIENT_SECRET` na jedinečnú lokálnu hodnotu a neukladajte ju do zdrojových
súborov ani histórie shellu. Zadajte túto hodnotu po zobrazení výzvy:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` vypíše nastavenia;
Spring Boot nenačítava súbory `.env` automaticky.

```powershell
mvn clean verify
```

Testy zadajú dočasné lokálne tajomstvo, spustia náhodne vybraný lokálny port, získajú
token a pomocou oficiálneho SDK zistia a zavolajú nástroj pozdravu.
Nepoužívajú sa žiadne poverenia Azure ani externý autorizačný poskytovateľ.
Zostavenie by sa malo skončiť hlásením `BUILD SUCCESS`. Ak sa Maven alebo Java nenájde,
nainštalujte vyššie uvedené verzie a znovu otvorte terminál; ak zostavenie zlyhá,
prečítajte si prvú chybu Maven namiesto toho, aby ste pokračovali príkazom na spustenie servera.

## Lokálne spustenie

V tomto adresári, keď je nastavená premenná `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Služba sa naviaže na adresu `127.0.0.1:8081`. Prenos MCP povoľuje iba hlavičky Host a Origin zo slučkovej adresy
Lokálneho hostiteľa. Ak chýba token typu bearer, vráti sa stav 401 s výzvou
`WWW-Authenticate` obsahujúcou odkaz na metadáta chráneného prostriedku:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

V druhom termináli PowerShell nastavte rovnaké lokálne `OAUTH_CLIENT_SECRET`,
tajomstvo a potom požiadajte o token bez toho, aby ste ho zapisovali do súboru:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autorizačný server odmietne chýbajúce alebo odlišné indikátory prostriedku.
Server prostriedku prijíma iba JWT podpísané kľúčom tejto ukážky, s
nakonfigurovaným vydavateľom, prostriedkom MCP ako cieľovou skupinou a požadovaným rozsahom.

`OAuthMcpProtocolTest.java` ukazuje, ako pripojiť token ku každej požiadavke oficiálneho
SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Zavolajte `client.discover()`, `client.tools().list()`, potom
`client.tool("hello").arguments(Map.of()).call()`. Pozdrav je
`Hello from MCP OAuth2 Demo!`; výsledok nástroja má stav `resultType: "complete"`.
. Zdroje a výzvy sú prázdne.

Pomocou rovnakého tajomstva uloženého v pamäti `$token`skontrolujte pozdrav cez Inspector:
Tento voliteľný krok vyžaduje Node.js **26.14.0** a sieťové pripojenie na získanie
určeného balíka Inspector.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Explicitne zadajte verziu protokolu a neukladajte token do súborov ani do systému
správy verzií. `--stored-auth-only` zabráni neočakávanému interaktívnemu prihláseniu; tento
príkaz dodá token typu bearer priamo namiesto použitia OAuth v prehliadači.
Očakávajte `Hello from MCP OAuth2 Demo!` vo výsledku dokončeného volania nástroja. Ak sa zobrazí stav
401, skontrolujte, či server beží, či oba terminály používajú rovnaké tajomstvo
a či bol token vyžiadaný pre `http://127.0.0.1:8081/mcp`. Po dokončení zastavte server
stlačením Ctrl+C.

## Overte si porozumenie

Prečo tu nestačí prístupový token určený pre iné rozhranie API? Server
porovnáva cieľovú skupinu tokenu s vlastným prostriedkom MCP. Lokálna ukážka
overuje túto hranicu; nejde o produkčnú službu identít.

## Kontajner

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontajner používa Java 25. Publikovaný port hostiteľa zostáva dostupný iba cez slučkovú adresu.
Spustenie kontajnera je nezávislé od testov Maven. Spustite ho v termináli,
v ktorom je stále nastavená premenná `OAUTH_CLIENT_SECRET` , a zastavte ho stlačením Ctrl+C.

Po lokálnom alebo voliteľnom kontajnerovom cvičení vymažte premenné a
nastavenie prostredia v každom termináli PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produkčné prostredie a interaktívne prihlásenie

Pre interaktívnych klientov použite externý autorizačný server OAuth 2.1 s
autorizačným kódom a PKCE, kontrolou vydavateľa, trvalými kľúčmi, krátkodobými
tokenmi viazanými na prostriedok a spravovanými povereniami. Grant prihlasovacích údajov klienta v tejto ukážke
neimplementuje prihlásenie cez prehliadač, PKCE, CIMD ani DCR.
Dynamická registrácia klienta (DCR) registruje klienta na autorizačnom
serveri. Táto ukážka nepreposiela tokeny poskytovateľa modelu na server MCP.
PKCE viaže autorizačný kód na klienta, ktorý oň požiadal; jeho metóda S256
vytvorí výzvu pomocou hašovacej funkcie SHA-256. CIMD
(dokumenty metadát identifikátora klienta) opisujú klienta prostredníctvom zverejnených metadát.
Lekcia o [Entra](../mcp-security-entra/README.md) podrobnejšie vysvetľuje interaktívny
postup.

Ak zmeníte lokálnu adresu, nakonfigurujte `DEMO_OAUTH_ISSUER` a
`DEMO_OAUTH_RESOURCE` konzistentne s požiadavkou na token a metadátami a
skontrolujte zoznamy povolených hodnôt HTTP. Nevystavujte tento autorizačný server bežiaci v procese
ako produkčnú službu. Testovanie v reálnom Entra ID, s externým poskytovateľom, nasadenie v Azure
a práca s kontajnerom sú samostatné kontroly, ktoré vyžadujú príslušné poverenia.

Pozrite si [aktuálne požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Čo ďalej

**Predchádzajúce:** [jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md) ·
**Nasledujúce:** [Microsoft Entra ID a autorizácia MCP](../mcp-security-entra/README.md).
Návrh nasadenia v [Azure](./apimoauth.md) je voliteľné pokročilé opakovanie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->