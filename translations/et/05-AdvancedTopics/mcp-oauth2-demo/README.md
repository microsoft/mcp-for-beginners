# OAuthiga kaitstud MCP tervitus

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Java 25 LTS-i (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
ja MCP Java SDK 2.2.0. Spring Booti versiooni leiad failist [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**3. etapp · Kesktase · Hinnanguliselt 60–120 minutit**, v.a seadistamine,
allalaadimised ja pilvekeskkonna ettevalmistamine. Lõpeta esmalt [moodul 02: turvalisus](../../02-Security/README.md)
ning [lihtne autentimine](../../03-GettingStarted/11-simple-auth/README.md).

OAuth võimaldab kliendil hankida kaitstud ressursile pääsutõendi. Siin on
ressursiks MCP lõpp-punkt ja tõendi sihtrühm määrab selle
lõpp-punkti. See näide kasutab kliendi mandaadi voogu programmi jaoks, mis tegutseb
enda nimel; see ei näita kasutaja sisselogimist.
Pääsutõend on JSON Web Token (JWT): allkirjastatud väidete kogum, sealhulgas
selle väljastaja, ettenähtud sihtrühm ja õigused. Ulatus määrab õiguse, mida
klient taotleb.

Selle **väljastaja** on autoriseerimisserver, mis väljastab tõendi.
**kandjatõend** esitab klient sihtressursile juurdepääsuks,
seega hoia seda saladuses. Kaitstud ressursi metaandmed ütlevad kliendile, milline
ressurss on kaitstud ja kust leida selle autoriseerimisserver.

> [!WARNING]
> See on kohalik masinatevahelise suhtluse õppenäide, mitte tootmiskeskkonna identiteedi
> pakkuja. Kliendid ja tõendid salvestatakse mällu ning allkirjastamisvõtmed muutuvad
> käivitamisel. Ära kunagi juuruta jagatud ega lähtekoodihaldusesse lisatud kliendisaladust.

## Mida õpid

- Väljasta pääsutõend OAuthi kliendi mandaadi vooga.
- Avasta kaitstud ressursi metaandmed RFC 9728 abil.
- Taotle MCP ressursile tõend, kasutades RFC 8707 `resource` parameetrit.
- Valideeri JWT väljastaja, sihtrühm ja `mcp.access` ulatus MCP päringutes.
- Kutsu päris MCP tööriista ametliku SDK ja kandjatõendi autentimise abil.

MCP tööriist `hello` on saadaval aadressil `/mcp`. Seanssi ega käivitamise
käepigistust ei toimu. SDK lisab iga päringu metaandmed ja HTTP-päised.

## Seadistamine

Ava PowerShell kaustas `05-AdvancedTopics\mcp-oauth2-demo`. Määra
`OAUTH_CLIENT_SECRET` kordumatuks kohalikuks väärtuseks, ära lisa seda lähtekoodi
failidesse ega shelli ajalukku. Sisesta väärtus viiba küsimisel:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` loetleb sätted;
Spring Boot ei laadi automaatselt `.env` faile.

```powershell
mvn clean verify
```

Testid kasutavad ajutist kohalikku saladust, käivitavad juhusliku kohaliku pordi, hangivad
tõendi ning kasutavad ametlikku SDK-d tervitustööriista leidmiseks ja kutsumiseks.
Azure'i mandaate ega välist autoriseerimisteenuse pakkujat ei kasutata.
Järk peaks lõppema teatega `BUILD SUCCESS`. Kui Maveni või Javat ei leita,
paigalda ülal loetletud versioonid ja ava terminal uuesti; kui järk nurjub,
loe enne serverikäsu käivitamist esimest Maveni veateadet.

## Käivita kohalikult

Sellest kataloogist, kui `OAUTH_CLIENT_SECRET` on määratud:

```powershell
mvn spring-boot:run
```

Teenus kuulab aadressil `127.0.0.1:8081`. MCP transport lubab ainult loopbacki
Host- ja Origin-päiseid. Puuduv kandjatõend annab vastuseks 401 koos
`WWW-Authenticate` väljakutsega, mis viitab kaitstud ressursi metaandmetele:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Teises PowerShelli terminalis määra sama kohalik `OAUTH_CLIENT_SECRET`,
ja seejärel taotle tõendit faili salvestamata:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autoriseerimisserver lükkab tagasi puuduvad või erinevad ressursiindikaatorid.
Ressursiserver aktsepteerib ainult selle demo võtmega allkirjastatud JWT-sid, millel on
konfigureeritud väljastaja, MCP ressurss sihtrühmana ja nõutav ulatus.

`OAuthMcpProtocolTest.java` näitab, kuidas lisada tõend igale ametliku
SDK päringule:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Kutsu `client.discover()`, `client.tools().list()`, seejärel
`client.tool("hello").arguments(Map.of()).call()`. Tervitus on
`Hello from MCP OAuth2 Demo!`; tööriista tulemil on `resultType: "complete"`.
Ressursid ja viibad on tühjad.

Sama mälus oleva `$token`, kontrolli tervitust Inspectori abil:
See valikuline samm nõuab Node.js-i **26.14.0** ja võrguühendust määratud
Inspectori paketi hankimiseks.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Määra protokolli ajastu selgesõnaliselt ning ära salvesta tõendit failidesse ega lähte-
koodi versioonihaldusesse. `--stored-auth-only` hoiab ära ootamatu interaktiivse sisselogimise; see
käsk edastab kandjatõendi otse, mitte brauseri OAuthi abil.
Eeldatavasti kuvatakse `Hello from MCP OAuth2 Demo!` lõpetatud tööriistatulemuses. Kui saad
401, kontrolli, et server töötab, mõlemas terminalis on sama saladus
ja tõend taotleti `http://127.0.0.1:8081/mcp`jaoks. Peata server
lõpetamisel Ctrl+C abil.

## Kontrolli arusaamist

Miks ei piisa siin teise API jaoks mõeldud pääsutõendist? Server
võrdleb tõendi sihtrühma enda MCP ressursiga. Kohalik näide
valideerib selle piiri, kuid ei loo tootmiskeskkonna identiteediteenust.

## Konteiner

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Konteiner kasutab Java 25. Avaldatud hostiport on ligipääsetav ainult loopback-aadressilt.
Konteineri käitamine on Maveni testidest eraldi. Käivita see terminalis,
kus `OAUTH_CLIENT_SECRET` on endiselt määratud, ja peata see Ctrl+C abil.

Pärast kohalikku või valikulist konteineriharjutust tühjenda muutujad ja
keskkonnasäte igas PowerShelli terminalis:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Tootmiskeskkond ja interaktiivne sisselogimine

Kasuta interaktiivsete klientide jaoks välist OAuth 2.1 autoriseerimisserverit, kasutades
autoriseerimiskoodi koos PKCE-ga, väljastaja kontrolli, püsivaid võtmeid, lühiajalisi
ressursiga seotud tõendeid ja hallatud mandaate. Selle näite kliendi
mandaadi voog ei rakenda brauseris sisselogimist, PKCE-d, CIMD-d ega DCR-i.
Dünaamiline kliendi registreerimine (DCR) registreerib kliendi autoriseerimis-
serveris. See demo ei edasta mudelipakkuja tõendeid MCP serverisse.
PKCE seob autoriseerimiskoodi seda taotlenud kliendiga; selle S256
meetod tuletab väljakutse SHA-256 räsifunktsiooni abil. CIMD
(Kliendi ID metaandmete dokumendid) kirjeldavad klienti avaldatud metaandmete kaudu.
Lisateavet annab [Entra õppetükk](../mcp-security-entra/README.md) interaktiivse
voo kohta.

Kohaliku aadressi muutmisel seadista `DEMO_OAUTH_ISSUER` ja
`DEMO_OAUTH_RESOURCE` kooskõlas tõenditaotluse ja metaandmetega ning
vaata üle HTTP lubatud loendid. Ära avalda seda protsessisisest autoriseerimisserverit
tootmisteenusena. Reaalajas Entra ID, välise teenusepakkuja, Azure'i juurutuse
ja konteineri töövood vajavad eraldi mandaadipõhist valideerimist.

Vaata [kehtivaid autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Mis järgmiseks

**Eelmine:** [lihtne autentimine](../../03-GettingStarted/11-simple-auth/README.md) ·
**Järgmine:** [Microsoft Entra ID ja MCP autoriseerimine](../mcp-security-entra/README.md).
Ka [Azure'i juurutuse kavand](./apimoauth.md) on valikuline edasijõudnutele mõeldud kordamisteema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->