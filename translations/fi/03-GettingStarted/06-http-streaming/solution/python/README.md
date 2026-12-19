# Välitä MCP:n edistymistä HTTP:n kautta

Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä paikallinen HTTP-palvelin ja asiakas, jotka raportoivat edistymisestä työkalukutsun aikana.

## Mitä opit

Vastaanota pyyntökohtaisia edistymisilmoituksia Streamable HTTP:n kautta.
Nämä ilmoitukset kuuluvat ne käynnistäneeseen työkalupyyntöön.

## Edellytykset

Käytä CPython-versiota **3.13.17** ja **mcp==2.3.0**.

## Määritä ja käynnistä

Suorita tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS:ssä tai Linuxissa aktivoi ympäristö komennolla `source .venv/bin/activate`.
Avaa toisessa päätelaitteessa samaa ympäristöä käyttäen `python client.py`.
Päätepiste on `http://127.0.0.1:8000/mcp`.
Odota kasvavia edistymisraportteja `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, minkä jälkeen
tulevat käsiteltyjen tiedostojen nimet ja viesti `hello`.

## Mitä opit

`process_files` simuloi työtä; se ei lue tiedostoja levyltä.
`ctx.report_progress` lähettää ilmoitukset Server-Sent Events -tapahtumina (SSE) HTTP POST -vastauksessa. Tavallinen FastAPI
reitti ei ole MCP:n `/stream` toteutus, eikä sitä käytetä tässä. Vanhaa
ei tarjoilla `welcome.html` tässä esimerkissä.
Palvelin on tilaton: jokainen pyyntö sisältää oman protokollakontekstinsa. Se

kuuntelee vain loopback-osoitteessa
paikallisessa koneessa (ja validoi Host- ja Origin-otsakkeet) rajoittaakseen hyväksymiään osoitteita ja selainten alkuperiä.
Asiakas käyttää nykyaikaista etsintää ja pyyntökohtaista metatietoa. Se ei lähetä
, eikä käytä istunto-otsaketta tai avaa erillistä GET-virtaa.
`initialize`Älä ota käyttöön
kun tarvitset virtautettua edistymistä. `json_response=True` Tämä todentamaton paikallinen oppitunti ei ole tarkoitettu internetiin käyttöönotettavaksi; tutustu
valtuutusoppituntiin ennen päätepisteen avaamista muille käyttäjille.
Suorita

jaetut Python-testit [hakemiston](../../../tests/python/README.md) juuresta. Ne varmistavat todellisen HTTP-edistymisen, reititysotsakkeet, versio
virheet sekä hylätyt Host-
Origin-arvot./Lähdemallit:

SDK:n edistyminen [ja](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
Streamable HTTP [Vianmääritys](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Jos asiakas ei saa yhteyttä, tarkista, että palvelin on yhä käynnissä

ensimmäisessä päätelaitteessa ja ettei portti 8000 ole jo käytössä. Jos tuonnit epäonnistuvat,
aktivoi ympäristö, johon asensit riippuvuudet.
Testaa ymmärrystäsi

## Lukeeko

tiedostoja levyltä? Ei. Se simuloi työtä ja raportoi `process_files` edistymisestä annettujen nimien osalta.
Yhteenveto

## Asiakas vastaanottaa pyyntökohtaista edistymistietoa paikallisen HTTP-palvelimen ollessa käynnissä.

Seuraavaksi

## Jatka oppimista

MCP Inspectorista [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->