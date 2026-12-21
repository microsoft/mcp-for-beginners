# OAuth apsaugotas MCP pasisveikinimo įrankis

Šioje pamokoje naudojamos [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
ir MCP Java SDK 2.2.0. Spring Boot versiją rasite faile [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**3 etapas · Vidutinis lygis · Numatyta trukmė – 60–120 minučių**, neįskaitant parengimo,
atsisiuntimų ir debesijos išteklių parengimo. Pirmiausia užbaikite [02 modulio saugą](../../02-Security/README.md)
ir [paprastą autentifikavimą](../../03-GettingStarted/11-simple-auth/README.md).

OAuth suteikia klientui galimybę gauti prieigos raktą, skirtą apsaugotam ištekliui pasiekti. Šiuo atveju
išteklius yra MCP galinis taškas, o rakto auditorija nurodo šį
galinį tašką. Šiame pavyzdyje naudojama kliento kredencialų suteikimo procedūra, skirta programai, veikiančiai
savo vardu; čia neparodoma, kaip prisijungia naudotojas.
Prieigos raktas yra JSON žiniatinklio prieigos raktas (JWT): pasirašytas teiginių rinkinys, kuriame nurodytas
išdavėjas, numatyta auditorija ir teisės. Aprėptis nurodo kliento prašomą
teisę.

Prieigos rakto **išdavėjas** yra autorizavimo serveris, išduodantis prieigos raktą. Klientas pateikia
**turėtojo prieigos raktą** norėdamas pasiekti jam skirtą išteklių,
todėl saugokite jį paslaptyje. Apsaugoto ištekliaus metaduomenys nurodo klientui, kuris
išteklius yra apsaugotas ir kur rasti jo autorizavimo serverį.

> [!WARNING]
> Tai mokomasis vietinis mašinų tarpusavio sąveikos pavyzdys, o ne gamybinis tapatybės
> teikėjas. Klientai ir prieigos raktai saugomi atmintyje, o pasirašymo raktai keičiami
> paleidžiant programą. Niekada neįdiekite bendrinamo kliento slapto rakto ar tokio, kuris laikomas šaltinio kode.

## Ko išmoksite

- Išduoti prieigos raktą naudojant OAuth kliento kredencialų suteikimo procedūrą.
- Pagal RFC 9728 aptikti apsaugoto ištekliaus metaduomenis.
- Paprašyti MCP ištekliui skirto prieigos rakto pagal RFC 8707 `resource` parametrą.
- MCP užklausose patikrinti JWT išdavėją, auditoriją ir `mcp.access` aprėptį.
- Iškviesti tikrą MCP įrankį naudojant oficialų SDK ir turėtojo autentifikavimą.

MCP įrankį `hello` rasite adresu `/mcp`. Nėra nei seanso, nei paleisties
sujungimo procedūros. SDK kiekvienai užklausai prideda metaduomenis ir HTTP antraštes.

## Parengimas

Atidarykite PowerShell aplinką kataloge `05-AdvancedTopics\mcp-oauth2-demo`. Nustatykite
`OAUTH_CLIENT_SECRET` unikalią vietinę reikšmę ir neįrašykite jos į šaltinio failus
arba komandų eilutės istoriją. Įveskite reikšmę, kai būsite paraginti:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` parodo nustatymus;
Spring Boot automatiškai neįkelia `.env` failų.

```powershell
mvn clean verify
```

Testuose pateikiamas trumpalaikis vietinis slaptas raktas, paleidžiamas serveris atsitiktiniame vietiniame prievade, gaunamas
prieigos raktas, o pasisveikinimo įrankiui aptikti ir iškviesti naudojamas oficialus SDK.
Nenaudojami nei Azure kredencialai, nei išorinis autorizavimo teikėjas.
Kompiliavimas turėtų baigtis pranešimu `BUILD SUCCESS`. Jei Maven arba Java nerandama,
įdiekite pirmiau nurodytas versijas ir iš naujo atidarykite terminalą; jei kompiliavimas nepavyksta,
prieš vykdydami serverio komandą perskaitykite pirmąją Maven klaidą.

## Paleidimas vietoje

Šiame kataloge, kai nustatytas `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Paslauga susiejama su adresu `127.0.0.1:8081`. MCP transportas leidžia naudoti tik ciklinio grįžtamojo ryšio
pagrindinio kompiuterio ir kilmės antraštes. Jei nėra turėtojo prieigos rakto, grąžinamas 401 atsakymas su
`WWW-Authenticate` iššūkiu, kuriame pateikiama nuoroda į apsaugoto ištekliaus metaduomenis:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Kitame PowerShell terminale nustatykite tą pačią vietinę `OAUTH_CLIENT_SECRET`,
reikšmę, tada paprašykite prieigos rakto neįrašydami jo į failą:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Autorizavimo serveris atmeta trūkstamus arba kitokius ištekliaus indikatorius.
Išteklių serveris priima tik šios demonstracinės programos raktu pasirašytus JWT, kurių
išdavėjas yra sukonfigūruotas, auditorija – MCP išteklius, o aprėptis – privaloma.

`OAuthMcpProtocolTest.java` parodo, kaip prie kiekvienos oficialaus SDK užklausos pridėti prieigos raktą:
SDK užklausos:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Iškvieskite `client.discover()`, `client.tools().list()`, tada
`client.tool("hello").arguments(Map.of()).call()`. Pasisveikinimo rezultatas yra
`Hello from MCP OAuth2 Demo!`; įrankio rezultatas turi `resultType: "complete"`.
Ištekliai ir raginimai yra tušti.

Naudodami tą pačią atmintyje saugomą `$token`reikšmę, per Inspector patikrinkite pasisveikinimo įrankį:
Šiam pasirenkamam veiksmui reikia Node.js **26.14.0** ir tinklo prieigos, kad būtų galima gauti
nurodytą Inspector paketą.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Aiškiai nurodykite protokolo versiją ir nelaikykite prieigos rakto failuose ar šaltinio
kodo valdymo sistemoje. `--stored-auth-only` padeda išvengti netikėto interaktyvaus prisijungimo; ši
komanda tiesiogiai pateikia turėtojo prieigos raktą, o ne naudoja naršyklės OAuth.
Tikėkitės `Hello from MCP OAuth2 Demo!` užbaigtame įrankio rezultate. Jei gaunate
401 klaidą, patikrinkite, ar serveris veikia, ar abiejuose terminaluose naudojamas tas pats slaptas raktas
ir ar prieigos rakto buvo paprašyta ištekliui `http://127.0.0.1:8081/mcp`. Baigę sustabdykite serverį
paspausdami Ctrl+C.

## Pasitikrinkite, ką išmokote

Kodėl čia nepakanka prieigos rakto, skirto kitai API? Serveris
patikrina, ar rakto auditorija sutampa su jo MCP ištekliumi. Vietiniame pavyzdyje
patikrinama ši riba, tačiau nesukuriama gamybinė tapatybės paslauga.

## Konteineris

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Konteineryje naudojama Java 25. Paskelbtas pagrindinio kompiuterio prievadas pasiekiamas tik per ciklinio grįžtamojo ryšio sąsają.
Konteinerio paleidimas atskirtas nuo Maven testų. Vykdykite jį terminale,
kuriame vis dar nustatyta `OAUTH_CLIENT_SECRET` , ir sustabdykite paspausdami Ctrl+C.

Atlikę vietinį arba pasirenkamą darbą su konteineriu, išvalykite kintamuosius ir
aplinkos nustatymą kiekviename PowerShell terminale:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Gamybinė aplinka ir interaktyvus prisijungimas

Interaktyviems klientams naudokite išorinį OAuth 2.1 autorizavimo serverį ir
autorizavimo kodo procedūrą su PKCE, išdavėjo tikrinimą, nuolatinius raktus, trumpalaikius
su ištekliumi susietus prieigos raktus ir valdomus kredencialus. Šiame pavyzdyje naudojama kliento
kredencialų suteikimo procedūra nepalaiko prisijungimo per naršyklę, PKCE, CIMD ar DCR.
Dinaminė klientų registracija (DCR) užregistruoja klientą autorizavimo
serveryje. Ši demonstracinė programa neperduoda modelio teikėjo prieigos raktų MCP serveriui.
PKCE susieja autorizavimo kodą su jo paprašiusiu klientu; taikant S256
metodą iššūkis apskaičiuojamas naudojant SHA-256 maišos funkciją. CIMD
(Kliento ID metaduomenų dokumentai) aprašo klientą paskelbtais metaduomenimis.
Pamokoje apie [Entra](../mcp-security-entra/README.md) išsamiau paaiškinama interaktyvi
eigos tvarka.

Jei keičiate vietinį adresą, sukonfigūruokite `DEMO_OAUTH_ISSUER` ir
`DEMO_OAUTH_RESOURCE` taip, kad jie sutaptų su prieigos rakto užklausa ir metaduomenimis, ir
peržiūrėkite HTTP leidžiamų reikšmių sąrašus. Neeksponuokite šio tame pačiame procese veikiančio autorizavimo serverio
kaip gamybinės paslaugos. Tikros Entra ID, išorinių teikėjų, Azure diegimo
ir konteinerių eigos lieka atskirai tikrinamos ir priklauso nuo kredencialų.

Žr. [dabartinius autorizavimo reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Kas toliau

**Ankstesnė pamoka:** [paprastas autentifikavimas](../../03-GettingStarted/11-simple-auth/README.md) ·
**Kita pamoka:** [Microsoft Entra ID ir MCP autorizavimas](../mcp-security-entra/README.md).
Azure diegimo [projektas](./apimoauth.md) yra pasirenkamas pažengusiųjų temos pakartojimas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->