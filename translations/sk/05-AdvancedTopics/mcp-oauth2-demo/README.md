# Pozdrav MCP chránený protokolom OAuth

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
a MCP Java SDK 2.2.0. Verziu Spring Boot nájdete v [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Fáza 3 · Stredne pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na prípravu,
sťahovanie a zriaďovanie cloudových zdrojov. Najprv dokončite [Modul 02 o zabezpečení](../../02-Security/README.md)
a [jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md).

OAuth umožňuje klientovi získať prístupový token pre chránený prostriedok. V tomto prípade je
prostriedkom koncový bod MCP a publikum tokenu identifikuje tento
koncový bod. Tento príklad používa udelenie oprávnení na základe prihlasovacích údajov klienta pre program, ktorý koná
vo vlastnom mene; neukazuje prihlásenie používateľa.
Prístupový token je webový token JSON ((JWT)): podpísaná množina nárokov vrátane
vydavateľa, zamýšľaného publika a oprávnení. Rozsah pomenúva oprávnenie,
ktoré klient požaduje.

„ **Vydavateľ** “ je autorizačný server, ktorý vydáva token. „
**Token typu bearer** “ predkladá klient na prístup k určenému prostriedku,
preto ho uchovávajte v tajnosti. Metadáta chráneného prostriedku informujú klienta o tom, ktorý
prostriedok je chránený a kde nájde jeho autorizačný server.

> [!WARNING]
> Toto je ukážka na učenie pre komunikáciu medzi lokálnymi počítačmi, nie produkčný poskytovateľ identity.
> Klienti a tokeny sa ukladajú v pamäti a podpisovacie kľúče sa menia
> pri spustení. Nikdy nenasadzujte zdieľané tajomstvo klienta ani tajomstvo uložené v zdrojovom kóde.

## Čo sa naučíte

- Vydať prístupový token pomocou udelenia oprávnení OAuth na základe prihlasovacích údajov klienta.
- Zistiť metadáta chráneného prostriedku pomocou RFC 9728.
- Vyžiadať token pre prostriedok MCP pomocou parametra podľa RFC 8707 `resource` .
- Overiť vydavateľa, publikum a `mcp.access` rozsah JWT pri požiadavkách MCP.
- Zavolať skutočný nástroj MCP pomocou oficiálneho SDK a overovania pomocou tokenu typu bearer.

Nástroj MCP `hello` je dostupný na adrese `/mcp`. Neexistuje žiadna relácia ani úvodné
podanie ruky. SDK poskytuje metadáta a hlavičky HTTP pre každú požiadavku.

## Príprava

Otvorte PowerShell v priečinku `05-AdvancedTopics\mcp-oauth2-demo`. Nastavte
`OAUTH_CLIENT_SECRET` na jedinečnú lokálnu hodnotu a neukladajte ju do zdrojového kódu
ani histórie shellu. Zadajte hodnotu po zobrazení výzvy:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` vypíše nastavenia;
Spring Boot automaticky nenačítava `.env` súbory.

```powershell
mvn clean verify
```

Testy nastavia dočasné lokálne tajomstvo, spustia náhodný lokálny port, získajú
token a pomocou oficiálneho SDK vyhľadajú a zavolajú nástroj pozdravu.
Nepoužívajú sa žiadne poverenia Azure ani externý autorizačný poskytovateľ.
Zostavenie by sa malo skončiť hlásením `BUILD SUCCESS`. Ak sa nenájde Maven alebo Java,
nainštalujte vyššie uvedené verzie a znovu otvorte terminál; ak zostavenie zlyhá,
prečítajte si prvú chybu Mavenu namiesto pokračovania príkazom na spustenie servera.

## Lokálne spustenie

V tomto priečinku, kde je nastavená premenná `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Služba sa naviaže na adresu `127.0.0.1:8081`. Transport MCP povoľuje iba hlavičky Host a Origin zo slučky spätnej väzby.
Chýbajúci token typu bearer vráti stav 401 s výzvou
`WWW-Authenticate` odkazujúcou na metadáta chráneného prostriedku:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

V ďalšom termináli PowerShell nastavte rovnaké lokálne `OAUTH_CLIENT_SECRET`,
tajomstvo a potom požiadajte o token bez jeho zápisu do súboru:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autorizačný server odmietne chýbajúce alebo odlišné indikátory prostriedku.
Server prostriedku prijíma iba tokeny JWT podpísané kľúčom tejto ukážky, ktoré majú
nakonfigurovaného vydavateľa, prostriedok MCP ako publikum a požadovaný rozsah.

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

Pomocou toho istého tajomstva uloženého v pamäti `$token`overte pozdrav cez Inspector:
Tento voliteľný krok vyžaduje Node.js **26.14.0** a prístup k sieti na získanie
uvedeného balíka Inspector.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Výslovne zadajte verziu protokolu a token neukladajte do súborov ani
systému na správu zdrojového kódu. `--stored-auth-only` zabráni neočakávanému interaktívnemu prihláseniu; tento
príkaz poskytuje token typu bearer priamo namiesto použitia OAuth cez prehliadač.
Očakávajte `Hello from MCP OAuth2 Demo!` vo výsledku dokončeného volania nástroja. Ak sa zobrazí chyba
401, skontrolujte, či server beží, či oba terminály používajú rovnaké tajomstvo
a či bol token vyžiadaný pre `http://127.0.0.1:8081/mcp`. Po dokončení zastavte server
stlačením Ctrl+C.

## Overte si, čo ste sa naučili

Prečo tu nestačí prístupový token určený pre iné API? Server
porovnáva publikum tokenu s vlastným prostriedkom MCP. Lokálna ukážka
overuje túto hranicu; nevytvára produkčnú službu identity.

## Kontajner

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontajner používa Java 25. Publikovaný port hostiteľa zostáva dostupný iba cez slučku spätnej väzby.
Spustenie v kontajneri je oddelené od testov Mavenu. Spustite ho v termináli,
v ktorom je stále nastavená premenná `OAUTH_CLIENT_SECRET` , a zastavte ho stlačením Ctrl+C.

Po lokálnom alebo voliteľnom kontajnerovom cvičení vymažte premenné a
nastavenie prostredia v každom termináli PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produkčné prostredie a interaktívne prihlásenie

Pre interaktívnych klientov použite externý autorizačný server OAuth 2.1 s tokom
autorizačného kódu a PKCE, kontrolami vydavateľa, trvalými kľúčmi, krátkodobými
tokenmi viazanými na prostriedok a spravovanými povereniami. Udelenie oprávnení klienta
v tejto ukážke nepodporuje prihlásenie cez prehliadač, PKCE, CIMD ani DCR.
Dynamická registrácia klientov ((DCR)) zaregistruje klienta na autorizačnom
serveri. Táto ukážka neposiela tokeny poskytovateľa modelu ďalej na server MCP.
PKCE viaže autorizačný kód na klienta, ktorý oň požiadal; jeho metóda S256
vytvorí výzvu pomocou hašovacej funkcie SHA-256. CIMD
((dokumenty metadát ID klienta)) opisuje klienta prostredníctvom zverejnených metadát.
Lekcia [Entra](../mcp-security-entra/README.md) vysvetľuje interaktívny
tok podrobnejšie.

Ak zmeníte lokálnu adresu, nakonfigurujte `DEMO_OAUTH_ISSUER` a
`DEMO_OAUTH_RESOURCE` rovnako ako pri žiadosti o token a v metadátach a
skontrolujte zoznamy povolených požiadaviek HTTP. Tento autorizačný server spustený v procese nevystavujte
ako produkčnú službu. Živé Entra ID, externý poskytovateľ, nasadenie v Azure
a kontajnerové postupy zostávajú samostatnými overeniami závislými od poverení.

Pozrite si [aktuálne požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Čo ďalej

**Predchádzajúca lekcia:** [Jednoduché overovanie](../../03-GettingStarted/11-simple-auth/README.md) ·
**Nasledujúca lekcia:** [Microsoft Entra ID a autorizácia MCP](../mcp-security-entra/README.md).
Návrh nasadenia [v Azure](./apimoauth.md) je voliteľné pokročilé opakovanie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->