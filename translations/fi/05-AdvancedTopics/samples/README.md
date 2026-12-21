# Suoritettavia edistyneitä MCP-esimerkkejä

Nämä esimerkit noudattavat [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Python-versiota **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ja
`azure-ai-ml` **1.35.2**, täydellisten versiolukitusten kanssa tiedostossa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testeissä käytetään `pytest` **9.2.0**.
Usean edestakaisen kierroksen pyynnöt (MRTR) antavat palvelimen pyytää syötettä ennen kuin asiakas
yrittää toimintoa uudelleen vastauksen saatuaan.

Noudata [moduulin käyttöönotto-ohjeita](../README.md#run-and-validate) luodaksesi ja aktivoidaksesi
virtuaaliympäristön. Suorita `05-AdvancedTopics`, komento:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Lähde | Oppitunti | Ulkoinen palvelu |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ja [asiakas](../../../../05-AdvancedTopics/samples/advanced_client.py) | Kontekstikahvat, reititys, media, edistyminen, resurssit, kehotteet, MRTR | Ei mitään; julkiset synteettiset testiaineistot |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Tilaton Streamable HTTP, Host/Origin-tarkistukset | Ei mitään; vain aritmetiikkaa, paikallinen eikä todennusta |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Rajattu virta-adapteri ja siivous | Ei mitään; prosessin sisäiset SDK-jonot |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Suora palveluntarjoajan korvaaja Sampling-toiminnolle | Määritetty Foundry-mallin käyttöönotto |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Tarkastettu Azure ML -työ ja rekisteröidyn mallin työkalu | Määritetty työtila, työ ja malli |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Kaksi vastakkaista agenttia ja tuomari yhteisen MCP-aineiston pohjalta | Injektoitu palveluntarjoajan asiakas |
| [Hakupalvelin](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Neljä SerpAPI-työkalua | SerpAPI-avain reaaliaikaiseen käyttöön |
| [Foundry-silta](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Hyväksytyt agenttien funktiokutsut modernin MCP:n kautta | Määritetty Foundry-projekti |

Testit simuloivat maksullisia/pilvipalveluntarjoajia niiden rajapinnassa, eivät koskaan tuotannon
vararatkaisuna. Paikalliset testit eivät testaa käytössä olevaa Azure/Foundrya, SerpAPIa tai
hajautettuja välittäjiä; ne edellyttävät käyttöön varattuja resursseja ja tunnistetietoja. Mikään
onnistunut paikallinen testi ei osoita pilvipalvelun käyttöoikeuksia tai kapasiteettia.

Kontekstipalvelimen identiteetin sidonta perustuu käynnistävään käyttöjärjestelmän käyttäjään, joten se soveltuu
vain paikalliseen stdio-käyttöön. Älä julkaise sitä jaettuna HTTP-palveluna. Käytä
[OAuth-esimerkkiä](../mcp-oauth2-demo/README.md) ja
[tietoturvaohjeita](../mcp-security/README.md) suojattuja etäresursseja varten.

Taustalla olevista SDK-rajapinnoista saat lisätietoja seuraavista:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-funktiokutsut](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
ja [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Palaa [moduulihakemistoon](../README.md) valitaksesi oppitunnin ja siihen kuuluvan harjoituksen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->