# MCP-sanasto

Jos jokin termi on vieras, tutustu tähän sanastoon ja palaa sitten
[oppaaseen](../study_guide.md) tai [johdantoon](./README.md).
Määritelmät kuvaavat MCP:tä, eivät minkään yksittäisen isäntäsovelluksen käyttöliittymää.
Kolme viimeistä kohtaa ovat Microsoft Foundry -tuotteita ja kurssin toimintamallia koskevia nimityksiä.

Tässä oppitunnissa käytetään versiota [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Alla olevat protokollatiedot tarkistettiin 3. joulukuuta 2026.

## Etsi termi

[MCP](#model-context-protocol-mcp), [Isäntä](#host), [Asiakas](#client),
[Palvelin](#server), [LLM](#large-language-model-llm), [Agentti](#agent),
[Työkalu](#tool), [Resurssi](#resource), [Kehote](#prompt),
[Konteksti](#context), [Siirtotapa](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Skeema](#schema), [SDK](#software-development-kit-sdk),
[Löytäminen](#discovery), [Ominaisuus](#capability),
[Pyynnön metatiedot](#request-metadata), [Tuloksen tyyppi](#result-type),
[Tilaton](#stateless), [Lisätietojen pyytäminen](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Laajennus](#extension),
[Tehtävä](#task), [Todennus](#authentication),
[Valtuutus](#authorization), [OAuth](#oauth), [Tunniste](#access-token),
[Käyttöoikeusalue](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Kehotteen injektio](#prompt-injection), [Työkalun huomautus](#tool-annotation),
[Sivutus](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Upotus](#embedding), [Juuret](#roots), [Näytteistys](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-silta](#mcp-bridge)

## Model Context Protocol (MCP)

Avoin protokolla kontekstin vaihtamiseen ja ominaisuuksien käyttämiseen seuraavien välillä:
sovellukset ja palvelimet. MCP standardoi asiakkaan ja/palvelimen välisen rajan, ei
mallin kutsumiseen käytettävää API:a. Aloita [johdannosta](./README.md).

## Isäntä

Sovellus, joka koordinoi käyttöliittymää, mallin käyttöä, käyttöoikeuksia
ja MCP-asiakkaita. Esimerkiksi editori voi olla isäntä. Isäntä päättää,
lähetetäänkö mallin ehdottama työkalukutsu; malli ei itse ole MCP-asiakas.

## Asiakas

Protokollakomponentti, jonka isäntä luo viestimään yhden MCP-palvelimen kanssa.
Isäntä voi hallita useita asiakkaita, joista kukin liittyy eri palvelimeen.
Lue lisää erosta kohdasta [keskeiset käsitteet](../01-CoreConcepts/README.md).

## Palvelin

Paikallinen prosessi tai etäpalvelu, joka tarjoaa MCP-ominaisuuksia, kuten työkaluja,
resursseja ja kehotteita. Laskinpalvelin voi tarjota `add` työkalun ilman
LLM:n suorittamista. Kokeile [ensimmäistä palvelinta](../03-GettingStarted/01-first-server/README.md).

## Suuri kielimalli (LLM)

Malli, joka käsittelee ja tuottaa kieltä. Sovellus voi antaa LLM:lle työkalujen
kuvauksia ja pyytää sitä ehdottamaan kutsuja. Sovellus hallitsee silti
suorittamista ja sitä, mitä tuloksia jaetaan mallin kanssa.

## Agentti

Sovelluksen työnkulku, jossa malli auttaa valitsemaan toimia tavoitteen saavuttamiseksi.
Agentti voi käyttää MCP-työkaluja, mutta MCP ei määrittele sen suunnittelusilmukkaa eikä
anna sille automaattisesti lupaa toimia.

## Työkalu

Nimetty toiminto, jonka asiakas voi kutsua rakenteisilla argumenteilla, kuten
`add(a, b)` tai asiakirjahaulla. Työkaluilla voi olla sivuvaikutuksia. Syöteskeema
kuvaa kelvolliset argumentit; se ei anna lupaa niiden suorittamiseen.

## Resurssi

Palvelimen URI:n kautta tarjoamaa dataa, kuten asiakirja tai tietokantaskeema.
Resurssimalli kuvaa parametreja sisältävien URI-tunnusten perheen. Resurssin URI:n tunteminen
ei anna pääsyä sen sisältöön.

## Kehote

Tavallisessa tekoälyn käytössä mallille annettava syöte tai ohje. MCP:n **kehote**
on palvelimen tarjoama uudelleenkäytettävä viestimalli, jonka asiakas voi noutaa
halutessaan argumenttien kanssa. Kehotteen noutaminen ei itsessään kutsu mallia.
Vertaa [työkaluja, resursseja ja kehotteita](../04-PracticalImplementation/README.md).

## Konteksti

Mallille tai sovellukselle tehtävän suorittamisen avuksi annettua tietoa, kuten
asiakirjan katkelma tai työkalun tulos. Kontekstiin ei voi automaattisesti luottaa, eikä se
syrjäytä käyttöoikeuksia. Tutustu
[nimenomaisesti annettavaan kontekstiin](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Siirtotapa

Mekanismi, jolla protokollaviestit siirretään. MCP määrittelee stdio- ja Streamable
HTTP -sidonnat; molemmat välittävät samat viestien ydintoiminnot. Katso virallinen
[siirtotapojen yleiskatsaus](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardisyöte ja -tuloste, joita käytetään viestien vaihtamiseen
asiakkaan käynnistämän aliprosessin kanssa. Lähetä diagnostiikkalokit vakiovirheeseen, (`stderr`),
älä protokollan vakiotulosteeseen (`stdout`). Kokeile
[stdio-oppituntia](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP:n vakio-HTTP-siirtotapa. Jokainen viesti on HTTP POST -pyyntö MCP:n
päätepisteeseen; vastaus voi olla JSON-muodossa tai pyyntökohtaista SSE-virtaa. Se ei
edellytä MCP-protokollaistuntoa. Kokeile
[HTTP-suoratoistoa](../03-GettingStarted/06-http-streaming/README.md).

## Palvelimen lähettämät tapahtumat (SSE)

HTTP-vastausmuoto palvelimelta suoratoistettaville tapahtumille. Streamable HTTP
voi käyttää SSE-kehystystä; se ei ole sama asia kuin vanhentunut HTTP+SSE-siirtotapa.
SSE-vastaus ei todista, että malli suoratoistaisi generoimaansa tekstiä.

## JSON-RPC

Rakenteinen viestimuoto pyynnöille, vastauksille, virheille ja ilmoituksille.
MCP käyttää JSON-RPC 2.0:aa. Pyynnöllä on tunniste, jonka avulla vastaus voidaan yhdistää siihen;
ilmoitus ei pyydä vastausta.

## Skeema

Koneellisesti luettava tietorakenteen kuvaus. Työkalujen syöteskeemoissa käytetään
JSON Schemaa argumenttien, kuten pakollisten ominaisuuksien ja numerotyyppien, kuvaamiseen.
Validointi tarkistaa rakenteen, ei sitä, onko toiminto valtuutettu.

## Ohjelmistokehityspaketti (SDK)

Kirjasto ja sitä tukevat työkalut, joilla toteutetaan asiakkaan tai palvelimen toimintoja
ohjelmointikielellä. SDK-pakettien versiot ja MCP-määrityksen tarkistukset
ovat eri tunnisteita. Tarkista esimerkin riippuvuudet ja tuetun
protokollaversion tiedot erikseen kohdasta [Aloittaminen](../03-GettingStarted/README.md).

## Löytäminen

Palvelimen ilmoittamien versioiden ja ominaisuuksien selvittäminen käyttämällä
`server/discover`. Löytäminen ei ole todennusta, eikä ilmoitettu tuki tarkoita
lupaa kutsua työkalua. Katso
[palvelimen ominaisuuksien selvittäminen](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Ominaisuus

Ilmoitus siitä, että asiakas tai palvelin tukee ominaisuutta. Asiakkaat ilmoittavat
ominaisuutensa jokaisessa pyynnössä; palvelimet ilmoittavat omansa löytämisen kautta.
Valinnainen ominaisuus edellyttää asianmukaista tukea molemmilta osapuolilta.
Katso virallinen [arkkitehtuuri](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Pyynnön metatiedot

Protokollatiedot, jotka välitetään pyynnön `_meta` kentissä, mukaan lukien sen
versio ja asiakkaan ominaisuudet. Streamable HTTP peilaa myös valitut kentät
otsakkeisiin. Metatiedot eivät todista pyytäjän henkilöllisyyttä.

## Tuloksen tyyppi

Kenttä `resultType` ilmaisee onnistuneen protokollatuloksen tyypin,
kuten `complete` tai `input_required`. JSON-RPC-virhe on erillinen virhe
vastaus, ei onnistunut tulos. Lue lisää kohdasta
[protokollan ominaisuuksia käsittelevä oppitunti](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tilaton

Jokainen protokollapyyntö on itsenäinen, eikä se riipu aiemmasta
alustuskättelystä tai protokollaistunnosta. Sovellukset voivat silti hallita
tilaa nimenomaisesti esimerkiksi valtuutettujen kahvojen avulla. Tilattomuus ei
tarkoita, että jokainen toiminto olisi toistettavissa tai turvallista yrittää uudelleen.

## Lisätietojen pyytäminen

Tapa, jolla palvelin voi pyytää vastauksen yhteydessä käyttäjältä lisätietoja.
Isäntä näyttää pyynnön ja kerää hyväksytyt tiedot. Nykyisessä
protokollassa käytetään MRTR-mallia, ei palvelimen pyytämätöntä takaisinkutsua.

## Monen edestakaisen viestin pyynnöt (MRTR)

Malli, jossa palvelin palauttaa `input_required`, asiakas hankkii
pyydetyt tiedot ja yrittää sitten toimintoa uudelleen syötevastauksilla
ja läpinäkymättömällä pyyntötilalla. Uusi pyyntö on silti valtuutettava.
Katso virallinen [MRTR-määritelmä](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Laajennus

MCP:n valinnainen lisäys, joka edellyttää nimenomaista ominaisuustukea.
Laajennukset eivät ole automaattisesti käytettävissä kaikissa isännissä tai palvelimissa.
Esimerkkejä ovat Tasks ja MCP Apps; katso
[määrityksen yleiskatsaus](https://modelcontextprotocol.io/specification/2026-07-28).

## Tehtävä

Valinnaisessa Tasks-laajennuksessa pitkäkestoinen toiminto, jota edustaa
kahva, jonka avulla asiakas voi tarkistaa edistymisen ja noutaa tuloksen.
Tämä ei ole sama asia kuin tavallinen työkalukutsu tai kurssiharjoitus.
Lue [keskeiset käsitteet](../01-CoreConcepts/README.md) ennen laajennuksen käyttämistä.

## Todennus

Sen selvittäminen, kuka tai mikä pyynnön tekee. Esimerkiksi tunnistetiedon vahvistaminen
voi varmistaa pyytäjän henkilöllisyyden. Tämä eroaa sen päättämisestä, minkä
tietyn toiminnon kyseinen henkilöllisyys voi suorittaa.

## Valtuutus

Sen päättäminen, mitä todennettu pyytäjä saa käyttää tai tehdä. Sovella sitä jokaiseen
toimintoon ja pyydettyyn resurssiin, älä vain yhteyden muodostamisen yhteydessä.
Aloita kohdasta [MCP:n tietoturva](../02-Security/README.md).

## OAuth

Kehys valtuutetun käyttöoikeuden myöntämiseen käyttöoikeustunnisteiden avulla. MCP:n HTTP-
valtuutusvirrassa MCP-palvelin on suojattu resurssipalvelin ja MCP-
asiakas hankkii tunnisteita valtuutuspalvelimelta. OAuth ei yksinään ole käyttäjän
kirjautumisprotokolla; OpenID Connect lisää siihen identiteettikerroksen.
Katso [MCP-valtuutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [OAuth-harjoitus](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Käyttöoikeustunniste

Tunnistetieto, joka esitetään suojatulle palvelulle. Palvelimen on tarkistettava
tunniste, mukaan lukien sen myöntäjä, kohdeyleisö, vanhenemisaika ja sovellettavat
käyttöoikeudet. Älä koskaan kirjaa tunnisteita lokiin tai välitä yhdelle palvelulle tarkoitettua tunnistetta
toiselle palvelulle oikopolkuna.

## Käyttöoikeusalue

Nimetty käyttöoikeus, jota pyydetään tai joka myönnetään valtuutusvirrassa.
Käyttöoikeusalue rajoittaa käyttöoikeuksia; se ei korvaa tiettyä dataa tai
toimintoa koskevia tarkistuksia. Pyydä vain tarvittavat käyttöoikeudet.

## Todiste avainkoodin vaihtoa varten (PKCE)

OAuth-suojaus, joka sitoo valtuutuskoodin vaihdon asiakkaan
luomaan salaiseen koodintarkistajaan. Valtuutuspyynnössä lähetetään
johdettu haaste; tunnistepyynnössä todistetaan tarkistajan tunteminen.
MCP-valtuutuksessa käytetään S256-haastemenetelmää.

## JSON-verkkotunniste (JWT)

Muoto väittämien esittämiseen, jota käytetään usein käyttöoikeustunnisteissa. Allekirjoitettu JWT
ei ole luotettava vain siksi, että sen voi purkaa: tarkista allekirjoitus, myöntäjä,
kohdeyleisö, vanhenemisaika ja sovellettavat käyttöoikeudet ennen hyväksymistä.
Katso [yksinkertainen todennus](../03-GettingStarted/11-simple-auth/README.md).

## Asiakastunnisteen metatietodokumentti (CIMD)

OAuth-asiakkaan metatietodokumentti, joka noudetaan HTTPS-URL-osoitteesta asiakastunnisteena.
Valtuutuspalvelin tarkistaa dokumentin ja siihen rekisteröidyt uudelleenohjausosoitteet.
Dokumentti kuvaa asiakkaan; se ei anna pääsyä tietoihin.
Katso [MCP-valtuutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynaaminen asiakkaan rekisteröinti (DCR)

OAuth-mekanismi asiakkaan rekisteröintiin ohjelmallisesti. DCR on vanhentunut
MCP-versiossa 2026-07-28; uusissa integraatioissa tulee käyttää asiakastunnisteen metatietodokumentteja
tai tarvittaessa ennakkorekisteröintiä. Tämä
[vertailuesimerkki](../02-Security/samples/cimd-dcr-auth/README.md)
sisältää vanhan toimintatavan oppimista varten, ei uusien toteutusten oletusratkaisuna.

## Kehotteen injektio

Epäluotettava sisältö, joka yrittää ohjata mallin tai sovelluksen pois
tarkoitetuista ohjeistaan. Haettu sivu tai työkalun tulos voi sisältää tällaista
sisältöä. Käsittele ulkoista tekstiä datana ja valvo käyttöoikeuksia mallin ulkopuolella.
Tutustu [tietoturvakontrolleihin](../02-Security/mcp-security-controls.md).

## Työkalun huomautus

Työkalua koskevia metatietovihjeitä, kuten `readOnlyHint`, `destructiveHint`, tai
`idempotentHint`. Vihjeet auttavat asiakasta selittämään kutsuja tai käsittelemään niitä; ne eivät ole
tietoturvan valvontaa eivätkä todiste siitä, että työkalu olisi turvallinen.

## Sivutus

Luettelon rajatun osan palauttaminen ja kohdistimen antaminen seuraavaa sivua varten.
Se rajoittaa vastauksen kokoa ja antaa asiakkaiden noutaa loput hallitusti.
Kokeile [sivutusta](../04-PracticalImplementation/pagination/README.md).

## Hakuavusteinen generointi (RAG)

Sovellusmalli, jossa haetaan olennaista tietoa ja toimitetaan se
mallille ennen vastauksen luomista. MCP voi tarjota hakutyökaluja tai dataa,
mutta se ei määritä eikä takaa RAG-putken laatua.
Tutustu [tietokanta- ja RAG-laboratorioihin](../11-MCPServerHandsOnLabs/README.md).

## Upotusvektori

Sisällön numeerinen esitys, jota käytetään esimerkiksi samankaltaisuuden
hakuun. Samankaltaisuus ei todista tuloksen oikeellisuutta tai käyttöoikeutta.
Kokeile [semanttista hakua](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Vanhentunut MCP-ominaisuus, jolla kuvattiin olennaisia tiedostojärjestelmän sijainteja.
Roots oli vain informatiivinen ominaisuus, ei käyttöoikeuksien valvontaraja. Uusissa toteutuksissa välitä
hyväksytyt polut työkalun argumenteissa, resurssi-URI-osoitteissa tai palvelimen määrityksissä
ja valvo käyttöoikeuksia erikseen.

## Sampling

Vanhentunut MCP-ominaisuus, jonka avulla palvelin saattoi pyytää mallin tuottamaan sisältöä
asiakkaan kautta. Se ei tarkoita, että tavallinen mallin tuottama sisältö olisi vanhentunut.
Uusissa palvelinpuolen integraatioissa käytä nimenomaisesti valtuutettua mallipalveluntarjoajan
APIa; katso [suoraa generointia palveluntarjoajan kautta](../05-AdvancedTopics/mcp-sampling/README.md).
Virallinen [vanhentuneiden ominaisuuksien rekisteri](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
erottaa vanhentuneet ominaisuudet poistetuista.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code on laajennus agenttien,
mallien ja MCP-palvelimien rakentamiseen ja testaamiseen editorissa. Se on
kehitystyökalu, ei MCP-päätepiste, vaikka sillä voi luoda aloituspohjan
koodia [Foundry Toolbox](#foundry-toolbox)ia varten. Se ei ole [MCP-silta](#mcp-bridge).
Kokeile [Foundry Toolkit -oppituntia](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
tai lue [Learn-yleiskatsaus](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Hallittu MCP-päätepiste Microsoft Foundry -projektissa. Se tarjoaa agenteille yhden
päätepisteen monille työkaluille, kuten MCP-palvelimille, OpenAPIlle, A2A:lle ja verkkohakupalveluille,
ja vaatii Azure- (maksullisia resursseja). Työkalun merkintä `require_approval=always`
ei estä `tools/call`; agentin koodin on pyydettävä käyttäjältä lupa ensin.
Yhteensopivuutta MCP-version 2026-07-28 kanssa ei ole testattu
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Vertaa [Foundry Toolkitia](#foundry-toolkit) ja [MCP-siltaa](#mcp-bridge), tai
lue [Toolbox-yleiskatsaus](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-silta

Tällä kurssilla isäntäkoodi tarjoaa MCP-palvelimen työkalut Foundry-agentille
funktionaalisina työkaluina. Isäntä tarkistaa sallittujen kohteiden luettelon, pyytää hyväksymään jokaisen
kutsun, suorittaa sen MCP-asiakkaalla ja palauttaa tuloksen. Tämä on kurssin
esimerkki, ei Microsoftin tuote, ja se eroaa
[Foundry Toolboxista](#foundry-toolbox) ja [Foundry Toolkitista](#foundry-toolkit).
Katso [oppitunti 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ja [Foundry-funktiokutsut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Jatka oppimista

Palaa [viisivaiheiseen oppimispolkuun](../study_guide.md#five-stage-learning-path)
tai [keskeisiin käsitteisiin](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->