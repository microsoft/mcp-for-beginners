# MCP:n tietoturvan parhaat käytännöt

Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Taso:** Keskitason ja edistyneen tason viiteopas. **Arvioitu kesto:** 30 minuuttia,
ilman käyttöönottoa.

**Edellytykset:** Suorita ensin [tietoturvaoppitunti](./README.md) .
**JWT** on tunnusmuoto, joka sisältää väittämiä; sen kohdeyleisö kertoo tarkoitetun
palvelun ja sen käyttöoikeusalue sallitut toiminnot. Käsitteet
[edistyneissä aiheissa](./README.md#terms-for-the-advanced-references) selittävät MRTR:n,
PKCE:n ja asiakkaan rekisteröinnin.

## Oppimistavoitteet

Tämän viiteoppaan luettuasi osaat:

- Erottaa tunnuksen kelpoisuuden tarkistamisen, tilan omistajuuden ja työkalun sisällön tarkistukset.
- Valita, mitkä tietoturvan tarkistuslistan osiot soveltuvat palvelimen arviointiin.

## Valitse tarkastuspolku

Aloita tunnustietoturvasta, tilatunnisteista, tekoälykohtaisista uhkista ja käyttöoikeuksista
(osioista 1–4). Osioissa 5–12 käsitellään valinnaisia toiminta- ja yritystason
käytäntöjä. Tunnista kunkin hallintakeinon kohdalla, mikä komponentti panee sen täytäntöön ja mitä
näyttöä tarkastelisit; pelkkä tarkistuslista ei suojaa palvelinta.

**Tarkista:** Jos kutsuja esittää kelvollisen tunnuksen, joka on tarkoitettu toiselle palvelimelle, pitäisikö
tämän palvelimen hyväksyä se? Ei. Tunnuksen on oltava myönnetty tälle palvelimelle, ja sen on täytettävä sen
valtuutusvaatimukset, mukaan lukien mahdolliset vaaditut käyttöoikeusalueet.

> **Tärkeää:** Tämä asiakirja perustuu määritykseen
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ja viralliseen asiakirjaan
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Noudata [valtuutusmääritystä](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [ajantasaista pyyntömallin tarkistuslistaa](./README.md#secure-the-current-request-model).
Käytä [suoritettavaa valtuutusesimerkkiä](./samples/cimd-dcr-auth/README.md) harjoitellaksesi
JWT:n tarkistamista jokaisen pyynnön yhteydessä sekä toimintokohtaisia käyttöoikeusalueita.

## Nykyiset protokollarajat

MCP `2026-07-28` on tilaton: siinä ei ole `initialize`, protokollan istunto-otsakkeita eikä
erillistä GET-virtaa. Selvitä ominaisuudet käyttämällä `server/discover` ja lähetä
varatut `_meta` kentät jokaisen pyynnön yhteydessä. HTTP:ssä peilaa versio,
menetelmä ja nimetty toiminto kenttiin `MCP-Protocol-Version`, `Mcp-Method`, ja
`Mcp-Name`. Tarkista `Host` sekä mukana oleva `Origin`.

Vastaukset sisältävät `resultType`; pidä kutsujasta riippuvat välimuistivihjeet yksityisinä ja
valtuuta välimuistista luetut tiedot uudelleen. Lisäsyötteissä käytetään MRTR:ää, ei palvelimen itsenäisesti
aloittamia pyyntöjä. Sido eheydeltään suojattu `requestState` kutsujaan, alkuperäiseen toimintoon ja vanhenemisaikaan; valtuuta
uudelleenyritykset uudelleen ja vaadi
kertakäyttöisyyttä silloin, kun sitä edellytetään.

## 🏔️ Käytännön tietoturvakoulutus

Käytännön toteutuskokemuksen kartuttamiseksi suosittelemme **[MCP Security Summit -työpajaa (Sherpa)](https://azure-samples.github.io/sherpa/)** – kattavaa, opastettua retkeä MCP-palvelinten suojaamiseen Azuressa. Työpajassa käsitellään kaikkia OWASP MCP Top 10 -riskejä menetelmällä ”haavoittuva → hyväksikäyttö → korjaus → validointi”.

Kaikki tämän asiakirjan käytännöt ovat yhdenmukaisia oppaan kanssa **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** josta saat Azure-kohtaisia toteutusohjeita.

## MCP-toteutusten keskeiset tietoturvakäytännöt

Model Context Protocol tuo mukanaan ainutlaatuisia tietoturvahaasteita, jotka ulottuvat
perinteistä ohjelmistoturvallisuutta laajemmalle. Näillä käytännöillä vastataan perustavanlaatuisiin
vaatimuksiin ja MCP-kohtaisiin uhkiin, kuten kehoteruiskeisiin, työkalujen
myrkyttämiseen, tilatunnisteiden kaappaamiseen, hämmentyneen sijaisen ongelmiin ja tunnusten
välityshaavoittuvuuksiin.

### **PAKOLLISET tietoturvavaatimukset** 

**MCP-määrityksen kriittiset vaatimukset:**

> **EI SAA**: MCP-palvelimet **EI SAA** hyväksyä tunnuksia, joita ei ole nimenomaisesti myönnetty MCP-palvelimelle
> 
> **ON**: valtuutusta toteuttavien MCP-palvelinten **ON** tarkistettava KAIKKI saapuvat pyynnöt
>  
> **EI SAA**: MCP-palvelimet **EI SAA** pitää tilatunnisteen hallussapitoa todennuksena
>
> **ON**: staattista kolmannen osapuolen asiakastunnusta käyttävien MCP-välityspalvelinten **ON**
> hankittava kunkin MCP-asiakkaan suostumus ennen valtuutuksen välittämistä

---

## 1. **Tunnusten tietoturva ja todennus**

**Todennuksen ja valtuutuksen hallintakeinot:**
   - **Perusteellinen valtuutuksen tarkastus**: Tarkasta MCP-palvelimen valtuutuslogiikka kattavasti ja varmista, että vain tarkoitetut käyttäjät ja asiakkaat pääsevät resursseihin
   - **Ulkoisen identiteetintarjoajan integrointi**: Käytä vakiintuneita identiteetintarjoajia, kuten Microsoft Entra ID:tä, äläkä toteuta mukautettua todennusta
   - **Tunnuksen kohdeyleisön tarkistaminen**: Varmista aina, että tunnukset on nimenomaisesti myönnetty MCP-palvelimellesi – älä koskaan hyväksy ylemmän tason tunnuksia
   - **Tunnuksen elinkaaren asianmukainen hallinta**: Toteuta turvallinen tunnusten kierto ja vanhenemiskäytännöt sekä estä tunnusten uudelleentoistohyökkäykset
   - **Resurssien etsintä**: Julkaise RFC 9728 -metatiedot ja `resource_metadata`
     haaste; sisällytä RFC 8707 `resource` valtuutus- ja tunnuspyyntöihin
   - **Myöntäjään sitominen**: Tallenna rekisteröinnit ja tunnukset myöntäjän mukaan avaimella ja
     rekisteröi uudelleen, kun valitaan uusi valtuutuspalvelin

**Suojattu tunnusten tallennus:**
   - Käytä kaikkien salaisten tietojen tallentamiseen Azure Key Vaultia tai vastaavia suojattuja tunnistetietovarastoja
   - Salaa tunnukset sekä tallennettuina että siirron aikana
   - Kierrätä tunnistetiedot säännöllisesti ja valvo luvattomia käyttöyrityksiä

## 2. **Tilatunnisteiden ja siirron tietoturva**

**Sovelluksen tilan turvalliset käytännöt:**

- **Läpinäkymättömät tilatunnisteet**: Käytä suojattuja, ei-deterministisiä tunnisteita sellaiseen
   sovelluksen tilaan, joka säilyy pyyntöjen välillä
- **Käyttäjäkohtainen sidonta**: Sido tunnisteet palvelinpuolella todennettuun
   käyttäjään ja hylkää niiden käyttö toisen käyttäjän nimissä
- **Elinkaaren hallinta**: Vanhenna ja peruuta tunnisteet haavoittuvuusikkunoiden
   rajoittamiseksi
- **Valtuutus jokaisen pyynnön yhteydessä**: Älä koskaan pidä tilatunnistetta todennuksena;
   valtuuta jokainen sen sisältävä pyyntö

**Siirtokerroksen tietoturva:**

- Edellytä tuotantoympäristön etäkäytön HTTP-siirroilta HTTPS-yhteyttä
- Eristä paikalliset stdio-palvelimet prosesseilla ja käytä ympäristön tunnistetietoja
- Määritä ajantasainen TLS sekä asianmukainen varmenteiden kierto ja tarkistus

## 3. **Tekoälykohtainen uhkasuojaus** 🤖

**Kehoteruiskeiden torjunta:**
   - **Microsoft Prompt Shields**: Ota käyttöön AI Prompt Shields haitallisten ohjeiden edistyneeseen tunnistamiseen ja suodatukseen
   - **Syötteen validointi**: Tarkista argumentit ja valvo valtuutusta; pelkkä syötteen validointi ei estä kaikkia kehoteruiskeita tai hämmentyneen sijaisen hyökkäyksiä
   - **Sisällön rajat**: Käsittele työkalujen tulosteita, resurssitekstiä ja metatietoja
     epäluotettavina tietoina. Erottimet ja luokittelijat eivät ole valtuutuksen hallintakeinoja

**Työkalujen myrkyttämisen ehkäisy:**
   - **Työkalujen metatietojen validointi**: Toteuta työkalumääritelmien eheystarkistukset ja valvo odottamattomia muutoksia
   - **Dynaamisten työkalujen valvonta**: Valvo suorituksenaikaista toimintaa ja määritä hälytykset odottamattomille suoritusmalleille
   - **Hyväksyntätyönkulut**: Edellytä käyttäjän nimenomaista hyväksyntää työkalujen ja ominaisuuksien muutoksille

## 4. **Käyttöoikeuksien hallinta**

**Vähimpien oikeuksien periaate:**
   - Myönnä MCP-palvelimille vain niiden aiottuun toimintaan tarvittavat vähimmäisoikeudet
   - Toteuta roolipohjainen käyttöoikeuksien hallinta (RBAC) yksityiskohtaisilla käyttöoikeuksilla
   - Tarkista käyttöoikeudet säännöllisesti ja valvo jatkuvasti oikeuksien laajentumista

**Suorituksenaikaiset käyttöoikeuksien hallintakeinot:**
   - Aseta resurssirajoituksia resurssien ehtymiseen tähtäävien hyökkäysten estämiseksi
   - Eristä työkalujen suoritusympäristöt säiliöillä  
   - Rajoita tiedostojärjestelmän käyttöä kanonisoinnin ja symbolisten linkkien selvittämisen jälkeen;
     nimenomaiset polkuargumentit ja resurssien URI-tunnisteet eivät anna käyttöoikeutta
   - Ota hallintatoiminnoissa käyttöön juuri oikeaan aikaan myönnettävä käyttöoikeus

## 5. **Sisällön turvallisuus ja valvonta**

**Sisällön turvallisuuden toteutus:**
   - **Azure Content Safetyn integrointi**: Käytä Azure Content Safetya haitallisen sisällön, jailbreak-yritysten ja käytäntörikkomusten tunnistamiseen
   - **Käyttäytymisen analysointi**: Valvo suorituksenaikaista käyttäytymistä MCP-palvelimen ja työkalujen suorituksen poikkeamien havaitsemiseksi
   - **Kattava lokikirjaus**: Kirjaa kaikki todennusyritykset, työkalukutsut ja tietoturvatapahtumat turvalliseen, peukaloinnilta suojattuun tallennuspaikkaan

**Jatkuva valvonta:**
   - Hälytä reaaliajassa epäilyttävistä malleista ja luvattomista käyttöyrityksistä  
   - Integroi SIEM-järjestelmiin keskitettyä tietoturvatapahtumien hallintaa varten
   - Tarkasta MCP-toteutukset säännöllisesti tietoturvan ja tunkeutumistestauksen avulla

## 6. **Toimitusketjun tietoturva**

**Komponenttien varmentaminen:**
   - **Riippuvuuksien tarkistus**: Käytä automatisoitua haavoittuvuustarkistusta kaikille ohjelmistoriippuvuuksille ja tekoälykomponenteille
   - **Alkuperän validointi**: Varmista mallien, tietolähteiden ja ulkoisten palvelujen alkuperä, lisenssit ja eheys
   - **Allekirjoitetut paketit**: Käytä kryptografisesti allekirjoitettuja paketteja ja tarkista allekirjoitukset ennen käyttöönottoa

**Suojattu kehitysputki:**
   - **GitHub Advanced Security**: Ota käyttöön salaisuuksien tarkistus, riippuvuusanalyysi ja staattinen CodeQL-analyysi
   - **CI/CD:n tietoturva**: Integroi tietoturvan validointi automaattisiin käyttöönottoputkiin
   - **Artefaktien eheys**: Toteuta käyttöönotettujen artefaktien ja määritysten kryptografinen varmennus

## 7. **OAuth-tietoturva ja hämmentyneen sijaisen ongelman ehkäisy**

**OAuth 2.1:n toteutus:**

- **PKCE**: Käytä valtuutuskoodivirtaa ja **S256:ta**
- **Asiakkaan rekisteröinti**: Suosi Client ID Metadata Documents -asiakirjoja tai
  ennakkorekisteröintiä; käytä vanhentunutta dynaamista asiakkaan rekisteröintiä vain
  yhteensopivuuden varmistavana varakeinona
- **Nimenomainen suostumus**: Staattista kolmannen osapuolen asiakastunnusta käyttävien MCP-välityspalvelinten on
  hankittava kunkin MCP-asiakkaan suostumus ennen valtuutuksen välittämistä
- **Uudelleenohjaus-URI:n tarkistus**: Edellytä uudelleenohjaus-URI:n ja asiakastunnuksen täsmällistä tarkistusta
- **Vastauksen myöntäjä**: Vertaa mukana olevaa RFC 9207 -arvoa `iss` täsmälleen siihen
  validoituun myöntäjään, joka tallennettiin ennen uudelleenohjausta, vaikka arvoa ei olisi ilmoitettu.
  Hylkää puuttuva `iss` ennen koodin vaihtoa, jos tuen ilmoitettiin olevan käytössä
- **CIMD ja etsinnän SSRF**: Tarkista metatietojen identiteetti ja uudelleenohjaus-URI:t.
  Rajoita lähtevää liikennettä, ratkaistuja IP-osoitteita, uudelleenohjauksia, DNS-muutoksia, vastausten kokoa ja
  aikakatkaisuja; älä oleta HTTPS-URL-osoitteen olevan turvallinen noutaa

### Vanhoja käytäntöjä koskevat huomautukset

[Roots, Sampling, Logging ja DCR on merkitty vanhentuneiksi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
mutta niitä ei ole poistettu tästä määritysversiosta. Suosi nimenomaisia polkuargumentteja ja rajoitettua ympäristöä,
suoria palveluntarjoajan rajapintoja, stderr-tulostusta,/OpenTelemetryä sekä CIMD:tä tai ennakkorekisteröintiä.
Jos protokollan lokikirjaus säilytetään, aseta `io.modelcontextprotocol/logLevel` se
jokaisen pyynnön `_meta`yhteydessä; älä käytä pysyvää lokitustason asetusta.

**Välityspalvelimen tietoturva:**

- Estä valtuutuksen ohittaminen staattisen asiakastunnuksen hyväksikäytöllä
- Toteuta asianmukaiset suostumuksen työnkulut kolmannen osapuolen rajapintojen käytölle
- Valvo valtuutuskoodien varastamista ja luvatonta rajapintojen käyttöä

## 8. **Poikkeamien hallinta ja palautuminen**

**Nopea reagointikyky:**
   - **Automaattinen reagointi**: Toteuta automatisoidut järjestelmät tunnistetietojen kiertoa ja uhkien rajaamista varten
   - **Palautusmenettelyt**: Mahdollisuus palauttaa nopeasti tunnetusti hyvät määritykset ja komponentit
   - **Forensiset valmiudet**: Yksityiskohtaiset tarkastusketjut ja lokit poikkeamien tutkintaa varten

**Viestintä ja koordinointi:**
   - Selkeät tietoturvapoikkeamien eskalointimenettelyt
   - Integrointi organisaation poikkeamien hallintatiimeihin
   - Säännölliset tietoturvapoikkeamien simulaatiot ja harjoitukset

## 9. **Vaatimustenmukaisuus ja hallinto**

**Sääntelyn noudattaminen:**
   - Varmista, että MCP-toteutukset täyttävät toimialakohtaiset vaatimukset (GDPR, HIPAA, SOC 2)
   - Toteuta tekoälyn tietojenkäsittelyä koskevat tietojen luokittelu- ja tietosuojakeinot
   - Ylläpidä kattavaa dokumentaatiota vaatimustenmukaisuuden tarkastuksia varten

**Muutostenhallinta:**
   - Viralliset tietoturvan tarkastusprosessit kaikille MCP-järjestelmän muutoksille
   - Määritysten muutosten versionhallinta ja hyväksyntätyönkulut
   - Säännölliset vaatimustenmukaisuuden arvioinnit ja puuteanalyysit

## 10. **Edistyneet tietoturvan hallintakeinot**

**Zero Trust -arkkitehtuuri:**
   - **Älä koskaan luota, varmista aina**: Käyttäjien, laitteiden ja yhteyksien jatkuva varmentaminen
   - **Mikrosegmentointi**: Yksityiskohtaiset verkonhallintakeinot, jotka eristävät yksittäiset MCP-komponentit
   - **Ehdollinen käyttö**: Riskiin perustuvat käyttöoikeudet, jotka mukautuvat nykyiseen tilanteeseen ja käyttäytymiseen

**Sovelluksen suorituksenaikainen suojaus:**
   - **Sovelluksen suorituksenaikainen itsesuojaus (RASP)**: Ota käyttöön RASP-tekniikoita uhkien reaaliaikaiseen tunnistamiseen
   - **Sovelluksen suorituskyvyn valvonta**: Valvo suorituskyvyn poikkeamia, jotka voivat viitata hyökkäyksiin
   - **Dynaamiset tietoturvakäytännöt**: Toteuta tietoturvakäytännöt, jotka mukautuvat nykyiseen uhkatilanteeseen

## 11. **Integrointi Microsoftin tietoturvaekosysteemiin**

**Kattava Microsoft-tietoturva:**
   - **Microsoft Defender for Cloud**: MCP-työkuormien pilvitietoturvan tilanhallinta
   - **Azure Sentinel**: Pilvinatiiviset SIEM- ja SOAR-ominaisuudet edistyneeseen uhkien tunnistamiseen
   - **Microsoft Purview**: Tekoälyn työnkulkujen ja tietolähteiden tiedonhallinta ja vaatimustenmukaisuus

**Identiteetin ja käyttöoikeuksien hallinta:**
   - **Microsoft Entra ID**: Yritystason identiteetinhallinta ehdollisen käytön käytännöillä
   - **Privileged Identity Management (PIM)**: Juuri oikeaan aikaan myönnettävä käyttöoikeus ja hyväksyntätyönkulut hallintatoimintoja varten
   - **Identity Protection**: Riskiin perustuva ehdollinen käyttö ja automaattinen uhkiin reagointi

## 12. **Tietoturvan jatkuva kehittäminen**

**Ajantasalla pysyminen:**
   - **Määritysten seuranta**: Tarkista säännöllisesti MCP-määritysten päivitykset ja tietoturvaohjeiden muutokset
   - **Uhkatiedustelu**: Integroi tekoälykohtaisia uhkatietosyötteitä ja vaarantumisen merkkejä
   - **Tietoturvayhteisöön osallistuminen**: Osallistu aktiivisesti MCP-tietoturvayhteisöön ja haavoittuvuuksien ilmoitusohjelmiin

**Mukautuva tietoturva:**
   - **Koneoppimisen tietoturva**: Käytä koneoppimiseen perustuvaa poikkeamien tunnistusta uusien hyökkäysmallien havaitsemiseen
   - **Ennakoiva tietoturva-analytiikka**: Toteuta ennakoivia malleja uhkien tunnistamiseksi etukäteen
   - **Tietoturvan automatisointi**: Päivitä tietoturvakäytännöt automaattisesti uhkatiedustelun ja määritysmuutosten perusteella

---

## **Keskeiset tietoturvaresurssit**

### **Virallinen MCP-dokumentaatio**
- [MCP-määritys (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP:n tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP:n valtuutusmääritys](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP:n MCP-tietoturvaresurssit**
- [OWASP:n MCP:n Azure-tietoturvaopas](https://microsoft.github.io/mcp-azure-security-guide/) - Kattava OWASP:n MCP Top 10 ja sen toteutus Azuressa
- [OWASP:n MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Viralliset MCP:n tietoturvariskit
- [MCP Security Summit -työpaja (Sherpa)](https://azure-samples.github.io/sherpa/) - Käytännönläheistä tietoturvakoulutusta MCP:stä Azuressa

### **Microsoftin tietoturvaratkaisut**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID:n tietoturva](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Tietoturvastandardit**
- [OAuth 2.0:n tietoturvan parhaat käytännöt (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP:n suurten kielimallien Top 10](https://genai.owasp.org/)
- [NISTin tekoälyn riskienhallintakehys](https://www.nist.gov/itl/ai-risk-management-framework)

### **Toteutusoppaat**
- [Azure API Managementin MCP-todennusyhdyskäytävä](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID MCP-palvelinten kanssa](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Tietoturvahuomautus:** MCP:n tietoturvakäytännöt kehittyvät nopeasti. Tarkista aina
> ajantasainen [MCP-määritys](https://modelcontextprotocol.io/specification/2026-07-28/)
> ja [virallinen tietoturvadokumentaatio](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> ennen käyttöönottoa.

## Yhteenveto

Tunnuksen kelpoisuuden tarkistus, käyttöoikeuspäätökset, tilan omistajuuden tarkistukset ja sisällön
tarkastus suojaavat eri rajoja. Mikään niistä ei korvaa muita.

## Seuraavaksi

- Edellinen: [Tietoturvan pikaopas](./mcp-best-practices.md)
- Valinnainen seuraava: [MCP:n tietoturvakontrollit](./mcp-security-controls.md)
- Palaa kohtaan: [Tietoturvamoduulin yleiskatsaus](./README.md)
- Jatka pääpolkua: [Yksinkertainen todennus](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->