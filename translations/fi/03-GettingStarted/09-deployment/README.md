# MCP-palvelinten käyttöönotto

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu kesto:** 60–120 minuuttia, käyttöönottoa lukuun ottamatta
ja resurssien provisiointia. **Edellytys:** [Testaus](../08-testing/README.md) ja
sen tietoturvavaiheen, joka on kuvattu [oppimispolussa](../README.md#your-learning-path).

**Polku:** [Edellinen: Testaus](../08-testing/README.md) |
[Seuraava: Käytännön toteutus](../../04-PracticalImplementation/README.md).

Paketoi ajantasainen MCP-palvelin ennen isännöintialustan valintaa. Paketin
pelkkä päivittäminen ei riitä: käyttöönotettujen asiakkaiden on käytettävä nykyaikaista etsintää ja
lähetettävä pyyntöjen metatiedot ja HTTP-reititysotsakkeet jokaisessa kutsussa.

## Oppimistavoitteet

- Valitse paikallisen aliprosessin ja verkkopalvelun välillä.
- Paketoi versionhallintaan tallennettu ajantasainen palvelin konttiin.
- Tunnista valtuutukseen ja verkkoon liittyvät hallintakeinot, joita tarvitaan ennen pilvikäyttöönottoa.

## Paikalliset aliprosessit

stdio-isäntä käynnistää palvelimen itse. Rakenna
[TypeScriptin ensimmäinen palvelin](../01-first-server/solution/typescript/README.md)
Node.js 26.14.0 LTS:llä:
Suorita nämä komennot hakemistosta `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Määritä isäntä käynnistämään `node` käyttäen kohteen absoluuttista polkua `build/index.js`.
Käytä isäntää, joka tukee versiota `2026-07-28`; omien asiakkaiden on lukittava tämä versio.
Älä tulosta käynnistysdiagnostiikkaa stdout-virtaan.

## Paikalliset HTTP-kontit

Käytä versionhallintaan tallennettua [Java-laskinta](../samples/java/calculator/README.md),
joka toteuttaa nykyaikaisen MCP:n eikä siihen liittymätöntä vanhaa sääpalvelinta.
Sen Dockerfile rakentuu Java 25:llä ja Maven 3.9.16:lla.

Suorita komento hakemistosta `03-GettingStarted/samples/java/calculator`, näin:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Osoitteen ohitusasetus sallii palvelun vastaanottaa liikennettä **kontin sisällä**.
Isäntäkoneen portti pysyy sidottuna vain loopback-osoitteeseen. Älä muuta isäntäkoneen porttisidontaa osoitteeseen
`0.0.0.0` äläkä julkaise sitä internetiin: tätä paikallista laskinta ei ole
tarkoitettu todennetuksi etäpalveluksi.

Yhdistä Inspector 2.18.0:aan:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Nykyaikainen Streamable HTTP käyttää itsenäisiä POST-pyyntöjä, ei `/sse`,
`initialize`, istuntotunnuksia tai erillistä GET-ilmoitusvirtaa. SDK
asettaa `MCP-Protocol-Version`, `Mcp-Method`, ja nimetyissä operaatioissa
`Mcp-Name`, yhdenmukaisesti JSON-RPC-rungon kanssa.

## Pilvikäyttöönotto

Konttipalvelut, Kubernetes ja sopivat palvelimettomat alustat voivat isännöidä
samaa protokollaa. Ennen kuin julkaiset tämän paikallisen esimerkin, toteuta ja varmista:

1. HTTPS ja valtuutus seuraamalla
   [ajantasaisia valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Käyttöönotetun päätepisteen tarkat luotettujen Host- ja Origin-otsakkeiden käytännöt.
1. Salaisuuksien tallennus, tunnisteen audience-arvon validointi ja valtuutus jokaisessa operaatiossa.
1. Pyyntörajoitukset, peruutus, aikakatkaisut, kuntotarkistukset sekä stderr- tai telemetrialokit.
1. Jaettu pysyvä tallennus sovelluksen eksplisiittisille kahvoille tarvittaessa sekä
   kutsujan sidonta, vanheneminen ja operaatiokohtainen valtuutus.

Älä käytä protokollaistuntoja identiteettinä tai valtuutuksena. Määritä
asiakas käyttämään käyttöönotettua `/mcp` päätepistettä ja varmista etsintä sekä kaikki näkyviin asetetut
työkalut, reititysotsakkeiden hylkääminen ja virhe virheellisestä versiosta `-32022`.

**Validoinnin rajat:** paikalliset Java-protokollatestit suoritetaan ilman pilviresursseja.
Docker-kuvan rakentaminen, alustan käyttöönotto, julkinen sisääntuleva liikenne ja toimivan pilviympäristön
valtuutus on silti tarkistettava omassa ympäristössäsi.
Tämä harjoitus ei sisällä pilvikäyttöönottoa eikä laskutettavien resurssien luomista.

## Vianmääritys

Jos paikallinen kontti ei käynnisty, tarkista Dockerin tulosteet ja onko portti
8080 jo käytössä. Jos Inspector ei saa yhteyttä, tarkista, että kontti
on käynnissä ja että isäntäkoneen portti on sidottu loopback-osoitteeseen.

## Testaa ymmärrystäsi

1. Miksi konttiesimerkissä isäntäkoneen portti sidotaan osoitteeseen `127.0.0.1`?
2. Onko MCP-protokollaistunto todennusmekanismi?

Loopback-sidonta rajoittaa pääsyä muilta isäntäkoneilta. Protokollaistunnot eivät ole
todennusmekanismi; käytä sen sijaan valtuutusta jokaisessa operaatiossa.

## Yhteenveto

Suorita paikallisia palvelimia rajoitetulla näkyvyydellä ja varmista siirtotavan ja valtuutuksen
hallintakeinot ennen palvelimen käyttöönottoa etäkäyttöä varten.

## Lisäresurssit

- [Azure Container Apps -yleiskatsaus](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP:n siirtovaatimukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP:n tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Mitä seuraavaksi

Jatka aiheeseen [käytännön toteutus](../../04-PracticalImplementation/README.md).
Halutessasi voit perehtyä tarkemmin tutustumalla aiheeseen [palvelimen edistyneet aiheet](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->