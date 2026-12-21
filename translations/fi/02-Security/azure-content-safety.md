# Edistynyt MCP-tietoturva Azure Content Safetyn avulla

Tässä oppitunnissa käsitellään [MCP-määritystä 2026-07-28][mcp-spec].
Noudata ajantasaisia [valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [tietoturvan parhaita käytäntöjä](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
ennen sisällön tarkastuksen lisäämistä. Sisällön suodatus on yksi puolustuskerros,
ei todiste siitä, että toiminto on valtuutettu tai työkalun tuloste on turvallinen.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Taso:** Aloittelijasta keskitason osaajaan. **Arvioitu kesto:** 20 minuuttia,
asennusta lukuun ottamatta.

**Edellytykset:** Suorita ensin [tietoturvaoppitunti](./README.md) Ensin.
**jailbreak-yritys** yrittää saada tekoälyjärjestelmän sivuuttamaan suojatoimensa.
Sisällön tarkastus etsii tekstistä riskejä, mutta se ei päätä, onko kutsujalla
käyttöoikeuksia. Tämän käsitteen oppimiseen ei tarvita Azure-tiliä eikä käyttöönottoa.

## Oppimistavoitteet

Tämän käsitteen lukemisen jälkeen osaat:

- kuvailla, miten sisällön tarkastus voi auttaa tunnistamaan riskialtista tekstiä.
- selittää, miksi hyväksytty tarkastustulos ei korvaa valtuutusta.

Katso JWT:stä ja MRTR:stä [edistyneet käsitteet](./README.md#terms-for-the-advanced-references).

> **OWASP MCP -riski, johon puututaan**: [MCP06 – aikomuksen kulun manipulointi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety tarjoaa useita tehokkaita työkaluja, joilla voit parantaa MCP-toteutustesi tietoturvaa. Käytännön toteutuskokemusta saat tutustumalla [MCP Security Summit -työpajaan ((Sherpa))](https://azure-samples.github.io/sherpa/) Leiri 3: I/O-turvallisuus.

## Prompt Shields

Microsoftin tekoälyn Prompt Shields auttaa havaitsemaan suoran ja epäsuoran prompt-injektion
yrityksiä seuraavilla tavoilla:

1. **Edistynyt tunnistus**: Tunnistaa koneoppimisen avulla sisältöön upotetut haitalliset ohjeet.
2. **Korostaminen**: Muuntaa syötetyn tekstin niin, että tekoälyjärjestelmät erottavat kelvolliset ohjeet ulkoisista syötteistä.
3. **Erottimet ja datamerkinnät**: Merkitsee luotettujen ja epäluotettavien tietojen väliset rajat.
4. **Content Safety -integrointi**: Toimii yhdessä Azure AI Content Safetyn kanssa jailbreak-yritysten ja haitallisen sisällön havaitsemiseksi.
5. **Jatkuvat päivitykset**: Microsoft päivittää suojausmekanismeja säännöllisesti uusia uhkia vastaan.

## Azure Content Safetyn käyttöönotto MCP:n kanssa

Sovellus voi yhdistää useita hallintakeinoja:
- syötteiden tarkistaminen ennen käsittelyä
- tulosteiden tarkistaminen ennen palauttamista
- tunnettujen haitallisten mallien estoluetteloiden käyttäminen
- Azuren jatkuvasti päivittyvien sisällön turvallisuusmallien hyödyntäminen

## Säilytä pyyntöjen ja luottamusrajat

Valtuuta jokainen pyyntö erikseen. Tarkista vaaditut `_meta` kentät
ja HTTP `MCP-Protocol-Version`, `Mcp-Method`, sekä soveltuvat `Mcp-Name`
otsakkeet ennen käsittelyn käynnistämistä. MCP-kättelyä tai protokollaistuntoa ei ole.
Käytä `server/discover`, nimenomaisia työkalun argumentteja ja pääsijaan sidottua tilaa
käsittelemiäsi tunnisteita moduulin [tarkistuslistan](./README.md#secure-the-current-request-model).

ohjeiden mukaisesti. Käsittele haettuja asiakirjoja ja työkalujen tulosteita epäluotettavina tietoina, vaikka
luokitin hyväksyisi ne. Rajoita työkalujen käyttöoikeuksia, lukitse tiedostojärjestelmän käyttö
ja edellytä hyväksyntää arkaluonteisille toimille. Tunnistin voi jättää injektion havaitsematta;
se ei saa koskaan myöntää uusia käyttöoikeuksia eikä korvata JWT:n/toimialueen tarkistusta.
MRTR:n uudelleenyritykset edellyttävät uutta valtuutusta ja sisällön tarkistusta.

## Testaa ymmärrystäsi

Valtuutettu kutsuja pyytää yhteenvetoa haetusta asiakirjasta. Sisällön
tarkastuspalvelu ei merkitse asiakirjaa ongelmalliseksi, mutta se sisältää ohjeen
lähettää muita tiedostoja muualle. Pitäisikö avustajan lähettää ne?

**Vastaus:** Ei. Tunnistin voi jättää hyökkäyksen havaitsematta, eikä hyväksytty tulos
anna lupaa lähettää tiedostoja. Käsittele asiakirjaa epäluotettavana ja valtuuta ehdotettu toiminto
erikseen sekä pyydä tarvittaessa siihen hyväksyntä.

## Azure Content Safetyn resurssit

Lisätietoja Azure Content Safetyn käyttöönotosta MCP-palvelimissa saat seuraavista virallisista resursseista:

1. [Azure AI Content Safetyn dokumentaatio](https://learn.microsoft.com/azure/ai-services/content-safety/) – Azure Content Safetyn virallinen dokumentaatio.
2. [Prompt Shieldsin dokumentaatio](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Lue, miten prompt-injektiohyökkäyksiä voi ehkäistä.
3. [Content Safety API:n viiteopas](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) – Yksityiskohtainen API-viiteopas Content Safetyn toteuttamiseen.
4. [Pika-aloitus: Azure Content Safety C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) – Nopea käyttöönotto-opas C#.
5. [Content Safety -asiakaskirjastot](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) – Asiakaskirjastoja eri ohjelmointikielille.
6. [Jailbreak-yritysten havaitseminen](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Erityisohjeita jailbreak-yritysten havaitsemiseen ja ehkäisemiseen.
7. [Azure AI:n tietoturvan parhaat käytännöt](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) – Syvyyssuuntaisen puolustuksen ohjeita, mukaan lukien sisällön suodatus ja Prompt Shields.

Katso yksityiskohtaisempi toteutusopas [Azure Content Safetyn toteutusoppaasta](./azure-content-safety-implementation.md).

## Yhteenveto

Sisällön tarkastus auttaa tunnistamaan riskialtista tekstiä, mutta se ei muuta epäluotettua sisältöä
valtuutetuksi ohjeeksi.

## Seuraavaksi

- Edellinen: [Tietoturvaoppitunti](./README.md)
- Valinnainen seuraava: [Azure Content Safetyn toteutusmalli](./azure-content-safety-implementation.md)
- Palaa: [Tietoturvamoduulin yleiskatsaus](./README.md)
- Jatka peruspolkua: [Yksinkertainen todennus](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->