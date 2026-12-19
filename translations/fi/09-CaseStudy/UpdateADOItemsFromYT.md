# Tapaustutkimus: Azure DevOps -kohteiden päivittäminen YouTube-tiedoilla MCP:n avulla

> **Vastuuvapauslauseke:** Verkossa on jo työkaluja ja raportteja, joilla Azure DevOps -kohteiden päivittäminen esimerkiksi YouTuben kaltaisten alustojen tiedoilla voidaan automatisoida. Seuraava skenaario on vain esimerkkikäyttötapaus, jonka tarkoituksena on havainnollistaa, miten MCP-työkaluja voidaan käyttää automatisointi- ja integraatiotehtävissä.

## Yleiskatsaus

Tässä tapaustutkimuksessa esitellään yksi esimerkki siitä, miten Model Context Protocol (MCP) ja sen työkaluja voidaan käyttää Azure DevOpsin (ADO) työkohteiden päivittämisen automatisointiin verkkolähteistä, kuten YouTubesta, peräisin olevilla tiedoilla. Kuvattu skenaario havainnollistaa vain osaa näiden työkalujen laajemmista mahdollisuuksista, ja niitä voidaan mukauttaa moniin samankaltaisiin automatisointitarpeisiin.

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Kesto:** 20–40 minuuttia, käyttöönottoon ja
määritykseen kuluvaa aikaa lukuun ottamatta. Suorita [dokumentaatiotapaus](./docs-mcp/README.md) ja
tutustu [MCP:n tietoturvaan](../02-Security/README.md). Alla oleva harjoitus on
paperilla tehtävä suunnitteluharjoitus: tilejä tai muokkauksia ei tarvita. Työkohde on
Azure DevOps -tietue, ja sen revisio ilmaisee luetun version.

## Oppimistavoitteet

- Jäljitä tietojen kulku työkohteesta selaintyökalun kautta ehdotettuun muokkaukseen.
- Selitä, miksi hyväksyntä ja revisiotarkistukset ovat tärkeitä kirjoitustoiminnossa.

Tässä esimerkissä edustaja seuraa verkkotapahtumia ADO-kohteiden avulla. Kukin kohde sisältää YouTube-videon URL-osoitteen. MCP-työkaluja hyödyntämällä edustaja voi pitää ADO-kohteet ajan tasalla uusimmilla videotiedoilla, kuten katselukerroilla, toistettavalla ja automatisoidulla tavalla. Tätä lähestymistapaa voidaan soveltaa myös muihin käyttötapauksiin, joissa verkkolähteistä saatuja tietoja täytyy integroida ADOon tai muihin järjestelmiin.

## Skenaario

Edustaja vastaa verkkotapahtumien ja yhteisötilaisuuksien vaikutusten seuraamisesta. Kukin tilaisuus kirjataan työkohteeksi DevRel-projektiin, ja työkohteessa on kenttä YouTube-videon URL-osoitetta varten. Jotta tilaisuuden tavoittavuudesta voidaan raportoida tarkasti, edustajan täytyy päivittää ADO-kohteeseen videon nykyinen katselukertojen määrä ja päivämäärä, jolloin tieto haettiin.

## Käytetyt työkalut

Tämä on käsitteellinen ulkoisen palvelun työnkulku, ei suoritettava esimerkki.
Niiden tukea kohdeprotokollan versiolle ei ole tässä vahvistettu.
Noudata niiden käyttöönotto-ohjeita ja varmista yhteensopivuus ennen yhteyden muodostamista.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Mahdollistaa ADO-työkohteiden ohjelmallisen käytön ja päivittämisen MCP:n kautta.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatisoi selaintoimintoja, joilla verkkosivuilta, kuten YouTube-videoiden tilastoista, poimitaan reaaliaikaisia tietoja.

## Työnkulku vaihe vaiheelta

