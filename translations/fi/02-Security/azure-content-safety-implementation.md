# Azure Content Safetyn toteuttaminen MCP:n kanssa

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28][mcp-spec].
Noudata nykyisiä [valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [virallisia tietoturvan parhaita käytäntöjä](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Tässä kuvataan integraatiomalli, ei suoritettavaa Azure SDK -toteutusta.
Oheinen paikallinen valtuutusnäyte ei ota käyttöön Azure-resursseja.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Taso:** Tason 2 suunnittelureferenssi. **Arvioitu kesto:** 20 minuuttia,
ilman käyttöönottoa.

**Edellytykset:** Lue [Azure Content Safetyn käsitteet](./azure-content-safety.md)
ja suorita [tietoturvaoppitunti](./README.md). **Väliohjelmisto** on koodia, joka
suoritetaan osana pyyntöjen käsittelyä; **luokitin** analysoi sisällöstä
mahdollisia riskejä. Luokittimen tulos ei anna valtuutusta. Katso
[edistyneet termit](./README.md#terms-for-the-advanced-references) OAuth-pyyntöjen
termejä varten. Tällä sivulla kuvataan, mihin tarkistukset kuuluvat; kyseessä ei ole suoritettava
Azure SDK -toteutus. Käytä linkitettyä Azuren pika-aloitusohjetta palvelun määritykseen.

## Oppimistavoitteet

Tämän suunnittelureferenssin luettuasi osaat:

- Sijoittaa sisällön tarkistamisen ja valtuutuksen pyyntövirtaan.
- Kuvata, mitä tehdä, jos pakollisen tarkistuksen aikakatkaisu umpeutuu.

> **OWASP MCP -riski, johon vastataan**: [MCP06 – aikomusvirran väärentäminen](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

MCP:n tietoturvan vahvistamiseksi kehoteinjektiota, työkalujen myrkyttämistä ja muita tekoälyyn liittyviä haavoittuvuuksia vastaan Azure Content Safetyn integrointi on erittäin suositeltavaa. Tämä toteutusopas on linjassa seuraavan kanssa: [MCP Security Summit -työpaja (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrointi MCP-palvelimeen

Voit integroida Azure Content Safetyn MCP-palvelimeesi lisäämällä sisällönturvasuodattimen väliohjelmistona pyyntöjen käsittelyputkeen:

1. Alusta suodatin palvelimen käynnistyksen aikana.
2. Todenna jokainen pyyntö, validoi käyttöoikeusalueet ja argumentit sekä tarkista sen
   `Host`, `Origin`, varattu `_meta`ja peilatut HTTP-otsakkeet.
3. Tarkista epäluotettu sisältö ennen työkalun suorittamista. Pidä toimintojen käyttöoikeudet
   erillään sisällön luokittimen päätöksestä.
4. Tarkista lähtevä sisältö ennen sen palauttamista, mukaan lukien sisältö, joka on saatu
   jatkokäsittelyn työkaluista. Säilytä protokollan `resultType` kirjekuori.
5. Kirjaa tietoturvatapahtumat ilman arkaluonteisia tietoja ja luo hälytys käytäntörikkomuksista tallentamatta
   tunnuksia, henkilötietoja tai raakaa arkaluonteista sisältöä.
6. Jos tarkistus epäonnistuu, pysäytä suojattu toiminto ja palauta selkeä
   virhe. Älä koskaan jatka ikään kuin tietoturvatarkistus olisi läpäisty.

MCP `2026-07-28` ei sisällä alustusvaihtokättelyä tai protokollaistuntoa. Käytä
`server/discover` ja eksplisiittisiä argumentteja tai päämieheen sidottuja kahvoja. MRTR:n
osalta valtuuta uudelleen ja tarkista sisältö jokaisella uudelleenyrityksellä; varmista suojattu
`requestState` ennen käyttöä. Katso
[pyyntömallin tarkistuslista](./README.md#secure-the-current-request-model).

Sisällön tarkistus voi auttaa tunnistamaan vaarallista tai vihamielistä tekstiä, mutta se ei voi
taata työkalujen myrkyttämisen, tietojen suodattamisen tai haitallisen sisällön havaitsemista.
Käytä erillisinä suojakeinoina työkalujen eheyden tarkistuksia, käyttöoikeuksien hallintaa ja tulosteiden
käsittelyä.

## Tarkista virhetilanne

Oletetaan, että tarkistuspalvelun aikakatkaisu umpeutuu ennen kuin työkalu suorittaa toiminnon,
jonka käytäntösi edellyttää tarkistettavaksi. Pysäytä toiminto ja palauta
selkeä virhe sen sijaan, että käsittelisit aikakatkaisua hyväksyttynä tuloksena. Yritä uudelleen vasta
kun uusi pyyntö on valtuutettu ja tarkistus onnistuu.

## Azure Content Safetyn integroinnin parhaat käytännöt

1. **Mukautetut estoluettelot**: Luo mukautettuja estoluetteloita erityisesti MCP-injektiomalleja varten
2. **Vakavuuden säätäminen**: Säädä vakavuuskynnyksiä käyttötapauksesi ja riskinsietokykysi mukaan
3. **Kattava kattavuus**: Tarkista sisällön turvallisuus kaikista syötteistä ja tulosteista
4. **Välimuisti**: Yksilöi tarkistustulokset sisällön, käytännön/malliversion ja
   vuokralaisen rajan mukaan. Noudata `ttlMs`/`cacheScope` MCP-tuloksille; älä käytä uudelleen
   toisen päämiehen välimuistiin tallentamaa sisältöä tai valtuutuspäätöksiä.
5. **Virhetilanteiden käsittely**: Estä toiminto, jos tarkistuspalvelu ei vastaa tai on poissa käytöstä,
   kun toiminto edellyttää tarkistusta; palauta selkeä virhe
6. **Käyttäjäpalaute**: Anna käyttäjille selkeää palautetta, kun sisältö estetään turvallisuussyistä
7. **Jatkuva parantaminen**: Päivitä estoluetteloita ja malleja säännöllisesti uusien uhkien perusteella

Luokittimet eivät pysty luotettavasti estämään kaikkia kehoteinjektioita. Käsittele hyväksyttyä
sisältöä epäluotettavana, noudata vähimpien oikeuksien periaatetta, rajoita tiedostojärjestelmän käyttöä symbolisten linkkien
ratkaisemisen jälkeen ja edellytä ihmisen hyväksyntää arkaluonteisille toiminnoille.

## Lisäresurssit

### OWASP MCP:n tietoturvaohjeistus
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) – Kattava OWASP MCP Top 10 Azure-toteutuksineen
- [MCP06 – kehoteinjektio](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) – Yksityiskohtaisia malleja kehoteinjektioiden torjumiseen
- [MCP Security Summit -työpaja](https://azure-samples.github.io/sherpa/) – Käytännönläheisessä Camp 3:ssa: I/O Security käsitellään sisällön turvallisuutta

### Azure-dokumentaatio
- [Azure Content Safetyn yleiskatsaus](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields -dokumentaatio](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safetyn pika-aloitusohje](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Yhteenveto

Tarkista sisältö erillisenä kerroksena ja pysäytä suojatut toiminnot, jos pakollinen
tarkistus epäonnistuu. Jatka pyyntöjen valtuuttamista ja työkalujen käytön rajoittamista.

## Seuraavaksi

- Edellinen: [Azure Content Safetyn käsitteet](./azure-content-safety.md)
- Palaa kohtaan: [Tietoturvaoppitunti](./README.md)
- Jatka ydinkokonaisuutta: [Yksinkertainen tunnistautuminen](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->