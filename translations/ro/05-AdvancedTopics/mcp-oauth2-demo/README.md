# Salut MCP protejat prin OAuth

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
și MCP Java SDK 2.2.0. Găsiți versiunea Spring Boot în [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Etapa 3 · Intermediar · Durată estimată: 60–120 de minute**, fără a include configurarea,
descărcările și furnizarea resurselor cloud. Parcurgeți mai întâi [Modulul 02 despre securitate](../../02-Security/README.md)
și [autentificarea simplă](../../03-GettingStarted/11-simple-auth/README.md).

OAuth permite unui client să obțină un token de acces pentru o resursă protejată. Aici,
resursa este punctul final MCP, iar publicul tokenului identifică acel
punct final. Acest exemplu folosește un flux de acreditări de client pentru un program care acționează
în nume propriu; nu demonstrează autentificarea unui utilizator.
Tokenul de acces este un JSON Web Token (JWT): un set semnat de revendicări, care include
emitentul, publicul vizat și permisiunile. Un domeniu de aplicare denumește o permisiune
solicitată de client.

Un **emitent** este serverul de autorizare care emite tokenul. Un
**token purtător** este prezentat de un client pentru a accesa resursa vizată,
așadar păstrați-l secret. Metadatele resursei protejate îi indică clientului ce
resursă este protejată și unde își găsește serverul de autorizare.

> [!WARNING]
> Acesta este un exemplu didactic local, pentru comunicare între mașini, nu un furnizor de identitate
> pentru producție. Clienții și tokenurile sunt stocate în memorie, iar cheile de semnare se schimbă
> la pornire. Nu implementați niciodată un secret de client partajat sau păstrat în controlul versiunilor.

## Ce veți învăța

- Să emiteți un token de acces folosind fluxul OAuth de acreditări de client.
- Să descoperiți metadatele resursei protejate folosind RFC 9728.
- Să solicitați un token pentru resursa MCP folosind parametrul din RFC 8707 `resource` .
- Să validați emitentul, publicul și `mcp.access` domeniul de aplicare al JWT-ului în cererile MCP.
- Să apelați un instrument MCP real folosind SDK-ul oficial și autentificarea cu token purtător.

Instrumentul `hello` MCP este disponibil la `/mcp`. Nu există nicio sesiune sau etapă de
handshake la pornire. SDK-ul furnizează metadate și antete HTTP pentru fiecare cerere.

## Configurare

Deschideți PowerShell în `05-AdvancedTopics\mcp-oauth2-demo`. Setați
`OAUTH_CLIENT_SECRET` la o valoare locală unică, fără a o include în fișierele sursă
sau în istoricul shell-ului. Introduceți valoarea la solicitare:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` afișează setările;
Spring Boot nu încarcă automat fișierele `.env` .

```powershell
mvn clean verify
```

Testele furnizează un secret local efemer, pornesc un port local aleatoriu, obțin
un token și folosesc SDK-ul oficial pentru a descoperi și apela instrumentul de salut.
Nu se folosesc acreditări Azure sau un furnizor extern de autorizare.
Compilarea ar trebui să se încheie cu `BUILD SUCCESS`. Dacă Maven sau Java nu este găsit,
instalați versiunile indicate mai sus și redeschideți terminalul; dacă compilarea eșuează,
citiți prima eroare Maven înainte de a continua cu comanda pentru server.

## Rulare locală

Din acest director, cu `OAUTH_CLIENT_SECRET` setat:

```powershell
mvn spring-boot:run
```

Serviciul ascultă pe `127.0.0.1:8081`. Transportul MCP permite doar antetele Host și Origin
cu adrese de loopback. În lipsa unui token purtător, se returnează 401 cu o
`WWW-Authenticate` provocare care trimite către metadatele resursei protejate:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Într-un alt terminal PowerShell, setați aceeași valoare locală `OAUTH_CLIENT_SECRET`,
apoi solicitați un token fără a-l scrie într-un fișier:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Serverul de autorizare respinge indicatorii de resursă lipsă sau diferiți.
Serverul de resurse acceptă doar JWT-uri semnate cu cheia acestui exemplu, având
emitentul configurat, resursa MCP drept public și domeniul de aplicare obligatoriu.

`OAuthMcpProtocolTest.java` demonstrează atașarea tokenului la fiecare cerere efectuată de SDK-ul oficial:
SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Apelați `client.discover()`, `client.tools().list()`, apoi
`client.tool("hello").arguments(Map.of()).call()`. Salutul este
`Hello from MCP OAuth2 Demo!`; rezultatul instrumentului are `resultType: "complete"`.
Resursele și solicitările sunt goale.

Cu același `$token`din memorie, verificați salutul folosind Inspector:
Acest pas opțional necesită Node.js **26.14.0** și acces la rețea pentru a obține
pachetul Inspector specificat.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Specificați explicit versiunea protocolului și nu salvați tokenul în fișiere sau în
controlul versiunilor. `--stored-auth-only` previne o autentificare interactivă neașteptată; această
comandă furnizează direct tokenul purtător, în loc să folosească OAuth prin browser.
Așteptați-vă la `Hello from MCP OAuth2 Demo!` într-un rezultat complet al apelului instrumentului. Dacă primiți un
401, verificați dacă serverul rulează, dacă ambele terminale folosesc același secret
și dacă tokenul a fost solicitat pentru `http://127.0.0.1:8081/mcp`. Opriți serverul
cu Ctrl+C când ați terminat.

## Verificați ce ați înțeles

De ce nu este suficient aici un token de acces destinat unui alt API? Serverul
verifică publicul tokenului în raport cu propria resursă MCP. Exemplul local
validează această limită; nu stabilește un serviciu de identitate pentru producție.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Containerul folosește Java 25. Portul publicat pe gazdă rămâne disponibil doar prin loopback.
Executarea în container este separată de testele Maven. Rulați-o în terminalul
în care `OAUTH_CLIENT_SECRET` este încă setat și opriți-o cu Ctrl+C.

După exercițiul local sau opțional din container, ștergeți variabilele și
setarea de mediu din fiecare terminal PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Autentificare pentru producție și interactivă

Folosiți un server extern de autorizare OAuth 2.1 pentru clienții interactivi, cu
fluxul codului de autorizare plus PKCE, verificări ale emitentului, chei persistente, tokenuri
cu durată scurtă de viață, legate de resursă, și acreditări gestionate. Fluxul de acreditări
de client din acest exemplu nu implementează autentificarea prin browser, PKCE, CIMD sau DCR.
Înregistrarea dinamică a clienților (DCR) înregistrează un client la un server de
autorizare. Acest exemplu nu transmite tokenurile furnizorului modelului către serverul MCP.
PKCE leagă un cod de autorizare de clientul care l-a solicitat; metoda S256
generează o provocare folosind funcția hash SHA-256. CIMD
(Documentele de metadate pentru ID-ul clientului) descriu un client prin metadate publicate.
Lecția despre [Entra](../mcp-security-entra/README.md) explică fluxul interactiv
în detaliu.

Dacă schimbați adresa locală, configurați `DEMO_OAUTH_ISSUER` și
`DEMO_OAUTH_RESOURCE` consecvent cu solicitarea tokenului și cu metadatele și
revizuiți listele de permisiuni HTTP. Nu expuneți acest server de autorizare în proces
ca serviciu pentru producție. Fluxurile Entra ID live, cu furnizori externi, de implementare Azure
și de container rămân validări separate, dependente de acreditări.

Consultați [cerințele actuale de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Ce urmează

**Anterior:** [autentificarea simplă](../../03-GettingStarted/11-simple-auth/README.md) ·
**Următorul:** [Microsoft Entra ID și autorizarea MCP](../mcp-security-entra/README.md).
Proiectarea [implementării Azure](./apimoauth.md) este o recapitulare avansată opțională.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->