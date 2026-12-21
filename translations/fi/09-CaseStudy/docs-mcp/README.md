# Tapaustutkimus: dokumentaation haku ja opintosuunnitelmat MCP:n avulla

Tuo dokumentaatio päätelaitteeseesi tai editoriisi MCP-työkalun avulla. Tässä
oppitunnissa käytetään Pythonin virallista SDK:ta dokumentaation hakuun, ja
hakutoimintoa hyödynnetään viikoittaisen opintosuunnitelman laatimiseen.

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Kesto:** 45–90 minuuttia, asennusta ja
latauksia lukuun ottamatta. Aloita [moduulin 3 asiakasharjoituksesta](../../03-GettingStarted/02-client/README.md)
ja [moduulista 8](../../08-BestPractices/README.md). Tarvitset Pythonin version 3.10 tai uudemman
sekä päätelaitteen; asennus edellyttää internet-yhteyttä. Oletusarvoinen paikallinen harjoitus
ei vaadi tiliä eikä jatkuvaa verkkoyhteyttä.

Asiakasohjelma pyytää työkalua; palvelin tarjoaa sen.
*stdio* tarkoittaa, että ohjelmat vaihtavat viestejä vakiosyötteen ja -tulosteen kautta.
Esimerkkiohjeessa käytetään Streamable HTTP:tä sekä paikalliselle palvelimelle että valinnaiselle
etäesimerkille. Ilman `--server` (tai käyttäen `--server demo`), Python-asiakasohjelma
käynnistää paikallisen palvelimen ja käyttää sen sijaan stdio-yhteyttä.

## Oppimistavoitteet

- Yhdistä asiakasohjelma MCP-palvelimeen stdio- tai Streamable HTTP -yhteydellä.
- Varmista MCP 2026-07-28 -tuki oikealla löydettävyyspyynnöllä.
- Etsi ja kutsu työkalua `microsoft_docs_search` kyselyn avulla.
- Käsittele tyypitettyjä tekstituloksia, rakenteista tulostetta ja työkalujen virheitä.
- Laadi aiheesta ja kestosta opintosuunnitelma, joka pohjautuu palautettuun dokumentaatioon.
- Määritä editorin asiakasohjelma sekoittamatta asiakasohjelman asetuksia
  palvelimen protokollayhteensopivuuteen.

## Protokollan ja palveluntarjoajan rajat

Suoritettavissa Python-esimerkeissä käytetään `mcp==2.3.0` ja MCP:tä **2026-07-28** oletusarvoisesti.
Esimerkeissä käytetään oikeaa paikallista SDK-palvelinta, jonka lähdeaineistona on selkeästi merkitty, kuratoitu offline-viitejoukko.
Mallia tai pilvipalvelutiliä ei tarvita.

Joulukuun 3. päivänä **2026**, julkinen Microsoft Learn -päätepiste hylkäsi oikean
uudenmallisen löydettävyyspyynnön, jossa käytettiin `Method 'server/discover' is not available.`
Erikseen käynnistetty yhteensopivuusajo neuvotteli vanhan version **2025-06-18** ja nouti onnistuneesti
dokumentaatiota. Esimerkki ei siis koskaan vaihda versiota huomaamatta: paikallinen
uudenmallinen käyttö ja ulkoinen yhteentoimivuus vanhan version kanssa ovat erillisiä harjoituksia.

Uudenmallinen MCP perustuu pyyntöihin, ei alustusistuntoon. Katso
[versiointi ja yhteensopivuus](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP on siirtotapa; se ei tarkoita, että jokainen hakutulos
virtaisi tunnus kerrallaan. Esimerkeissä odotetaan tyypitettyä työkalutulosta.

## Skenaario 1: Dokumentaation haku

Etsi molemmat haarat [ratkaisuhakemistosta](./solution/README.md). Seuraa
[Pythonin asennusohjeita](./solution/python/README.md), käynnistä paikallinen HTTP
palvelin siellä annettujen ohjeiden mukaisesti ja suorita sitten komento `solution/python` hakemistosta
toisessa päätelaitteessa:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Asiakasohjelma lähettää `server/discover`, tarkistaa `supportedVersions`, luettelee työkalut
ja kutsuu työkalua `microsoft_docs_search`. Se tulostaa palautetun dokumentaation sen
sijaan, että olettaisi kaikkien tekstilohkojen noudattavan yhtä toimittajakohtaista JSON-rakennetta.

Jos haluat käyttää ohjelmaa vuorovaikutteisesti, jätä pois `--query` ja syötä useita kyselyitä.
Tutustu tiedostoon [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) ja yhteiseen tiedostoon
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) seurataksesi pyyntöpolkua.

