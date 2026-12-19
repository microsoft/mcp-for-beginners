# Tapaustutkimus: Azure AI Travel Agents

## Yleiskatsaus

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
on moniagenttinen viitesovellus. Sen orkestroija tulkitsee matka
pyynnön ja kutsuu erikoistuneita työkaluja MCP-asiakkaiden kautta. MCP yhdenmukaistaa nämä
työkalujen väliset vuorovaikutukset; se ei itsessään orkestroi agentteja tai tallenna keskusteluja.

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Aika:** 20–40 minuuttia ilman käyttöönottoa, latauksia
ja pilvipalveluiden käyttöönottoa. Käy ensin läpi [dokumentaatiota käsittelevä tapaus](./docs-mcp/README.md)
. Tätä selvitystä varten tarvitaan selain ja linkitetty lähdekoodi; sovelluksen suorittaminen
on valinnaista.

Orkestroija *on* sovelluskoodia, joka koordinoi vaiheita. MCP-asiakas
yhdistää sovelluksen palvelimeen, joka tarjoaa työkaluksi kutsuttuja toimintoja.

Tämä kuvaus perustuu alkuperäisen projektin
[README-tiedostoon, versio c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
, joka tarkistettiin 3. joulukuuta 2026. Ulkoisen sovelluksen yhteensopivuutta
MCP 2026-07-28:n kanssa ei ole tässä varmennettu. Arkkitehtuurikuvaus ei todista protokollatukea tai
valmiutta tuotantokäyttöön.

## Oppimistavoitteet

- Erota sovelluksen orkestrointi MCP-työkalujen käytöstä.
- Seuraa käyttäjän pyyntöä erikoistuneiden palveluiden kautta takaisin käyttöliittymään.
- Vertaa orkestrointikehyksiä pitäen työkaluraja ennallaan.
- Tunnista, mihin käyttöönotto, identiteetti, mallin päättely ja havainnoitavuus kuuluvat.

## Arkkitehtuuri

![Matkasovelluksen käyttöliittymä, orkestroijat ja erikseen isännöidyt MCP-työkalupalvelimet](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Alkuperäisen sovelluksen dokumentaatiossa kuvataan kolme itsenäistä orkestrointivaihtoehtoa:
**LangChain.js**, **LlamaIndex.TS**, ja **Microsoft Agent Framework**. Kukin
orkestroija koordinoi agentteja ja MCP-asiakkaita. MCP-palvelimet toteutetaan
itsenäisesti Pythonilla, Node.js:llä, Javalla ja .NETillä.

Dokumentaatiossa mainitut agenttien vastuut ovat:

| Komponentti | Vastuu |
|---|---|
| Asiakkaan kyselyn ymmärtäminen | Poimi matkatoiveet käyttäjän pyynnöstä. |
| Kohdesuositus | Ehdota kohteita näiden toiveiden perusteella. |
| Matkasuunnitelman laatiminen | Kokoa matkasuunnitelma ja matkaohjelma. |
| Echo Ping | Tarjoa pieni MCP-palvelinesimerkki yhteystestaukseen. |

Kontit tukevat käyttöönottoa Azure Container Appsissa. Alkuperäisessä README-tiedostossa
kuvataan myös OpenTelemetry-instrumentointi ja Aspire Dashboard. Orkestroija,
mallipalveluntarjoaja ja MCP-palvelimet ovat erillisiä kokonaisuuksia: mallin
päätepisteen vaihtaminen ei edellytä työkalun syöteskeeman muuttamista.

Älä oleta, että kaikki käyttöönotot sisältävät Azure AI Searchin, että MCP
-palvelin hallitsee keskustelua tai että identiteettisäädöt ovat käytössä vain
siksi, että sovellus toimii Azuressa. Tarkista valitun alkuperäisen toteutusversion
ja käyttöönottokokoonpanon ominaisuudet.

## Seuraa matkustamiseen liittyvää pyyntöä

Tarkastellaan pyyntöä: ”Suunnittele kolmen päivän vierailu Pariisiin, johon sisältyy museoita ja joukkoliikennettä
.”

1. Käyttöliittymä lähettää pyynnön valitulle sovelluksen orkestroijalle.
2. Kyselyn ymmärtämisestä vastaava komponentti poimii kohteen, keston ja
   toiveet. Isäntä säilyttää tarvitsemansa keskustelutilan.
3. Orkestroija kutsuu MCP-asiakkaiden avulla sopivia kohde- ja
   matkasuunnitelmatyökaluja. Kukin palvelin validoi työkalun argumentit erikseen.
4. Orkestroija yhdistää työkalujen tulokset mallin tuottamaan sisältöön ja palauttaa suunnitelman
   käyttöliittymään.
5. Havainnoitavuus tallentaa yksittäiset kutsut, jotta virheet voidaan
   erottaa puutteellisesta tai tukemattomasta suosituksesta.

Tämä on dokumentoitujen komponenttien käsitteellinen jäljitys, ei tallennettu
suorituskerta. Matkasuositukset eivät ole vahvistettuja varauksia. Kaikki laajennukset, jotka tekevät varauksia
tai maksuja, edellyttävät nimenomaista hyväksyntää ja palvelinpuolen valtuutusta;
työkalujen huomautukset ovat vihjeitä, eivät käyttöoikeuksien valvontaa.

## Käytännön selvitys

Noudata alkuperäisen projektin
[asennus- ja arkkitehtuuriohjeita](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
valitun version osalta sen sijaan, että kopioisit vanhentuneen käyttöönottoskriptin.

1. Etsi linkitetystä README-tiedostosta arkkitehtuurikaavio ja valitse yksi
   orkestroija. Tunnista kaaviosta käyttöliittymä, orkestroija ja työkalupalvelimet.
2. Kirjaa Pariisia koskevan pyynnön kulkureitti käyttäjältä matkasuunnitelmapalveluun
   ja takaisin. Vertaa sitä [yllä olevaan käsitteelliseen jäljitykseen](#follow-a-travel-request).
3. Valinnainen: tutki valittua toteutusta ja jäljitä työkalun skeema sekä
   toteutus. Kirjaa sen syötteet, tulosteet, tietolähteet ja virheet.
4. Jos suoritat sen omassa ympäristössäsi, tarkista käytössä oleva protokollaversio.
   MCP 2026-07-28:ssa lähetä pyyntö, jossa on `2026-07-28` versio kohdassa
   `_meta` (esimerkiksi `server/discover`, ja tarkista sitten `supportedVersions`),
   luettele ja kutsu sitten vain luku -työkalua. Toimiva `initialize` kättely todistaa
   vain yhteentoimivuuden vanhan version kanssa, ei nykyisen protokollan tukea.
5. Vertaa samaa työkalurajaa toiseen orkestrointivaihtoehtoon. Erota
   kehyskohtainen tila protokollaviesteistä ja liiketoimintalogiikasta.

Alkuperäisen projektin paikallinen esikatselu käyttää Docker Model Runneria ja suurta mallia; se
ei kuulu tämän moduulin offline-tilassa suoritettavaan Python-testisarjaan. Azure-käyttöönotto voi luoda
maksullisia resursseja. Tarkista edellytykset, kustannusarviot, identiteettiasetukset
ja siivousohjeet ennen suorittamista.

Jos lähdekoodin polku on muuttunut, käytä yllä olevaa kiinnitetyn version README-tiedostoa sen sijaan, että olettaisit
uusimman haaran olevan sama. Jos paikallinen malli tai kontti ei käynnisty,
tarkista alkuperäisen projektin edellytykset ja lokit; kaavioharjoitus ei
edellytä käyttöönottoa.

## Testaa ymmärryksesi

Mikä komponentti koordinoi agentteja? Orkestroija; MCP välittää
asiakkaan ja palvelimen välisiä työkalupyyntöjä. Suositus ei ole vahvistettu varaus.
Varaustyökalun yhteydessä vaadi nimenomainen hyväksyntä ja valvo valtuutusta
palvelimella, älä pelkästään kehotteessa.

## Sovellettavat toimintamallit

Pidä orkestrointi sovelluksessa, tarjoa suppeat työkalurajapinnat ja
validoi tiedot palvelinrajalla. Käytä suojatuissa HTTP-työkaluissa pyyntökohtaista identiteettiä ja valtuutusta
sen sijaan, että luottaisit aiempaan yhteyteen tai
istuntotunnisteeseen. Suosi
[nykyistä MCP-valtuutusvirtaa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
suojatuilla etäpalvelimilla; hae stdio-tunnistetiedot ympäristöstä.

Nämä ovat toteutustasi koskevia suunnittelusuosituksia, eivät väitteitä siitä, että
jokainen alkuperäisen projektin toteutusversio jo noudattaisi niitä.

## Viitteet

- [Azure AI Travel Agents -lähdekoodi](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 -versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Paikallinen moderni MCP-dokumentaatioasiakas](./docs-mcp/solution/python/README.md)

## Seuraavaksi

- Edellinen: [Dokumentaation haku](./docs-mcp/README.md)
- Valinnainen seuraava tapaus: [Azure DevOps -kohteiden päivittäminen YouTubesta](./UpdateADOItemsFromYT.md)
- Takaisin: [Tapaustutkimusten yleiskatsaus](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->