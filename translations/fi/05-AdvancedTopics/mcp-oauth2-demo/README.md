# OAuth-suojattu MCP-tervehdys

Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Java 25 LTS:ää (Temurin 25.0.5.1+2), Maven 3.9.16:ta ja Spring AI 2.1.0:aa,
sekä MCP Java SDK 2.2.0:aa. Spring Bootin version löydät tiedostosta [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Vaihe 3 · Keskitaso · Arvioitu kesto 60–120 minuuttia**, ilman määrityksiin
kuluvaa aikaa, latauksia ja pilvipalvelujen käyttöönottoa. Suorita ensin loppuun [moduulin 02 tietoturvaosuus](../../02-Security/README.md)
ja [yksinkertainen todennus](../../03-GettingStarted/11-simple-auth/README.md).

OAuthin avulla asiakas voi hankkia käyttöoikeustunnuksen suojattua resurssia varten. Tässä
resurssi on MCP-päätepiste, ja tunnuksen yleisö yksilöi kyseisen
päätepisteen. Tässä esimerkissä käytetään asiakastunnistetietojen myöntämistapaa ohjelmalle, joka toimii
omissa nimissään; esimerkissä ei näytetä käyttäjän kirjautumista.
Käyttöoikeustunnus on JSON-verkkotunnus (JWT): allekirjoitettu joukko väitteitä, joihin kuuluvat
myöntäjä, tarkoitettu yleisö ja käyttöoikeudet. Käyttöalue nimeää asiakkaan pyytämän
käyttöoikeuden.

Tunnuksen **myöntäjä** on valtuutuspalvelin, joka myöntää tunnuksen.
**Haltijatunnus** esitetään asiakkaan toimesta sille tarkoitetun resurssin käyttämiseksi,
joten pidä se salassa. Suojatun resurssin metatiedot kertovat asiakkaalle, mikä
resurssi on suojattu ja mistä sen valtuutuspalvelimen löytää.

> [!WARNING]
> Tämä on paikallinen koneiden välinen oppimisesimerkki, ei tuotantokäyttöön tarkoitettu identiteetin
> tarjoaja. Asiakkaat ja tunnukset säilytetään muistissa, ja allekirjoitusavaimet vaihtuvat
> käynnistyksen yhteydessä. Älä koskaan ota käyttöön jaettua tai lähdekoodiin tallennettua asiakassalaisuutta.

## Mitä opit

- Myönnät käyttöoikeustunnuksen OAuthin asiakastunnistetietojen myöntämistavalla.
- Etsit suojatun resurssin metatiedot RFC 9728:n avulla.
- Pyydät MCP-resurssia varten tunnuksen RFC 8707:n `resource` parametrilla.
- Vahvistat JWT:n myöntäjän, yleisön ja `mcp.access` käyttöalueen MCP-pyynnöissä.
- Kutsut oikeaa MCP-työkalua virallisella SDK:lla ja haltijatodennuksella.

Työkalu `hello` MCP-työkalu on käytettävissä osoitteessa `/mcp`. Istuntoa ei ole, eikä käynnistys
kättelyä tarvita. SDK lisää pyyntökohtaiset metatiedot ja HTTP-otsakkeet.

## Määritys

Avaa PowerShell hakemistossa `05-AdvancedTopics\mcp-oauth2-demo`. Määritä
`OAUTH_CLIENT_SECRET` arvoksi yksilöllinen paikallinen arvo ja pidä se poissa lähde
tiedostoista ja komentohistoriasta. Kirjoita arvo kehotteeseen:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` näyttää asetukset;
Spring Boot ei lataa automaattisesti `.env` tiedostoja.

```powershell
mvn clean verify
```

Testit asettavat väliaikaisen paikallisen salaisuuden, käynnistävät palvelimen satunnaiseen paikalliseen porttiin, hankkivat
tunnuksen ja käyttävät virallista SDK:ta tervehdyksen etsintään ja kutsumiseen.
Azure-tunnistetietoja tai ulkoista valtuutuspalvelua ei käytetä.
Koontiversion pitäisi päättyä tulokseen `BUILD SUCCESS`. Jos Mavenia tai Javaa ei löydy,
asenna yllä luetellut versiot ja avaa pääte uudelleen. Jos koonti epäonnistuu,
lue ensimmäinen Maven-virhe ennen palvelinkomennon suorittamista.

## Suorita paikallisesti

Aseta tässä hakemistossa `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Palvelu kuuntelee osoitteessa `127.0.0.1:8081`. MCP-siirtotapa sallii vain loopback-
Host- ja Origin-otsakkeet. Puuttuva haltijatunnus palauttaa 401-vastauksen, jossa on
`WWW-Authenticate` haaste ja linkki suojatun resurssin metatietoihin:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Aseta toisessa PowerShell-päätteessä sama paikallinen `OAUTH_CLIENT_SECRET`,
arvo ja pyydä sitten tunnus kirjoittamatta sitä tiedostoon:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Valtuutuspalvelin hylkää puuttuvat tai erilaiset resurssi-indikaattorit.
Resurssipalvelin hyväksyy vain tämän demon avaimella allekirjoitetut JWT:t, joiden
myöntäjä on määritetty, yleisönä on MCP-resurssi ja käyttöalue vaadittu.

`OAuthMcpProtocolTest.java` Näyttää, miten tunnus liitetään jokaiseen virallisen
SDK:n pyyntöön:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Kutsu `client.discover()`, `client.tools().list()`, sitten
`client.tool("hello").arguments(Map.of()).call()`. Tervehdys on
`Hello from MCP OAuth2 Demo!`; työkalun tuloksessa on `resultType: "complete"`.
Resursseja ja kehotteita ei ole.

Tarkista samalla muistissa olevalla `$token`tunnuksella tervehdys Inspectorilla:
Tämä valinnainen vaihe edellyttää Node.js:ää **26.14.0** ja verkkoyhteyttä määritetyn
Inspector-paketin hankkimista varten.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Määritä protokollakausi nimenomaisesti ja pidä tunnus poissa tiedostoista ja lähdekoodin
versionhallinnasta. `--stored-auth-only` estää odottamattoman vuorovaikutteisen kirjautumisen; tämä
komento välittää haltijatunnuksen suoraan selaimessa käytettävän OAuthin sijaan.
Valmiin työkalutuloksen pitäisi sisältää `Hello from MCP OAuth2 Demo!` . Jos saat
401-vastauksen, tarkista, että palvelin on käynnissä, molemmissa päätteissä käytetään samaa salaisuutta
ja tunnus pyydettiin osoitteelle `http://127.0.0.1:8081/mcp`. Pysäytä palvelin
näppäinyhdistelmällä Ctrl+C, kun olet valmis.

## Tarkista ymmärryksesi

Miksi toiselle API:lle tarkoitettu käyttöoikeustunnus ei riitä tässä? Palvelin
tarkistaa tunnuksen yleisön omaa MCP-resurssiaan vasten. Paikallinen esimerkki
varmistaa tämän rajan; se ei muodosta tuotantokäyttöön tarkoitettua identiteettipalvelua.

## Kontti

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontissa käytetään Java 25:tä. Julkaistu isäntäportti pysyy vain loopback-käytössä.
Kontin suoritus on erillinen Maven-testeistä. Suorita se päätteessä, jossa
arvo `OAUTH_CLIENT_SECRET` on yhä asetettuna, ja pysäytä suoritus näppäinyhdistelmällä Ctrl+C.

Tyhjennä paikallisen tai valinnaisen konttiharjoituksen jälkeen muuttujat ja
ympäristöasetus jokaisessa PowerShell-päätteessä:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Tuotantokäyttö ja vuorovaikutteinen kirjautuminen

Käytä vuorovaikutteisiin asiakkaisiin ulkoista OAuth 2.1 -valtuutuspalvelinta, jossa on
valtuutuskoodi ja PKCE, myöntäjän tarkistukset, pysyvät avaimet, lyhytikäiset
resurssiin sidotut tunnukset ja hallitut tunnistetiedot. Tämän esimerkin asiakas
ei toteuta selaimessa kirjautumista, PKCE:tä, CIMD:tä eikä DCR:ää.
Dynaaminen asiakkaan rekisteröinti (DCR) rekisteröi asiakkaan valtuutus
palvelimeen. Tämä demo ei välitä mallintarjoajan tunnuksia MCP-palvelimelle.
PKCE sitoo valtuutuskoodin sen pyytäneeseen asiakkaaseen; sen S256-
menetelmä muodostaa haasteen SHA-256-hajautusfunktiolla. CIMD
(asiakastunnuksen metatietodokumentit) kuvaavat asiakkaan julkaistujen metatietojen avulla.
Oppitunti [Entra](../mcp-security-entra/README.md) selittää vuorovaikutteisen
kulun tarkemmin.

Jos muutat paikallista osoitetta, määritä `DEMO_OAUTH_ISSUER` ja
`DEMO_OAUTH_RESOURCE` johdonmukaisesti tunnuspyynnön ja metatietojen kanssa sekä
tarkista HTTP-sallintaluettelot. Älä altista tätä prosessinsisäistä valtuutuspalvelinta
tuotantopalveluna. Käytössä oleva Entra ID, ulkoiset palveluntarjoajat, Azure-käyttöönotto
ja konttityönkulut vaativat erillisen tunnistetietoihin perustuvan validoinnin.

Katso [voimassa olevat valtuutusvaatimukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Mitä seuraavaksi

**Edellinen:** [yksinkertainen todennus](../../03-GettingStarted/11-simple-auth/README.md) ·
**Seuraava:** [Microsoft Entra ID ja MCP-valtuutus](../mcp-security-entra/README.md).
Azure-käyttöönoton [suunnitteluun](./apimoauth.md) voi halutessaan palata myöhemmin edistyneempänä aiheena.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->