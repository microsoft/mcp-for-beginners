# Kuka myönsi tämän tunnisteen, ja kenelle?

> Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jokainen käyttöoikeustunniste vastaa kahteen kysymykseen: kuka sen myönsi ja kenelle se on tarkoitettu. Tässä
harjoituksessa kokeilet rinnakkain kolmea tapaa hankkia tunniste MCP-palvelimelle
paikallisia testifixtureja vasten. Sitten tarkastelet kunkin tunnisteen myöntäjää (`iss`), subjektia
(`sub`)ja kohdeyleisöä (`aud`)sekä näet, miten palvelimet hylkäävät tunnisteet, jotka
vastaavat jompaankumpaan kysymykseen väärin.

Ajattele toimistorakennusta. A **vierailijakortti** on käyttäjän delegointia: vastaanotto
tulostaa sen yhdelle vieraalle, yhteen kerrokseen, kun vieras on kirjautunut sisään. A **toimitusajoneuvon
pysäköintilupa** on asiakkaan tunnistetietojen käyttöä: se päästää ajoneuvon sisään, mutta sen takana ei ole ketään
henkilöä, joten sillä ei voi avata kenenkään toimistoa. A **henkilökortin** myöntää pääkonttori
on Enterprise-Managed Authorization (EMA): pääkonttori takaa
työntekijän henkilöllisyyden, ja paikallinen vastaanotto vaihtaa kirjeen kerroskorttiin. Kukaan
ei käytä pääkonttorin kirjettä oven avaamiseen suoraan.

