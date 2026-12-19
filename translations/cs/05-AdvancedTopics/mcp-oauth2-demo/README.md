# Pozdrav MCP chráněný protokolem OAuth

Tato lekce je zaměřena na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
a MCP Java SDK 2.2.0. Verzi Spring Boot najdete v souboru [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Fáze 3 · Středně pokročilí · Odhadovaná doba 60–120 minut**, bez započítání přípravy,
stahování a zřizování cloudových prostředků. Nejprve dokončete [Modul 02 – zabezpečení](../../02-Security/README.md)
a [jednoduché ověřování](../../03-GettingStarted/11-simple-auth/README.md).

OAuth umožňuje klientovi získat přístupový token pro chráněný prostředek. Zde je
prostředkem koncový bod MCP a cílová skupina tokenu tento
koncový bod identifikuje. Tento příklad používá grant client credentials pro program jednající
sám za sebe; neukazuje přihlašování uživatele.
Přístupový token je webový token JSON (JWT): podepsaná sada deklarací, včetně
vydavatele, zamýšlené cílové skupiny a oprávnění. Rozsah označuje oprávnění,
které klient požaduje.

„ **Vydavatel** “ je autorizační server, který vydává token. „
**Token nositele** “ předkládá klient, aby získal přístup k určenému prostředku,
proto jej uchovávejte v tajnosti. Metadata chráněného prostředku klientovi sdělují, který
prostředek je chráněn a kde najde jeho autorizační server.

> [!WARNING]
> Jde o místní výukový příklad komunikace mezi stroji, nikoli o produkčního poskytovatele
> identit. Klienti a tokeny se ukládají do paměti a podpisové klíče se mění
> při spuštění. Nikdy nenasazujte sdílené tajemství klienta ani tajemství uložené ve zdrojovém kódu.

## Co se naučíte

- Vydávat přístupový token pomocí grantu OAuth client credentials.
- Zjišťovat metadata chráněného prostředku pomocí RFC 9728.
- Požadovat token pro prostředek MCP pomocí parametru RFC 8707 `resource` resource.
- Ověřovat vydavatele, cílovou skupinu a `mcp.access` rozsah JWT u požadavků MCP.
- Volat skutečný nástroj MCP pomocí oficiálního SDK a ověřování pomocí tokenu nositele.

Nástroj `hello` MCP je dostupný na adrese `/mcp`. Neexistuje žádná relace ani úvodní
navázání spojení. SDK zajišťuje metadata a hlavičky HTTP pro každý požadavek.

## Příprava

Otevřete PowerShell v adresáři `05-AdvancedTopics\mcp-oauth2-demo`. Nastavte
`OAUTH_CLIENT_SECRET` na jedinečnou místní hodnotu a neukládejte ji do zdrojových
souborů ani historie shellu. Zadejte hodnotu do výzvy:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` vypíše nastavení;
Spring Boot automaticky nenačítá soubory `.env` .

```powershell
mvn clean verify
```

Testy použijí dočasné místní tajemství, spustí službu na náhodném místním portu, získají
token a pomocí oficiálního SDK zjistí a zavolají nástroj greeting.
Nepoužívají se žádné přihlašovací údaje Azure ani externí autorizační poskytovatel.
Sestavení by mělo skončit hlášením `BUILD SUCCESS`. Pokud Maven nebo Java nejsou nalezeny,
nainstalujte výše uvedené verze a znovu otevřete terminál; pokud sestavení selže,
přečtěte si první chybu Mavenu a nepokračujte příkazem pro spuštění serveru.

## Spuštění místně

V tomto adresáři, kde je nastaveno `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Služba naslouchá na adrese `127.0.0.1:8081`. Transport MCP povoluje pouze hlavičky Host a Origin
z lokální smyčky. Chybějící token nositele vyvolá odpověď 401 s výzvou
`WWW-Authenticate` obsahující odkaz na metadata chráněného prostředku:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

V jiném terminálu PowerShell nastavte stejné místní `OAUTH_CLIENT_SECRET`,
tajemství a poté požádejte o token, aniž byste jej zapisovali do souboru:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autorizační server odmítne chybějící nebo odlišné indikátory prostředku.
Server prostředku přijímá pouze JWT podepsané klíčem tohoto demonstračního příkladu, se
nakonfigurovaným vydavatelem, prostředkem MCP jako cílovou skupinou a požadovaným rozsahem.

`OAuthMcpProtocolTest.java` ukazuje připojení tokenu ke každému požadavku oficiálního
SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Zavolejte `client.discover()`, `client.tools().list()`, potom
`client.tool("hello").arguments(Map.of()).call()`. Pozdrav je
`Hello from MCP OAuth2 Demo!`; výsledek nástroje obsahuje `resultType: "complete"`.
Zdroje a výzvy jsou prázdné.

Se stejným tajemstvím uloženým v paměti `$token`ověřte pozdrav prostřednictvím Inspectoru:
Tento nepovinný krok vyžaduje Node.js **26.14.0** a přístup k síti pro získání
uvedeného balíčku Inspector.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Výslovně určete verzi protokolu a neukládejte token do souborů ani do správy
zdrojového kódu. `--stored-auth-only` zabraňuje neočekávanému interaktivnímu přihlášení; tento
příkaz předává token nositele přímo, místo aby používal OAuth v prohlížeči.
Očekávejte `Hello from MCP OAuth2 Demo!` ve výsledku dokončeného volání nástroje. Pokud se zobrazí
chyba 401, ověřte, že server běží, oba terminály používají stejné tajemství
a že token byl vyžádán pro `http://127.0.0.1:8081/mcp`. Po dokončení zastavte server
stisknutím Ctrl+C.

## Ověřte své znalosti

Proč zde nestačí přístupový token určený pro jiné rozhraní API? Server
porovnává cílovou skupinu tokenu s vlastním prostředkem MCP. Místní příklad
ověřuje tuto hranici; nezajišťuje produkční službu identit.

## Kontejner

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontejner používá Java 25. Publikovaný port hostitele zůstává přístupný pouze z místní smyčky.
Spuštění v kontejneru je oddělené od testů Mavenu. Spusťte jej v terminálu,
ve kterém je stále nastavena proměnná `OAUTH_CLIENT_SECRET` , a zastavte jej stisknutím Ctrl+C.

Po místním nebo nepovinném cvičení s kontejnerem vymažte proměnné a
nastavení prostředí v každém terminálu PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produkční prostředí a interaktivní přihlašování

Pro interaktivní klienty použijte externí autorizační server OAuth 2.1 s
autorizačním kódem a PKCE, ověřováním vydavatele, trvalými klíči, krátkodobými
tokeny vázanými na prostředek a spravovanými přihlašovacími údaji. Grant client credentials v tomto
příkladu neimplementuje přihlašování v prohlížeči, PKCE, CIMD ani DCR.
Dynamická registrace klientů (DCR) registruje klienta u autorizačního
serveru. Tato ukázka nepředává tokeny poskytovatele modelu serveru MCP.
PKCE svazuje autorizační kód s klientem, který o něj požádal; jeho metoda S256
odvozuje výzvu pomocí hashovací funkce SHA-256. CIMD
(Dokumenty metadat ID klienta) popisují klienta prostřednictvím publikovaných metadat.
Lekce [Entra](../mcp-security-entra/README.md) podrobněji vysvětluje interaktivní
postup.

Pokud změníte místní adresu, nakonfigurujte `DEMO_OAUTH_ISSUER` a
`DEMO_OAUTH_RESOURCE` v souladu s požadavkem na token a metadaty a
zkontrolujte seznamy povolených hodnot HTTP. Nevystavujte tento autorizační server běžící v procesu
jako produkční službu. Živé prostředí Entra ID, externí poskytovatelé, nasazení v Azure
a kontejnerové scénáře vyžadují samostatné ověření závislé na přihlašovacích údajích.

Viz [aktuální požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Co dál

**Předchozí:** [jednoduché ověřování](../../03-GettingStarted/11-simple-auth/README.md) ·
**Další:** [Microsoft Entra ID a autorizace MCP](../mcp-security-entra/README.md).
Návrh nasazení [v Azure](./apimoauth.md) je nepovinné pokročilé opakování.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->