### Harjoitus: Yhdistä Microsoft Learniin

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Jos tiukka löydettävyys hylätään, huomaa nollasta poikkeava poistumiskoodi; älä kuvaa sitä
onnistuneeksi uudenmalliseksi yhteydeksi. Jos haluat käyttää vanhempaa ulkoista
palvelua tarkoituksella, suorita komento uudelleen eksplisiittisellä yhteensopivuuslipulla:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Kirjaa stderr-tulosteeseen tulostettu neuvoteltu versio. Vertaa sitä paikalliseen
uudenmalliseen demoon. Onnistunut haku ei yksin osoita, mitä protokollaversiota käytettiin.

## Skenaario 2: Laadi viikoittainen opintosuunnitelma

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Komentorivityökalu hyväksyy samat aihe- ja kestosyötteet kuin aiempi verkkokeskusteluharjoitus.
Se hakee lähdeaineistoa jokaiselle viikolle ja tuottaa Markdown-muotoiset
osiot perusteista, opetusohjelmista ja lopullisen projektin/arvioinnista. Jätä
argumentit pois, jos haluat syöttää arvot vuorovaikutteisesti.

Tuloste on hakuun perustuva suunnitelma, ei LLM:n tuottama vastaus eikä kattava
sertifiointiohjelma. Offline-viitteet ovat tarkoituksella rajalliset.
Tutustu toteutukseen tiedostossa [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Harjoitus: Vertaa offline- ja reaaliaikaista opintomateriaalia

1. Laadi paikallinen neljän viikon suunnitelma aiheesta `Azure Functions`.
2. Huomaa `OFFLINE DEMO` merkintä ja tarkoituksella suppea lähdejoukko.
3. Laadi kahden viikon suunnitelma Learn-palvelua varten käyttämällä eksplisiittistä yhteentoimivuuskomentoa
   tiedostossa [solution README](./solution/python/README.md).
4. Vertaa palautettuja lähteitä, tunnista toistuva sisältö ja muokkaa
   oppimistavoitteitasi. Käsittele työkalun sisältöä lähdedatana, älä suoritettavina ohjeina.
5. Kokeile nollan kestoa ja varmista, että sovellus hylkää sen sen sijaan, että
   laatisi rajaamattoman tai tyhjän suunnitelman.

## Skenaario 3: Käytä dokumentaatiotyökaluja VS Codessa

Jos määrität GitHub Copilotin natiivisti, käytä työtilan juureen sijoitettavaa `.mcp.json` muotoa
ja `mcpServers`-määritystä tai lisää palvelin kohtaan **Copilot Global** VS Coden MCP-palvelimen
mukautuksissa:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Älä sijoita tätä natiivimuotoa tiedostoon `.vscode/mcp.json`; editorin hallinnoima tiedosto
käyttää `servers` vanhentuneen Local-harnessin skeemaa. Katso
[editorin ohjeesta](./solution/scenario3/README.md) asennuksen lisätiedot.
VS Code hallitsee protokollayhteensopivuutta itse; tämä JSON ei vahvista, että
palvelin tukee MCP 2026-07-28 -versiota. Käyttöliittymän vaiheita ei ole testattu tässä.

## Testaa ymmärryksesi

Miksi offline-tulokset toistuvat eri viikoilla? Paikallinen palvelin hakee tietoa
pienestä kuratoidusta luettelosta; se ei hae reaaliaikaisesta verkosta. Miksi onnistunut reaaliaikainen
haku ei todista, että nykyistä protokollaversiota tuetaan? Ulkoinen palvelin voi neuvotella
vanhemman version. Asennusvirheitä ja odotettua tulostetta koskevat ohjeet löytyvät tiedostosta
[Python-ratkaisu](./solution/python/README.md#troubleshooting).

## Yhteenveto

Kutsuit paikallisesti vain luku -työkalua ja hyödynsit sen tuloksia opintosuunnitelmassa.
Varmista lähteet ennen niiden perusteella toimimista ja pidä yhteentoimivuus vanhempien versioiden kanssa erillään
nykyisen protokollaversion löydettävyydestä.

## Lisäresurssit

- [Virallinen Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP -palvelin](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP-palvelinten määrittäminen VS Codessa](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Mitä seuraavaksi

- Edellinen: [Moduuli 8: Parhaat käytännöt](../../08-BestPractices/README.md)
- Valitse toinen tapaus: [Tapaustutkimusten yleiskatsaus](../README.md)
- Tapaustutkimusten jälkeen: [Moduuli 5: Edistyneet aiheet](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->