# MCP for Beginners -opas

Käy läpi viisi vaihetta MCP:n ymmärtämisestä oman integraation rakentamiseen, suojaamiseen ja soveltamiseen
omaa integraatiota. Aloita [pää-README-tiedostosta](./README.md), käytä alla olevaa oppituntikarttaa
opintojen suunnitteluun ja pidä
[sanasto](./00-Introduction/glossary.md) lähellä tuntemattomia termejä varten.

Tämä oppitunti perustuu [MCP:n määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Määritys ja linkitetyt opetussuunnitelman aloituskohdat tarkistettiin
3. joulukuuta 2026. Oppitunnin kohderevisio ei takaa, että kaikki
ulkoiset palvelimet tai palvelut tukevat sitä; noudata oppitunnin yhteensopivuusohjeita.

## Valitse polkusi

- **Uusi MCP:n parissa:** Aloita kohdasta [Ymmärrä](#stage-1-understand), suorita sitten
  [Rakenna](#stage-2-build), [Suojaa](#stage-3-secure)ja
  [Sovella](#stage-4-apply) ennen kuin valitset [Syvenny](#stage-5-go-further) aiheen.
- **Valinnainen pikapolku:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Arvioitu kesto 180–345 minuuttia (noin 3–6 tuntia), käyttöönottoa lukuun ottamatta.** Tällä reitillä
  ohitetaan Rakenna-oppitunnit; palaa niihin [vaiheesta 2](#stage-2-build) ennen kuin
  turvaudut LLM-asiakkaisiin, isäntäintegraatioihin tai etäsiirtoihin.
- **Olet jo rakentanut paikallisen palvelimen:** Tarkista Ymmärrä- ja Rakenna-vaiheiden tavoitteet,
  ja siirry sitten Suojaa-vaiheeseen. Valitse yksi kieli, älä kaikkia toteutuksia.
- **Tutustut ilman pilvipalvelun käyttöoikeutta:** Käy läpi Ymmärrä sekä paikallisen
  palvelimen/ja asiakkaan harjoitukset Rakenna-vaiheessa. Mallipalvelun tarjoajan, identiteetintarjoajan ja
  käyttöönoton harjoituksilla on erilliset esitietovaatimukset; älä ota palveluja käyttöön
  vain opetussuunnitelman lukemista varten.

## Ennen aloittamista

Ymmärrä-vaihe ei edellytä MCP-kokemusta tai pilvitiliä. Rakenna-vaihetta varten osaat
muokata tiedostoa ja suorittaa päätekomennon yhdellä tuetuista kielistä.
Käytä [Aloitusohjeita](./03-GettingStarted/README.md) valmistellaksesi kyseisen kielen
suoritusympäristön, pakettienhallinnan ja editorin. Kunkin esimerkin README sisältää omat
riippuvuutensa ja komentonsa.

Isäntä [hallinnoi mallin käyttöoikeuksia ja käyttöoikeuksia;](./00-Introduction/glossary.md#host) sen
asiakkaat [viestivät](./00-Introduction/glossary.md#client) palvelimien
[kanssa](./00-Introduction/glossary.md#server). Malli voi ehdottaa
[työkalun](./00-Introduction/glossary.md#tool) kutsua, mutta se ei ole MCP-asiakas.
Aloita paikallisella laskimella, ennen kuin yhdistät oikeita tietoja tai kirjoitusoikeuksia sisältäviä työkaluja.

**Tasot kuvaavat aloitustaitoja:** Aloittelija tarkoittaa, ettei aiempaa MCP-kokemusta ole;
keskitaso tarkoittaa, että osaat rakentaa ja tarkastella paikallista työkalua; edistynyt tarkoittaa, että
osaat myös testata sitä ja selittää sen valtuutuksen rajat.

**Kaikki ajat ovat suunnitteluarvioita, eivät mitattuja suoritus­aikoja.** Varaa
20–40 minuuttia käsitteen tai tapaustutkimuksen lukemiseen, 45–90 minuuttia tavalliseen
käytännön oppituntiin ja 60–120 minuuttia edistyneeseen integraatioon. Poikkeukset on
merkitty alla. Aikoihin eivät sisälly suoritusympäristön asennus, lataukset, pilvipalvelujen käyttöönotto
eivätkä vianmääritys. Navigointihakemistot ja vaihtoehtoiset kieliratkaisut
eivät ole ylimääräisiä ajastettuja oppitunteja.

## Viisivaiheinen oppimispolku

| Vaihe | Tavoite | Voit siirtyä eteenpäin, kun osaat... |
| --- | --- | --- |
| [1. Ymmärrä](#stage-1-understand) | Selitä protokolla ja sen rajat | Erottaa isännän, asiakkaan, palvelimen, työkalun, resurssin ja kehotteen. |
| [2. Rakenna](#stage-2-build) | Käynnistää ja tarkastella paikallista palvelinta ja asiakasta | Kutsua työkalua, tarkastella sen argumentteja ja tulosta sekä selittää siirtotavan. |
| [3. Suojaa](#stage-3-secure) | Suojata käyttöoikeudet ennen integraation jakamista | Erottaa todennus valtuutuksesta ja hylätä luvattoman toiminnon. |
| [4. Sovella](#stage-4-apply) | Testata ja käyttää integraatiota todellisessa tilanteessa | Osoittaa testin läpäisy, selittää virhe ja perustella käyttöönoton hallintakeinot. |
| [5. Syvenny](#stage-5-go-further) | Valita erikoistumisala tai osallistua kehitykseen | Suorittaa valittu haara ja dokumentoida sen oletukset ja rajoitukset. |

Jokaisella oppitunnilla on yksi **ensisijainen vaihe** alla. Kansioiden numerointi pysyy samana:
oppimisjärjestys ei ole pelkkä hakemistojärjestys. Tukiesimerkkien ja ratkaisujen
README-tiedostot kuuluvat samaan vaiheeseen kuin niiden pääoppitunti. Viitteisiin ja
sanastoon voi palata missä tahansa vaiheessa.

## Vaihe 1: Ymmärrä

**Lähtötaso:** Ei MCP-kokemusta. **Taso:** Aloittelija.
Lue tässä järjestyksessä; käytä sanastoa apuna äläkä ulkoa opetteluun.

| Järjestys | Oppitunti | Arvioitu kesto |
| --- | --- | --- |
| 1 | [00 Johdanto](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Keskeiset käsitteet](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Vuoden 2026-07-28 määritys](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Tarkistuspiste:** Kuvaile, miten isäntä käyttää asiakasta palvelimen kutsumiseen, ja anna
yksi esimerkki kustakin: [resurssista](./00-Introduction/glossary.md#resource),
[kehotteesta](./00-Introduction/glossary.md#prompt)ja työkalusta. Selitä, miksi työkalun
kuvaus ei anna lupaa sen suorittamiseen. Jatka Rakenna-vaiheeseen.

## Vaihe 2: Rakenna

**Lähtötaso:** Ymmärrä-vaiheen tarkistuspiste ja yksi määritetty ohjelmointiympäristö.
**Taso:** Aloittelija. Aloita
[ympäristön käyttöönotosta](./03-GettingStarted/README.md), ja noudata sitten perusjärjestystä.
LLM-asiakas edellyttää kyseisessä oppitunnissa kuvattua palveluntarjoajan määritystä;
älä tallenna tunnistetietoja lähdetiedostoihin.

| Järjestys | Oppitunti | Arvioitu kesto |
| --- | --- | --- |
| 1 | [03.01 Ensimmäinen palvelimesi](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Asiakas](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Asiakas LLM:n kanssa](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 VS Code -integraatio](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 stdio-siirtotapa](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Valinnainen | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Valinnainen | [03.12 MCP-isäntien määrittäminen](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Valinnainen – edellyttää pilvipalvelua | [03.16 Mikä on Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, maksulliset resurssit) | 30–45 min |

Kohdan 03.02 [täydelliset asiakasesimerkit](./03-GettingStarted/02-client/complete_examples.md)
ovat valinnaista lisämateriaalia, eivät uusi ajastettu perusvaihe.

Valinnaiset oppitunnit ovat vaihtoehtoista isännän/työkalujen käyttöh harjoittelua, eivät kaikkien myöhempien oppituntien esitietovaatimuksia
. Noudata niissä lueteltuja editori- ja tilivaatimuksia.
Jos sinulla ei ole mallipalvelun tarjoajan tiliä, suorita ensin paikallisen palvelimen/asiakas-
ja siirtotapaharjoitukset ja palaa LLM-harjoitukseen myöhemmin.

Käytä Inspectoria varten korjattua versiota 2.18.0 ja valitse moderni protokolla.
Jos rekisterissäsi ei ole kyseistä versiota,
[Inspector-opas](./03-GettingStarted/13-mcp-inspector/README.md) sisältää linkin
lähdekoodista rakennettavaan CLI-vaihtoehtoon. Älä käytä tilalla ongelmallista versiota 2.17.0.

**Tarkistuspiste:** Tee laskinkutsu asiakkaasi kautta, tarkastele tulosta
ja selitä [stdio](./00-Introduction/glossary.md#stdio) verrattuna
[Streamable HTTP:hen](./00-Introduction/glossary.md#streamable-http).
Harjoittele paikallisia tarkistuksia kohdasta [03.08 Testaus](./03-GettingStarted/08-testing/README.md)
jo nyt, jos siitä on apua; sen ensisijainen vaihe on Sovella. Pidä todentamattomat esimerkit paikallisina,
ja jatka sitten Suojaa-vaiheeseen ennen arkaluonteisten tietojen käyttöä tai palvelimen jakamista.

## Vaihe 3: Suojaa

**Lähtötaso:** Rakenna-vaiheen tarkistuspiste. **Taso:** Keskitaso käytännön työssä;
tietoturvakatsaus sopii aloittelijoille. Tukimateriaalien tasot on
merkitty erikseen alla.
Lue katsaus ennen tunnistetietojen lisäämistä sovellukseesi.

| Järjestys | Oppitunti | Arvioitu kesto |
| --- | --- | --- |
| 1 | [02 Tietoturvakatsaus](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Yksinkertainen todennus](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 OAuth-valtuutus](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Entra-harjoitus edellyttää vuokraajan/sovellusmääritystä, joka kuvataan sen
README-tiedostossa. Voit lukea suunnitelman ottamatta mitään käyttöön, jos sinulla ei ole tarvittavia käyttöoikeuksia.
Perustason todennus tai erillinen
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) esittely ei korvaa
MCP:n HTTP-valtuutusvirtaa.

Käytä näitä tukimateriaaleja tarpeen mukaan; ne kaikki kuuluvat Suojaa-vaiheeseen. Yritystason
tarkistuslistat ovat valinnaisia viitteitä, eivät paikallisen palvelimen ensimmäisen käyttöönoton esitietovaatimuksia.

| Lukeminen tai harjoitus | Taso | Arvioitu kesto |
| --- | --- | --- |
| [Tietoturvan parhaat käytännöt](./02-Security/mcp-security-best-practices.md) | Keskitasosta edistyneeseen | 30 min |
| [Tietoturvan hallintakeinot](./02-Security/mcp-security-controls.md) | Edistynyt | 40 min |
| [Parhaiden käytäntöjen pikaopas](./02-Security/mcp-best-practices.md) | Keskitaso | 30 min |
| [Azure Content Safety -käsitteet](./02-Security/azure-content-safety.md) | Aloittelijasta keskitasoon | 20 min |
| [Azure Content Safety -toteutus](./02-Security/azure-content-safety-implementation.md) (suunnitteluviite) | Keskitaso | 20 min |
| [CIMD:n ja vanhan DCR:n vertailu](./02-Security/samples/cimd-dcr-auth/README.md) | Edistynyt | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) kuvaa
asiakkaan metatietoja; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
on käytöstä poistettu vaihtoehtoinen rekisteröintitapa.

**Tarkistuspiste:** Selitä [todennus](./00-Introduction/glossary.md#authentication)
verrattuna [valtuutukseen](./00-Introduction/glossary.md#authorization), tunnista
mille palvelulle käyttöoikeustunniste on tarkoitettu ja osoita paikallisessa harjoituksessasi, että
luvattomasta pyynnöstä kieltäydytään. OAuth- ja Entra-oppitunnit kuuluvat
tähän, vaikka ne on tallennettu moduuliin 05. Palaa niihin ennen
käyttöönotto-oppituntia ja kaikkia identiteetistä riippuvaisia Syvenny-vaiheen integraatioita.

## Vaihe 4: Sovella

**Lähtötaso:** Suojaa-vaiheen tarkistuspiste. **Taso:** Keskitaso.
Palaa moduuliin 03 testausta ja käyttöönottoa varten ja sovella sitten taitoja
moduulissa 04, tarkastele luotettavuutta moduulissa 08 ja valitse tapaustutkimus moduulista 09.
Käyttöönotto edellyttää oppitunnissa lueteltuja alustakohtaisia esitietoja ja voi
aiheuttaa kustannuksia; käyttöönoton suunnitelma ei todista, että ympäristö on valmis.

| Järjestys | Oppitunti | Arvioitu kesto |
| --- | --- | --- |
| 1 | [03.08 Testaus](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Käyttöönotto](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Käytännön toteutus](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Sivutus](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Valinnainen harjoitus | [04 Välimuistitus](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Parhaat käytännöt](./08-BestPractices/README.md) | 20–40 min |
| Valinnainen harjoitus | [08 Luotettavuuden sivupalvelut](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Valinnainen harjoitus | [08 Työkalujen suunnittelu](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Tapaustutkimusten yleiskatsaus](./09-CaseStudy/README.md) | 20–40 min |

Valitse tapaustutkimus perusharjoitusten jälkeen. Nämä ovat vaihtoehtoja, eivät
vaatimus kaikkien mainittujen palvelujen käyttöönotolle:

| Tapaustutkimus | Arvioitu kesto |
| --- | --- |
| [Matkatoimistot](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps ja YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Dokumentaation haku, opintosuunnitelmat ja editori-integraatio](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Julkaiseminen sosiaalisessa mediassa](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Tarkistuspiste:** Suorita valitsemasi esimerkin tarkistukset, selitä yksi odotettu
virhe ja tunnista sen ulkoisen palvelun ja käyttöoikeuksien vaatimukset.
Ennen kuin jaat sen, palaa kohtaan Secure ja toista Testing määritysten
muuttamisen jälkeen. Jatka Go further -haaraan; kaikkia haaroja ei tarvitse suorittaa.

## Vaihe 5: Jatka pidemmälle

**Lähtötaso:** Suorita tarkistuspiste sekä alla olevat haarakohtaiset edellytykset.
Valitse tavoitteitasi tukevat aiheet sen sijaan, että lukisit kaikki edistyneet oppitunnit
hakemistojärjestyksessä. [Edistyneiden aiheiden hakemisto](./05-AdvancedTopics/README.md)
ja [esimerkkihakemisto](./05-AdvancedTopics/samples/README.md) yhdistävät lukemiston
toteutuksiinsa. OAuth ja Entra kuuluvat edelleen Secure-osioon.

### Laajenna toteutustasi

**Taso:** Edistynyt. Käytä lähtökohtana testattua paikallista palvelintasi.
Palveluntarjoajaan perustuvat aiheet edellyttävät kunkin oppitunnin yhteydessä mainittuja tunnistetietoja ja resursseja;
suora generointi palveluntarjoajalla ei ole vanhentunut MCP Sampling -ominaisuus.
Valitse suoran generoinnin harjoitukseen tuettu käyttöönotto, joka on yhteensopiva
Responses API:n ja reasoning-effort-asetusten kanssa. Tarkista oppitunnin
edellytykset ja kustannukset; paikalliset testit eivät vaadi pilvitiliä.

| Oppitunti | Lisäedellytys tai painopiste | Arvioitu aika |
| --- | --- | --- |
| [03.10 Palvelimen edistynyt käyttö](./03-GettingStarted/10-advanced/README.md) | Työkalut, resurssit ja kehotteet | 60–120 min |
| [03.14 Kysy käyttäjältä tai mallilta (siirretty)](./03-GettingStarted/14-sampling/README.md) | Säilytetty vanhoja kirjanmerkkejä varten; ohjaa kohtaan 3.18 (kysy käyttäjältä) ja 5.6 tai 3.3 (kysy mallilta) | 5 min |
| [03.15 MCP-sovellukset](./03-GettingStarted/15-mcp-apps/README.md) | Yhteensopiva isäntä, joka tukee sovelluksia | 60–120 min |
| [03.16 Mikä on Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (valinnainen – edellyttää pilvipalvelua) | Azure-tilaus ja Foundry-projekti, jossa on toolbox (maksulliset resurssit) | 30–45 min |
| [03.17 Tilattomat pyynnöt ja eksplisiittiset kahvat](./03-GettingStarted/17-stateless-core/README.md) | Ensimmäisen palvelimen/asiakasohjelmaoppitunnit; Python, TypeScript tai C# (Java- ja Rust-porttaukset kattavat vain ydintiedonvaihdon); ei pilviriippuvuutta | 45–60 min |
| [03.18 Käyttäjän syöte usean edestakaisen viestin kautta](./03-GettingStarted/18-multi-round-trip/README.md) | Tilattomat pyynnöt; Python, TypeScript tai C#; ei-arkaluonteinen paikallinen syöte; URL-tila Pythonissa, ja Java-asiakasohjelma, joka vastaa URL-tilaa | 45–60 min |
| [03.19 Tilaukset ja muutostapahtumat](./03-GettingStarted/19-subscriptions/README.md) | Tilattomat pyynnöt ja välimuistiharjoitus; vain Python; ei pilviriippuvuutta | 30–45 min |
| [03.20 Siirrä marraskuun vertaispalvelin ja osoita, mitä protokollaa käytettiin](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Tilattomat pyynnöt; Python-harjoitus sekä siirtokortit Pythonille, TypeScriptille, C:lle#, Javalle ja Rustille; ei pilviriippuvuutta | 60–75 min |
| [05 Azure-integraatio](./05-AdvancedTopics/mcp-integration/README.md) | Azure-määritykset käytännön työhön | 60–120 min |
| [05 Multimodaalisuus](./05-AdvancedTopics/mcp-multi-modality/README.md) | Mallin/palveluntarjoajan tuki valitulle medialle | 60–120 min |
| [05 OAuth-käyttöönoton suunnittelun liite](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (valinnainen) | [Paikallinen OAuth-oppitunti](./05-AdvancedTopics/mcp-oauth2-demo/README.md) ja [käyttötapaustutkimukset](./09-CaseStudy/README.md) | 60–120 min |
| [05 Eksplisiittinen konteksti](./05-AdvancedTopics/mcp-root-contexts/README.md) | Resurssien URI:t ja valtuutus | 60–120 min |
| [05 Reititys](./05-AdvancedTopics/mcp-routing/README.md) | Pyyntöjen käsittely ja työkalumääritykset | 60–120 min |
| [05 Kutsu mallia suoraan](./05-AdvancedTopics/mcp-sampling/README.md) | Eksplisiittinen mallipalveluntarjoajan määritys, kustannusrajat ja suostumus | 60–120 min |
| [05 Skaalaus](./05-AdvancedTopics/mcp-scaling/README.md) | Sovella luotettavuutta ja käyttöönottoa käsitteleviä oppeja | 60–120 min |
| [05 Suojauksen vahvistaminen](./05-AdvancedTopics/mcp-security/README.md) | Palaa ensin Secure-osioon | 60–120 min |
| [05 Verkkohaun työkaluesimerkki](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-tunnistetiedot reaaliaikaiseen hakuun | 60–120 min |
| [05 Reaaliaikainen suoratoisto](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Suoratoistettava HTTP ja peruutus | 60–120 min |
| [05 Reaaliaikainen haku](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Hakutyönkulku ja tulosten käsittely | 60–120 min |
| [05 Foundry-agentti-integraatio](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-määritykset reaaliaikaista integraatiota varten | 60–120 min |
| [05 Kontekstin suunnittelu](./05-AdvancedTopics/mcp-contextengineering/README.md) | Eksplisiittinen konteksti ja työkalujen tulokset | 60–120 min |
| [05 Mukautetut siirtotavat](./05-AdvancedTopics/mcp-transport/README.md) | Vakiomuotoiset siirtotavat ja JSON-RPC | 60–120 min |
| [05 Protokollaominaisuudet](./05-AdvancedTopics/mcp-protocol-features/README.md) | Löytäminen, metatiedot ja virheet | 60–120 min |
| [05 Vastakkainasetteleva monen agentin päättely](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agenttien orkestrointi ja rajattu työkalujen käyttö | 60–120 min |
| [05.18 Isännöity agentti Foundry Toolboxilla](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (valinnainen – edellyttää pilvipalvelua) | Oppitunti 03.16; Azure-tilaus, Foundry-projekti, jossa on toolbox, sekä käyttöön otettu malli (maksulliset resurssit); vain Python tai .NET | 60–90 min |
| [05.19 Beeta-laajennukset: Skills, Server Cards ja Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (valinnainen) | Protokollaominaisuudet; vain Python; paikallinen poll-tilan Events-tietue | 45–60 min |
| [05.20 Tasks-laajennus: palauta tehtävä, älä lupausta](./05-AdvancedTopics/mcp-tasks/README.md) | Protokollaominaisuudet; Python tai C#; paikallinen tehtävävarasto | 60–75 min |
| [05.21 Yhdyskäytäväkäytäntö: valtuuta pyyntö, jonka yhdyskäytävä todella välittää eteenpäin](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Tilattomat pyynnöt ja OAuth-perusteet; Python tai TypeScript; paikallinen myöntäjä; valinnaista APIM-käytäntöä ei sovelleta | 75–90 min |
| [05.22 Yritystason todennus: kuka myönsi tämän tunnuksen ja kenelle?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth-perusteet ja [suojausoppitunti](./02-Security/README.md); Python tai TypeScript; vain paikalliset myöntäjät, ei Entra- tai Okta-vuokraajaa | 60–90 min |

### Opi yhteisöltä

**Taso:** Keskitaso. Ota mukaan konkreettinen kysymys tai pieni muutos, josta haluat keskustella.
Lue ensin 06 ja sitten 07; käytä palvelinopasta viitteenä, älä suosituksena
kaikista siinä luetelluista integraatioista.

| Oppitunti | Arvioitu aika |
| --- | --- |
| [06 Yhteisön kontribuutiot](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Löydettävyys ei ole sama asia kuin luotettavuus](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Varhaisen käyttöönoton oppeja](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Microsoftin MCP-palvelinopas](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Rakenna kokonainen työnkulku

**Taso:** Keskitaso. Seuraa
[moduulin 10 edellytyksiä](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
Pythonin, Gitin, editorin ja valittujen selaimen/malliharjoitusten osalta.
Suorita nämä harjoitukset järjestyksessä:

| Harjoitus | Arvioitu aika |
| --- | --- |
| [10.1 Tutki malleja ja agentteja](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Yhdistä selainagentti](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Rakenna sääpalvelin](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatisoi kehitystyönkulku](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Lisää tietokantahaku

**Taso:** Edistynyt. Käytä
[tietokanta- ja RAG-harjoitusten yleiskatsausta](./11-MCPServerHandsOnLabs/README.md)
valitaksesi offline-harjoitukset tai määritetyn PostgreSQLin/Azure-työskentelyä varten.
Opi [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
ja [upotukset](./00-Introduction/glossary.md#embedding) sovelluskonsepteina,
älä ylimääräisinä MCP-perusominaisuuksina. Seuraa harjoituksia järjestyksessä; niissä rakennetaan yksi sovellus.

| Harjoitus | Arvioitu aika |
| --- | --- |
| [11.00 Johdanto](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arkkitehtuuri](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Tietoturva](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Asennus](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Tietokanta](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 MCP-palvelin](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Työkalut](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semanttinen haku](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testaus](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Käyttöönotto](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Valinnainen: kaksi todellista replikaa](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Valvonta](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Parhaat käytännöt](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Tutustu toiseen isäntään

**Taso:** Keskitaso. Käytä
[työkalujen yleiskatsausta](./12-tooling/README.md) ja tarkista isännän tukema
protokollaversio ja käyttöoikeusmalli ennen palvelimen yhdistämistä.

| Oppitunti | Arvioitu aika |
| --- | --- |
| [12.01 MCP GitHub Copilot -sovelluksessa](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Tarkistuspiste:** Selitä, mitä valitsemasi haara lisää, toista sen paikallinen
harjoitus, jos sellainen on, ja erottele paikalliset testitiedostot palveluntarjoajan
reaaliaikaisesta toiminnasta. Palaa kohtiin Testing ja Secure aina, kun muutat siirtotapoja,
tunnistetietoja, tietojen käyttöä tai sivuvaikutuksia.

## Jatka oppimista

Käytä [sanastoa](./00-Introduction/glossary.md) määritelmien etsimiseen,
[MCP:n virallista dokumentaatiota](https://modelcontextprotocol.io/) protokollan
ohjeisiin ja [MCP:n GitHub-organisaatiota](https://github.com/modelcontextprotocol)
SDK:iden ja määritysten kehittämiseen.

Jos haluat tehdä pienen parannuksen, noudata ohjeita:
[Yhteisön kontribuutiot](./06-CommunityContributions/README.md).
Opetussuunnitelma sisältää kielikohtaisia esimerkkejä, lähdekoodikuvituksia ja
automaattisesti tuotettuja käännöksiä; käytä lähdemuutoksen lähtökohtana
englanninkielistä oppituntia ja sen esimerkin README-tiedostoa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->