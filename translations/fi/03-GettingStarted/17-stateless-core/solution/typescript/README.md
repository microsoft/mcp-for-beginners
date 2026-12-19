# Tilaton ydin TypeScriptillä

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi moderni versionneuvottelu, kutsukohtaiset metatiedot, eksplisiittiset kahvat ja vuorottainen
reititys. Lue [oppitunti ja vain paikalliseen käyttöön tarkoitettuja tunnisteita koskeva varoitus](../../README.md)
ennen HTTP-tilan suorittamista.

## Edellytykset ja käyttöönotto

Käytä Node.js-versiota 26.14.0 ja Python-versiota 3.13.17 vakiokirjaston testisuorittimessa.
Tässä hakemistossa:

```powershell
npm ci
npm run build
```

Modulaarisen asiakasohjelman/palvelimen/ja ytimen paketit on lukittu versioon 2.4.0, ja Node-sovittimen versio on
2.1.2, Zodin versio 4.6.7 ja TypeScriptin versio 6.0.3. Modulaarisen SDK:n tuen vähimmäisversio
on 2.0.0; esimerkissä käytetään uudempaa repositorion kohdeversiota.

Tämä `cross-spawn` ylikirjoitus lukitsee riippuvuudeksi upstreamin version 7.1.1 julkaisusitoumuksen
`f408280b07671b1c24d22c7282259016da80403a`, noudattaen repositorion käytäntöä
korjatun Windows-prosessien käynnistysriippuvuuden osalta. npm varmistaa
lukitustiedoston arkiston eheyden; TLS:n ohitusta ei tarvita.

## Suorita

```powershell
npm run client
```

Asiakasohjelma testaa oikeaa STDIO-palvelinta käyttämällä automaattista neuvottelua, joka tukee vain uutta versiota.
Odota, että löydöissä näkyvät kaksi työkalun nimeä sekä tulos, joka sisältää `guide`.

Pidä tämä palvelin käynnissä HTTP-tilaa varten:

```powershell
npm start -- --http
```

Avaa toinen pääte:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Odota, että `guide` näkyy tuloksessa. Testit varmistavat, että palautettu replika eroaa
luontireplikasta. Pysäytä palvelin painamalla Ctrl+C.

## Varmennus

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Odota viittä läpäistyä testiä komennosta `test_protocol.py`, ja sen jälkeen yhtä läpäistyä testiä komennosta
jaetussa `test_transcript.py`, sekä kahta lueteltua työkalua. Testit käynnistävät ja pysäyttävät
omat palvelimensa. API:n alkuperää ja todisteiden rajoituksia käsitellään [oppitunnissa](../../README.md#inspector-and-source-provenance).

## Miksi palvelin käärii STDIO-siirtokerroksen

Määrityksen mukaan palvelimen **MUST** vastata pyyntöön, jonka protokollaversiota se
ei tue, virheellä `UnsupportedProtocolVersionError` (`-32022`), ja että
se hyväksyy tai hylkää jokaisen pyynnön erikseen
([Protokollaversion neuvottelu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK:n versiossa 2.4.0 `serveStdio` tarkistaa version vain yhteyden muodostamisen yhteydessä.
Ensimmäisen uuden version mukaisen pyynnön jälkeen se välittää myöhemmät pyynnöt eteenpäin tarkistamatta niitä.

`server.ts` siksi sille annetaan pieni `VersionCheckedStdio` siirtokerros, joka välitetään kohteelle
`serveStdio`. Se palauttaa `-32022` kaikille pyynnöille, joiden ilmoittama versio ei ole tuettu, ja välittää kaiken muun eteenpäin. Jaetun testitallenteen
vaihe epäonnistuu ilman sitä. HTTP-käsittelijä tarkistaa jo jokaisen
`unsupported-version` pyynnön, joten se ei tarvitse käärettä. Lisätiedot löytyvät
TypeScript-siirtokortista
[;](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
siinä on kaikki yksityiskohdat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->