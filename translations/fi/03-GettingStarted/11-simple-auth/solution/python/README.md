# Rajattujen OAuth-käyttöoikeustunnisteiden tarkistaminen

Tämä oppitunti perustuu määrityksen versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä paikallinen MCP-palvelin, joka hyväksyy luotetun myöntäjän rajattuja tunnisteita.

## Mitä opit

Tarkistamaan tunnisteen allekirjoituksen ja väitteet sekä edellyttämään tiettyä käyttöoikeusaluetta.

## Edellytykset

Käytä CPythonia **3.13.17**, **mcp==2.3.0**, ja **PyJWT==2.15.1**.
Tarvitset luotetun myöntäjän, joka voi myöntää käyttöoikeustunnisteen tälle paikalliselle resurssille.
Katso JWT:n RS256- ja JWKS-termit
[JWT-laboratoriosta](../../code/jwt-lab/python/README.md).

## Käyttöönotto ja käynnistys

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
Aseta `OAUTH_ISSUER`, `OAUTH_JWKS_URL`ja `MCP_RESOURCE` luotettua
valtuutuspalvelintasi ja paikallista päätepistettä varten. Resurssin on oltava
`http://127.0.0.1:8000/mcp` tätä käynnistyskomentoa varten.
Hanki käyttöoikeustunniste, jolla on kyseisen resurssin/yleisö ja täsmälleen oikea käyttöoikeusalue
`Admin.Write`; aseta `MCP_ACCESS_TOKEN`. Vahvistin edellyttää arvoa `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`sekä välilyönneillä eroteltua `scope` merkkijonoa.
Pidä myöntäjän asetukset yhdenmukaisina tunnisteen täsmällisen myöntäjän URL-osoitteen kanssa.
Käytä myöntäjän ja JWKS:n kanssa HTTPS-yhteyttä paikallisen kehityksen ulkopuolella.

```powershell
python server.py
```

Suorita toisessa päätteessä samoilla ympäristöasetuksilla komento `python client.py`.
Tulos sisältää nykyisen ajan, jossa on `+00:00` UTC-aikavyöhyke-erotus.
Älä koskaan lisää versionhallintaan tiedostoa `.env`. `util.py` tarkistaa tunnisteet; se ei enää luo
tunnisteita eikä kirjoita tunnistetietoja tiedostoon `.env`.

## Mitä opit ja tarkistat

Palvelin tarkistaa RS256-allekirjoitukset määritetyn JWKS-URL-osoitteen kautta,
myöntäjän, yleisön, voimassaolon päättymisen, identiteettiväitteet ja käyttöoikeusalueen täsmällisen vastaavuuden.
SDK `AuthSettings(validate_token_resource=True)` lisää resurssisidonnan.
SDK tarjoaa RFC 9728:n mukaiset suojatun resurssin metatiedot ja 401-haasteet;
RFC 8707 sitoo myönnetyt tunnisteet tähän resurssiin.
Palvelin ei välitä käyttöoikeustunnisteita toiselle palvelulle.

Perusvaihe [jakaa tämän vahvistimen, mutta](../../code/basic/python/README.md) edellyttää arvoa
; tässä vaiheessa esitellään erilainen valtuutuskäytäntö. `mcp:read`JWT-laboratorio
selittää allekirjoitukset, ei [OAuth-tunnisteiden myöntämistä. Kumpikaan vaihe ei korvaa oikeaa valtuutuspalvelinta.](../../code/jwt-lab/python/README.md) Suorita
jaetut Python-testit

tietovaraston juurihakemistosta. Ne käynnistävät oikean HTTP-kuuntelijan ja testaavat vain testikäyttöön tarkoitettua JWKS- [myöntäjää, virheellisiä Bearer-otsakkeita, virheellisiä allekirjoituksia sekä myöntäjän](../../../tests/python/README.md) yleisön
ja voimassaoloajan tarkistusten epäonnistumisia, täsmällisen käyttöoikeusalueen tarkistuksia, metatietoja, UTC-aikaleimoja sekä Host-
Origin-tarkistuksia./Nämä offline-testit eivät varmista ulkoisen myöntäjän integrointia tai vuorovaikutteista/kirjautumista
tai PKCE:tä; ne edellyttävät erikseen määritettyä valtuutuspalvelinta./Lähde-esimerkki:
SDK:n virallinen valtuutusohje
Testaa ymmärrystäsi/Myöntääkö tämä palvelin tunnisteita? Ei. Se tarkistaa määritetyn

valtuutuspalvelimen myöntämät käyttöoikeustunnisteet. [Vianmääritys](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Jos asiakas ei saa yhteyttä, tarkista, että palvelin toimii portissa 8000.

Jos saat 401- tai 403-virheen, varmista, että tunnisteen myöntäjä, yleisö, voimassaolo ja
käyttöoikeusalue vastaavat asetuksia. Älä jaa tunnistetta tai lokeja, joissa se esiintyy

## .

Yhteenveto
Palvelin tarkistaa myöntäjän antamat tunnisteet ja valvoo vaadittua käyttöoikeusaluetta.
`Admin.Write` Seuraavaksi
Jatka aiheeseen

## OAuth

.

## Tunnisteen allekirjoitusten ja väitteiden tarkistus sekä tietyn käyttöoikeusalueen edellyttäminen.

Edellytykset [Käytä CPythonia](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->