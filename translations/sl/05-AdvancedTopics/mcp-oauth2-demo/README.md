# Pozdrav MCP-ja, zaščiten z OAuth

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
in MCP Java SDK 2.2.0. Različico Spring Boot poiščite v [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**3. stopnja · Srednje zahtevno · Predvideno trajanje 60–120 minut**, brez časa za nastavitev,
prenose in zagotavljanje virov v oblaku. Najprej dokončajte [varnostni modul 02](../../02-Security/README.md)
in [preprosto preverjanje pristnosti](../../03-GettingStarted/11-simple-auth/README.md).

OAuth odjemalcu omogoča pridobitev žetona za dostop do zaščitenega vira. V tem primeru je
vir končna točka MCP, ciljna skupina žetona pa določa to
končno točko. Ta primer uporablja odobritev s poverilnicami odjemalca za program, ki deluje
v svojem imenu; ne prikazuje prijave uporabnika.
Žeton za dostop je spletni žeton JSON (JWT): podpisan nabor zahtevkov, vključno z
izdajateljem, predvideno ciljno skupino in dovoljenji. Obseg poimenuje dovoljenje,
ki ga zahteva odjemalec.

» **Izdajatelj** « je avtorizacijski strežnik, ki izda žeton. »
**Žeton prinašalca** « odjemalec predstavi za dostop do predvidenega vira,
zato ga hranite kot skrivnost. Metapodatki o zaščitenem viru odjemalcu povedo, kateri
vir je zaščiten in kje najde njegov avtorizacijski strežnik.

> [!WARNING]
> To je učni primer za lokalno komunikacijo med stroji, ne pa ponudnik identitete za
> produkcijsko okolje. Odjemalci in žetoni so shranjeni v pomnilniku, podpisni ključi pa se
> spremenijo ob zagonu. Nikoli ne uvedite skupne skrivnosti odjemalca ali skrivnosti iz izvorne kode.

## Kaj se boste naučili

- Izdati žeton za dostop z odobritvijo OAuth za poverilnice odjemalca.
- Odkriti metapodatke o zaščitenem viru z uporabo RFC 9728.
- Zahtevati žeton za vir MCP z uporabo `resource` parametra.
- Preveriti izdajatelja JWT, ciljno skupino in `mcp.access` obseg pri zahtevah MCP.
- Poklicati pravo orodje MCP z uradnim SDK-jem in preverjanjem pristnosti z žetonom prinašalca.

Orodje MCP `hello` je na voljo na naslovu `/mcp`. Seje ali zagonskega
rokovanja ni. SDK za vsako zahtevo doda metapodatke in glave HTTP.

## Nastavitev

Odprite PowerShell v `05-AdvancedTopics\mcp-oauth2-demo`. Nastavite
`OAUTH_CLIENT_SECRET` na enolično lokalno vrednost in je ne shranjujte v izvorni
datoteki ali zgodovini lupine. Vrednost vnesite ob pozivu:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` izpiše nastavitve;
Spring Boot samodejno ne naloži `.env` datotek.

```powershell
mvn clean verify
```

Testi uporabijo začasno lokalno skrivnost, zaženejo strežnik na naključnih lokalnih vratih, pridobijo
žeton in z uradnim SDK-jem odkrijejo ter pokličejo orodje za pozdrav.
Poverilnice Azure ali zunanji avtorizacijski ponudnik niso uporabljeni.
Gradnja se mora končati z `BUILD SUCCESS`. Če Maven ali Java nista najdena,
namestite zgoraj navedene različice in znova odprite terminal; če gradnja ne uspe,
preberite prvo Mavenovo napako, preden nadaljujete z ukazom za strežnik.

## Zaženi lokalno

V tem imeniku, ko je `OAUTH_CLIENT_SECRET` nastavljeno:

```powershell
mvn spring-boot:run
```

Storitev posluša na `127.0.0.1:8081`. Prenos MCP dovoljuje samo glave
Host in Origin z naslovi loopback. Če žeton prinašalca manjka, strežnik vrne 401 z
`WWW-Authenticate` izzivom, ki vodi do metapodatkov o zaščitenem viru:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

V drugem terminalu PowerShell nastavite isto lokalno `OAUTH_CLIENT_SECRET`,
in nato zahtevajte žeton, ne da bi ga zapisali v datoteko:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Avtorizacijski strežnik zavrne manjkajoče ali drugačne označevalnike vira.
Strežnik virov sprejema samo JWT-je, podpisane s ključem tega predstavitvenega primera, z
nastavljenim izdajateljem, virom MCP kot ciljno skupino in zahtevanim obsegom.

`OAuthMcpProtocolTest.java` prikazuje dodajanje žetona vsaki zahtevi uradnega
SDK-ja:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Pokličite `client.discover()`, `client.tools().list()`, nato
`client.tool("hello").arguments(Map.of()).call()`. Pozdrav je
`Hello from MCP OAuth2 Demo!`; rezultat orodja ima `resultType: "complete"`.
Viri in pozivi so prazni.

Z istim žetonom v pomnilniku `$token`preverite pozdrav prek Inspectorja:
Ta neobvezni korak zahteva Node.js **26.14.0** in omrežni dostop za pridobitev
navedenega paketa Inspector.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Izrecno navedite različico protokola in žetona ne shranjujte v datoteke ali izvorno
kodo. `--stored-auth-only` prepreči nepričakovano interaktivno prijavo; ta
ukaz žeton prinašalca posreduje neposredno, ne da bi uporabil OAuth v brskalniku.
Pričakujte `Hello from MCP OAuth2 Demo!` v dokončanem rezultatu orodja. Če prejmete
401, preverite, ali strežnik deluje, ali oba terminala uporabljata isto skrivnost
in ali je bil žeton zahtevan za `http://127.0.0.1:8081/mcp`. Ko končate, ustavite strežnik
s Ctrl+C.

## Preverite svoje razumevanje

Zakaj žeton za dostop do drugega API-ja tukaj ne zadostuje? Strežnik
ciljno skupino žetona preveri glede na svoj vir MCP. Lokalni primer
preverja to mejo; ne vzpostavlja pa storitve za produkcijsko identiteto.

## Vsebnik

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Vsebnik uporablja Java 25. Objavljena vrata gostitelja ostanejo dostopna samo prek naslova loopback.
Izvajanje v vsebniku je ločeno od Mavenovih testov. Zaženite ga v terminalu,
v katerem je `OAUTH_CLIENT_SECRET` še vedno nastavljeno, in ga ustavite s Ctrl+C.

Po lokalni ali neobvezni vaji z vsebnikom počistite spremenljivke in
nastavitev okolja v vsakem terminalu PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produkcijsko okolje in interaktivna prijava

Za interaktivne odjemalce uporabite zunanji avtorizacijski strežnik OAuth 2.1, z
avtorizacijsko kodo in PKCE, preverjanjem izdajatelja, trajno shranjenimi ključi, kratkoživimi
žetoni, vezanimi na vir, in upravljanimi poverilnicami. Odobritev s poverilnicami odjemalca v tem primeru
ne podpira prijave v brskalniku, PKCE, CIMD ali DCR.
Dinamična registracija odjemalca (DCR) registrira odjemalca pri avtorizacijskem
strežniku. Ta predstavitveni primer žetonov ponudnika modela ne posreduje strežniku MCP.
PKCE poveže avtorizacijsko kodo z odjemalcem, ki jo je zahteval; njegova metoda S256
ustvari izziv z uporabo zgoščevalne funkcije SHA-256. CIMD
(Dokumenti metapodatkov ID-ja odjemalca) opisujejo odjemalca prek objavljenih metapodatkov.
Lekcija o [Entri](../mcp-security-entra/README.md) podrobneje pojasnjuje interaktivni
potek.

Če spremenite lokalni naslov, ustrezno nastavite `DEMO_OAUTH_ISSUER` in
`DEMO_OAUTH_RESOURCE` v skladu z zahtevo za žeton in metapodatki ter
preglejte sezname dovoljenih HTTP-vrednosti. Tega avtorizacijskega strežnika, ki deluje znotraj procesa, ne izpostavljajte
kot produkcijske storitve. Preverjanje z dejanskim Entra ID-jem, zunanjim ponudnikom, uvedbo v Azure
in vsebnikom je ločeno ter odvisno od poverilnic.

Oglejte si [trenutne zahteve za avtorizacijo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Kaj sledi

**Nazaj:** [preprosto preverjanje pristnosti](../../03-GettingStarted/11-simple-auth/README.md) ·
**Naprej:** [Microsoft Entra ID in avtorizacija MCP](../mcp-security-entra/README.md).
Zasnova [uvedbe v Azure](./apimoauth.md) je neobvezen naprednejši ponovni ogled.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->