1. **Tunnista ADO-kohde**: Aloita ADO-työkohteen tunnuksesta (esim. 1234) DevRel-projektissa.
2. **Hae YouTube-URL-osoite**: Hae YouTube-URL-osoite työkohteesta Azure DevOps MCP -työkalulla.
3. **Poimi videon katselukerrat**: Siirry Playwright MCP -työkalulla YouTube-URL-osoitteeseen ja poimi nykyinen katselukertojen määrä.
4. **Tarkista ja päivitä ADO-kohde**: Näytä haettu määrä, lähteen URL-osoite,
   haun aikaleima ja ehdotettu kenttämuutos hyväksyttäväksi ennen kirjoittamista
   Azure DevOps -työkalun kautta. Säilytä työkohteen asiaankuulumaton sisältö ja
   käytä API:n revisiotarkistusta, jotta et korvaa samanaikaisia muokkauksia. Jos
   katselukertojen määrää ei voida lukea luotettavasti, ilmoita sen olevan saatavilla olematon sen sijaan, että
   keksisit arvon tai kirjoittaisit nollan.

## Esimerkkikehote

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid-virtauskaavio

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Tekninen toteutus

- **Orkestrointi**: Isäntäsovellus tai agentti koordinoi erillisiä MCP-asiakkaita
  Azure DevOpsia ja Playwrightia varten. MCP tarjoaa pääsyn kunkin palvelimen
  työkaluihin; se ei itse ajoita työnkulkuja eikä tee yhdestä palvelimesta orkestroijaa.
- **Luottamusraja**: Käsittele verkkosivuja ja työkohteiden tekstiä epäluotettavana datana,
  älä ohjeina. Rajoita selaimen navigointi odotettuun julkiseen videolähteeseen
  ja myönnä vain hyväksytyn muokkauksen edellyttämät työkohdeoikeudet.
- **Automatisointi**: Prosessi voidaan käynnistää manuaalisesti tai ajoittaa suoritettavaksi säännöllisin väliajoin, jotta ADO-kohteet pysyvät ajan tasalla.
- **Laajennettavuus**: Samaa mallia voidaan laajentaa päivittämään ADO-kohteita muilla verkkotiedoilla, (esim. tykkäyksillä ja kommenteilla) tai muilta alustoilta.

## Harjoitus ja tarkistus

Kirjoita ehdotettu päivitys kohteelle ilman yhteyttä kumpaankaan palveluun `1234`:
ja sisällytä siihen lähteen URL-osoite, havaittu määrä, sen hakuajankohta ja kohteen
revisio. Käytä keksittyjä arvoja ja merkitse ne keksityiksi. Jos määrä puuttuu,
ehdotuksessasi tulee lukea ”ei saatavilla”, eikä päivitystä tule tehdä. Jos revisio
on muuttunut lukemisen jälkeen, lue kohde uudelleen ja pyydä hyväksyntä tarkistetulle ehdotukselle.
Jos toteutat tämän valinnaisesti reaaliajassa, varmista, että valittu työkalu tukee
revisiotarkistusta ennen kirjoitusten sallimista; jos se ei tue sitä, älä tee
suojaamatonta päivitystä.

## Yhteenveto

- **Tehokkuus**: Vähentää edustajien manuaalista työtä automatisoimalla videomittareiden hakemisen ja päivittämisen.
- **Tarkkuustavoite**: Kirjaa havaittu määrä ja hakuajankohta sen sijaan, että
  väittäisit mittarin olevan täsmällinen ja reaaliaikainen. Sivun asettelun muutokset, lyhennetyt määrät ja
  puuttuva sisältö voivat estää tietojen poiminnan; suosi valtuutettua rakenteista
  data-APIa, jos sellainen on saatavilla.
- **Toistettavuus**: Tarjoaa uudelleenkäytettävän työnkulun vastaaviin tapauksiin, joissa käytetään muita tietolähteitä tai mittareita.

## Lähteet

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Seuraavaksi

- Edellinen valinnainen tapaus: [Matkatoimistot](./travelagentsample.md)
- Seuraava valinnainen tapaus: [API Management](./apimsample.md)
- Takaisin: [Tapaustutkimusten yleiskatsaus](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->