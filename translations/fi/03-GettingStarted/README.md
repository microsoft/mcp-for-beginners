# Aloittaminen

Tämä oppitunti perustuu versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Rakenna ensimmäinen MCP-palvelimesi](../../../translated_images/fi/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

## Oppimispolkusi

Suorita ensin [Keskeiset käsitteet](../01-CoreConcepts/README.md). Seuraa sitten näitä
oppitunteja järjestyksessä. A **palvelin** tarjoaa työkaluja tai tietoja; **asiakas** muodostaa siihen yhteyden
. Suuri kielimalli (LLM) on valinnainen kahdessa ensimmäisessä oppitunnissa.
Stdio tarkoittaa standard inputia ja outputia: virtoja, joita isäntä käyttää viestien vaihtamiseen
paikallisen palvelinprosessin kanssa.

1. [Rakenna ensimmäinen palvelimesi](01-first-server/README.md).
2. [Luo asiakas](02-client/README.md).
3. [Lisää asiakkaaseesi LLM](03-llm-client/README.md).
4. [Käytä palvelinta Visual Studio Codessa](04-vscode/README.md).
5. [Käytä paikallista stdio-siirtotapaa](05-stdio-server/README.md).
6. [Käytä Streamable HTTP:tä](06-http-streaming/README.md).
7. [Tarkastele palvelinta ja etsi virheitä](13-mcp-inspector/README.md).

Tutustu seuraavaksi aiheeseen [MCP:n tietoturva](../02-Security/README.md), sitten
[yksinkertaiseen todennukseen](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)ja
[Microsoft Entran tietoturvaan](../05-AdvancedTopics/mcp-security-entra/README.md).
Palaa sitten aiheisiin [testaus](08-testing/README.md) ja
[käyttöönotto](09-deployment/README.md), ja jatka sen jälkeen aiheeseen
[käytännön toteutus](../04-PracticalImplementation/README.md).

### Valinnaiset polut

Tutustu [Microsoft Foundry Toolkitiin](07-aitk/README.md) tai
[muihin MCP-isäntiin](12-mcp-hosts/README.md) sen jälkeen, kun osaat suorittaa paikallisen palvelimen.
Kokeile keskeisen oppimispolun jälkeen [palvelimen edistynyttä käyttöä](10-advanced/README.md),
[tilattomia pyyntöjä ja eksplisiittisiä kahvoja](17-stateless-core/README.md),
[käyttäjän monivaiheista syötettä](18-multi-round-trip/README.md) (mukaan lukien
URL-tila: kysy selaimessa paljastamatta tunnistetietoja),
[tilauksia ja muutostapahtumia](19-subscriptions/README.md),
[siirrä marraskuun vertaisversio ja varmista, mitä protokollaa käytettiin](20-migrate-legacy-peer/README.md), tai tutustu aiheeseen
[MCP Apps](15-mcp-apps/README.md). Nämä aiheet menevät aloittelijan oppimispolkua pidemmälle.

Erilliset Sampling-esimerkit on poistettu. Katso
[minne oppitunti 3.14 siirtyi](14-sampling/README.md): kysy käyttäjältä oppitunnissa 3.18 tai kutsu
mallia suoraan oppitunnissa 5.6.

**Valinnainen – edellyttää pilvipalvelua:** [Mikä on Foundry Toolbox?](16-foundry-toolbox/README.md)
luettelee Microsoft Foundry -työkalupakin työkalut. Se edellyttää Azuren (maksullisia resursseja)
eikä kuulu ilmaiseen aloittelijoiden oppimispolkuun.

Model Context Protocol (MCP) on avoin protokolla, joka standardoi tavan, jolla sovellukset tarjoavat kontekstia LLM-malleille. MCP:tä voi ajatella tekoälysovellusten USB-C-liitäntänä – se tarjoaa standardoidun tavan yhdistää tekoälymalleja eri tietolähteisiin ja työkaluihin.

## Oppimistavoitteet

Tämän oppitunnin lopuksi osaat:

- Määrittää MCP:n kehitysympäristöt kielellä C#, Javalla, Pythonilla, TypeScriptillä ja JavaScriptillä
- Rakentaa ja ottaa käyttöön MCP-palvelimia mukautetuilla ominaisuuksilla (kuten resursseilla, kehotteilla ja työkaluilla)
- Luoda isäntäsovelluksia, jotka muodostavat yhteyden MCP-palvelimiin
- Testata ja selvittää MCP-toteutusten ongelmia
- Ymmärtää yleiset määritysongelmat ja niiden ratkaisut
- Yhdistää MCP-toteutuksesi suosittuihin LLM-palveluihin

## MCP-ympäristön määrittäminen

Ennen kuin aloitat MCP:n käytön, on tärkeää valmistella kehitysympäristö ja ymmärtää peruskulku. Tässä osiossa käydään läpi alkuvaiheen määritysvaiheet, jotta MCP:n käytön aloittaminen sujuu mutkattomasti.

### Edellytykset

Ennen kuin aloitat MCP-kehityksen, varmista, että sinulla on:

- **Kehitysympäristö**: Valitsemallesi kielelle (C#, Java, Python, TypeScript tai JavaScript)
- **IDE/tai editori**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm tai mikä tahansa nykyaikainen koodieditori
- **Pakettienhallintaohjelmat**: NuGet, Maven/Gradle, pip tai npm/yarn
- **API-avaimet**: Vain esimerkkeihin, jotka kutsuvat ulkoista tekoälypalvelua; ensimmäinen
  paikallinen palvelin ja asiakas eivät tarvitse avainta. Älä tallenna avaimia lähdekoodivarastoon.


### Viralliset SDK:t

Tulevissa luvuissa esitellään Pythonilla, TypeScriptillä,
Javalla ja .NETillä toteutettuja ratkaisuja. Tässä ovat viralliset SDK:t.

MCP:n SDK-tuki `2026-07-28` otetaan käyttöön kielikohtaisesti, toisistaan riippumatta.
Tarkista ennen esimerkin suorittamista sen paketin versio ja SDK:n julkaisutiedot
tuetuista protokollaversioista. Katso
[virallinen SDK-luettelo](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – ylläpidetään yhteistyössä Microsoftin kanssa
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – ylläpidetään yhteistyössä Spring AI:n kanssa
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – virallinen TypeScript-toteutus
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – virallinen Python-toteutus (`MCPServer`, jonka nimi oli `FastMCP` ennen SDK 2.x -versiota)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – virallinen Kotlin-toteutus
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – ylläpidetään yhteistyössä Loopwork AI:n kanssa
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – virallinen Rust-toteutus
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) – virallinen Go-toteutus

## Testaa ymmärryksesi

1. Mitä eroa on MCP-asiakkaalla ja MCP-palvelimella?
2. Mikä siirtotapa käynnistää paikallisen palvelimen aliprosessina?
3. Mitä sinun pitäisi opiskella ennen kuin tarjoat palvelimen muiden käyttäjien käyttöön?

MCP-asiakas muodostaa yhteyden palvelimeen, joka tarjoaa ominaisuuksia, kuten työkaluja.
Stdio-siirtotapa käyttää paikallista aliprosessia. Tutustu tietoturvaosioon ennen
kuin asetat palvelimen muiden käyttöön.

## Keskeiset asiat

- MCP-kehitysympäristön määrittäminen on helppoa kielikohtaisten SDK:iden avulla
- MCP-palvelinten rakentamiseen kuuluu työkalujen luominen ja rekisteröiminen selkeine skeemoineen
- MCP-asiakkaat muodostavat yhteyden palvelimiin ja malleihin laajennettujen ominaisuuksien hyödyntämiseksi
- Testaus ja virheenkorjaus ovat olennaisia luotettavien MCP-toteutusten kannalta
- Käyttöönottovaihtoehdot ulottuvat paikallisesta kehityksestä pilvipohjaisiin ratkaisuihin

## Harjoittelu

Olemme koonneet esimerkkejä, jotka täydentävät tämän osion kaikkien lukujen harjoituksia. Lisäksi jokaisessa luvussa on omat harjoituksensa ja tehtävänsä

- [Java-laskin](./samples/java/calculator/README.md)
- [.NET-laskin](./samples/csharp/README.md)
- [JavaScript-laskin](./samples/javascript/README.md)
- [TypeScript-laskin](./samples/typescript/README.md)
- [Python-laskin](./samples/python/README.md)

## Lisäresurssit

- [Agenttien rakentaminen Model Context Protocolin avulla Azuressa](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Mitä seuraavaksi

Aloita ensimmäisestä oppitunnista: [Ensimmäisen MCP-palvelimesi luominen](01-first-server/README.md)

Inspectorin jälkeen jatka tietoturva- ja testausvaiheisiin
[oppimispolullasi](#your-learning-path) ennen kuin siirryt moduuliin 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->