Harjoitus käsittelee kahta vakaata valtuutuksen laajennusta, yhtä muutosta siihen, miten asiakkaat
etsivät metatietoja, sekä tarkistuksia, jotka estävät tunnisteiden väärinkäytön:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, vakaa)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, vakaa)
- [Valtuutuspalvelimen etsintä](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  polun sisältäville myöntäjille (SEP-2351)
- [Päivitystunnisteet](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  joiden myöntämisestä valtuutuspalvelin voi kieltäytyä (SEP-2207)
- Valtuutusvastauksen myöntäjän tarkistukset
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), sekä asiakastunnistetiedot
  myöntäjäkohtaisesti

> [!IMPORTANT]
> Kaikki tässä esitetty on opetuskäyttöön tarkoitettua. Identiteetintarjoaja, valtuutuspalvelimet ja
> MCP-palvelimet ovat Python-olioita, jotka allekirjoittavat tunnisteet kertakäyttöisillä
> ES256-avaimilla ja kiinteällä kellolla. Pyynnöt eivät poistu prosessista. Älä kopioi
> testifixtureja tuotantoon. Käytä sen sijaan identiteetintarjoajaasi ja MCP SDK:ta.

## Oppimistavoitteet

- Piirrä kolme vuota: käyttäjän delegointi valtuutuskoodilla ja PKCE:llä,
  koneiden välinen viestintä (M2M) asiakkaan tunnistetietojen laajennuksella sekä EMA-
  vaihto, jossa identiteettiväite vaihdetaan käyttöoikeustunnisteeseen.
- Nimeä kunkin vuon jokaisen tunnisteen myöntäjä, subjekti ja kohdeyleisö sekä
  selitä, miksi ID-tunnisteella, ID-JAG:llä ja käyttöoikeustunnisteella on kolme
  eri kohdeyleisöä.
- Vertaa palveluidentiteettiä käyttäjään, joka on delegoitu yrityksen
  identiteetintarjoajan (IdP:n).
- kautta. Tunnista, jos valtuutuspalvelin ei ilmoita laajennuksesta, ja siirry
  ydinvuohon tai epäonnistu hallitusti.
- Muodosta polun sisältävän myöntäjän metatieto-URL-osoitteet MCP:n vaatimassa järjestyksessä.
- Käsittele tilanne, jossa valtuutuspalvelin kieltäytyy myöntämästä päivitystunnistetta,
  pyytämättä laajempia käyttöoikeuksia.
- Erota toisistaan kolme myöntäjän tarkistusta: metatietojen myöntäjä, valtuutusvastauksen
  myöntäjä ja käyttöoikeustunnisteen myöntäjä.
- Tallenna asiakastunnistetiedot valtuutuspalvelimen myöntäjän mukaan ja rekisteröi ne
  suositellussa järjestyksessä.

## Edellytykset

Lue [MCP:n tietoturvaa](../../02-Security/README.md)käsittelevät OAuth-osuudet.
[Entra ID -oppitunti](../mcp-security-entra/README.md) ja
[OAuth 2.0 -esittely](../mcp-oauth2-demo/README.md) esittelevät todellisen vuokraajan ja Spring-
valtuutuspalvelimen. Tämä harjoitus ei tarvitse kumpaakaan.

| Kieli | Suoritusympäristö | Lukittu SDK | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-ratkaisu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Ei mitään; TypeScript `6.0.3` koontia varten | [TypeScript-ratkaisu](solution/typescript/README.md) |
| HTTP | Mikä tahansa Markdown-katselin | Ei mitään | [Litteraatit](#run-the-lab) |

Pilviresursseja, tilejä tai verkkoyhteyttä ei tarvita. TypeScript-
versio toteuttaa ydinsopimuksen samoilla paikallisilla myöntäjillä. Se ei toista
jokaista Python-testiä; katso README.

Varaa aikaa 60–90 minuuttia.

## Tutustu osapuoliin

| Osapuoli | Tunniste | Rooli |
| --- | --- | --- |
| Yrityksen IdP | `https://idp.example.com` | Kirjaa käyttäjät sisään ja myöntää ID-tunnisteita sekä ID-JAG-tunnisteita |
| MCP-valtuutuspalvelin, vuokraaja 1 | `https://auth.example.com/tenant1` | Myöntää käyttöoikeustunnisteita molemmille MCP-palvelimille. Sen myöntäjä sisältää polun. |
| MCP-valtuutuspalvelin, vuokraaja 2 | `https://auth.example.com/tenant2` | Käytössä vain, kun muistiinpanopalvelin siirtyy |
| MCP-palvelin A | `https://mcp.example.com/notes` | Muistiinpanotyökalut: `list_my_notes`, `create_note`, `index_stats` |
| MCP-palvelin B | `https://mcp.example.com/reports` | Raportointityökalu: `nightly_summary` |
| Käyttäjät | `00u-alice` (talous), `00u-bob` (myynti) | Yrityksen käytäntö antaa talousosastolle luku- ja kirjoitusoikeudet ja myynnille vain lukuoikeuden |

Asiakkaat ovat `notes-desktop` (työpöytäsovellus, johon käyttäjä kirjautuu sisään),
`notes-agent` (sekä tekoälyagentti, jonka yrityksen IdP takaa), ja kaksi palvelua
ilman käyttäjää: `notes-indexer` ja `nightly-report-bot`.

## Kolme tapaa hankkia käyttöoikeustunniste

### Käyttäjän delegointi valtuutuskoodilla ja PKCE:llä

Tämä on MCP:n ydinvuo. Alice käyttää työpöytäsovellusta. Sovellus lähettää hänen selaimensa
MCP-valtuutuspalvelimelle ja PKCE-haasteen
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) sekä `resource`
parametrin ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) joka nimeää
MCP-palvelimen. Palautuva käyttöoikeustunniste koskee Alicea ja on tarkoitettu kyseiselle
palvelimelle.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Kun `create_note` palauttaa `403 insufficient_scope`, sovellus suorittaa
[oikeuksien korotusvuon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ja pyytää yhdisteen aiemmin pyytämistään oikeuksista ja haasteessa
nimetyistä oikeuksista (SEP-2350). Katso [litteraatti 01](transcripts/01-user-delegation.md).

### Koneiden välinen viestintä asiakkaan tunnistetietojen laajennuksella

Yöajolla ei ole käyttäjää. Se todistaa oman identiteettinsä allekirjoitetulla asiakas-
väitteellä ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ja käyttää
granttia `client_credentials` . Selainta tai suostumusnäkymää ei ole.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Katso [litteraatti 02](transcripts/02-client-credentials.md). Siinä esitellään myös
`notes-indexer`, toinen palvelu, joka tunnistautuu asiakkaan salaisella avaimella.

### Yrityksen hallinnoima valtuutus

Alice on jo kirjautunut tekoälyagenttiin yrityksensä IdP:n kautta, joten agentilla
on hänen ID-tunnisteensa. Agentti pyytää IdP:tä vaihtamaan ID-tunnisteen
Identity Assertion JWT Authorization Grant (ID-JAG-tunnisteeksi) käyttäen tunnisteen vaihtoa
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Sen jälkeen agentti esittää
ID-JAG-tunnisteen MCP-valtuutuspalvelimelle JWT bearer -grantilla. Alice ei näe
suostumusnäkymää, ja IdP:n käytäntö määrittää, mitä agentti saa tehdä.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Katso [litteraatti 03](transcripts/03-enterprise-managed-authorization.md). Sen
viimeisessä pyynnössä ID-JAG lähetetään suoraan MCP-palvelimelle, joka hylkää sen.

## Tarkastele kunkin tunnisteen myöntäjää ja kohdeyleisöä

### ID-JAG-vaihdon myöntäjät ja kohdeyleisöt

Kolme tunnistetta, kaksi myöntäjää, kolme kohdeyleisöä. Kukin tunniste kelpaa vain
seuraavassa vaiheessa. Nimikkeet ovat testifixturen todellisia claim-arvoja, ja testi
vertaa niitä siirrettävien tunnisteiden arvoihin.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- ID- **tunnisteen**'kohdeyleisö on SSO-asiakas (`notes-agent-sso`). Se todistaa
  Alicen kirjautuneen agenttiin. Se ei kelpaa missään muualla.
- ID- **JAG-tunnisteen**'kohdeyleisö on MCP-valtuutuspalvelimen myöntäjä. EMA-
  määrityksen mukaan tunnisteen vaihdon `audience` "**ON OLTAVA** resurssin valtuutuspalvelimen myöntäjän
  tunniste, ja `resource`sen, jos se on asetettu,
  "**ON OLTAVA** MCP-palvelimen resurssitunniste
  ([EMA:n kohta 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Käyttöoikeus- **tunnisteen**'kohdeyleisö on MCP-palvelin. Valtuutuspalvelimen
  "**ON**" rajoitettava se "MCP-palvelimeen, joka on tunnistettu ID-JAG-tunnisteen `resource` claimin
  perusteella" (EMA:n kohta 5.1).

MCP-palvelin hyväksyy vain `at+jwt` tunnisteita
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) omalta
valtuutuspalvelimeltaan, ja sen on oltava niiden kohdeyleisö. Siksi se ei koskaan hyväksy
ID-JAG-tunnistetta, vaikka Alice on molempien tunnisteiden subjekti.

### Asiakastunnistetietojen sopimuksen myöntäjät ja kohdeyleisöt

M2M-vuossa asiakas luo oman väitteensä, eikä mukana ole lainkaan käyttäjää.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Asiakastunnistetietojen laajennuksen mukaan väitteen `iss` ja `sub` ovat
asiakastunnuksen, ja sen `aud` on oltava valtuutuspalvelimen myöntäjän tunniste "ainoana
arvona", ei tunnistepääte-URL-osoite
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testifixture hylkää tunnistepäätepisteelle osoitetun väitteen ja
hylkää uudelleen käytetyn väitteen.

### Kaikki harjoituksen tunnisteet

| Tunniste | Myöntäjä (`iss`) | Subjekti (`sub`) | Kohdeyleisö (`aud`) | Toimii seuraavan puolesta | Tarkistaja |
| --- | --- | --- | --- | --- | --- |
| Käyttäjän delegoinnin käyttöoikeustunniste | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, seuraavan kautta: `notes-desktop` | MCP-palvelin A |
| Asiakasväite | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Ei kukaan. Se todistaa asiakkaan identiteetin. | MCP-valtuutuspalvelin |
| Asiakastunnistetietojen käyttöoikeustunniste | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Palvelu itse | MCP-palvelin B |
| ID-tunniste | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, kirjautumassa agenttiin | Agentti |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, seuraavan kautta: `notes-agent` | MCP-valtuutuspalvelin |
| EMA-käyttöoikeustunniste | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, seuraavan kautta: `notes-agent` | MCP-palvelin A |

Palvelimelle B tarkoitettu tunniste hylätään palvelimella A, samoin tunniste, jonka kohdeyleisössä ovat molemmat
palvelimet, vuokraajan 2 tunniste sekä tunniste, joka nimeää juurimyöntäjän
`https://auth.example.com`, ja vanhentunut tunniste. Jokainen hylätään
`401 invalid_token`.

## Palveluidentiteetti vai käyttäjän delegointi

Molemmat laajennukset ohittavat selaimen, joten ne on helppo sekoittaa. Ero on siinä,
ketä tunniste koskee. Tässä `notes-indexer` käyttää asiakastunnistetietoja ja
`notes-agent` käyttää EMAa samaan muistiinpanopalvelimeen.

| Kysymys | Asiakastunnistetiedot (palveluidentiteetti) | Yrityksen hallinnoima valtuutus (käyttäjän delegointi) |
| --- | --- | --- |
| Laajennus | `io.modelcontextprotocol/oauth-client-credentials` (Vakaa) | `io.modelcontextprotocol/enterprise-managed-authorization` (Vakaa) |
| Kuka käynnistää sen | Ajastettu työ, jonka aikana käyttäjää ei ole paikalla | Alice tekoälyagentin kautta, johon hän on kirjautunut sisään |
| Kuka takaa kutsujan | Asiakas itse salaisella avaimella tai allekirjoitetulla väitteellä | Yrityksen IdP Alicea koskevalla ID-JAG-tunnisteella |
| Grant MCP-valtuutuspalvelimella | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Uudelleenohjaus selaimeen | Ei mitään | Ei mitään. Agentti ei koskaan käy MCP-valtuutuspalvelimen valtuutuspäätepisteessä. |
| Käyttöoikeus- `sub` | `notes-indexer`, asiakas | `00u-alice`, käyttäjä |
| Käyttöoikeustunniste `client_id` | `notes-indexer` | `notes-agent` |
| Käyttöoikeustunniste `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kuka rajoittaa oikeudet | Valtuutuspalvelimen asiakkaalle sallimat oikeudet (`notes:read`) | IdP:n käytäntö käyttäjän ryhmälle, sitten valtuutuspalvelin |
| `list_my_notes` (toimii käyttäjän puolesta) | 403 `user_delegation_required` | 200, toimii `00u-alice` |
| `index_stats` (palvelutyökalu) | 200, ei käyttäjää: palvelu toimii itsenään | 200, toimii seuraavan puolesta `00u-alice` |
| Päivitystunniste | Ei mitään. Pyydä uusi tunniste samoilla tunnistetiedoilla. | Ei mitään. Hanki uusi ID-JAG IdP:ltä. |

Asiakastunnistetietotunnisteella on `sub` arvo `client_id`. Notes-palvelin
tulkitsee tämän tarkoittavan ”ei käyttäjää” ja kieltäytyy käyttämästä työkaluja jonkun puolesta. Tämä on palvelimen
käytäntö tässä laboratoriossa, ei laajennuksen sääntö. Palvelimesi päättää, mitä
työkaluja palvelu saa kutsua. Älä koskaan anna käyttäjän tunnistetta vastaavan asiakastunnisteen
esiintyä kyseisenä käyttäjänä; tämän laboratorion valtuutuspalvelin kieltäytyy
rekisteröimästä tällaista asiakasta.

Käytäntö toimii samalla tavalla EMA:n kautta. Bob työskentelee myynnissä, joten IdP antaa hänelle
`notes:read` vain. Kun `create_note` pyytää `notes:write`, agentti yrittää
uudelleen, mutta IdP sallii yhä vain lukemisen, joten agentti pysähtyy eikä
`403 insufficient_scope` yritä uudelleen.

## Neuvottele laajennuksesta ja siirry varatoimintoon, jos se puuttuu

Laajennukset ovat valinnaisia: ”Laajennukset ovat valinnaisia eivätkä koskaan oletusarvoisesti aktiivisia”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Kumpikin osapuoli ilmoittaa, mitä se tukee:

- Asiakas sisällyttää laajennuksen jokaisen pyynnön
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`-kenttään. The
  jäljitystiedot osoittavat sen jokaisessa `tools/call`.
- EMA:n tapauksessa asiakas tarkistaa MCP-valtuutuspalvelimen metatiedoista
  `urn:ietf:params:oauth:grant-profile:id-jag` kohdassa
  `authorization_grant_profiles_supported` (EMA:n osio 6), ja IdP:n
  metatiedoista `urn:ietf:params:oauth:token-type:id-jag` kohdassa
  `identity_chaining_requested_token_types_supported`.
- Asiakastunnistetietojen tapauksessa valtuutuspalvelin ilmoittaa `client_credentials`
  kohdassa `grant_types_supported`. MCP-palvelin voi ilmoittaa laajennuksesta myös
  ominaisuuksissaan `server/discover` , mitä laajennus pitää valinnaisena mutta
  suositeltavana.

Kun toinen osapuoli ei tue laajennusta, ”tukevan osapuolen on joko
siirryttävä takaisin ydinyhteyskäytännön mukaiseen toimintaan tai hylättävä pyyntö
asianmukaisella virheellä, jos laajennus on pakollinen”
([Hallittu heikentyminen](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorio testaa molemmat lopputulokset:

| Tilanne | Asiakkaan toiminta | Myönnetty käyttöoikeus |
| --- | --- | --- |
| Valtuutuspalvelin ei ilmoita ID-JAG-profiilista, ja agentilla on varatoiminto | Käyttää ydintason valtuutuskoodivirtaa. Se ei koskaan kutsu IdP:tä. | Sama `notes:read` mitä se olisi pyytänyt |
| Sama, mutta agentti edellyttää EMA:ta | Antaa virheen `ExtensionUnavailable` ennen tunnistepyynnön lähettämistä | Ei mitään |
| Valtuutuspalvelin ei tue `client_credentials` | Antaa virheen `ExtensionUnavailable`. Tunnistetietoja ei lähetetä. | Ei mitään |
| MCP-palvelin ei ilmoita asiakastunnistetietolaajennuksesta | Toimii silti: valtuutuspalvelimen metatiedot ratkaisevat | `reports:read` vain |

Varatoimintoon siirtyminen ei koskaan tarkoita lisäoikeuksien pyytämistä. Varatoimintoa käyttävä asiakas pyytää
MCP-palvelimen nimeämät käyttöoikeusalueet, ei mitään, minkä laajennus olisi ehkä sallinut. Katso
[jäljitys 04](transcripts/04-extension-not-advertised.md).

## Etsi polun sisältävän myöntäjän metatiedot

Vuokralaisen 1 myöntäjällä on polku: `https://auth.example.com/tenant1`. Tämän voi tehdä kahdella
tavalla lisäämällä `/.well-known/` nimen tällaiseen URL-osoitteeseen:

- **Polun väliin lisääminen** sijoittaa tunnetun nimen palvelinnimen ja polun väliin.
- **Polun perään lisääminen** lisää tunnetun nimen polun perään.

Polkukomponentteja sisältävien myöntäjien URL-osoitteiden kohdalla ”asiakkaiden **TÄYTYY** kokeilla päätepisteitä seuraavassa
tärkeysjärjestyksessä”
([Valtuutuspalvelimen etsintä](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0 -valtuutuspalvelimen metatiedot polun väliin lisättynä:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect -etsintä polun väliin lisättynä:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect -etsintä polun perään lisättynä:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Jos myöntäjällä ei ole polkua, kuten IdP:llä, asiakas kokeilee ensin
`/.well-known/oauth-authorization-server` ja sitten
`/.well-known/openid-configuration` juuritasolla.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Testiympäristö voi tarjota vuokralaisen 1 metatiedot missä tahansa näistä kolmesta URL-osoitteesta. Se tarjoaa myös
harhaanjohtavat tiedot palvelinnimen juuressa, jossa myöntäjänä on `https://auth.example.com`
ja käyttöoikeusalueena `notes:admin` . Asiakas pysähtyy ensimmäiseen `200`osumaan eikä koskaan
pyydä juuri-URL-osoitetta. Se hylkää kaikki asiakirjat, joiden `issuer` ei ole täsmälleen
sama kuin haettu myöntäjä. Määrityksen mukaan, jos myöntäjät eroavat,
”asiakas **EI SAA** käyttää metatietoja”. MCP:n Python SDK muodostaa saman
luettelon, ja testi vertaa niitä keskenään. Katso
[jäljitys 05](transcripts/05-pathful-issuer-discovery.md), jossa kaksi ensimmäistä
URL-osoitetta palauttavat `404`.

## Älä luota päivitystunnisteen saamiseen

Säännöt [päivitystunnisteille](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) antavat asiakkaille luvan, eivät lupausta. Asiakas "**VOI** lisätä
`offline_access` arvon `scope` parametriin”, kun valtuutuspalvelin ilmoittaa
sen `scopes_supported`-kentässä, mutta se "**EI SAA** olettaa, että päivitystunnisteita
myönnetään; valtuutuspalvelin päättää asiasta”. MCP-palvelinten "**EI PITÄISI**" ilmoittaa
`offline_access` suojatun resurssin metatiedoissa.

Vuokralainen 1 ilmoittaa `offline_access` ja `refresh_token` myöntötyypin, mutta tässä
tilanteessa se ei myönnä päivitystunnistetta. Se myöntää `notes:read` ja jättää pois
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Asiakas ei yritä uudelleen lisäkäyttöoikeusalueilla eikä lähetä päivityspyyntöä,
johon sillä ei ole tunnistetta. Kun käyttöoikeustunniste vanhenee, se valtuuttaa
uudelleen täsmälleen samoilla käyttöoikeusalueilla kuin ensimmäisellä kerralla. Katso
[jäljitys 06](transcripts/06-refresh-token-declined.md).

Kaksi muuta sääntöä pätee kaikkialla laboratoriossa:

- Päivitys ei koskaan laajenna käyttöoikeusaluetta. Päivityspyyntö, jossa pyydetään enemmän kuin
  alkuperäinen myönnetty käyttöoikeusalue, saa virheen `invalid_scope`
  ([RFC 6749:n osio 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  päivitystunnistetta ei voi siirtää toiselle resurssille, ja kutakin kierrettyä päivitystunnistetta
  voi käyttää vain kerran. Laajempi käyttöoikeusalue edellyttää aina uutta käyttäjän valtuutusta.
- EMA-käyttöoikeustunnisteiden mukana ei tule päivitystunnistetta. Valtuutuspalvelin
  ”EI PITÄISI palauttaa päivitystunnistetta” ID-JAG-tunnisteelle, ja asiakas saa uuden
  ID-JAG-tunnisteen, kun käyttöoikeustunniste vanhenee
  ([ID-JAG:n osio 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Tarkista kolme erillistä myöntäjää

”Myöntäjä” tulee vastaan kolmessa erillisessä tarkistuksessa, joista kukin torjuu eri
hyökkäyksen:

| Tarkistus | Vertaa | Arvoon | Sääntö | Jos arvot eivät täsmää |
| --- | --- | --- | --- | --- |
| Metatietojen myöntäjä | `issuer` metatietoasiakirjassa | myöntäjä, jonka perusteella URL-osoite muodostettiin | [RFC 8414:n osio 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Älä käytä metatietoja |
| Valtuutusvastauksen myöntäjä | `iss` uudelleenohjauksessa takaisin sovellukseen | myöntäjä, jonne käyttäjä ohjattiin | [RFC 9207:n osio 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Älä lunasta koodia äläkä näytä virhettä |
| Käyttöoikeustunnisteen myöntäjä | `iss` tunnisteen claim-kentässä | MCP-palvelimen oma valtuutuspalvelin | [RFC 9068:n osio 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Toinen tarkistus torjuu sekoitushyökkäyksen, jossa haitallinen valtuutuspalvelin
huijaa sovellustasi lähettämään toisen palvelimen koodin itselleen. MCP-asiakkaiden "**TÄYTYY**
soveltaa RFC 9207:n osion 2.4 mukaista vahvistusta ennen kuin ne lähettävät
valtuutuskoodin millekään tunnistepäätepisteelle”. Vertailu tehdään yksinkertaisella merkkijonojen
vertailulla ilman kirjainkoon yhtenäistämistä tai lopun vinoviivan normalisointia
([Valtuutusvastauksen tarkistus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` vastauksessa | Asiakkaan toiminta |
| --- | --- | --- |
| `true` | Mukana | Vertaa tallennettuun myöntäjään |
| `true` | Puuttuu | Hylkää vastaus |
| `false` tai puuttuu | Mukana | Vertaa tallennettuun myöntäjään |
| `false` tai puuttuu | Puuttuu | Jatka |

Laboratorion testit käyvät läpi taulukon jokaisen rivin MCP Python SDK:ta vasten
`validate_authorization_response_iss`, ja varmistavat, että ristiriita pysäyttää
asiakkaan ennen tunnistepyyntöä. TypeScript-esimerkissä kohdassa
[MCP:n tietoturva](../../02-Security/samples/cimd-dcr-auth/README.md) on sama
tarkistus kohdassa
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
”myöntäjän ristiriidan on pysäytettävä toiminta ennen tunnisteiden vaihtoa”.

> [!WARNING]
> Tunnisteen subject ei kerro, kuka sen myönsi. ID-JAG ja käyttöoikeustunniste
> koskevat molemmat `00u-alice`. Tarkista aina `iss`, `aud`, sekä `typ`
> että, ja luota vain määrittämiisi myöntäjiin.

## Rekisteröi kerran valtuutuspalvelinta kohden

Kaikkia vaihtoehtoja tukevien asiakkaiden "**PITÄISI**" rekisteröityä tässä järjestyksessä
([Asiakkaan rekisteröinti](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Valmiiksi rekisteröidyt asiakastiedot kyseiselle valtuutuspalvelimelle.
2. Asiakkaan tunnistetietojen metatietoasiakirja (CIMD), jos valtuutuspalvelin määrittää
   `client_id_metadata_document_supported`.
3. Dynaaminen asiakkaan rekisteröinti (DCR), joka on vanhentunut ja säilytetään
   taaksepäinyhteensopivuuden vuoksi.
4. Kysy käyttäjältä.

Tunnistetiedot kuuluvat ne myöntäneelle valtuutuspalvelimelle. Asiakkaiden
"**TÄYTYY** liittää tunnistetiedot nimenomaiseen valtuutuspalvelimeen, joka ne
myönsi, ja käyttää avaimena valtuutuspalvelimen `issuer` tunnistetta”, eikä
"**TÄYDY** käyttää uudelleen toiselta valtuutuspalvelimelta saatuja asiakastunnistetietoja”
(sama sivu, valtuutuspalvelimeen sitominen).

Kohdassa [jäljitys 07](transcripts/07-client-registration.md), notes-palvelin
siirtyy vuokralaisesta 1 vuokralaiseen 2. Kolmella työpöytäasiakkaalla on `notes-desktop`,
vuokralaisen 1 myöntämät tunnistetiedot, joten yksikään niistä ei lähetä niitä vuokralaiselle 2:

- CIMD-asiakas käyttää HTTPS-asiakastunnistettaan, joka toimii kaikilla CIMD:tä
  tukevilla valtuutuspalvelimilla. Se ei koskaan kutsu rekisteröintipäätepistettä.
- DCR-asiakas, joka jättää pois `application_type` hylätään, koska OIDC
  tulkitsee sen tarkoittavan `web` ja koska `web` sovellus ei voi käyttää loopback-uudelleenohjaus-URI:ta. DCR-asiakkaiden
  on "**TÄYTY** määrittää asianmukainen `application_type`".
- DCR-asiakas, joka lähettää `application_type: "native"` onnistuu ja tallentaa
  uuden asiakastunnisteen vuokralaisen 2 myöntäjän alle.

DCR:llä ei voi luoda myöskään palveluidentiteettiä. Tämän
laboratorion valtuutuspalvelin rekisteröi vain julkisia asiakkaita, joilla on `authorization_code` ja
`refresh_token` myöntötyypit, eikä CIMD-asiakirja voi antaa itselleen
`client_credentials`.

## Lähetä palvelimen tarkistettavissa olevat pyyntömetatiedot

Jokainen jäljitysten MCP-pyyntö sisältää `Mcp-Method` ja `Mcp-Name`
otsakkeet JSON-RPC-rungon lisäksi
([Virtaava HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Testiympäristön MCP-palvelin tarkistaa tunnisteen ja hylkää sitten pyynnön, jonka otsakkeet
eivät vastaa runkoa. Se palauttaa HTTP-virheen `400` ja JSON-RPC-virheen `-32020`, ennen kuin se
suorittaa yhtäkään työkalua. Myös
asiakas lähettää protokollaversion ja asiakastiedot `_meta` jokaisen
pyynnön mukana, koska mikään istunto ei säilytä niitä.

## Suorita laboratorio

Noudata [Python-ratkaisun](solution/python/README.md) käyttöönotto-ohjeita ja suorita sitten
esittely kohdasta `solution/python`:

```powershell
python -W error demo.py
```

Esittely suorittaa kahdeksan skenaariota ja tulostaa yhden JSON-raportin. Tallennetut HTTP
jäljitykset näyttävät samat pyynnöt verkossa:

| Jäljitys | Mitä tarkkailla |
| --- | --- |
| [01 Käyttäjän puolesta toimiminen](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` uudelleenohjauksessa, käyttöoikeuksien korotus vaiheittain arvoon `notes:read notes:write` |
| [02 Asiakastunnistetiedot](transcripts/02-client-credentials.md) | Asiakkaan väite, `sub` on sama kuin `client_id`, `403 user_delegation_required` |
| [03 Yrityksen hallinnoima valtuutus](transcripts/03-enterprise-managed-authorization.md) | Tunnisteiden vaihto `audience`, JWT:n haltijaväite-myyntityyppi, MCP-palvelin hylkää ID-JAG:n |
| [04 Laajennuksesta ei ilmoiteta](transcripts/04-extension-not-advertised.md) | Ei IdP-pyyntöä, varatoimintona valtuutuskoodivirta |
| [05 Polun sisältävän myöntäjän etsintä](transcripts/05-pathful-issuer-discovery.md) | Kaksi `404` vastausta, sitten metatiedot kolmannesta URL-osoitteesta |
| [06 Virkistystunnus hylätty](transcripts/06-refresh-token-declined.md) | `offline_access` pyydettiin, `notes:read` myönnettiin, uudelleenvaltuutus |
| [07 Asiakasrekisteröinti](transcripts/07-client-registration.md) | CIMD, hylätty DCR-pyyntö, sitten `application_type` `native` |

### Odotettu tulos

Raportti on tässä lyhennetty: joitakin avaimia on jätetty pois, ja jokainen näytetty arvo
vastaa täsmälleen demoa. Testi tarkistaa tämän lohkon vertaamalla sitä arvoon `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Toiminnan tarkistaminen

Suorita `solution/python`:

```powershell
python -W error -m pytest -q
```

Odotuksena on 33 läpäistyä testiä. Jokaisen testin lopussa tehdään auditointi, joka lukee pyyntö
lokin, tarkistaa jokaisen myönnetyn tai hyväksytyn tunnuksen ja vertaa sitä
määritysrajoihin: kunkin MCP-palvelimen määrittelemiin scope-alueisiin, kunkin
palvelun sallittuihin arvoihin ja kunkin ryhmän IdP-käytäntöön. Myös virkistys tarkistetaan
sen valtuutuksen perusteella, josta se on peräisin. Siksi yksikään testi ei voi läpäistä niin, että jokin työnkulku salaa
laajentaisi käyttöoikeuksia, ja metatesti todistaa, että auditointi havaitsee jokaisen laajennustyypin.

| Kriteeri | Testi |
| --- | --- |
| ID-JAG-vaihtokaavion myöntäjät ja yleisöt vastaavat oikeita tunnuksia | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Asiakastunnistetietosopimuksen kaavion myöntäjät ja yleisöt vastaavat oikeita tunnuksia | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Palveluidentiteetin ja käyttäjädelegoinnin taulukko vastaa testifixturejä | `test_c2_service_identity_versus_user_delegation_table` |
| Vain paikalliset metatiedot, socket-yhteydet poistettu käytöstä | `test_c3_all_metadata_comes_from_local_fixtures` |
| Polullinen myöntäjä: lisäys ja sitten perään liittäminen SEP-2351:n mukaisessa järjestyksessä | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Valtuutuspalvelin hylkää virkistystunnuksen, ja asiakas valtuuttaa itsensä uudelleen samoilla scope-alueilla | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Käyttäjädelegointi PKCE:llä ja `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Kolme erillistä yleisöä, eikä MCP-palvelin koskaan hyväksy ID-JAG-tunnusta | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Väärän yleisön tunnus hylätään | `test_wrong_audience_token_rejected` |
| Vararatkaisu, kun EMA:ta ei ilmoiteta | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Asiakastunnistetietoja ei tueta | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ristiriita hylätään ennen tunnuspyyntöä | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Kolme myöntäjän tarkistusta ovat erillisiä | `test_three_issuer_checks_are_distinct` |
| Virkistys ei koskaan laajenna scope-aluetta | `test_refresh_never_broadens_scope` |
| EMA uusii tunnuksen uudella ID-JAG-tunnuksella, ei virkistystunnuksella | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Valtuutuspalvelin hylkää virheelliset ID-JAG-tunnukset: väärä `aud`, `resource`, `client_id`, `typ`, allekirjoitusavain tai vanhentuminen, puuttuva aihe tai ID-JAG-tunnuksen ylittävä scope-alue | `test_as_rejects_id_jag_claim_violations` |
| IdP soveltaa ryhmäkäytäntöä ja yleisösääntöjä tunnusten vaihdossa | `test_idp_enforces_policy_on_token_exchange` |
| Asiakastunnistetiedot pysyvät kunkin palvelun sallittujen arvojen rajoissa | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Molemmat tunnistepäätteet hylkäävät useat asiakkaan todennusmenetelmät HTTP 400 -vastauksella `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ja `Mcp-Name` on vastattava runkoa | `test_mcp_request_headers_must_match_body` |
| Myöntäjän mukaan avaimistetut tunnistetiedot | `test_credentials_keyed_by_issuer_after_server_moves` |
| Rekisteröintijärjestys, CIMD ja DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP:n Python SDK -tarjoajat toimivat testifixturejä vasten | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Auditointi havaitsee laajentamisen | `test_audit_detects_each_kind_of_broadening` |
| Litteraatit ja tämä README vastaavat testifixturejä | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

TypeScript- [versio](solution/typescript/README.md) suorittaa testit
samalla auditoinnilla. Suorita `solution/typescript`:stä komennolla `npm ci`, `npm run build`, ja
`npm test`. Ne kattavat kolme yleisöä, väärän yleisön hylkäämisen,
vararatkaisun ja sen siistin epäonnistumisen, RFC 9207:n `iss` ristiriidan, hylätyn
virkistystunnuksen, polullisen etsinnän ja myöntäjän mukaan avaimistetut tunnistetiedot.

## Kokeile oikealla tenantilla

Jos haluat toistaa harjoituksen oikeaa identiteetintarjoajaa vasten, tarkista ensin sen julkaistut
metatiedot. Etsi `authorization_grant_profiles_supported` MCP:n
valtuutuspalvelimelta ja `identity_chaining_requested_token_types_supported`
IdP:stä. Jos jompikumpi puuttuu, tarjoaja ei tue EMA:ta, ja asiakkaasi
pitäisi käyttää vararatkaisua litteraatin 04 mukaisesti. Vertaa sitten dekoodattuja tunnuksia
taulukkoon kohdassa [Jokainen harjoituksen tunnus](#every-token-in-the-lab).

> [!NOTE]
> Tätä harjoitusta ei ole ajettu Microsoft Entra ID:tä, Oktaa tai mitään muuta
> ylläpidettyä IdP:tä vasten. Ei ole vahvistettu, myöntääkö jokin tarjoaja ID-JAG-tunnuksia ja millaisin väittämin.
> **VAHVISTAMATON** tässä. Artikkeli [Entra ID:tä käsittelevä oppitunti](../mcp-security-entra/README.md)
> näyttää toimivan käyttäjädelegointiasetuksen oikealla tenantilla.

## Mitä tämä harjoitus ei varmista

Seuraavat asiat ovat testien ulkopuolella, ja kukin on merkitty **VAHVISTAMATON**:

- Oikeiden identiteetintarjoajien toiminta, mukaan lukien Microsoft Entra ID ja Okta.
- Todellinen verkkoliikenne ja TLS. Kaikki pyynnöt ovat prosessin sisäisiä funktiokutsuja.
- Python-harjoituksen osat, joita TypeScript-versio ei toista, kuten
  SDK-tarjoajien testit sekä CIMD- ja DCR-rekisteröinti. README luettelee ne.
- Tämän README-tiedoston Markdown-linttaus ja Mermaid-kaavioiden renderöinti.
- MCP-palvelimen täydellinen vaatimustenmukaisuus. Testipalvelin vastaa `tools/call` vain.
  Sen capabilities-objekti on sellainen, jonka `server/discover` tulos sisältäisi,
  mutta se ei tarjoa `server/discover` menetelmää.
- SAML-väittämät tai IdP:n virkistystunnukset tunnuksenvaihdon aiheena.
- Tuotantoympäristön avaintenhallinta. Testifixturet luovat käynnistyksen yhteydessä kertakäyttöavaimet.

## Miten tämä liittyy muihin oppitunteihin

- [MCP:n tietoturva](../../02-Security/README.md) esittelee MCP:n OAuthin ja sisältää
  TypeScript-esimerkin CIMD:stä ja DCR:stä.
- [Entra ID](../mcp-security-entra/README.md) myöntää käyttäjädelegointia varten yleisiä Entra-pääsy
  tunnuksia. Siinä ei esitellä ID-JAG-tunnusten vaihtoa.
- [OAuth 2.0 -demo](../mcp-oauth2-demo/README.md) käynnistää Spring-valtuutus
  palvelimen, jossa on `client_credentials`. Se on tehty ennen asiakastunnistetietolaajennuksen
  sopimusta, esimerkiksi asiakkaan assertion-kohdeyleisöä.

## Lähteiden alkuperä

Tarkistettu 2026-12-03 alla mainituista julkaistuista sivuista. Molemmat valtuutus
laajennukset on luokiteltu **vakaiksi** kohdassa
[laajennusten yleiskatsaus](https://modelcontextprotocol.io/extensions/overview).

### Normatiiviset lähteet

| Aihe | Lähde | Tila |
| --- | --- | --- |
| EMA: tunnusten vaihto `audience` ja `resource` (MUST), pääsytunnuksen yleisö (MUST), etsintä käyttäen `authorization_grant_profiles_supported` | [EMA:n yleiskatsaus](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-määritys 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) kohdat 4, 5.1, 6 | SEP-990, vakaa |
| ID-JAG-muoto, `typ` `oauth-id-jag+jwt`, ei virkistystunnusta (SHOULD NOT), IdP:n metatiedot | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) kohdat 4.4.1, 4.4.3, 7 | IETF:n Internet-luonnos |
| Asiakastunnistetiedot: assertion `iss`, `sub`ja `aud` (vain myöntäjä), asiakkaan kyvykkyys kohdassa `_meta`, valinnainen palvelinilmoitus | [OAuth-asiakastunnistetietojen](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [määritys 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, vakaa |
| Laajennukset ovat valinnaisia; käytä vararatkaisua tai hylkää, jos niitä ei tueta | [Laajennusten yleiskatsaus](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Nykyinen |
| Polullisen myöntäjän etsintäjärjestys (MUST), metatietojen täsmällinen myöntäjä (MUST) | [Valtuutuspalvelimen etsintä](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), virkistystunnusta ei oleteta olevan (MUST NOT), ei resurssin metatiedoissa (SHOULD NOT) | [Virkistystunnukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up pyytää scope-alueiden yhdistelmää | [Step-up-valtuutuskulku](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Valtuutusvastauksen `iss` validointi (MUST), ei normalisointia (MUST NOT) | [Valtuutusvastauksen validointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Rekisteröintijärjestys (SHOULD), `application_type` (MUST), myöntäjän mukaan avaimistetut tunnistetiedot (MUST) | [Asiakasrekisteröinti](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR vanhentunut |
| Virkistys ei voi laajentaa scope-aluetta | [RFC 6749, kohta 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metatietojen URL-osoitteiden ja myöntäjän vastaavuus | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) kohdat 3.1 ja 3.3 | RFC |
| Pääsytunnus `typ` `at+jwt` ja `iss` ja `aud` tarkistukset | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) kohta 4 | RFC |
| Tunnusten vaihto, JWT-bearer-valtuutus, asiakkaan assertionit, PKCE, resurssiosoittimet, suojatun resurssin metatiedot | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Harjoituksen käytäntö, ei määritys

- Virhe `user_delegation_required` ja sääntö, jonka mukaan palvelutunnuksilla ei voi
  käyttää käyttäjän työkaluja, ovat tämän harjoituksen palvelinkäytäntöä.
- IdP:n ryhmäkäytäntö, palvelukohtaiset scope-alueiden sallitut arvot ja
  valtuutuspalvelimen päätös jättää pois `offline_access` ovat testifixturejen asetuksia.
- Uudelleenvaltuutus samoilla scope-alueilla hylätyn virkistystunnuksen jälkeen on turvallinen
  käytäntö, joka seuraa yllä olevasta MUST NOT -vaatimuksesta. Määritys ei
  määrää, mitä asiakas tekee seuraavaksi.
- Käyttäjäaihetta vastaavan asiakastunnuksen hylkääminen, uudelleentoistettujen
  assertionien hylkääminen ja assertionin eliniän rajoittaminen 300 sekuntiin ovat kovennus
  valintoja.
- `X-Fixture-User` korvaa selainistunnon. Oikeat valtuutuspalvelimet
  käyttävät evästeitä ja kirjautumissivua.

Palaa kohtaan [Lisäaiheet](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->