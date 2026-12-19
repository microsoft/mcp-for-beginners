# Model Context Protocol (MCP) aloittelijoille

![MCP-for-beginners](../../translated_images/fi/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-osallistujat](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-ongelmat](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-pull requestit](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Pull requestit tervetulleita](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-seuraajat](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-haarukat](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-tähdet](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Tämä avoimen lähdekoodin oppimateriaali esittelee Model Context Protocolin (MCP) perusteet käytännön esimerkkien avulla useilla kielillä: .NET (C#), Java, TypeScript, JavaScript, Rust ja Python. Se on suunnattu kehittäjille ja keskittyy käytännön menetelmiin modulaaristen, skaalautuvien ja turvallisten tekoälytyönkulkujen rakentamiseksi. Aiheita ovat muun muassa ensimmäisen pyyntöpohjaisen palvelimen rakentaminen, palvelujen löytäminen, valtuutus, testaus, käyttöönotto, reititys ja skaalaus.

## Mitä opit

- Selittämään MCP-isäntien, -asiakkaiden ja -palvelinten toiminnan ja ominaisuudet.
- Selittämään, miten MCP:n tilaton, pyyntöpohjainen malli toimii: istuntoa ei tarvitse luoda, palvelimet kuvaavat itsensä komennolla `server/discover`, ja jokainen pyyntö sisältää omat metatietonsa.
- Rakentamaan ja testaamaan MCP-palvelimen sekä yhdistämään asiakkaan siihen.
- Soveltamaan tietoturvakäytäntöjä MCP-sovelluksiin.
- Käyttämään MCP:tä käytännön projekteissa ja tutustumaan edistyneisiin toimintamalleihin.

## Pikaopas

Tarvitset ohjelmoinnin perustiedot sekä seuraavat: [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)ja [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), joka sisältää npm:n.

1. Kloonaa tietovarasto ja avaa se VS Codessa:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Jos haluat ladata tietovaraston ilman käännöksiä, käytä sparse-checkout-ohjeita kohdassa [Monikielisyyden tuki](#multi-language-support).
2. Asenna ja käännä [ensimmäisen palvelimen TypeScript-esimerkki](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Suorita `npm run inspector` esimerkin ohjeiden mukaan. Käytä korjattua Inspector 2.18.0 -julkaisua, valitse moderni protokolla, muodosta yhteys ja kutsu toimintoa `add` parametreilla `1` ja `2`; tuloksen pitäisi olla `3`. [Inspector-oppaassa](./03-GettingStarted/13-mcp-inspector/README.md) kerrotaan työkalusta ja 2.17.0-version tietoturvatiedotteesta.

   Jos Inspector-paketti ei ole saatavilla käyttämästäsi rekisteristä, seuraa [lähdekoodista rakentamisen ohjeita](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)ja suorita sitten tämä komento esimerkin hakemistossa. Korvaa `<inspector-cli-path>` rakennetun CLI:n polulla:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Jatka [ensimmäisen palvelimen oppituntiin](./03-GettingStarted/01-first-server/README.md) ja [oppimispolkuun](#your-learning-journey). Jos haluat käyttää muuta kieltä, valitse [laskinesimerkki](#basic-mcp-calculator-samples), kuten [Python-laskin](./03-GettingStarted/samples/python/README.md).

## MCP-versio

Tämä oppimateriaali perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP käyttää päivämääriin perustuvia protokollaversioita. Lisätietoja on kohdissa [määrityksen versiointi](https://modelcontextprotocol.io/specification/versioning) ja [Mitä MCP:ssä on muuttunut](./01-CoreConcepts/mcp-2026-07-28.md) .

Versio `2026-07-28` poistaa käytöstä `initialize` kättelyn sekä `Mcp-Session-Id` protokollaistunnon. Istuntoa ei avata ennen työkalun kutsumista: jokainen pyyntö sisältää protokollaversion ja asiakkaan ominaisuudet, ja asiakas voi kutsua ensin toimintoa `server/discover` selvittääkseen, mitä palvelin tukee. Sovellukset voivat edelleen ylläpitää omaa tilaansa; MCP ei vain edellytä, että protokolla välittää sitä. Oppitunneilla, joilla vanha toiminta tarkoituksella säilytetään, se merkitään vanhentuneeksi.

## Nykytila

Moduulien 00–12 oppitunnit ja niiden omat esimerkit perustuvat 4. joulukuuta 2026 MCP-versioon `2026-07-28`. Oppitunneilla mainitut ulkoiset palvelimet, isännät ja palveluntarjoajat saattavat tukea muita versioita.

- **Automaattiset tarkistukset:** Työnkulku [Esimerkkien validointi](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([määritelmä](../../.github/workflows/samples-ci.yml)) läpäisi 60 työtä alustalla `main` commitissa `7977ad14`; yksi ehdollinen työ ohitettiin. Tarkistukset kattavat kielet Rust, Java, JavaScript ja TypeScript, .NET sekä Python. Osa töistä on yhteisiä testikokonaisuuksia, jotka kattavat useita esimerkkejä. Myöhemmät muutokset validoidaan omissa pull requesteissaan.
- **Mitä tarkistukset eivät todista:** Tarkistukset suorittavat koonti- ja testausvaiheet ilman verkkoyhteyttä. Ne eivät suorita kaikkia oppituntien koodikatkelmia eivätkä testaa käytössä olevia malli- tai pilvipalveluntarjoajia, kirjautumisprosesseja tai graafisia työkaluja. Tarkista kunkin oppitunnin esitiedoista vaiheet, joihin tarvitset omia tilejä tai resursseja.
- **Tiedot ja historia:** Materiaalin [muutoslokissa](./changelog.md) luetellaan muutokset päivämäärän mukaan. Seuraava raportti, [korjausraportti](./REMEDIATION_REPORT.md) , kuvaa tarkistuksen laajuuden ja jäljellä olevat puutteet, ja [auditointiraportti](./AUDIT_REPORT.md) on historiallinen 2. joulukuuta laadittu lähtötasoraportti.
- **Käännökset:** Vain englanninkielisiä tiedostoja päivitetään käsin. Käännetyt versiot tuotetaan automaattisesti, eivätkä ne välttämättä sisällä viimeisimpiä englanninkielisiin tiedostoihin tehtyjä muutoksia.

## Oppimispolkusi

Noudata näitä vaiheita järjestyksessä tai valitse aihe oppimateriaalin taulukosta.

1. **Ymmärrä:** Aloita seuraavista: [johdanto](./00-Introduction/README.md) ja [keskeiset käsitteet](./01-CoreConcepts/README.md).
2. **Rakenna:** Luo [ensimmäinen palvelin](./03-GettingStarted/01-first-server/README.md), [asiakas](./03-GettingStarted/02-client/README.md), ja [LLM-asiakas](./03-GettingStarted/03-llm-client/README.md). Tutustu sitten [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), ja [Inspectoriin](./03-GettingStarted/13-mcp-inspector/README.md). Halutessasi kokeile [Foundry Toolkitia](./03-GettingStarted/07-aitk/README.md) ja muita [MCP-isäntiä](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Suojaa:** Tutustu [tietoturvaan](./02-Security/README.md), [yksinkertaiseen todennukseen](./03-GettingStarted/11-simple-auth/README.md), [OAuthiin](./05-AdvancedTopics/mcp-oauth2-demo/README.md), ja [Microsoft Entra ID:hen](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Sovella:** Tutustu [testaukseen](./03-GettingStarted/08-testing/README.md), [käyttöönottoon](./03-GettingStarted/09-deployment/README.md), [käytännön toteutukseen](./04-PracticalImplementation/README.md), [parhaisiin käytäntöihin](./08-BestPractices/README.md), ja [tapaustutkimuksiin](./09-CaseStudy/README.md).
5. **Syvenny aiheisiin:** Valitse jäljellä olevista [edistyneistä aiheista](./05-AdvancedTopics/README.md), [yhteisön osallistumisesta](./06-CommunityContributions/README.md), [varhaisen käyttöönoton opeista](./07-LessonsfromEarlyAdoption/README.md), [työpajasta](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [tietokantalaboratorioista](./11-MCPServerHandsOnLabs/README.md), ja [työkaluista](./12-tooling/README.md). Halutessasi tutustu [palvelimen edistyneeseen käyttöön](./03-GettingStarted/10-advanced/README.md), [MRTR-elicitationiin](./05-AdvancedTopics/mcp-protocol-features/README.md), ja [MCP Appseihin](./03-GettingStarted/15-mcp-apps/README.md).

## Koko opetussuunnitelma

Ajat ovat likimääräisiä suunnitteluarvioita, eivät mitattuja kestoja, eivätkä ne sisällä asennusta, latauksia tai pilvipalvelujen käyttöönottoa. Numerointi helpottaa navigointia, eikä se tarkoita ylimääräisiä ajoitettuja oppitunteja. **Aloittelija** ei edellytä MCP-kokemusta; **keskitaso** edellyttää, että osaat rakentaa paikallisen työkalun; **edistynyt** edellyttää, että osaat suojata ja testata työkalun. Kunkin linkitetyn oppitunnin omat esitietovaatimukset on ilmoitettu erikseen.

| Moduuli | Aihe | Kuvaus | Linkki | Taso | Arvioitu aika |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP:n esittely | Yleiskatsaus Model Context Protocol -protokollaan ja sen merkitykseen tekoälyputkissa | [Lue lisää](./00-Introduction/README.md) | Aloittelija | 20–40 min |
| 0.1 | MCP-sanasto | Selkokieliset määritelmät isännistä, asiakkaista, palvelimista, etsinnästä, valtuutuksesta ja muista keskeisistä termeistä | [Sanasto](./00-Introduction/glossary.md) | Aloittelija | Viite |
| 01 | Keskeiset käsitteet selitettyinä | MCP:n keskeisten käsitteiden perusteellinen tarkastelu | [Lue lisää](./01-CoreConcepts/README.md) | Aloittelija | 20–40 min |
| 1.1 | Mikä MCP:ssä on muuttunut (2026-07-28) | Tilaton protokolla, Extensions-kehys ja nykyisen määrityksen vanhentuneet ominaisuudet | [Opas](./01-CoreConcepts/mcp-2026-07-28.md) | Aloittelija | 20–40 min |
| 02 | Tietoturva MCP:ssä | Tietoturvauhat ja parhaat käytännöt; yritysten tarkistuslistat ovat valinnaisia | [Lue lisää](./02-Security/README.md) | Aloittelija | 20–40 min |
| 2.1 | CIMD- ja DCR-valtuutus | Vertaa ensisijaista CIMD-rekisteröintiä vanhentuneeseen DCR-varamenettelyyn suojatun MCP-palvelimen avulla | [Esimerkki](./02-Security/samples/cimd-dcr-auth/README.md) | Edistynyt | 60–120 min |
| 03 | MCP:n käytön aloittaminen | Ympäristön määritys, peruspalvelimet/asiakkaat, integrointi | [Lue lisää](./03-GettingStarted/README.md) | Aloittelija | Navigointi |
| 3.1 | Ensimmäinen palvelin | Luo ensimmäinen MCP-palvelimesi | [Opas](./03-GettingStarted/01-first-server/README.md) | Aloittelija | 45–90 min |
| 3.2 | Ensimmäinen asiakas | Kehitä yksinkertainen MCP-asiakas | [Opas](./03-GettingStarted/02-client/README.md) | Aloittelija | 45–90 min |
| 3.3 | Asiakas ja LLM | Integroi suuria kielimalleja | [Opas](./03-GettingStarted/03-llm-client/README.md) | Aloittelija | 45–90 min |
| 3.4 | VS Code -integrointi | Käytä MCP-palvelimia VS Codessa | [Opas](./03-GettingStarted/04-vscode/README.md) | Aloittelija | 45–90 min |
| 3.5 | stdio-palvelin | Luo palvelimia stdio-siirtoa käyttäen | [Opas](./03-GettingStarted/05-stdio-server/README.md) | Aloittelija | 45–90 min |
| 3.6 | HTTP-suoratoisto | Toteuta HTTP-suoratoisto MCP:ssä | [Opas](./03-GettingStarted/06-http-streaming/README.md) | Aloittelija | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Käytä Microsoft Foundry Toolkitia MCP:n kanssa | [Opas](./03-GettingStarted/07-aitk/README.md) | Aloittelija | 45–90 min |
| 3.8 | Testaus | Testaa MCP-palvelimesi toteutus | [Opas](./03-GettingStarted/08-testing/README.md) | Keskitaso | 45–90 min |
| 3.9 | Käyttöönotto | Ota MCP-palvelimet käyttöön tuotantoympäristössä | [Opas](./03-GettingStarted/09-deployment/README.md) | Keskitaso | 60–120 min |
| 3.10 | Palvelimen edistynyt käyttö | Käytä edistyneitä palvelimia edistyneiden ominaisuuksien hyödyntämiseen ja arkkitehtuurin parantamiseen | [Opas](./03-GettingStarted/10-advanced/README.md) | Edistynyt | 60–120 min |
| 3.11 | Yksinkertainen todennus | Luku, jossa käsitellään todennusta alusta alkaen ja RBACia | [Opas](./03-GettingStarted/11-simple-auth/README.md) | Keskitaso | 60–120 min |
| 3.12 | MCP-isännät | Määritä Claude Desktop, Cursor, Cline ja muut MCP-isännät | [Opas](./03-GettingStarted/12-mcp-hosts/README.md) | Aloittelija | 45–90 min |
| 3.13 | MCP Inspector | Virheenjäljitä ja testaa MCP-palvelimia Inspector-työkalulla | [Opas](./03-GettingStarted/13-mcp-inspector/README.md) | Aloittelija | 30–45 min |
| 3.14 | Kysy käyttäjältä tai mallilta (siirretty) | Säilytetty vanhoja kirjanmerkkejä varten: kysy käyttäjältä kohdassa 3.18, kysy mallilta kohdassa 5.6 tai 3.3 | [Mihin seuraavaksi](./03-GettingStarted/14-sampling/README.md) | Viite | 5 min |
| 3.15 | MCP Apps | Rakenna MCP Appseja | [Opas](./03-GettingStarted/15-mcp-apps/README.md) | Edistynyt | 60–120 min |
| 3.16 | Mikä on Foundry Toolbox? | **Valinnainen – edellyttää pilvipalvelua.** Luettele Microsoft Foundry -työkalupakin työkalut MCP Inspectorin ja Pythonin avulla; edellyttää Azurea (maksulliset resurssit) | [Opas](./03-GettingStarted/16-foundry-toolbox/README.md) | Keskitaso | 30–45 min |
| 3.17 | Tilattomat pyynnöt ja eksplisiittiset kahvat | Löytäminen, metatiedot, kutsujakohtaiset korit ja kaksi replikkaa vuorottelevan reitityksen takana; Python, TypeScript, C#, sekä Java- ja Rust-porttaukset ydinvaihdosta | [Opas](./03-GettingStarted/17-stateless-core/README.md) | Keskitaso | 45–60 min |
| 3.18 | Monikierroksinen käyttäjän syöte | Elicitointi, nimenomainen suostumus, suojattu jatkotila ja turvalliset uudelleenyritykset; URL-tila kysyy selaimessa paljastamatta tunnistetietoja; Python, TypeScript, C#, sekä Java-asiakas URL-tilan vastaavuuden testaamiseen | [Opas](./03-GettingStarted/18-multi-round-trip/README.md) | Keskitaso | 45–60 min |
| 3.19 | Tilaukset ja muutosilmoitukset | Kuuntele muutoksia, kuittaa ne, suodata, kuuntele uudelleen katkenneen virran jälkeen ja poista uudelleenyritysten kaksoiskappaleet toimintoavaimella; Python | [Opas](./03-GettingStarted/19-subscriptions/README.md) | Keskitaso | 30–45 min |
| 3.20 | Marraskuisen vertaispalvelun migrointi | Tutki vanhoja ja uusia vertaispalvelimia, siirry varalle vain, kun se on sallittua, äläkä koskaan valtuutusvirheen yhteydessä; varmista verkkoliikenteen jäljityksellä, mikä versio suoritettiin; Python-harjoitus, jossa on migrointikortit Pythonille, TypeScriptille ja C:lle#, Javalle ja Rustille | [Opas](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Edistynyt | 60–75 min |
| 04 | Käytännön toteutus | SDK:t, virheenkorjaus, testaus ja uudelleenkäytettävät kehotesapluunat | [Lue lisää](./04-PracticalImplementation/README.md) | Keskitaso | 60–120 min |
| 4.1 | Sivutus | Suurten tulosjoukkojen käsittely kohdistinpohjaisella sivutuksella | [Opas](./04-PracticalImplementation/pagination/README.md) | Keskitaso | 45–90 min |
| 4.2 | Välimuistitus | Tallenna luettelo välimuistiin jakamatta vuokralaisen tietoja: `ttlMs`, `cacheScope`, yksityiset välimuistit valtuutuskontekstia kohden ja mitätöinti muutosten yhteydessä | [Opas](./04-PracticalImplementation/caching/README.md) | Keskitaso | 30–45 min |
| 05 | MCP:n edistyneet aiheet | Monimuotoinen tekoäly, skaalautuvuus, yrityskäyttö | [Lue lisää](./05-AdvancedTopics/README.md) | Edistynyt | Navigointi |
| 5.1 | Azure-integraatio | MCP-integraatio Azureen | [Opas](./05-AdvancedTopics/mcp-integration/README.md) | Edistynyt | 60–120 min |
| 5.2 | Monimuotoisuus | Työskentely useiden modaliteettien kanssa | [Opas](./05-AdvancedTopics/mcp-multi-modality/README.md) | Edistynyt | 60–120 min |
| 5.3 | OAuth2-demo | Toteuta OAuth2-todennus | [Opas](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Keskitaso | 60–120 min |
| 5.4 | Eksplisiittinen konteksti | Käytä argumentteja, resurssien URI-tunnisteita ja palvelimen luomia kahvoja; vanhentunut Roots-ominaisuus on poistumassa MCP:stä `2026-07-28` | [Opas](./05-AdvancedTopics/mcp-root-contexts/README.md) | Edistynyt | 60–120 min |
| 5.5 | Reititys | MCP-reititysstrategiat | [Opas](./05-AdvancedTopics/mcp-routing/README.md) | Edistynyt | 60–120 min |
| 5.6 | Kutsu mallia suoraan | Luo sisältöä suoraan mallipalvelun tarjoajalla kustannusrajoitukset ja erillinen suostumus huomioiden; vanhentunut Sampling-ominaisuus on poistumassa MCP:stä `2026-07-28` | [Opas](./05-AdvancedTopics/mcp-sampling/README.md) | Edistynyt | 60–120 min |
| 5.7 | Skaalaus | Skaalaa MCP-toteutuksia | [Opas](./05-AdvancedTopics/mcp-scaling/README.md) | Edistynyt | 60–120 min |
| 5.8 | Tietoturva | Tietoturvan edistyneet näkökohdat | [Opas](./05-AdvancedTopics/mcp-security/README.md) | Edistynyt | 60–120 min |
| 5.9 | Verkkohaku | Toteuta verkkohakutoiminnot | [Opas](./05-AdvancedTopics/web-search-mcp/README.md) | Edistynyt | 60–120 min |
| 5.10 | Reaaliaikainen suoratoisto | Toteuta reaaliaikainen suoratoisto | [Opas](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Edistynyt | 60–120 min |
| 5.11 | Reaaliaikainen haku | Toteuta reaaliaikainen haku | [Opas](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Edistynyt | 60–120 min |
| 5.12 | Entra ID -todennus | Todennus Microsoft Entra ID:llä | [Opas](./05-AdvancedTopics/mcp-security-entra/README.md) | Keskitaso | 60–120 min |
| 5.13 | Foundry-integraatio | Integroi Microsoft Foundryn kanssa | [Opas](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Edistynyt | 60–120 min |
| 5.14 | Kontekstin suunnittelu | Tehokkaan kontekstin suunnittelun menetelmät | [Opas](./05-AdvancedTopics/mcp-contextengineering/README.md) | Edistynyt | 60–120 min |
| 5.15 | MCP:n mukautettu siirtotapa | Mukautetut siirtotapatoteutukset | [Opas](./05-AdvancedTopics/mcp-transport/README.md) | Edistynyt | 60–120 min |
| 5.16 | Protokollan ominaisuudet | Edistymisilmoitukset, peruutus ja resurssimallit | [Opas](./05-AdvancedTopics/mcp-protocol-features/README.md) | Edistynyt | 60–120 min |
| 5.17 | Vastakkaisasettelu monen tekoälyagentin päättelyssä | Kaksi agenttia puolustaa vastakkaisia näkökulmia yhteisten MCP-työkalujen avulla; tuomariagentti arvioi tuloksen | [Opas](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Edistynyt | 60–120 min |
| 5.18 | Foundry Toolboxia käyttävä isännöity agentti | **Valinnainen – edellyttää pilvipalvelua.** Python- tai .NET-pohjainen isännöity agentti, joka käyttää Foundry Toolboxia sekä kutsujan puolen hyväksyntätarkistusta, versiolukitusta ja työkaluhakua; edellyttää Azurea (maksulliset resurssit) | [Opas](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Edistynyt | 60–90 min |
| 5.19 | Beetalaajennukset | **Valinnainen.** Vertaa Skills-, Server Cards- ja Events-ominaisuuksia niiden elinkaaren eri vaiheissa; suorita paikallinen Events-testiasetelma kyselytilassa | [Opas](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Edistynyt | 45–60 min |
| 5.20 | Tasks-laajennus | Palauta tehtävä, älä lupausta: ota käyttöön, kysy tilaa, anna syöte, peruuta ja jatka uudelleenkäynnistyksen jälkeen (Beetalaajennus); Python, C# | [Opas](./05-AdvancedTopics/mcp-tasks/README.md) | Edistynyt | 60–75 min |
| 5.21 | Yhdyskäytävän käytäntö | Valtuuta pyyntö, jonka yhdyskäytävä todellisuudessa välittää eteenpäin: tarkista reititys ja `Mcp-Param-*` otsakkeet suhteessa runkoon, valtuuta tunnisteen perusteella, korota käyttöoikeusalueita, välitä W3C-jäljityskonteksti ja yritä kadonneet kirjoitukset turvallisesti uudelleen; Python, TypeScript; valinnainen APIM-käytäntö | [Opas](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Edistynyt | 75–90 min |
| 5.22 | Yritystason todennus (valinnainen) | Kuka myönsi tämän tunnisteen ja kenelle? Vertaa käyttäjän delegointia, asiakastunnistetietoja (M2M) ja Enterprise-Managed Authorization ID-JAG -vaihtoa myöntäjän ja yleisön mukaan; käytössä vain paikalliset myöntäjät; Python, TypeScript | [Opas](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Edistynyt | 60–90 min |
| 06 | Yhteisön kontribuutiot | Näin osallistut MCP-ekosysteemin kehittämiseen | [Opas](./06-CommunityContributions/README.md) | Keskitaso | 20–40 min |
| 6.1 | Löytäminen ei tarkoita luottamusta | Vahvista rekisterimerkintä, lukitse työkalumäärittelyt ja pidä löytäminen erillään käyttöoikeuksista | [Opas](./06-CommunityContributions/discover-vs-trust/README.md) | Keskitaso | 45–60 min |
| 07 | Varhaisen käyttöönoton kokemuksia | Tosielämän toteutustarinoita | [Opas](./07-LessonsfromEarlyAdoption/README.md) | Keskitaso | 20–40 min |
| 7.1 | Microsoftin MCP-palvelimet | Tutustu Microsoftin MCP-palvelinesimerkkeihin | [Opas](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Keskitaso | 20–40 min |
| 08 | MCP:n parhaat käytännöt | Suorituskyky, vikasietoisuus ja palautumiskyky | [Opas](./08-BestPractices/README.md) | Keskitaso | 20–40 min |
| 8.1 | Luotettavuuden sivuprosessit | Tutustu luotettavuusmalleihin | [Opas](./08-BestPractices/reliability-sidecars/README.md) | Keskitaso | 60–120 min |
| 8.2 | Työkalujen suunnittelu | Suunnittele työkalut, jotka malli osaa valita ja joihin asiakas voi luottaa: rakenteiset tulokset, skeemarajoitukset ja lukitut määrittelyt | [Opas](./08-BestPractices/tool-design/README.md) | Keskitaso | 60–90 min |
| 09 | MCP-tapaustutkimukset | Käytännön toteutusesimerkkejä | [Opas](./09-CaseStudy/README.md) | Keskitaso | 20–40 min |
| 9.1 | Dokumentaation MCP-tapaustutkimus | Tutustu dokumentaatiopalvelimen käyttötapaukseen | [Opas](./09-CaseStudy/docs-mcp/README.md) | Keskitaso | 45–90 min |
| 10 | Käytännön työpaja | MCP-palvelimen rakentaminen Microsoft Foundry Toolkitillä | [Työpaja](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Keskitaso | Navigointi |
| 10.1 | Mallit ja agentit | Tutustu malleihin ja agentteihin | [Harjoitus 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Keskitaso | 45–90 min |
| 10.2 | Selainagentti | Yhdistä selainagentti | [Harjoitus 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Keskitaso | 45–90 min |
| 10.3 | Sääpalvelin | Rakenna sääpalvelin | [Harjoitus 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Keskitaso | 45–90 min |
| 10.4 | Kehitystyönkulku | Automatisoi Git- ja editorityönkulku | [Harjoitus 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Keskitaso | 45–90 min |
| 11 | MCP-palvelimen tietokantaintegraatio | Kattava 13 harjoituksen käytännön oppimispolku PostgreSQL-integraatioon | [Harjoitukset](./11-MCPServerHandsOnLabs/README.md) | Edistynyt | Navigointi |
| 11.1 | Johdanto | Yleiskatsaus MCP:hen tietokantaintegraation ja vähittäiskaupan analytiikan käyttötapauksen kautta | [Harjoitus 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Edistynyt | 45–90 min kukin |
| 11.2 | Ydinarkkitehtuuri | MCP-palvelimen arkkitehtuurin, tietokantakerrosten ja tietoturvamallien ymmärtäminen | [Harjoitus 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Edistynyt | 45–90 min kukin |
| 11.3 | Tietoturva ja usean vuokralaisen tuki | Rivitason tietoturva, todennus ja usean vuokralaisen tietojen käyttö | [Harjoitus 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Edistynyt | 45–90 min kukin |
| 11.4 | Ympäristön määritys | Kehitysympäristön, Dockerin ja Azure-resurssien käyttöönotto | [Harjoitus 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Edistynyt | 45–90 min kukin |
| 11.5 | Tietokannan suunnittelu | PostgreSQL:n käyttöönotto, vähittäiskaupan skeeman suunnittelu ja esimerkkidata | [Harjoitus 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Edistynyt | 45–90 min kukin |
| 11.6 | MCP-palvelimen toteutus | Tietokantaintegraatiolla varustetun palvelimen rakentaminen | [Harjoitus 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Edistynyt | 45–90 min kukin |
| 11.7 | Työkalujen kehitys | Tietokantakyselytyökalujen luominen ja skeeman introspektio | [Harjoitus 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Edistynyt | 45–90 min kukin |
| 11.8 | Semanttinen haku | Vektoriupotusten toteutus Azure OpenAIlla ja pgvectorilla | [Harjoitus 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Edistynyt | 45–90 min kukin |
| 11.9 | Testaus ja virheenkorjaus | Testausstrategiat, virheenkorjaustyökalut ja validointimenetelmät | [Harjoitus 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Edistynyt | 45–90 min kukin |
| 11.10 | VS Code -integraatio | VS Coden MCP-integraation ja tekoälychatin käytön määritys | [Harjoitus 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Edistynyt | 45–90 min kukin |
| 11.11 | Käyttöönoton strategiat | Docker-käyttöönotto, Azure Container Apps ja skaalausta koskevat näkökohdat | [Harjoitus 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Edistynyt | 45–90 min kukin |
| 11.11a | Kaksi todellista replikaa | **Valinnainen.** Suorita sama kutsu kahdessa replikaprosessissa yhteisellä tallennustilalla, käynnistä toinen uudelleen, yritä turvallisesti uudelleen ja yhdistä jäljitykset; valinnainen budjettirajoitettu Azure-malli | [Opas](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Edistynyt | 45–60 min |
| 11.12 | Valvonta | Application Insights, lokitus ja suorituskyvyn valvonta | [Harjoitus 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Edistynyt | 45–90 min kukin |
| 11.13 | Parhaat käytännöt | Suorituskyvyn optimointi, tietoturvan vahvistaminen ja tuotantovinkit | [Harjoitus 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Edistynyt | 45–90 min kukin |
| 12 | Työkalut | Yhdistä MCP-palvelimet isäntäsovelluksiin | [Opas](./12-tooling/README.md) | Keskitaso | 20–40 min |
| 12.1 | Copilot-sovellus | Käytä MCP-palvelimia Copilot-sovelluksessa | [Opas](./12-tooling/01-copilot-app/README.md) | Keskitaso | 45–90 min |

## Esimerkkikoodiprojektit

Aloita valitsemalla laskuriesimerkki ja tutustu sitten käytännön toteutuksiin.

### MCP-laskimen perusesimerkit

| Kieli | Kuvaus | Linkki |
|----------|-------------|------|
| C# | MCP-palvelinesimerkki | [Näytä koodi](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-laskin | [Näytä koodi](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-demo | [Näytä koodi](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-palvelin | [Näytä koodi](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-esimerkki | [Näytä koodi](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-esimerkki | [Näytä koodi](./03-GettingStarted/samples/rust/README.md) |

### Edistyneet MCP-toteutukset

| Kieli | Kuvaus | Linkki |
|----------|-------------|------|
| C# | Edistynyt esimerkki | [Näytä koodi](./04-PracticalImplementation/samples/csharp/README.md) |
| Java Springillä | Säilösovellusesimerkki | [Näytä koodi](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Edistynyt esimerkki | [Näytä koodi](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Monimutkainen toteutus | [Näytä koodi](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Säilöesimerkki | [Näytä koodi](./04-PracticalImplementation/samples/typescript/README.md) |

## Olennaista taustatietoa

MCP on protokolla: yhteinen joukko sääntöjä tiedon vaihtamiseen. MCP:n **isäntä** on sovellus, joka hallinnoi vuorovaikutusta mallin kanssa ja luo MCP- **asiakkaan** jokaiselle MCP- **palvelimelle** johon se muodostaa yhteyden. Kukin asiakas viestii täsmälleen yhden palvelimen kanssa. Palvelimet tarjoavat ominaisuuksia, kuten työkaluja, resursseja ja kehotteita. Itse malli ei ole MCP-asiakas.

## Apua ja resursseja

- Käytä [opinto-opasta](./study_guide.md) visuaalista yleiskatsausta ja ehdotettuja oppimispolkuja varten, [sanastoa](./00-Introduction/glossary.md) tuntemattomille termeille ja [muutoslokia](./changelog.md) opetussuunnitelman päivityksille.
- Liity [Microsoft Foundry Discordiin](https://discord.gg/nTYy5BXMWG) keskustellaksesi MCP:stä tai käy [Microsoft Foundryn kehittäjäfoorumilla](https://aka.ms/foundry/forum) antaaksesi tuote-palautetta ja ilmoittaaksesi virheistä.
- Tutustu [MCP-dokumentaatioon](https://modelcontextprotocol.io/) ja [MCP-yhteisöön](https://modelcontextprotocol.io/community/communication).

### Monikielinen tuki

#### Käännöksiä ylläpitää [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerian pidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [punjabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakki](../sk/README.md) | [sloveeni](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Kloonaa mieluummin paikallisesti?**
>
> Tässä repositoriossa on yli 50 käännöstä, mikä kasvattaa latauskokoa huomattavasti. Voit kloonata repositorion ilman käännöksiä käyttämällä sparse checkoutia:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Näin saat kaiken kurssin suorittamiseen tarvittavan huomattavasti nopeammalla latauksella.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Oppimisyhteisön hyväksi toimiminen

Tämä opetussuunnitelma kehittyy sinun kaltaistesi oppijoiden panoksen ansiosta! Olipa kyse kirjoitusvirheen korjaamisesta, selkeämmän selityksen ehdottamisesta tai uuden esimerkin lisäämisestä, panoksesi auttaa muita aloittelijoita onnistumaan.

Kiitos Microsoftin arvostetulle ammattilaiselle [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) koodiesimerkkien tekemisestä.

Osallistumisprosessi on suunniteltu vastaanottavaiseksi ja kannustavaksi. Useimmat osallistumiset edellyttävät Contributor License Agreement -sopimuksen hyväksymistä (CLA), mutta automatisoidut työkalut opastavat sinut sujuvasti prosessin läpi.

## 📜 Avoimen lähdekoodin oppimista

Koko opetussuunnitelma on saatavilla MIT- [LISENSSI](../../LICENSE)-lisenssillä, joten voit vapaasti käyttää, muokata ja jakaa sitä. Tämä tukee tavoitettamme tehdä MCP-tieto kaikkien kehittäjien saataville.
## 🤝 Osallistumisohjeet

Tämä projekti toivottaa tervetulleiksi ehdotukset ja osallistumisen. Useimmissa tapauksissa sinun on hyväksyttävä
Contributor License Agreement (CLA) ja vakuutettava, että sinulla on oikeus myöntää meille oikeudet ja että todella myönnät ne
käyttääksesi osallistumistasi. Lisätietoja on osoitteessa <https://cla.opensource.microsoft.com>.

Kun lähetät pull requestin, CLA-botti tarkistaa automaattisesti, onko sinun toimitettava
CLA, ja merkitsee pull requestin asianmukaisesti (esimerkiksi tilatarkistuksella tai kommentilla). Noudata vain botin
antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa repositorioissa, joissa käytämme CLA:ta.

Tämä projekti on ottanut käyttöön [Microsoftin avoimen lähdekoodin käytännesäännöt](https://opensource.microsoft.com/codeofconduct/).
Lisätietoja on [käytännesääntöjen usein kysytyissä kysymyksissä](https://opensource.microsoft.com/codeofconduct/faq/) tai
ota yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com) jos sinulla on muita kysymyksiä tai kommentteja.

---

*Oletko valmis aloittamaan MCP-matkasi? Aloita kurssilla [Moduuli 00 – Johdatus MCP:hen](./00-Introduction/README.md) ja ota ensimmäiset askeleesi Model Context Protocol -kehityksen maailmaan!*



## 🎒 Muita kursseja
Tiimimme tuottaa myös muita kursseja! Tutustu:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j aloittelijoille](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js aloittelijoille](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain aloittelijoille](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentit
[![AZD aloittelijoille](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge-tekoäly aloittelijoille](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP aloittelijoille](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoälyagentit aloittelijoille](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivisen tekoälyn sarja
[![Generatiivinen tekoäly aloittelijoille](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Perusopinnot
[![Koneoppiminen aloittelijoille](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datatiede aloittelijoille](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoäly aloittelijoille](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kyberturvallisuus aloittelijoille](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Verkkokehitys aloittelijoille](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Esineiden internet aloittelijoille](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-kehitys aloittelijoille](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sarja
[![Copilot tekoälyavusteiseen pariohjelmointiin](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-seikkailu](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->