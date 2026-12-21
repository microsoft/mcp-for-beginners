# CIMD-valtuutuksen esimerkki

Tämä oppitunti perustuu [MCP-spesifikaatioon 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Valinnainen edistynyt harjoitus. Arvioitu kesto:** 60–120 minuuttia, valmisteluja lukuun ottamatta,
latauksia, palveluntarjoajan määrityksiä ja pilvipalvelujen käyttöönottoa. Suorita ensin
[tietoturvaoppitunti](../../README.md), [yksinkertainen todennus](../../../03-GettingStarted/11-simple-auth/README.md),
ja [OAuth-oppitunti](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ensin.
Tämä harjoitus edellyttää yhteensopivaa ulkoista valtuutuspalveluntarjoajaa ja julkista
HTTPS-päätepistettä; paikalliset testit eivät.
Edistyneissä [termeissä](../../README.md#terms-for-the-advanced-references)
määritellään JWT, PKCE ja niihin liittyvät valtuutuskäsitteet.

Tässä TypeScript-esimerkissä verrataan kahta tapaa, joilla OAuth-asiakasohjelma voi hankkia identiteetin
ennen suojatun MCP-palvelimen käyttöä:

- **Asiakkaan tunnistetietojen metatietodokumentit (CIMD)** käyttävät vakaata HTTPS-URL-osoitetta
  `client_id`. Tämä on ensisijainen mekanismi asiakasohjelmille ja valtuutuspalvelimille,
  joilla ei ole aiempaa suhdetta toisiinsa.
- **Dynaaminen asiakkaan rekisteröinti (DCR)** pyytää valtuutuspalvelinta luomaan
  läpinäkymättömän asiakastunnuksen ajonaikaisesti. MCP `2026-07-28` säilyttää DCR:n vain taaksepäin
  yhteensopivuutta varten.

Esimerkissä käytetään vakaata MCP TypeScript SDK v2:ta ja tilatonta
MCP:n `2026-07-28` pyyntömallia. Se on suunniteltu käytettäväksi ulkoisen OAuth 2.1- ja/OpenID
Connect -valtuutuspalvelimen, kuten Auth0:n, kanssa. MCP-palvelin on resurssipalvelin:
se tarkistaa käyttöoikeustunnukset, mutta ei todenna käyttäjiä eikä myönnä
tunnuksia.

**Kohde:** [MCP:n `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-palvelin/asiakasohjelman/ytimen **2.4.0**, Node-sovittimen **2.1.2**, ja Express-
sovittimen **2.0.2**. Palvelin hylkää vanhan liikenteen; testiasiakasohjelmat kiinnittävät käytettävän
versioinnin sen sijaan, että automaattinen vanhan version varatuki otettaisiin käyttöön. Noudata
[valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [tietoturvan parhaita käytäntöjä](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Oppimistavoitteet

Tämän esimerkin suoritettuasi osaat:

- Selittää, miksi CIMD on uusille MCP-asiakasohjelmille suositeltavampi kuin DCR.
- Julkaista kelvollisen CIMD-dokumentin julkiselle natiiville asiakasohjelmalle.
- Määrittää MCP-resurssipalvelimen OAuth-hakua ja JWT-tunnisteiden tarkistusta varten.
- Kokeilla CIMD:tä ja DCR:ää samalla MCP-palvelimella ja valtuutuspalvelimella.
- Valvoa OAuth-käyttöoikeusaluetta MCP-työkalussa.
- Tunnistaa, mitkä vastuut kuuluvat asiakasohjelmalle, resurssipalvelimelle ja
  valtuutuspalvelimelle.

## Arkkitehtuuri

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Valtuutuspalvelin valitsee rekisteröintimekanismin ja tarkistaa sen.
MCP-palvelin näkee vain tuloksena saadun vahvistetun `client_id` väitteen. HTTPS-URL
jossa on polku, vastaa CIMD-tunnisteen muotoa; se ei todista, että palveluntarjoaja
tarkisti metatietodokumentin. Läpinäkymätön tunnus ei yksin todista DCR:n käyttöä, sillä myös
ennalta rekisteröity asiakasohjelma voi käyttää läpinäkymätöntä tunnusta; valinnainen
`DCR_CLIENT_ID_PREFIX` asetus antaa palveluntarjoajakohtaisen esimerkkivihjeen.

## Rekisteröinnin ensisijaisuusjärjestys

Kaikkia mekanismeja tukevien MCP-asiakasohjelmien tulisi käyttää seuraavaa järjestystä:

1. Käytä ennalta rekisteröityjä asiakastietoja, jos ne ovat jo saatavilla.
2. Käytä CIMD:tä, kun valtuutuspalvelin ilmoittaa tukevansa sitä
   `client_id_metadata_document_supported: true`.
3. Käytä DCR:ää vararatkaisuna vain, jos palvelin ilmoittaa tukevansa sitä
   `registration_endpoint`.
4. Pyydä käyttäjältä ennalta rekisteröidyt asiakastiedot, jos mitään edellä mainituista ei ole
   saatavilla.

## Projektin rakenne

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

## Edellytykset

- Node.js **26.14.0 LTS** tai uudempi. Skripteissä käytetään `--env-file` ja `--import`.
- OAuth 2.1- ja/OpenID Connect -valtuutuspalvelinta, joka tukee seuraavia:
  - Valtuutuskoodivirta S256 PKCE:llä.
  - OAuth Protected Resource Metadata ja Resource Indicators.
  - JWT-käyttöoikeustunnukset ja JWKS-päätepiste.
  - CIMD sekä DCR, jos haluat verrata vanhaa vararatkaisua.
- MCP Inspector **2.18.0** tai muu nimenomaisesti nykyaikainen MCP- `2026-07-28` asiakasohjelma.
- Julkinen HTTPS-URL CIMD-dokumentille. Kehitystunneli sopii
  harjoitukseen; käytä tuotannossa vakaata verkkotunnusta.

## Asennus ja testaus

Siirry näytehakemistoon repositorion juuresta:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Käytä PowerShellissä komentoa `cd 02-Security\samples\cimd-dcr-auth` sen sijaan. Suorita sitten:

```bash
npm ci
npm run build
npm test
```

Testeissä käytetään tilapäisiä paikallisia allekirjoitusavaimia, silmukkaliitännän testimyöntäjää sekä
samaa HTTP-sovellusta ja JWT-tarkistinta kuin `npm start`. Ne eivät tarvitse
valtuutuspalvelutiliä. Onnistunut suoritus päättyy ilman epäonnistuneita testejä.
Testit kattavat seuraavat:

- CIMD-dokumentin muoto ja URL-rajoitukset.
- URL-osoitteiden ja läpinäkymättömien asiakastunnusten asianmukainen luokittelu.
- DCR-pyyntöjen ja -vastausten käsittely.
- Suojaamattomien, silmukkaliitännän ulkopuolisten DCR-päätepisteiden hylkääminen.
- JWT-allekirjoituksen, myöntäjän, kohdeyleisön, vanhenemisajan, asiakastunnuksen ja käyttöoikeusalueen tarkistus.
- Haku ja molemmat työkalut oikean HTTP:n kautta ilman kättely- tai istunto-otsakkeita.
- `resultType`, yksityisen välimuistin vihjeet, vaaditut HTTP-otsakkeet ja `-32022` virheet.
- Host- ja/Origin-tarkistukset, Bearer-jäsennys, tunnuksen hylkääminen ja HTTP- `403` käyttöoikeusalueen korotus.
- S256-valtuutuskoodin vaihto RFC 8707:n `resource` ja myöntäjäkohtaisesti avaintettujen
  tunnistetietojen avulla virallisen SDK-asiakasohjelman kanssa. Testijärjestely jäljittelee käyttäjän suostumusta;
  tämä ei ole vuorovaikutteinen selain- eikä todellisen palveluntarjoajan kirjautumistesti.
- RFC 9207 -tarkistukset ennen koodin vaihtoa, mukaan lukien olemassa oleva `iss` ilman
  ilmoitusta ja puuttuva `iss` tilanteessa, jossa tuki on ilmoitettu.
- Uusi rekisteröinti toisen valtuutuspalvelimen valitsemisen jälkeen.

Testijärjestely ei hae julkista CIMD-URL-osoitetta eikä toteuta tuotantokäyttöön sopivaa
valtuutuspalvelinta. Julkisen HTTPS-dokumentin isännöinti sekä palveluntarjoajasi suostumus-,
CIMD-tarkistus-, päivitystunnuskäytäntö- ja hallintapaneeliasetukset on edelleen
tarkistettava manuaalisesti.

### Inspector-integraatio

Aseta `INSPECTOR_CLI` asennetun tai lähdekoodista kootun Inspectorin
2.18.0 CLI -ohjelman absoluuttiseen polkuun ja suorita sitten:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Tämä käynnistää eristetyt silmukkaliitäntäpalvelut, suorittaa varsinaisen Inspectorin komennolla
`--transport http --protocol-era modern --connect-timeout 15000`, luettelee
työkalut, kutsuu molempia työkaluja vahvistetulla test-JWT:llä ja sammuttaa kaikki palvelut.
Se ei käytä tallennettua OAuth-tilaasi.

## Valtuutuspalvelimen määrittäminen

Tarkat ohjausnimet vaihtelevat palveluntarjoajan mukaan. Määritä seuraavat ominaisuudet:

1. Luo API tai resurssipalvelin, jonka tunniste vastaa täsmälleen MCP:n
   URL-osoitetta, mukaan lukien `/mcp`, esimerkiksi `http://127.0.0.1:3001/mcp`.
2. Käytä RS256-käyttöoikeustunnuksia ja sisällytä niihin `client_id` tai `azp` -väite.
3. Lisää `tool:greet` käyttöoikeus tai käyttöoikeusalue.
4. Ota käyttöön valtuutuskoodivirta S256 PKCE:llä julkisille natiiveille asiakasohjelmille.
5. Ota käyttöön Client ID Metadata Documents.
6. Ota vertailua varten käyttöön Dynamic Client Registration.
7. Varmista, että valtuutuspalvelimen metatiedot ilmoittavat seuraavien tuen:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` kun DCR on käytössä
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` kun vastaukset
     sisältävät RFC 9207:n `iss`

### Auth0-esimerkki

Ota Auth0:ssa käyttöön Client ID Metadata Document Registration, OIDC Dynamic
Application Registration ja Resource Parameter -yhteensopivuus. Luo API,
jonka tunniste on täsmälleen MCP-URL, ja lisää siihen `tool:greet` käyttöoikeus.
Salli testikäyttäjän ja kolmannen osapuolen asiakasohjelmien pyytää kyseistä käyttöoikeutta.

Palveluntarjoajien hallintapaneelit ja ominaisuuksien saatavuus muuttuvat ajan myötä. Tarkista
palveluntarjoajan dokumentaatio ennen näiden asetusten käyttämistä tämän harjoituksen ulkopuolella.

## Esimerkin määrittäminen

Luo `.env` esimerkistä:

```powershell
Copy-Item .env.example .env
```

bash-yhteensopivissa komentotulkeissa:

```bash
cp .env.example .env
```

Aseta seuraavat arvot:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Tärkeitä huomioita:

- `AUTHORIZATION_SERVER_ISSUER` on vastattava täsmälleen `issuer` löydetyissä
  valtuutuspalvelimen metatiedoissa, myös mahdollisen lopussa olevan kauttaviivan osalta.
- `MCP_SERVER_URL` on vastattava käyttöoikeustunnuksen kohdeyleisöä.
- `CLIENT_METADATA_URL` on käytettävä HTTPS:ää, sisällettävä muu kuin juuripolku ja oltava
  julkinen URL-osoite, josta metatietoreittiä tarjotaan. Kyselymerkkijonot ja fragmentit
  hylätään, jotta reitti ja `client_id` pysyvät samoina.
- `OAUTH_REDIRECT_URIS` on pilkuilla eroteltu sallittujen luettelo. Oletusarvo on MCP-
  Inspectorin silmukkaliitännän paluukutsu.
- `DCR_CLIENT_ID_PREFIX` on valinnainen ja palveluntarjoajakohtainen. Jätä se tyhjäksi, jos
  palveluntarjoajallasi ei ole luotettavaa DCR-etuliitettä.

## CIMD-dokumentin julkaiseminen

Käynnistä tunneli, joka välittää sen julkisen HTTPS-alkuperän osoitteeseen `127.0.0.1:3001`.
Aseta `CLIENT_METADATA_URL` arvoksi kyseinen alkuperä sekä `/client-metadata.json`ja suorita sitten:

```bash
npm run build
npm start
```

Tarkista molemmat hakudokumentit:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Terveystarkistuspäätepiste palauttaa `{"status":"ok"}`; metatietopäätepisteet palauttavat
JSON-muodossa. Tarkista, että asiakasohjelman metatiedoissa oleva `client_id` ja suojatun resurssin metatiedoissa oleva resurssitunniste
vastaavat määrittämiäsi URL-osoitteita.

Julkisesta HTTPS-metatieto-URL-osoitteesta `client_id` palautetun arvon on oltava täsmälleen tavutasolla
sama kuin kyseinen URL-osoite. Valtuutuspalvelimen on tarkistettava dokumentti ja
sen uudelleenohjaus-URI ennen tunnuksen myöntämistä.

> [!NOTE]
> Esimerkissä asiakasdokumenttia ja MCP-resurssipalvelinta isännöidään samassa prosessissa
> harjoituksen pitämiseksi yksinkertaisena. Tuotannossa MCP-asiakasohjelma omistaa CIMD-
> dokumenttinsa ja isännöi sitä resurssipalvelimesta riippumatta.

## CIMD:n ja DCR:n vertailu

Käynnistä MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Valitse Streamable HTTP ja muodosta yhteys osoitteeseen `http://127.0.0.1:3001/mcp`.
Käytä Inspector 2.18.0:aa **nykyaikaisessa** protokollatilassa; älä valitse automaattista
vanhan version varatukea. Jos rekisterissä ei ole julkaistu versiota 2.18.0, käytä
[virallista julkaisutietolähdettä](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
sen sijaan, että käyttäisit vanhempaa Inspectoria.

### CIMD (Ensisijainen)

1. Syötä julkinen `CLIENT_METADATA_URL` OAuth-asiakastunnukseksi.
2. Pyydä `tool:greet` sekä palveluntarjoajasi mahdollisesti edellyttämät identiteetin käyttöoikeusalueet.
3. Suorita kirjautuminen ja anna suostumus.
4. Kutsu `registration-info`. Se ilmoittaa `mechanism: "cimd"`.
5. Kutsu `greet` arvolla `{"name":"Ada"}`. Kun käytössä on `tool:greet`, sen tekstimuotoinen tulos on
   `Hello, Ada.` Ilman tätä käyttöoikeusaluetta palvelin haastaa pyynnön sen sijaan.

### DCR (Yhteensopivuuden vararatkaisu)

1. Tyhjennä Inspectorin tallennettu OAuth-tila.
2. Jätä OAuth-asiakastunnus tyhjäksi, jotta Inspector voi käyttää ilmoitettua
   `registration_endpoint`.
3. Suorita kirjautuminen ja anna suostumus.
4. Kutsu `registration-info`.
5. Jos `DCR_CLIENT_ID_PREFIX` vastaa palveluntarjoajan luomia tunnuksia, työkalu
   ilmoittaa `mechanism: "dcr"`; muuten se ilmoittaa oikein
   `opaque-client-id`.

Voit myös havainnollistaa rekisteröintipyyntöä suoraan:

```bash
npm run build
npm run register:dcr
```

Apuohjelma tulostaa palautetun asiakastunnuksen, mutta ei koskaan asiakassalaisuutta.
Käsittele mahdollisia palautettuja salaisuuksia arkaluonteisina ja tallenna ne asianmukaiseen salaisuuksien säilöön.

## Vianmääritys

- **Ympäristömuuttuja puuttuu:** Tarkista `.env` arvo suhteessa arvoon `.env.example` ja
  käynnistä palvelin uudelleen. Älä jaa tunnuksia tai salaisuuksia apua pyytäessäsi.
- **Myöntäjä tai kohdeyleisö ei täsmää:** Vertaa määritettyä myöntäjää täsmälleen
  palveluntarjoajan metatietoihin, myös lopussa olevan kauttaviivan osalta. Tunnuksen kohdeyleisön
  on vastattava arvoa `MCP_SERVER_URL`, myös `/mcp`.
- **Riittämätön käyttöoikeusalue:** Pyydä palveluntarjoajalta `tool:greet` ja hanki
  uusi tunnus ennen kutsua `greet`.
- **CIMD:tä ei haeta:** Varmista, että julkinen HTTPS-metatieto-URL-osoite on
  palveluntarjoajan saavutettavissa ja täsmää täsmälleen sen palauttamaan `client_id`.
  Palveluntarjoajien tuki ja suostumusasetukset vaihtelevat.
- **Inspector-pakettia ei ole saatavilla:** Käytä yllä linkitettyä virallista lähdejulkaisua
  ; paikallinen testisarja ei edellytä Inspectoria.

Pysäytä palvelin näppäinyhdistelmällä Ctrl+C ja pysäytä kehitystunneli, kun olet valmis.

## Työkalut

| Työkalu | Vaadittu käyttöoikeusalue | Tarkoitus |
| --- | --- | --- |
| `registration-info` | Vahvistettu asiakas | Ilmoita asiakastunnuksen tyyppi |
| `greet` | `tool:greet` | Havainnollista työkalukohtaista valtuutusta |

## Tietoturvahuomioita

- Tarkista JWT-allekirjoitukset valtuutuspalvelimen JWKS-päätepisteen kautta.
- Edellytä täsmällistä myöntäjän ja kohdeyleisön vastaavuutta.
- Edellytä vanhenemis- ja asiakastunnusväitteitä.
- Älä koskaan hyväksy tunnusta, joka on myönnetty toiselle resurssille.
- Älä koskaan välitä MCP-tunnusta edelleen alavirran API:lle.
- Sido DCR-tunnistetiedot niiden luoneeseen myöntäjään.
- Avaimenna tunnukset ja rekisteröinnit myöntäjän mukaan; rekisteröidy uudelleen vaihtaessasi
  valtuutuspalvelinta. Vertaa ennen koodin vaihtamista mahdollisen olemassa olevan
  `iss` arvoa täsmälleen ennen uudelleenohjausta tallennettuun myöntäjään, vaikka sitä ei olisi
  ilmoitettu. Hylkää puuttuva `iss` jos metatiedoissa ilmoitetaan tuesta.
- Tarkista CIMD-uudelleenohjaus-URI:t täsmällisellä vastaavuudella.
- Sovella SSRF-suojauksia, kun valtuutuspalvelin hakee CIMD-URL-osoitteita.
- Valvo OAuthin/CIMD-hakujen ratkaistujen osoitteiden ja uudelleenohjausten käytäntöä sekä rajoitettuja
  vastauskokoja/aikakatkaisuja ja rajoitettua verkon ulospäin suuntautuvaa liikennettä. Tämä paikallinen laboratorio tarkistaa
  määritettyjen päätepisteiden skeemat ja myöntäjän identiteetin, ei yleiskäyttöistä SSRF-
  käytäntöä mielivaltaisille julkisille metatiedoille.
- Käytä HTTPS:ää valtuutus- ja metatietopäätepisteissä loopback-osoitteiden ulkopuolella
  kehitysympäristössä.
- Älä päättele DCR:ää läpinäkymättömästä asiakastunnuksesta, ellei palveluntarjoaja dokumentoi
  luotettavaa tunnistekäytäntöä.

## Nykyinen protokollan toiminta

Jokainen pyyntö sisältää varatun protokollaversion, asiakastiedot ja ominaisuudet
kentässä `_meta`. HTTP vaatii lisäksi `MCP-Protocol-Version`, `Mcp-Method`,
ja `Mcp-Name` arvoille `tools/call`. SDK täyttää ja tarkistaa nämä kentät.
Käytä `server/discover`, älä `initialize`; GET- ja DELETE-pyynnöt palauttavat `405`.
Palvelin tarkistaa `Host` sekä mahdollisen `Origin`, vahvistaa jokaisen JWT:n ja
haastaa `greet` arvolla `403 insufficient_scope` ennen kutsua tarvittaessa.
`registration-info` toimii edelleen myös vahvistetun tunnuksen kanssa, josta puuttuu `tool:greet`.

SDK tuottaa `resultType: "complete"` ja asettaa välimuistiin tallennettavien löydettävyyden/luettelon
tulosten oletusarvoksi `ttlMs: 0`, `cacheScope: "private"`. Tämä esimerkki ilmoittaa vain työkalut; resursseja, kehotteita, tilauksia tai MRTR-vuorovaikutuksia ei ole toteutettu.
Tämä esimerkki ilmoittaa vain työkalut: resursseja, kehotteita, tilauksia tai MRTR-vuorovaikutuksia ei ole toteutettu.
MRTR:n tilakahvoihin, tiedostojärjestelmän eristämiseen ja pyyntökohtaiseen lokitukseen liittyvät
ohjeet ovat [moduulin tarkistuslistassa](../../README.md#secure-the-current-request-model).

### Vanhentuneita huomioita

[Roots, Sampling, Logging ja DCR ovat vanhentuneita, mutta niitä ei ole poistettu](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Valinnainen DCR-aputoiminto vertailee rekisteröintimekanismeja; se ei ota käyttöön
vanhan MCP-protokollan palvelemista. Suosi uusille asiakkaille CIMD:tä tai ennakkorekisteröintiä.

## Viitteet

- [MCP-valtuutusmäärittely](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-asiakasrekisteröinti](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP:n tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2:n valtuutusopas](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuthin dynaaminen asiakasrekisteröinti (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document -luonnos](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Kiitokset

Rinnakkain etenevä opetustapa sai innoituksensa projektista
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Tämä
esimerkki on alkuperäinen ja palveluntarjoajaneutraali toteutus, joka on laadittu
tätä opetussuunnitelmaa varten virallisella MCP TypeScript SDK v2:lla.

## Mitä opit

Paikallinen palvelin tarkistaa tunnukset jokaisessa pyynnössä ja edellyttää `tool:greet`
arvoa `greet`varten. CIMD ja DCR ovat tapoja tunnistaa asiakas tai rekisteröidä se; kumpikaan
ei korvaa resurssipalvelimen tekemää tunnuksen tarkistusta tai valtuutusta.

## Jatka matkaasi

**Edellinen:** [Tietoturvaoppitunti](../../README.md) ja
[OAuth-oppitunti](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Seuraava:** [Microsoft Entra -tietoturva](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->