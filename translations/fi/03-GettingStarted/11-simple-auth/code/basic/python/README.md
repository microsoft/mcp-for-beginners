# Suojaa MCP-päätepiste

Tässä oppitunnissa käsitellään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yhdistä paikallinen MCP-asiakas palvelimeen, joka on suojattu myöntäjän antamalla tunnuksella.

## Mitä opit

Määritä tunnusten tarkistus ja erota toisistaan todennus ja tunnusten myöntäminen.

## Edellytykset

Käytä CPythonia **3.13.17**, **mcp==2.3.0**, ja **PyJWT==2.15.1**.
Tarvitset luotetun myöntäjän, joka voi myöntää käyttöoikeustunnuksen tälle paikalliselle resurssille.
JWT:hen, RS256:een ja JWKS:ään liittyvistä termeistä kerrotaan [JWT-harjoituksessa](../../jwt-lab/python/README.md).

## Määritä ja käynnistä

Suorita tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Käytä macOS- tai Linux-järjestelmässä komentoa `source .venv/bin/activate` ja
`[ -e .env ] || cp .env.example .env`. Kopiointivaihe säilyttää olemassa olevan
`.env` tiedoston.
Aseta `OAUTH_ISSUER` ja `OAUTH_JWKS_URL` luotetun myöntäjäsi osoitteeksi ja sen julkisen avainjoukon URL-osoitteeksi sekä aseta
arvoksi
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Hanki myöntäjältä RS256-käyttöoikeustunnus, jonka kohdeyleisö/resurssiksi on asetettu
ja `MCP_RESOURCE` jonka käyttöoikeusalue on täsmälleen `mcp:read`. Tallenna se tiedostoon `MCP_ACCESS_TOKEN`.
Käytä HTTPS-yhteyttä myöntäjään ja JWKS:ään paikallisen kehitysympäristön ulkopuolella.

```powershell
python server.py
```

Käynnistä `python client.py` toisessa päätteessä käyttäen samaa ympäristöä.
Asiakas etsii modernin palvelimen ja kutsuu toimintoa `get_time`, joka palauttaa
UTC-aikaleiman, jossa on aikavyöhyketieto. Älä koskaan tallenna versionhallintaan `.env` äläkä käytä palveluntarjoajan API-avainta
MCP-käyttöoikeustunnuksena.

## Mitä opit

Virallisen SDK:n `TokenVerifier` ja `AuthSettings` pakottavat todennuksen,
täsmälliset käyttöoikeusalueet ja resurssisidonnan. Tässä vaiheessa käytetään yhteistä
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), joka tarkistaa RS256-
allekirjoitukset JWKS:ää, myöntäjää, kohdeyleisöä, pakollisia identiteettiväitteitä ja
vanhenemisaikaa vasten. Ratkaisuvaihe edellyttää ominaisuutta `Admin.Write` ominaisuuden sijaan `mcp:read`.
Kiinteää tunnusta tai mukautettua otsakkeiden jäsennysväliohjelmistoa ei jää käyttöön.

SDK julkaisee `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Todentamattomat kutsut saavat vastauksen 401, jossa on `WWW-Authenticate` ja metatietojen
osoitin. Käyttöoikeusalueen vaatimusta täyttämättömät kelvolliset tunnukset saavat vastauksen 403.
Tunnuksen pyytäminen täsmälleen tietylle resurssille noudattaa standardia RFC 8707.
Tämä esimerkki käyttää olemassa olevaa tunnusta; siinä ei käsitellä vuorovaikutteista
sisäänkirjautumista, suostumusta tai PKCE:tä.

Suorita [yhteiset Python-testit](../../../../tests/python/README.md) hakemiston
juuresta. Testeissä käytetään paikallista, vain testausta varten tarkoitettua JWKS-myöntäjää ja oikeita RSA-
allekirjoituksia, ei tarkistuksen ohittavaa verifioijaa. Ulkoisen myöntäjän integrointi edellyttää
tunnistetietoja ja luotettua myöntäjää.

Lähdemalli: [virallisen SDK:n valtuutus](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Testaa ymmärrystäsi

Myöntääkö tämä esimerkki käyttöoikeustunnuksia? Ei. Se tarkistaa luotetun myöntäjän
myöntämät tunnukset.

## Vianmääritys

Jos asiakas ei saa yhteyttä, tarkista, että palvelin on käynnissä portissa 8000.
Jos saat vastauksen 401 tai 403, tarkista, että tunnuksen myöntäjä, kohdeyleisö, vanhenemisaika ja `mcp:read`
käyttöoikeusalue vastaavat asetuksia. Älä jaa tunnusta tai sitä sisältäviä lokeja.

## Yhteenveto

Palvelin tarkistaa myöntäjän antaman tunnuksen ennen pyynnön käsittelyä.

## Seuraavaksi

Jatka tutustumalla [todennusratkaisuun](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->