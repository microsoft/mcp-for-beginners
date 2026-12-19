# Suojaa edistynyt MCP-sovellus

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-esimerkeissä käytetään versiota **3.13.17** ja `mcp` **2.3.0**. Suojatussa Java-esimerkissä
käytetään Java-versiota **25.0.5.1+2**, Spring AI:tä **2.1.0**, ja MCP Java SDK:ta **2.2.0**.
Katso [Python-versioiden kiinnitykset](../../../../05-AdvancedTopics/requirements.txt) ja
[OAuth-esimerkki](../mcp-oauth2-demo/README.md) täydellisiä määritysohjeita varten.

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman määrityksiä, latauksia
ja pilvipalvelujen käyttöönottoa. Suorita ensin [moduulin 02 tietoturva](../../02-Security/README.md),
[yksinkertainen todennus](../../03-GettingStarted/11-simple-auth/README.md),
ja [OAuth-](../mcp-oauth2-demo/README.md) sekä
[Entra ID -](../mcp-security-entra/README.md) oppitunnit vaiheessa 3.

Valtuutuspäätöksessä selvitetään, saako todennettu kutsuja suorittaa
toiminnon. Suostumuksella henkilö antaa luvan; se ei korvaa
palvelimen valtuutustarkistusta. Palvelinpuolen pyyntöjen väärentäminen (SSRF) tapahtuu,
kun hyökkääjä saa palvelimen hakemaan tietoja tahattomasta verkkokohteesta.
Sivustojen välinen pyyntöjen väärentäminen (CSRF) huijaa selaimen lähettämään ei-toivotun
pyynnön käyttäjän olemassa olevia tunnistetietoja käyttäen.
Usean edestakaisen pyynnön (MRTR) avulla palvelin voi pyytää syötettä ennen kuin asiakas
yrittää toimintoa uudelleen vastauksen kanssa.

## Oppimistavoitteet

- Erota toisistaan todennus, valtuutus, suostumus ja mallin turvallisuus.
- Sovella ajantasaista OAuth-palvelun etsintää ja resurssiin sidottuja tunnistevaatimuksia.
- Estä hämmentyneen sijaisen toimintatavat, tunnisteiden välittäminen, SSRF ja kahvojen väärinkäyttö.
- Rajaa työkalujen suoritus ja käsittele haettuja ohjeita epäluotettavina tietoina.
- Suunnittele toiminnan valvonta ja toimitusketjun hallinta väittämättä suojausta kattavammaksi kuin se on.

## Tunnista luottamusrajat

MCP-isäntä sisältää asiakaskomponentteja, jotka viestivät palvelimien kanssa. Malli voi
ehdottaa työkalukutsua, mutta isäntä ja palvelin vastaavat edelleen käytännöistä.
Työkalujen kuvaukset, kehotteet ja tulosteiden merkinnät eivät ole valtuutusta.
Todenna kutsuja, tarkista toiminnon käyttöoikeudet ja vahvista sen
argumentit, hanki tarvittava suostumus ja suorita toiminto vasta sitten.

stdio-yhteydessä isäntä käynnistää paikallisen prosessin ja välittää tunnistetiedot
ympäristön tai salaisuuksienhallintamekanismin kautta. HTTP OAuth -virrat eivät ole stdio-yhteyden
todennusmekanismi. Paikallinenkin prosessi tarvitsee tiedostojärjestelmän eristyksen,
vähimmät käyttöoikeudet ja tarkistetun käynnistysmäärityksen.

## HTTP-valtuutuksen tarkistuslista

