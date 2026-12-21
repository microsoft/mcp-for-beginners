# MCP-palvelimen toteutus

Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Jaettu [lähdekoodi](../../../../11-MCPServerHandsOnLabs/solution/server.py) käyttää virallisen SDK:n
korkean tason `MCPServer` luokkaa.
Varaa 45–90 minuuttia käyttöönottoa lukuun ottamatta. Suorita [lab 04](../04-Database/README.md)
ja määritä rajoitettu tietokantakirjautuminen, jotta voit käyttää oikeaa asiakasta.
Offline-protokollatestit tarvitsevat vain [paikallisen käyttöönoton](../solution/README.md#run-without-external-services).

## Oppimistavoitteet

- Rakenna järjestelmällinen MCP-palvelin nykyisellä virallisella SDK:lla.
- Integroi yhteyspooli ja eksplisiittinen virheenkäsittely.
- Luo skeeman introspektio- ja kyselysuoritustyökalut.
- Rajaa RLS-konteksti yhteen operaatioon.
- Lisää kuntotarkistukset ja havainnoitavuus.
- Testaa paikallisesti ja yhdistä yhteensopiva VS Code -isäntä.

## Tutustu koostamisjuuriin

Palvelin [tehdas](../../../../11-MCPServerHandsOnLabs/solution/server.py) hyväksyy `Repository`, an
`Embedder`, ja luotetun `Principal`. Se rekisteröi viisi työkalua vakaassa järjestyksessä.
Tuotannon `main` luo nämä riippuvuudet SDK:n elinkaaren sisällä;
testit injektoivat ulkoiset rajapinnat mutta käyttävät silti oikeaa SDK-reititintä.

Kaksi keskeistä tuontia, jotka on kopioitu testatusta lähdekoodista, ovat:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` on pyyntökohtainen. Se tarjoaa nykyiset protokollan metatiedot ja MRTR:n
syötevastaukset. Se ei ole paikka käyttäjän/kauppavalinnan säilyttämiseen tulevia
kutsuja varten, ja sen protokollan loki-ilmoitusten apumetodit ovat vanhentuneita
päivämäärällä 2026-07-28; kirjaa lokiin Pythonin `logging` moduulilla stderr-virtaan.

`dependencies` tiedostossa [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) avaa ja sulkee asyncpg:n
poolin, Entra-tunnistetiedon ja HTTP-asiakasohjelman. Käynnistys hylkää pääkäyttäjä- ja
`BYPASSRLS` ajonaikaiset roolit. Noudata ohjetta [lab 04](../04-Database/README.md) varmistaaksesi, että
rooli ei myöskään ole omistaja ja että sillä on vain tarkoitetut käyttöoikeudet.

## Etsi ennen työkalujen kutsumista

Suorita [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), älä vanhaa alustussekvenssiä.
Se käyttää `Client(..., mode="2026-07-28")` ja lähettää nimenomaisesti
`client.session.send_discover("2026-07-28")` ennen `client.call_tool`.
Se validoi vastauksen `types.DiscoverResult.model_validate`, ottaa
kyseisen tuloksen käyttöön ja tarkistaa, että `client.session.protocol_version` on `2026-07-28`.
SDK:n versiossa 2.3.0 kiinteä tila lataa synteettisen etsinnän valmiiksi: pelkkä
`client.session.discover()` voi palauttaa välimuistin ottamatta yhteyttä
palvelimeen. Pyynnön nimenomainen lähettäminen vahvistaa palvelimen todellisen tuen.

SDK rakentaa pyyntökohtaisen varatun metatiedon ja sarjallistaa Pythonin
snake_case kentät protokollan nimiksi. Onnistuneet verkkovastaukset sisältävät
`resultType: "complete"`; MRTR-vastaukset sisältävät `resultType: "input_required"`.
Versiot, joita ei tueta, aiheuttavat virheen `-32022`, kuten verkkotesti osoittaa.

Älä lisää yhteys-/istunnon alustusasetuksia. Kaupan ja päivämäärän argumentit
kuuluvat kuhunkin pyyntöön. Sovellus käyttää tarkoituksella stdioa paikallisessa harjoituksessa;
etäkäyttöinen Streamable HTTP tarvitsee erillisen
[valtuutusrajan](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Suorita sovellus

Suorita [käyttöönotto](../solution/README.md) ja luo tietokanta ensin.
Komennosta `solution`, kun luotetut ympäristöarvot on asetettu:

```powershell
.\.venv\Scripts\python.exe client.py
```

Tämä käynnistää palvelimen aliprosessina, etsii sen ja pyytää
Seattlen raportin ajalle `[2026-01-01, 2027-01-01)`. Synteettisillä siemenarvoilla
raportti sisältää Rain jacket -tuotteen, kaksi yksikköä ja liikevaihdon `"160.00"`. Virheet saavat
asiakkaan epäonnistumaan sen sijaan, että se tulostaisi tyhjän ”onnistuneen” tuloksen.

Jotta toinen isäntä voi käynnistää prosessin, määritä se suorittamaan `server.py`
samassa virtuaaliympäristössä. Älä tulosta käsin bannereita tai vianmääritystietoja
stdout-virtaan; stdio-siirtotapa hallitsee stdout-virtaa. Lokitus käyttää stderr-virtaa.

## Tarkastele kuntoa ja virheitä

`health(store_id)` valtuuttaa kaupan ja tarkistaa tietokannan samalla
tapahtuman rajaamalla polulla kuin datatyökalut. Se ei ole julkinen, ilman tunnistautumista käytettävä
hallintapäätepiste. `schema(store_id)` palauttaa taulun/sarakkeiden metatiedot
jotka rajoitettu rooli näkee, ei asiakastietueiden sisältöä.

Suorita offline-protokollatestit ennen ulkoisiin palveluihin yhdistämistä:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testit suorittavat jokaisen työkalun virallisen SDK-reitityksen kautta ja tarkistavat raakamuotoisen
stdio-protokollan erikseen. Ne eivät vahvista reaaliaikaisen tietokannan valmiutta.

## Harjoittele

Jäljitä `sales_summary` dekoraattori, skeema, argumenttien validointi, käyttäjän
tarkistus, tietovarastokutsu ja sarjallistettu tulos. Suorita `solution`, suorita
olemassa oleva virheellisen pyynnön testi:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Tarkastele sen päivämäärävälin tapausta ja varmista, että testi tarkistaa, ettei riippuvuuskutsuja tehdä.
Vertaa työkalun virhettä protokollavirheeseen, joka koskee versiota, jota ei tueta.

Tarkista ymmärryksesi: virheellinen päivämääräväli on työkalun virhe; versiota, jota ei tueta,
koskeva protokolla hylätään protokollarajalla virheellä `-32022`.

## Mitä opit

SDK hoitaa protokollan mekaniikan; sovelluskoodi tarjoaa rajattuja
toimintoja ja valtuutuksen. [Edellinen: tietokannan suunnittelu](../04-Database/README.md) |
[Seuraava: työkalujen kehittäminen](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->