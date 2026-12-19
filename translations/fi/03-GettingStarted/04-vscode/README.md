# MCP-palvelimen käyttäminen GitHub Copilotin Agent-tilassa

Tässä oppitunnissa käytetään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija. **Arvioitu kesto:** 45–90 minuuttia ilman käyttöönottoa.
**Edellytys:** [Luo asiakas](../02-client/README.md), paikallinen MCP
palvelin, Visual Studio Code ja GitHub Copilot -laajennus.
Harjoituksessa käytetään Node.js 26.14.0 LTS -versiota ja koko repositorion kloonia.

**Oppimispolku:** [Edellinen: Asiakas, jossa on LLM](../03-llm-client/README.md) |
[Seuraava: stdio-siirtotapa](../05-stdio-server/README.md).

Visual Studio Code ja GitHub Copilot muodostavat MCP-isännän. Isäntä luo
MCP-asiakkaan jokaiselle palvelimelle, jolloin kyseisen palvelimen työkalut ovat käytettävissä
editorissasi. Esimerkiksi GitHub MCP -palvelin voi mahdollistaa GitHubin käytön
kehotteiden avulla sen sijaan, että kirjoittaisit kaikki komennot päätteeseen.

## Yleiskatsaus

Tässä oppitunnissa käsitellään MCP-palvelimen yhdistämistä Copilot-istuntoon
Visual Studio Codessa.

## Oppimistavoitteet

Oppitunnin lopuksi osaat:

- Käyttää MCP-palvelinta Visual Studio Coden kautta.
- Suorittaa ominaisuuksia, kuten työkaluja, GitHub Copilotin kautta.
- Määrittää Visual Studio Coden löytämään MCP-palvelimesi ja hallitsemaan sitä.

## Käyttö

Lisää palvelin Copilot-istuntoon VS Coden käyttöliittymän avulla. Tarkista
palvelimen komento ja käyttöoikeudet ennen sen käynnistämistä.

### Aiemmat käyttöliittymäesimerkit

Nämä kuvakaappaukset havainnollistavat aiempaa käyttöliittymää. Noudata alla olevia
nykyisiä Copilot-istuntoja koskevia ohjeita.

![Aiempi chat-tilan valikko, jossa Agent on valittuna.](../../../../translated_images/fi/chat-mode-agent.729a22473f822216.webp)
![Aiempi työkaluvalitsin, jossa näkyvät fetch- ja memory-palvelimen työkalut.](../../../../translated_images/fi/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Aiempi palvelinluettelo, jossa fetch- ja memory-palvelimet näkyvät pysäytettyinä.](../../../../translated_images/fi/mcp-list-servers.fce89eefe3f30032.webp)

Käsittelemme visuaalisen käyttöliittymän käyttöä tarkemmin seuraavissa osioissa.

## Lähestymistapa

Näin lähestymme asiaa yleisellä tasolla:

- Määritä tiedosto, jonka avulla MCP-palvelin löydetään.
- Käynnistä/ja muodosta yhteys kyseiseen palvelimeen, jotta se luettelee toimintonsa.
- Käytä näitä toimintoja GitHub Copilot Chatin käyttöliittymän kautta.

Nyt kun ymmärrämme työnkulun, kokeillaan MCP-palvelimen käyttöä Visual Studio Codessa harjoituksen avulla.

## Harjoitus: Palvelimen käyttäminen

Tässä harjoituksessa määritämme Visual Studio Coden löytämään MCP-palvelimesi, jotta sitä voidaan käyttää GitHub Copilot Chatin käyttöliittymästä.

### -1- Palvelimen rakentaminen

Tässä esimerkissä oletetaan, että olet avannut tämän repositorion VS Codessa. Esimerkki käynnistää
[TypeScriptin ensimmäisen palvelimen](../01-first-server/solution/typescript/README.md).
Rakenna palvelin ensin sen omassa projektikansiossa:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Palvelimen lisääminen Copilotiin

1. Valitse VS Coden chat-istunnossa **Copilot** istunnon kohteeksi.
1. Avaa komentopaletti, suorita komento **MCP: Add Server**, ja valitse **Command
   (stdio)**.
1. Kirjoita `node` ja sen jälkeen rakennetun tiedoston absoluuttinen polku
   `01-first-server/solution/typescript/build/index.js` työkopiossasi.
   Laita polku lainausmerkkeihin, jos se sisältää välilyöntejä.
1. Anna palvelimelle nimi `hello-mcp`, ja valitse **Global** > **Copilot Global**.
   Tarkista palvelimen luottamuskehote ennen sen hyväksymistä.

Ohjatussa käyttöönotossa käytetään Copilotin natiivia määritystä. Vanhempi
`.vscode/mcp.json` `servers` muoto on editorin hallinnoima, ja se kuuluu
vanhentuneeseen Local harness -ympäristöön; kelvolliset aiemmat merkinnät voidaan välittää eteenpäin, mutta
sitä ei pidä käyttää uuden Copilot-käyttöönoton oletuksena. Katso
[määritysviite](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
työtilan jakamista ja yhteensopivuutta koskevat tiedot.

### -3- Työkalun suorittaminen

1. Pyydä Copilotia käyttämään `hello-mcp` yhteenlaskutyökalua lukujen 22 ja 1 laskemiseen.
1. Tarkista työkalukutsu ja hyväksy se, jos niin pyydetään. Tarkista työkalukutsun tiedot
   varmistaaksesi, että käytössä oli `add` työkalu ja että se palautti arvon 23.

Jos palvelin ei käynnisty, tarkista absoluuttinen polku, varmista, että `node` on
PATH-muuttujassasi, ja tarkista palvelimen tuloste komennolla **MCP: List Servers**. Lisäohjeita saat
kohdasta [MCP-ongelmien vianmääritys](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Tehtävä

Lisää palvelin Copilotiin, kutsu sen `add` työkalua ja tarkastele tulosta.
Poista palvelin käytöstä, kun et enää tarvitse sitä.

## Ratkaisu

[Ratkaisu](./solution/README.md)

## Keskeiset asiat

Tämän luvun keskeiset asiat ovat seuraavat:

- Visual Studio Code ja GitHub Copilot muodostavat isännän, joka luo asiakkaan
  jokaiselle yhdistämälleen MCP-palvelimelle.
- Palvelinten kanssa toimitaan GitHub Copilot Chatin käyttöliittymän kautta.
- Copilotin natiivi määritys eroaa vanhemmasta, editorin hallinnoimasta muodosta.
  Älä lisää API-avaimia jaettuihin määritystiedostoihin.

## Testaa ymmärryksesi

Miksi työkalukutsu kannattaa tarkistaa chat-vastauksen lisäksi? Työkalukutsun tiedot
näyttävät, mitä MCP-työkalua kutsuttiin ja mitä se palautti.

## Esimerkit

- [Java-laskin](../samples/java/calculator/README.md)
- [.NET-laskin](../samples/csharp/README.md)
- [JavaScript-laskin](../samples/javascript/README.md)
- [TypeScript-laskin](../samples/typescript/README.md)
- [Python-laskin](../samples/python/README.md)

## Lisäresurssit

- [Visual Studion dokumentaatio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Seuraavaksi

- Seuraava: [stdio-palvelimen luominen](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->