Noudata normatiivista
[valtuutusmäärittelyä](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
sekä
[tietoturvan parhaita käytäntöjä](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Raja | Vaadittu toteutuksen toiminta |
| --- | --- |
| Resurssin etsintä | RFC 9728 -metatiedot ja julkinen 401-haaste |
| Myöntäjän etsintä | Vahvista RFC 8414 -määrityksen/OpenID Connect -myöntäjän metatiedot |
| Selainvirta | PKCE S256, state ja täsmälleen rekisteröidyt uudelleenohjaus-URI:t |
| Tunnisteen kohdistaminen | RFC 8707 `resource` kanonista MCP-resurssia varten |
| Valtuutusvastaus | Sido odotettu myöntäjä; vahvista, jos mukana `iss` |
| Ilmoitettu `iss` tuki | Hylkää puuttuva `iss` kun tuesta on ilmoitettu |
| Tunnisteen vahvistaminen | Allekirjoitus, myöntäjä, yleisö, voimassaolon päättyminen, laajuudet tai roolit |
| Tunnistetietojen tallennus | Eristä tunnistetiedot valtuutuspalvelimen myöntäjän mukaan |
| Asiakasrekisteröinti | CIMD tai ennakkorekisteröinti; DCR on vanhentunut |

Käytä vuorovaikutteisissa asiakkaissa valtuutuskoodivirtaa ja PKCE S256:ta. Lähetä
RFC 8707 `resource` sekä valtuutus- että tunnistepyynnöissä. Tallenna
odotettu myöntäjä PKCE-tapahtuman yhteyteen ja vertaa siihen mahdollisia vastauksessa olevia arvoja
`iss` täsmällisellä merkkijonovertaillulla ennen koodin lunastamista. Jos metatiedoissa määritetään
`authorization_response_iss_parameter_supported: true`, hylkää myös puuttuva
`iss` . Vahvista tunniste ja toimintokohtaiset käyttöoikeudet jokaisessa
resurssipyynnössä, ei vain etsinnän aikana.

Suosi Client ID Metadata Documents -asiakastunnistemetatietodokumentteja (CIMD) jos niitä tuetaan, tai
ennakkorekisteröintiä. Älä käytä asiakkaan tunnistetietoja uudelleen myöntäjän vaihtuessa.

CIMD ei tee mielivaltaisista HTTPS-metatiedoista turvallisia. Rajoita haun kokoa ja kestoa,
vahvista uudelleenohjaukset, ratkaise kohdeosoitteet ja tarkista ne uudelleen sekä estä
yksityiset, loopback-, link-local- ja pilvipalvelujen metatietokohteet, ellei erillinen paikalliskehityksen käytäntö nimenomaisesti
salli niitä. Käytä samoja SSRF
-suojauksia resurssien metatiedoissa, myöntäjän metatiedoissa ja työkalujen käynnistämissä URL-osoitteiden hauissa.

Julkiset asiakkaat eivät voi pitää asiakassalaisuutta salassa. Luottamuksellisten asiakkaiden on suojattava
tunnistetietonsa mieluiten hallitulla identiteetillä tai suojatulla tunnistetietojen
säilöllä. Älä käytä mallin kykyä toistaa salaisuus todennuksena.

## Älä välitä tunnisteita eteenpäin

MCP-palvelimen on hylättävä tunnisteet, joita ei ole myöntänyt sen oman resurssin yleisölle.
Älä hyväksy Microsoft Graphille tai Foundrylle tarkoitettua tunnistetta ja välitä sitä
muuttumattomana eteenpäin. Hanki erillinen jatkopalvelun tunnistetieto nimenomaisesti
valtuutetun vaihdon, delegoidun virran tai työkuorman identiteetin kautta. Varmista sekä
MCP-toiminnon valtuutus että jatkopalvelun API:n valtuutus.

Kun toimit OAuth-välityspalvelimena, hanki **asiakaskohtainen suostumus ennen** käynnistämistä
upstream-virralle. Sido suostumus käyttäjään, asiakastunnukseen, laajuuksiin ja täsmälleen
määritettyyn uudelleenohjaus-URI:in. Upstream-palveluntarjoajan olemassa oleva suostumuseväste ei valtuuta
uutta rekisteröityä MCP-asiakasta. Käytä CSRF-suojausta, kertakäyttöistä state-arvoa, suojattuja
evästeitä ja kehystämisen estoa selaimessa tapahtuvassa suostumuksessa.

## Tilaton ei tarkoita käyttöoikeudetonta

Nykyisessä ydinprotokollassa ei ole protokollaistuntoa eikä alustuskättelyä.
Jokainen pyyntö sisältää version ja ominaisuudet kentässä `_meta`; HTTP-reitityksessä käytetään kenttiä
`Mcp-Method` ja `Mcp-Name` tarvittaessa. Nämä kentät ovat epäluotettavia metatietoja,
eivät identiteettiä. Älä koskaan myönnä käyttöoikeuksia asiakkaan nimen, yhteystunnuksen tai muistetun
istunnon perusteella.

Esimerkki [kontekstista](../../../../05-AdvancedTopics/samples/advanced_server.py) havainnollistaa nimenomaisesti luotuja
palvelimen luomia kahvoja, joissa on vanheneminen, peruminen ja omistajan tarkistus. Käyttöjärjestelmäkäyttäjään
sitominen koskee vain paikallista stdio-yhteyttä. Etäpalvelimen on sidottava kahvat
vahvistettuun käyttäjään ja tarkistettava valtuutus jokaisella käyttökerralla jaetun tietovaraston avulla. Arvaamisen
estäminen ei yksinään ole valtuutusta.

MRTR `requestState` on asiakkaan palauttamana hyökkääjän hallittavissa.
Suojaa liiketoimintalogiikkaan vaikuttava tila sitomalla se eheyteen, käyttäjään, toimintoon,
parametreihin ja vanhenemiseen. Ota kertaluonteisissa toimissa käyttöön palvelinpuolinen kertakäyttöisyyden valvonta.
Älä käsittele lomakkeen tietojen pyytämistä todennuksen tai sivuvaikutuksen
hyväksynnän korvikkeena.

## Paikallisen siirron hallinta

HTTP-testipalvelin [-esimerkki](../../../../05-AdvancedTopics/samples/http_server.py) sitoo palvelimen osoitteeseen `127.0.0.1`
ja ottaa käyttöön nimenomaiset Host- ja Origin-sallittujen luettelot. Se tarjoaa vain aritmeettisia toimintoja
eikä ole **suojattu** tuotantopäätepiste. Loopback- ja Origin-tarkistukset
lieventävät DNS-uudelleensidontaa, mutta eivät korvaa todennusta.

Käytä [OAuth-tervehdystä](../mcp-oauth2-demo/README.md) suojattua paikallista
koneiden välistä virtaa varten. Sen testit kattavat todellisen tunnisteiden myöntämisen, väärän
resurssin hylkäämisen, myöntäjän ja yleisön tarkistukset sekä viralliset SDK-työkalukutsut.
Se ei ole tuotantokäyttöön tarkoitettu valtuutuspalvelin eikä selaimessa tapahtuvan kirjautumisen toteutus.

## Mallin ja työkalujen turvallisuus

Käsittele hakukatkelmia, asiakirjoja, työkalujen tulosteita ja agenttien argumentteja
epäluotettavina tietoina. Pidä ohjeet erillään, säilytä alkuperätiedot, salli vain
hyväksytyt työkalut ja kohteet sekä vaadi arkaluonteisiin toimiin nimenomainen hyväksyntä.
Rajoita syötteen ja tulosteen kokoa, samanaikaisuutta, suoritusaikaa ja palveluntarjoajan kustannuksia.
Käytä prosessin/ja säiliön eristystä suoritettaville työkuormille; älä tuo esiin
rajoittamatonta komentotulkkia tai tiedostojen kirjoitustyökalua aloittelijaesimerkissä.

Microsoft Prompt Shields ja Azure AI Content Safety voivat lisätä tunnistussignaaleja,
mutta ne eivät todista suojaa kehotesyötteiden manipulointia vastaan eivätkä muodosta valtuutusrajaa.
Testaa väärät positiiviset ja negatiiviset tulokset, käyttökatkot ja tietojen säilyttämistä koskevat
vaatimukset ennen niiden käyttöönottoa. Tässä ei väitetä olevan käytössä
Content Safetyn reaaliaikaista integraatiota.

## Valvonta ja toimitusketju

Kirjoita stdio-lokit stderr-virtaan ja käytä OpenTelemetryä tai hyväksyttyä telemetria
putkea käyttöönottoihin. Peitä tunnisteet, kyselymerkkijonon API-avaimet, henkilötiedot
ja palveluntarjoajien raakavirheet. Tallenna toimintonimet, turvalliset tilakoodit,
kestot, korrelaatiotunnisteet ja käytäntöpäätökset. Rajoita
telemetrian käyttöoikeuksia ja määritä säilytysaika harkiten.

Kiinnitä riippuvuuksien versiot, tarkista upstream-julkaisut, suorita natiivien riippuvuuksien tarkistukset
ja säilytä testatut lukitustiedostot, jos ekosysteemi käyttää niitä. Yksikkötestien läpäiseminen
ei osoita riippuvuustarkistuksen kattavuutta. Käsittele ilmoitetut
tietoturvahavainnot tietovaraston yksityisen tietoturvaprosessin kautta.

## Testaa ja dokumentoi

Suorita komento `05-AdvancedTopics`:

```powershell
python -m pytest tests -q
```

Tarkastele kohdennettuja testejä, joissa testataan väärää omistajaa,/vanhentuneita kahvoja, virheellistä Host- ja
Origin-arvoa, protokollaversiovirheitä, palveluntarjoajien virheitä ja nimenomaista Foundry
-hyväksyntää. Suorita erillisen Java-esimerkin testit sen hakemistosta ohjeiden mukaisesti.
Nämä ovat toiminnan tarkistuksia, eivät penetraatiotesti tai tietoturvahyväksyntä.
Nämä tarkistukset eivät kata käytössä olevaa Entraa, ulkoista OAuthia, Azure-käyttöönottoa tai
tietoturvapalvelukutsuja; ne edellyttävät määritettyjä resursseja ja tunnistetietoja.

## Tarkista ja kertaa

Riittääkö toisen API:n OAuth-tunniste tämän MCP-resurssin kutsumiseen? Ei.
Vahvista tunnisteen tarkoitettu yleisö ja kunkin toiminnon käyttöoikeus.
Etsintämetatiedot ja asiakkaan antama kahva eivät todista identiteettiä.

## Mitä seuraavaksi

**Edellinen::** [skaalaus](../mcp-scaling/README.md) ·
**Seuraava::** [verkkohaku](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->