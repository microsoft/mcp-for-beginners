# Yritystodennus Pythonissa

> Tämä oppitunti noudattaa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita käyttäjän delegointi, client credentials -laajennus ja Enterprise-Managed
Authorization paikallista IdP:tä, paikallista MCP-valtuutuspalvelinta ja kahta
paikallista MCP-palvelinta vasten. Lue [oppitunnin yleiskatsaus](../../README.md) ensin.

> [!CAUTION]
> Nämä ovat opetusfixturejä, eivät tuotantokoodia. Ne allekirjoittavat tunnisteita
> kertakäyttöisillä ES256-avaimilla, jotka luodaan muistissa, käyttävät kiinteää kelloa ja reitittävät
> "HTTP"-pyynnöt funktiokutsujen kautta. Ne eivät julkaise JWKS:ää, kierrätä
> avaimia, säilytä salaisuuksia turvallisesti tai avaa socketia. Käytä tuotantoympäristöissä identiteetintarjoajaasi ja
> MCP SDK:n OAuth-tukea.

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
Ainoa kiinnitetty riippuvuus on MCP SDK 2.3.0. Se asentaa myös PyJWT:n ja `cryptography`joita
fixturet käyttävät tunnisteiden allekirjoittamiseen. Asenna testien suorittamiseksi pytestillä myös
`"pytest>=9.2.0,<10"`. Pythonin vakiokirjaston `unittest` suorittaja toimii myös.

## Suorita

```powershell
python -W error demo.py
```

Esittely suorittaa kahdeksan skenaariota ja tulostaa yhden JSON-raportin. Raportti ei koskaan
sisällä tunnistetta. Vertaa sitä tiedostoon
[odotettu tuloste](../../README.md#expected-output).

Voit luoda HTTP-jäljenteet uudelleen tiedostoon `../../transcripts`suorittamalla:

```powershell
python -W error demo.py --write-transcripts
```

Testi vertaa tallennettuja jäljenteitä uuteen tulosteeseen, joten luo ne uudelleen
aina, kun muutat fixtureä.

## Varmista

```powershell
python -W error -m pytest -q
```

Tai ilman pytestiä:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Odotuksena on 33 läpäistyä testiä. Ne eivät tarvitse verkkoyhteyttä: yksi testi poistaa socketit käytöstä ja
suorittaa kaikki skenaariot. Jokainen testi päättyy auditointiin, joka tarkistaa jokaisen myönnetyn tai
hyväksytyn tunnisteen asetuksista johdettuja rajoja vasten, joten käyttöoikeuksia laajentava
kulku saa sen suorittaneen testin epäonnistumaan. Katso
[Varmista toiminta](../../README.md#verify-the-behavior) nähdäksesi, mitkä testit vastaavat
kutakin ehtoa.

## Tämän hakemiston sisältö

| Tiedosto | Kuvaus |
| --- | --- |
| `idp.py` | Yrityksen IdP. Kirjaa käyttäjät sisään ja vaihtaa sitten ID-tunnisteen ID-JAG-tunnisteeksi (RFC 8693) ryhmäkäytännön mukaisesti. |
| `authorization_server.py` | Polun sisältävä myöntäjä MCP-valtuutuspalvelimelle. Tukee `authorization_code` PKCE:n kanssa, `refresh_token`, `client_credentials`ja ID-JAG-tunnisteiden JWT bearer -myöntöä. Hylkää päivitystunnisteet, ellei niitä ole määritetty. |
| `resource_server.py` | MCP-palvelimen HTTP-kerros. Tarkistaa `typ`, `iss`, `aud`, käyttöoikeusalueen ja `Mcp-Method` sekä `Mcp-Name` otsakkeet ja tarjoaa suojatun resurssin metatiedot. |
| `discovery.py` | Muodostaa metatietojen URL-osoitteet SEP-2351-järjestyksessä ja tarkistaa metatiedot `issuer`. |
| `client.py` | Kolme asiakasta: käyttäjän delegointi, palvelu ja EMA-agentti. Lisäksi RFC 9207 -tarkistus, laajennuksen neuvottelu, vararatkaisu ja myöntäjän mukaan määritetyt tunnistetiedot. |
| `world.py` | Kytkee osapuolet yhdeksi muistissa toimivaksi kokonaisuudeksi, reitittää pyynnöt isännän ja polun perusteella ja hylkää kaikki isännät, joita se ei omista. |
| `tokens.py` | Vain opetuskäyttöön tarkoitetut JWT-allekirjoitus- ja varmennusapufunktiot. |
| `wire.py` | Pienet HTTP-tyyppiset pyyntö- ja vastaustyypit. |
| `asgi.py` | ASGI-sovitin, jonka avulla MCP SDK:n OAuth-palveluntarjoajat voivat kutsua fixturejä prosessin sisällä. |
| `demo.py` | Suorittaa skenaariot, tulostaa raportin ja muodostaa jäljenteet. |
| `test_enterprise_auth.py` | Testit. |

## Kokeile fixture-asetuksen muuttamista

`world.build_world()` ottaa avainsanaparametreja, joilla muutetaan yksi asia kerrallaan.
Voit esimerkiksi poistaa ID-JAG-profiilin käytöstä valtuutuspalvelimen metatiedoissa
ja määrittää EMA-agentille varalla olevan asiakkaan. Suorita tässä hakemistossa:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Odotettu tuloste:

```text
200 ['fallback:authorization_code']
```

Ilman `fallback=`agentti nostaa poikkeuksen `ExtensionUnavailable` ennen kuin se lähettää
yhtäkään tunnistepyyntöä. Katso `build_world` kohdasta `world.py` lisää asetuksia, kuten
ja `metadata_location`, `issue_refresh_tokens`, `include_iss`, sekä
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->