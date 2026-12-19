# MCP:n tietoturvan pikaopas

Tämä oppitunti perustuu [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Taso:** Keskitasoinen viiteopas. **Arvioitu kesto:** 30 minuuttia, ei sisällä
määritystä.

**Edellytykset:** Suorita ensin [tietoturvaoppitunti](./README.md) ensin. Tokenin
tokenin **kohdeyleisö** ilmaisee palvelun, jolle se on tarkoitettu; sen **laajuus**
nimeää sallitun toiminnon. Katso [edistyneistä termeistä](./README.md#terms-for-the-advanced-references)
OAuth- ja pyyntöterminologiasta.

## Oppimistavoitteet

Tämän viiteoppaan luettuasi osaat:

- Tunnistaa työkalun todennukseen, valtuutukseen ja syötteiden käsittelyyn liittyvät tarkistukset.
- Selittää, miksi tilatunniste tai sisältösuodatin ei anna käyttöoikeutta.

## Tämän viiteoppaan käyttö

Keskity ensimmäisellä tarkastelukerralla pakollisiin hallintakeinoihin, syötteen validointiin,
todennukseen ja sovelluksen tilaan. Muut osiot ovat valinnaisia
ideoita monimutkaisempiin käyttöönottoihin, eivät luettelo asennettavista tuotteista.
Jos työkalu esimerkiksi lukee tiedoston, tarkista, että kutsujalla on oikeus lukea kyseinen tiedosto
ja että ratkaistu polku pysyy sallitun hakemiston sisällä.

**Tarkistus:** Riittääkö arvaamaton tiedostotunniste oikeuttamaan lukemisen?
Ei. Vahvista kutsuja ja tämän pääsy kyseiseen tiedostoon jokaisella pyynnöllä.
Katso [hallintakeinojen viiteoppaasta](./mcp-security-controls.md) lisätietoja tarkastelusta.

Tässä kattavassa oppaassa esitellään olennaiset tietoturvan parhaat käytännöt
Model Context Protocol -järjestelmien toteuttamiseen (MCP) järjestelmissä, jotka perustuvat
**MCP Specification 2026-07-28 -määritykseen** ja nykyisiin alan standardeihin. Nämä
käytännöt käsittelevät sekä perinteisiä tietoturvahuolia että MCP-käyttöönottoihin
liittyviä tekoälykohtaisia uhkia.

Käytä protokollavaatimusten lähteenä [MCP `2026-07-28` määritystä](https://modelcontextprotocol.io/specification/2026-07-28/),
[valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ja [virallisia tietoturvaohjeita](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
.

## Nykyinen pyyntömalli

Lähetä varattu protokollaversio, asiakkaan tunnistetiedot ja ominaisuudet
`_meta` jokaisessa pyynnössä. HTTP edellyttää lisäksi `MCP-Protocol-Version`,
`Mcp-Method`, ja `Mcp-Name` nimetyissä toiminnoissa. Käytä `server/discover`;
— kättelyä tai protokollaistuntoa ei ole. Tarkista Host ja Origin ennen
käsittelyyn lähettämistä. Käytä `resultType` ja yksityisiä välimuistivihjeitä kutsujakohtaisille tiedoille.

Käytä MRTR:ää lisäsyötteille, valtuuta jokainen uudelleenyritys uudelleen ja sido suojatut
`requestState` niiden käyttäjään, toimintoon ja vanhenemisaikaan. Käsittele työkalun tulostetta ja
resurssitekstiä epäluotettavana datana. Käytä sovelluksen tilaan eksplisiittisiä argumentteja ja käyttäjään sidottuja
tunnisteita, älä yhteyttä. Katso
[pyyntömallin täydellinen tarkistuslista](./README.md#secure-the-current-request-model)
ja [valtuutusesimerkki](./samples/cimd-dcr-auth/README.md).

## Kriittiset tietoturvavaatimukset

### Pakolliset tietoturvan hallintakeinot (MUST-vaatimukset)

1. **Tunnisteen validointi**: MCP-palvelimet **EIVÄT SAA** hyväksyä tunnisteita, joita ei ole nimenomaisesti myönnetty itse MCP-palvelimelle
2. **Valtuutuksen tarkistaminen**: Valtuutusta toteuttavien MCP-palvelimien **ON** tarkistettava KAIKKI saapuvat pyynnöt
3. **Käyttäjän suostumus**: Staattisia kolmannen osapuolen asiakastunnuksia käyttävien MCP-välityspalvelimien **ON** hankittava kunkin MCP-asiakkaan nimenomainen suostumus ennen valtuutusvirran välittämistä
4. **Tilatunnisteen suojaus**: MCP-palvelimet **EIVÄT SAA** pitää hallussapitoa
	sovelluksen tilatunnisteen todennuksena, ja niiden **ON** valtuutettava jokainen
	tunnistetta käyttävä pyyntö

## Keskeiset tietoturvakäytännöt

### 1. Syötteen validointi ja puhdistus
- **Syötteen validointi**: Validoi työkalujen argumentit skeemojen ja liiketoimintasääntöjen mukaan. Käsittele haettua sisältöä epäluotettavana; pelkkä validointi ei voi estää kaikkia kehoteruiskutuksia.
- **Parametriskeeman valvonta**: Toteuta tiukka JSON-skeeman validointi kaikille työkalujen parametreille ja API-syötteille
- **Sisällön suodatus**: Käytä tarvittaessa tunnistustyökaluja, kuten Microsoft Prompt Shields ja Azure Content Safety; hyväksytty tulos ei takaa sisällön turvallisuutta
- **Tulosteen puhdistus**: Validoi ja puhdista kaikki mallin tulosteet ennen niiden esittämistä käyttäjille tai jatkokäsittelyjärjestelmille

### 2. Todennus ja valtuutus huippuunsa  
- **Ulkoiset identiteetintarjoajat**: Siirrä todennus vakiintuneiden identiteetintarjoajien hoidettavaksi (kuten Microsoft Entra ID ja OAuth 2.1 -palveluntarjoajat) sen sijaan, että toteuttaisit mukautetun todennuksen
- **Asiakasrekisteröinti**: Suosi Client ID Metadata Documents -asiakirjoja tai ennakkorekisteröintiä; käytä vanhentunutta Dynamic Client Registration -menetelmää vain yhteensopivuuden vuoksi
- **OAuthin etsintä**: Julkaise RFC 9728 -resurssin metatiedot ja
  `resource_metadata` haaste. Sisällytä RFC 8707 `resource` sekä
  valtuutus- että tunnistepyyntöihin
- **PKCE ja vastauksen validointi**: Käytä S256:ta. Jos RFC 9207 `iss`
  on mukana, validoi se täsmällisellä vertailulla ennen tunnisteiden vaihtoa, vaikka tuesta ei olisi ilmoitettu;
  hylkää puuttuva arvo `iss` jos tuen ilmoitettiin olevan käytössä
- **Myöntäjään sidotut tunnistetiedot**: Sido rekisteröinnit ja tunnisteet myöntäjään;
  rekisteröi uudelleen vaihtaessasi valtuutuspalvelinta
- **Metatietojen haku**: Toteuta CIMD-tunnisteen/uudelleenohjauksen validointi- ja SSRF
  hallintakeinot ratkaistuille osoitteille, uudelleenohjauksille, DNS-muutoksille, koolle ja aikakatkaisuille
- **Hienojakoiset käyttöoikeudet**: Toteuta yksityiskohtaiset, työkalukohtaiset käyttöoikeudet vähimpien oikeuksien periaatteen mukaisesti
- **Tunnisteiden elinkaaren hallinta**: Käytä lyhytikäisiä käyttöoikeustunnisteita, turvallista kierrätystä ja asianmukaista kohdeyleisön validointia
- **Monivaiheinen tunnistautuminen**: Edellytä MFA:ta ihmisten hallintakäytössä; käytä palvelutyökuormille sopivia ei-vuorovaikutteisia tunnistetietoja

### 3. Turvalliset tiedonsiirtoprotokollat
- **Kuljetuskerroksen tietoturva**: Käytä HTTPS:ää ja varmista varmenteiden asianmukainen validointi
	etäkäyttöisissä HTTP-pohjaisissa MCP-yhteyksissä; käytä prosessieristystä ja ympäristömuuttujien
	tunnistetietoja paikallisissa stdio-palvelimissa
- **Päästä päähän -salaus**: Toteuta lisäsalauskerroksia erittäin arkaluonteisille siirrettäville ja tallennetuille tiedoille
- **Varmenteiden hallinta**: Huolehdi varmenteiden elinkaaren hallinnasta ja automaattisesta uusimisesta
- **Protokollaversion valvonta**: Käytä MCP:n versiota `2026-07-28`, sisällytä vaaditut
	versiometatiedot jokaiseen pyyntöön ja hylkää versiot, joita ei tueta

### 4. Kehittynyt nopeusrajoitus ja resurssien suojaus
- **Monitasoinen nopeusrajoitus**: Rajoita pyyntönopeutta käyttäjän, tunnistetiedon,
  toiminnon, työkalun ja resurssin mukaan väärinkäytösten estämiseksi
- **Mukautuva nopeusrajoitus**: Käytä koneoppimiseen perustuvaa nopeusrajoitusta, joka mukautuu käyttötapoihin ja uhkien tunnusmerkkeihin
- **Resurssikiintiöiden hallinta**: Aseta asianmukaiset rajat laskentaresursseille, muistin käytölle ja suoritusaikaan
- **DDoS-suojaus**: Ota käyttöön kattava DDoS-suojaus ja liikenteen analysointijärjestelmät

### 5. Kattava lokitus ja valvonta
- **Rakenteinen auditointilokitus**: Toteuta yksityiskohtaiset, haettavat lokit kaikista MCP-toiminnoista, työkalujen suorituksista ja tietoturvatapahtumista
- **Reaaliaikainen tietoturvan valvonta**: Ota käyttöön SIEM-järjestelmiä, joissa on tekoälypohjainen poikkeamien tunnistus MCP-työkuormille
- **Tietosuojaa noudattava lokitus**: Kirjaa tietoturvatapahtumat tietosuojavaatimuksia ja säädöksiä noudattaen
- **Häiriötilanteiden hallinnan integrointi**: Yhdistä lokitusjärjestelmät automaattisiin häiriötilanteiden hallinnan työnkulkuihin

### 6. Tehostetut turvallisen tallennuksen käytännöt
- **Laitteistopohjaiset tietoturvamoduulit**: Käytä HSM-pohjaista avainten tallennusta (esimerkiksi Azure Key Vault tai AWS CloudHSM) kriittisissä salausoperaatioissa
- **Salausavainten hallinta**: Toteuta salausavainten asianmukainen kierrätys, erottelu ja käyttöoikeuksien hallinta
- **Salaisuuksien hallinta**: Tallenna kaikki API-avaimet, tunnisteet ja tunnistetiedot erillisiin salaisuuksien hallintajärjestelmiin
- **Tietojen luokittelu**: Luokittele tiedot arkaluonteisuuden mukaan ja sovella asianmukaisia suojaustoimia

### 7. Kehittynyt tunnisteiden hallinta
- **Tunnisteiden välittämisen estäminen**: Kiellä nimenomaisesti tunnisteiden välitysmallit, jotka ohittavat tietoturvan hallintakeinot
- **Kohdeyleisön validointi**: Varmista aina, että tunnisteen kohdeyleisöä koskevat väitteet vastaavat aiotun MCP-palvelimen identiteettiä
- **Väitteisiin perustuva valtuutus**: Toteuta hienojakoinen valtuutus tunnisteväitteiden ja käyttäjän ominaisuuksien perusteella
- **Tunnisteiden sitominen**: Varmista, että tunnisteet kohdistuvat tarkoitettuun MCP-resurssiin, ja
	sido sovelluksen tilatunnisteet palvelinpuolella todennettuun käyttäjään

### 8. Sovelluksen tilan suojaus

- **Salauspohjaiset tilatunnisteet**: Luo läpinäkymättömiä, ei-deterministisiä tunnisteita
	pyyntöjen välillä säilyvälle tilalle
- **Käyttäjäkohtainen sidonta**: Sido kukin tunniste palvelinpuolella todennettuun
	käyttäjään; älä luota asiakkaan antamaan käyttäjätunnukseen
- **Elinkaaren hallintakeinot**: Määritä tunnisteille vanhenemis- ja peruutuskäytännöt sekä se, miten kutsujat
	palautuvat vanhentuneesta tilasta
- **Pyyntökohtainen valtuutus**: Tarkista valtuutus uudelleen aina, kun tunniste
	esitetään; tunniste on nimi, ei tunnistetieto

### 9. Tekoälykohtaiset tietoturvan hallintakeinot
- **Kehoteruiskutusten torjunta**: Ota käyttöön Microsoft Prompt Shields sekä korostus-, erotinmerkki- ja datamerkintätekniikat
- **Työkalujen myrkyttämisen estäminen**: Validoi työkalujen metatiedot, seuraa dynaamisia muutoksia ja varmista työkalujen eheys
- **Mallin tulosteen validointi**: Tarkista mallien tulosteet mahdollisten tietovuotojen, haitallisen sisällön ja tietoturvakäytäntöjen rikkomusten varalta
- **Konteksti-ikkunan suojaus**: Toteuta hallintakeinoja konteksti-ikkunan myrkyttämisen ja manipulointihyökkäysten estämiseksi

### 10. Työkalujen suorittamisen tietoturva
- **Suorituksen eristysympäristö**: Suorita työkalut kontitetuissa, eristetyissä ympäristöissä, joissa on resurssirajoitukset
- **Tiedostojärjestelmän eristys**: Kanonisoi polut ja ratkaise symboliset linkit ennen
  sallitun hakemiston valvontaa; polkuparametri tai resurssin URI ei ole valtuutus
- **Käyttöoikeuksien erottelu**: Suorita työkalut vähimmillä tarvittavilla oikeuksilla ja erillisillä palvelutileillä
- **Verkon eristäminen**: Toteuta verkkosegmentointi työkalujen suoritusympäristöille
- **Suorituksen valvonta**: Valvo työkalujen suorittamista poikkeavan toiminnan, resurssien käytön ja tietoturvarikkomusten varalta

### 11. Jatkuva tietoturvan validointi
- **Automaattinen tietoturvatestaus**: Integroi tietoturvatestaus CI-/CD-putkiin esimerkiksi GitHub Advanced Securityn avulla
- **Haavoittuvuuksien hallinta**: Tarkista säännöllisesti kaikki riippuvuudet, mukaan lukien tekoälymallit ja ulkoiset palvelut
- **Tunkeutumistestaus**: Tee säännöllisiä tietoturva-arviointeja, jotka kohdistuvat erityisesti MCP-toteutuksiin
- **Tietoturvan koodikatselmoinnit**: Edellytä tietoturvatarkastusta kaikille MCP:hen liittyville koodimuutoksille

### 12. Tekoälyn toimitusketjun tietoturva
- **Komponenttien varmentaminen**: Varmista kaikkien tekoälykomponenttien alkuperä, eheys ja tietoturva (mallit, upotukset, API:t)
- **Riippuvuuksien hallinta**: Pidä ajan tasalla olevat luettelot kaikista ohjelmisto- ja tekoälyriippuvuuksista ja seuraa niiden haavoittuvuuksia
- **Luotetut arkistot**: Käytä kaikkien tekoälymallien, kirjastojen ja työkalujen hankintaan varmennettuja ja luotettuja lähteitä
- **Toimitusketjun valvonta**: Seuraa jatkuvasti tekoälypalveluntarjoajien ja mallivarastojen tietoturvaloukkauksia

## Kehittyneet tietoturvamallit

### Vanhoja huomioita

[Roots, Sampling, Logging ja DCR ovat vanhentuneita, mutta niitä ei ole poistettu](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Suosi eksplisiittisiä argumentteja, suoria LLM-palveluntarjoajien API-rajapintoja, stderr-/virtaa ja OpenTelemetrya,
sekä CIMD:tä tai ennakkorekisteröintiä. Protokollan säilytetty lokitus käyttää pyyntökohtaisia
`_meta["io.modelcontextprotocol/logLevel"]`tietoja, ei `logging/setLevel`.

### Zero Trust -arkkitehtuuri MCP:lle
- **Älä koskaan luota, varmista aina**: Toteuta jatkuva varmennus kaikille MCP-osapuolille
- **Mikrosegmentointi**: Eristä MCP-komponentit tarkoin määritellyillä verkko- ja identiteetinhallintakeinoilla
- **Ehdollinen käyttöoikeus**: Toteuta riskiin perustuvat käyttöoikeuden hallintakeinot, jotka mukautuvat kontekstiin ja toimintaan
- **Jatkuva riskinarviointi**: Arvioi tietoturvan tilaa dynaamisesti nykyisten uhkien tunnusmerkkien perusteella

### Yksityisyyttä suojaava tekoälyn käyttöönotto
- **Tietojen minimointi**: Tuo esiin vain kunkin MCP-toiminnon kannalta välttämättömät tiedot
- **Differentiaalinen yksityisyys**: Toteuta yksityisyyttä suojaavia tekniikoita arkaluonteisten tietojen käsittelyyn
- **Homomorfinen salaus**: Käytä kehittyneitä salaustekniikoita suojattuun laskentaan salatuilla tiedoilla
- **Hajautettu oppiminen**: Toteuta hajautettuja oppimismenetelmiä, jotka säilyttävät tietojen paikallisuuden ja yksityisyyden

### Tekoälyjärjestelmien häiriötilanteiden hallinta
- **Tekoälykohtaiset häiriötilannemenettelyt**: Kehitä tekoäly- ja MCP-kohtaisiin uhkiin räätälöityjä häiriötilanteiden hallintamenettelyjä
- **Automaattinen reagointi**: Toteuta automaattinen eristäminen ja korjaavat toimet yleisille tekoälyn tietoturvahäiriöille  
- **Forenssiset valmiudet**: Varmista valmius tekoälyjärjestelmien tietomurtojen ja tietovuotojen forenssiseen tutkintaan
- **Palautumismenettelyt**: Laadi menettelyt tekoälymallin myrkyttämisestä, kehoteruiskutushyökkäyksistä ja palveluiden tietomurroista palautumiseen

## Toteutusresurssit ja standardit

### 🏔️ Käytännön tietoturvakoulutus
- **[MCP Security Summit -työpaja (Sherpa)](https://azure-samples.github.io/sherpa/)** - Kattava käytännön työpaja MCP-palvelinten suojaamisesta Azuressa
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Viitearkkitehtuuri ja OWASP MCP Top 10 -toteutusohjeet

### Virallinen MCP-dokumentaatio
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Nykyinen MCP-protokollan määritys
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Viralliset tietoturvaohjeet
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP-valtuutusmallit
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Siirtotapavaatimukset

### Microsoftin tietoturvaratkaisut
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Kehoteruiskutusten kehittynyt torjunta
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Kattava tekoälysisällön suodatus
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Yritystason identiteetin- ja käyttöoikeuksien hallinta
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Salaisuuksien ja tunnistetietojen turvallinen hallinta
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Toimitusketjun ja koodin tietoturvaskannaus

### Tietoturvastandardit ja -kehykset
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Ajantasaiset OAuth-tietoturvaohjeet
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Verkkosovellusten tietoturvariskit
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Tekoälykohtaiset tietoturvariskit
- [NISTin tekoälyn riskienhallintakehys](https://www.nist.gov/itl/ai-risk-management-framework) - Kattava tekoälyn riskienhallinta
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Tietoturvan hallintajärjestelmät

### Käyttöönotto-oppaat ja tutoriaalit
- [Azure API Management MCP-todennus yhdyskäytävänä](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Yrityskäyttöön soveltuvat todennusmallit
- [Microsoft Entra ID MCP-palvelimien kanssa](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Identiteetintarjoajan integrointi
- [Suojatun tunnusten tallennuksen toteutus](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Tunnusten hallinnan parhaat käytännöt
- [Luottamuksellinen tekoäly](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Suojaa tietoja ja malleja käytön aikana luottamuksellisen laskennan avulla

### Edistyneet tietoturvaresurssit
- [Microsoftin tietoturvallisen ohjelmistokehityksen elinkaari](https://www.microsoft.com/sdl) - Tietoturvalliset kehityskäytännöt
- [Tekoälyn red team -ohjeistus](https://learn.microsoft.com/security/ai-red-team/) - Tekoälykohtainen tietoturvatestaus
- [Tekoälyjärjestelmien uhkamallinnus](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Tekoälyn uhkamallinnusmenetelmä
- [Tekoälyn tietosuojatekniikka](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Yksityisyyttä suojaavat tekoälytekniikat

### Vaatimustenmukaisuus ja hallinto
- [Tekoälyn GDPR-vaatimustenmukaisuus](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Tekoälyjärjestelmien tietosuojavaatimusten noudattaminen
- [Tekoälyn hallintakehys](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Vastuullisen tekoälyn käyttöönotto
- [Tekoälypalveluiden SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Tekoälypalveluntarjoajien tietoturvakontrollit
- [Tekoälyn HIPAA-vaatimustenmukaisuus](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Terveydenhuollon tekoälyn vaatimustenmukaisuusvaatimukset

### DevSecOps ja automaatio
- [Tekoälyn DevSecOps-putki](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Tekoälyn tietoturvalliset kehitysputket
- [Automaattinen tietoturvatestaus](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Jatkuva tietoturvan validointi
- [Infrastruktuurin koodina tietoturva](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Infrastruktuurin tietoturvallinen käyttöönotto
- [Tekoälyn konttiturvallisuus](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Tekoälyn työkuormien konttisoinnin tietoturva

### Valvonta ja häiriötilanteisiin reagointi  
- [Azure Monitor tekoälyn työkuormille](https://learn.microsoft.com/azure/azure-monitor/overview) - Kattavat valvontaratkaisut
- [Tekoälyn tietoturvahäiriöihin reagointi](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Tekoälykohtaiset häiriötilannemenettelyt
- [SIEM tekoälyjärjestelmille](https://learn.microsoft.com/azure/sentinel/overview) - Tietoturvatietojen ja -tapahtumien hallinta
- [Microsoft Sentinel -uhkatiedustelu](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integroi uhkatiedustelusyötteet tietoturvan valvontaan

## 🔄 Jatkuva kehittäminen

### Pysy ajan tasalla kehittyvistä standardeista
- **MCP-määrityksen päivitykset**: Seuraa MCP-määrityksen virallisia muutoksia ja tietoturvatiedotteita
- **Uhkatiedustelu**: Tilaa tekoälyn tietoturvauhkia käsittelevät syötteet ja haavoittuvuustietokannat  
- **Yhteisöön osallistuminen**: Osallistu MCP:n tietoturvayhteisön keskusteluihin ja työryhmiin
- **Säännöllinen arviointi**: Arvioi tietoturvan tilanne neljännesvuosittain ja päivitä käytäntöjä sen mukaisesti

### MCP:n tietoturvaan osallistuminen
- **Tietoturvatutkimus**: Osallistu MCP:n tietoturvatutkimukseen ja haavoittuvuuksien ilmoitusohjelmiin
- **Parhaiden käytäntöjen jakaminen**: Jaa tietoturvatoteutuksia ja opittuja kokemuksia yhteisön kanssa
- **Standardien kehittäminen**: Osallistu MCP-määrityksen kehittämiseen ja tietoturvastandardien luomiseen
- **Työkalujen kehittäminen**: Kehitä ja jaa tietoturvatyökaluja ja -kirjastoja MCP-ekosysteemille

---

*Tämä asiakirja kuvaa MCP:n tietoturvan parhaita käytäntöjä 9. syyskuuta 2026,
MCP-määrityksen perusteella `2026-07-28`. Tietoturvakäytäntöjä tulee säännöllisesti
arvioida uudelleen protokollan ja uhkaympäristön kehittyessä.*

## Yhteenveto

Valtuuta kukin toiminto itsenäisesti ja käsittele ulkoista sisältöä epäluotettavana,
ja suojaa tila luottamatta tunnisteen hallussapitoon.

## Mitä seuraavaksi

- Edellinen: [Tietoturvaoppitunti](./README.md)
- Valinnainen seuraava: [MCP:n tietoturvan parhaat käytännöt](./mcp-security-best-practices.md)
- Takaisin: [Tietoturvamoduulin yleiskatsaus](./README.md)
- Jatka ydinkokonaisuutta: [Yksinkertainen todennus](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->