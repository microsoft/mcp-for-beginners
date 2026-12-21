# Monikierroksinen edestakainen tiedonsiirto TypeScriptissä

Tässä oppitunnissa noudatetaan [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi käyttämään tyypitettyjä elicitation-apufunktioita ja allekirjoitettua tilaa, pyytämään käyttäjältä nimenomaisesti syötteitä sekä tekemään uusintayritys
uudella tunnisteella. Lue [identiteetistä ja uudelleentoiston rajoista](../../README.md#protect-continuation-state).

## Edellytykset ja käyttöönotto

Käytä Node.js-versiota 26.14.0 ja Python-versiota 3.13.17 vakiokirjaston testiajossa.
Tässä hakemistossa:

```powershell
npm ci
npm run build
```

Modulaarisen asiakkaan/palvelimen/ytimen paketit on lukittu versioon 2.4.0, Node-sovitin versioon
2.1.2, Zod versioon 4.6.7 ja TypeScript versioon 6.0.3. Modulaarisen SDK:n tuen vähimmäisversio
on 2.0.0; tässä esimerkissä käytetään uudempaa repositorion tavoiteversiota.

Tämä `cross-spawn` lukitsee upstreamin 7.1.1-julkaisun commitin
`f408280b07671b1c24d22c7282259016da80403a`, noudattaen repositorion käytäntöä
paikatulle Windows-prosessien käynnistysriippuvuudelle. npm tarkistaa
lukitustiedoston arkiston eheyden; TLS:n ohitusta ei tarvita.

## Suorita

```powershell
npm run client
```

Odotettavissa on `input_required: original request has ended`. Kirjoita `brief` kun
sinua pyydetään. `complete:` taulukko sisältää `brief note about MCP`.
Toista käyttäen `decline` tai `cancel`; odota virhetulosta, jossa ei ole huomautusta.

HTTP:tä käytettäessä pidä tämä palvelin käynnissä:

```powershell
npm start -- --http
```

Toisessa päätteessä:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Vuorovaikutus on samanlainen. Pysäytä palvelin painamalla Ctrl+C.

## Varmista

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Odotettavissa on viisi läpäistyä testiä ja `preview_note` työkalu. Testit käynnistävät ja pysäyttävät
omat palvelimensa. Inspector tarkistaa etsinnän; SDK-asiakastestit käyvät läpi
koko edestakaisen tiedonsiirron. Katso [API-lähteet ja näyttö](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->