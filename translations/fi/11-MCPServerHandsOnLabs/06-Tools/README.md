# Työkalujen kehittäminen

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPython-versiota **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Kaikki työkalut ovat [kanonisessa palvelimessa](../../../../11-MCPServerHandsOnLabs/solution/server.py); älä kokoa
osittaisista koodikatkelmista toista sovellusta.
Varaa aikaa 45–90 minuuttia asennuksia lukuun ottamatta. Suorita
[palvelimen toteutus](../05-MCP-Server/README.md) ja asenna
[testivaatimukset](../solution/README.md#run-without-external-services).

## Oppimistavoitteet

- Suunnittele työkaluja, joiden parametrit validoidaan.
- Toteuta SQL-injektioita vastustava tietokantakäyttö.
- Tarjoa hyödyllinen skeeman introspektio.
- Luo mukautettua myyntianalytiikkaa.
- Tuo virheet selkeästi esiin ja toimi heikommin ilman keksittyä dataa.
- Rajoita työkalujen työmäärää ja mittaa suorituskykyä.

## Valitse suppea sopimus

| Työkalu | Vaaditut liiketoimintaparametrit | Tulos |
| --- | --- | --- |
| `health` | `store_id` | Tietokannan valmius |
| `schema` | `store_id` | Näkyvän vähittäismyyntitaulun/sarakkeiden metatiedot |
| `sales_summary` | `start`, `end`; `store_id` MRTR:n toimittamina tai valitsemina | 50 parasta tuotetta liikevaihdon mukaan ryhmiteltyinä |
| `search_products` | `store_id`, `query`; valinnainen, rajattu `limit`, `mode` | Semanttiset tai hybridit tuoteosumat |
| `recommend_products` | `store_id`, positiivinen `product_id`; valinnainen, rajattu `limit` | Samankaltaiset valtuutetut tuotteet, siementuote pois lukien |

Päivämäärät määrittävät puoliksi avoimen aikavälin `[start, end)` enintään 366 päiväksi. Haku
teksti on 1–1 000 merkkiä; tulosrajoitukset ovat 1–50. Kaupan tunnisteilla on
rajattu muoto, mutta **käyttäjän sallittujen kauppojen luettelo**, myöntää käyttöoikeuden, ei tunnisteen muoto.

Vain luku -työkalumerkinnät auttavat isäntiä tekemään päätöksiä. Ne eivät pakota
käyttöoikeuksia. Sen sijaan sen tekevät valtuutus, vain luku -tapahtumat, vain SELECT -käyttöoikeudet, RLS
ja parametrien sidonta.

## Korvaa mielivaltainen SQL nimetyillä kyselyillä

Sovellus tukee skeeman löytämistä ja liikevaihdon analysointia selkeiden
toimintojen avulla. Malli ei voi lähettää SQL:ää, valita yhteysroolia
asettaa RLS-kontekstia suoraan tai antaa mielivaltaisia tunnisteita.

Tarkastele `SALES_SQL` ja `SEARCH_SQL` tiedostossa [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Kauppojen tunnisteet, päivämäärät, vektorit, teksti ja rajoitukset sidotaan arvoina. Avainsanojen estoluettelo
tai "vain SELECT" -merkkijonotarkistus ei ole SQL-jäsennin eikä tietoturvaraja.

Lisätäksesi uuden raportin määritä sen liiketoimintaparametrit, kirjoita kiinteä kysely,
rajaa sen vuokraajaliitokset ja testaa valtuutus sekä SQL-parametrien sidonta ennen työkalun rekisteröintiä
Jos tunnisteiden täytyy vaihdella, yhdistä pieni eksplisiittinen enum kiinteisiin SQL-
katkelmiin; paikkamerkit sitovat arvoja, eivät SQL-syntaksia.

## Noudata MRTR-virtaa

Kutsu `sales_summary` päivämäärillä mutta ilman kauppaa:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Tämä on työkalukutsun parametriobjekti, ei täydellinen raaka JSON-RPC-kääre.
SDK lisää nykyisen pyyntömetatiedon.

Palvelin palauttaa `input_required` merkinnällä `inputRequests.store` varustetun kohteen, jonka
metodi on `elicitation/create` ja jonka `params.requestedSchema` on objektin
skeema. Yhteensopiva asiakas pyytää valinnan ja yrittää sitten samaa työkalua uudelleen
ja samoja argumentteja käyttäen `inputResponses`. Palauta läpinäkymätön `requestState` muuttumattomana, jos
SDK palautti sellaisen.

Käsittelijä käyttää Pythonissa `ctx.input_responses` ja `types.ElicitResult` ,
eikä arvaile johdettuja camelCase-attribuutteja. Se tarkistaa hyväksynnän/hylkäämisen/tai peruutuksen,
validoi valitun arvon ja valtuuttaa pyynnön uudelleen ennen kyselyä. Tietokantaan
ei kosketa kyselyvaiheessa eikä peruutustilanteessa.

Nykyinen työnkulku ei tarvitse sovellustason jatkokäsittelytunnistetta: päivämäärät pysyvät
eksplisiittisinä, eikä kaupan vastaus ole valtuus. Älä luota toistettuihin tai
pyytämättömiin vastausviesteihin valtuutuksena. Jos myöhempi harjoitus lisää
hyväksyntää edellyttävää työtä, sido hyväksynnän/tila todennettuun kutsujaan ja
täsmälliseen toimintoon; tämä kaupan valintaesimerkki ei ole hyväksyntä sivuvaikutuksille.

## Palauta faktat ja hyödylliset virheet

Raportti käyttää `CallToolResult` ihmisluettavaa sisältöä sisältävää tulosta ja
`structured_content`. Muut työkalut palauttavat sanakirjoja, jotka SDK käärii
nykyisiksi tuloksiksi. Estetty kauppa, virheellinen aikaväli, puuttuva upote tai riippuvuuden
virhe on virhe, ei onnistunut tyhjä oletustulos.

Haku ei palauta hiljaisesti avainsanatuloksia, jos upotuspalvelu epäonnistuu.
Tuo virhe näkyviin, jotta isäntä voi selittää sen, yrittää uudelleen nimenomaisen
rajoitetun käytännön mukaisesti tai valita toisen työkalun. Älä paljasta mallille palveluntarjoajan vastauksia tai
tietokantayhteyden tietoja.

## Harjoittele

Suorita hakemistosta `solution`MRTR- ja validointitestit:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Vertaa puuttuvan kaupan, peruutetun kaupan ja valtuuttamattoman kaupan kutsuja
[testikoodissa](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Varmista,
ettei Seattleen rajoitetun käyttäjän Redmond-valinta kosketa tietovarastoa eikä
palveluntarjoajaa.

Suunnittele rajattu varastoraportti, joka käyttää olemassa olevaa tuotteen varastosaraketta.
Määritä valtuutus- ja tulossopimus ennen sen lisäämistä. Mittaa kyselyä
oikealla datalla sen sijaan, että pitäisit pienten offline-testien ajoituksia kuormitus-
testituloksina.

Tarkista ymmärryksesi: kaupan pyytäminen MRTR:n kautta tuottaa syötteen,
ei käyttöoikeutta. Palvelimen on valtuutettava valittu kauppa ennen tietovaraston tai
palveluntarjoajan käyttöä.

## Mitä opit

Hyvät työkalut tarjoavat liiketoimintatoimintoja, eivät raakaa valtaa.
[Edellinen: palvelimen toteutus](../05-MCP-Server/README.md) |
[Seuraava: semanttinen haku](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->