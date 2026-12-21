# Matalan tason työkalukäsittelijät

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita paikallinen palvelin, jossa on tyypitetty työkalurekisteri ja matalan tason pyyntökäsittelijät.

## Mitä opit

Luettele työkalut ja validoi niiden argumentit ennen käsittelijän kutsumista.

## Edellytykset

Käytä Node.js 26.14.0 LTS:ää ja modulaarista SDK:ta 2.4.0. Tässä esimerkissä on tyypitetty
työkalurekisteri, ja siihen asennetaan matalan tason merkkijonometodien käsittelijät metodeille `tools/list`
ja `tools/call` kautta `McpServer.server`. Zod validoi argumentit ennen kuin
takaisinkutsut suoritetaan; SDK lisää modernin pyyntö- ja vastauskehyksen.
Tutustu ensin [edistyneeseen palvelinoppituntiin](../../README.md) .

## Asenna, rakenna ja suorita

Suorita tästä hakemistosta:

```sh
npm ci
npm run build
npm start
```

Palvelin kirjoittaa käynnistysdiagnostiikan stderr-virtaan ja odottaa JSON-RPC-pyyntöjä
stdin-virrasta. Hiljaisuus stdout-virrassa ei tarkoita virhettä. Pysäytä se painamalla **Ctrl+C**.

## Testaa

```sh
npm test
```

Testi rakentaa esimerkin, tarkistaa aritmeettiset takaisinkutsut ja JSON-skeemat
ja kutsuu molempia työkaluja virallisen SDK-asiakasohjelman kautta, jonka versio on lukittu versioon `2026-07-28`.

Inspector 2.18.0:lla:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Luettelo sisältää `add` ja `subtract`, joista kumpikin edellyttää numeerista arvoa `a` ja `b`.
Kutsu palauttaa tekstimuotoisen tuloksen, joka sisältää takaisinkutsun vastauksen `3`.
Työkalun tulos sisältää myös annetut argumentit; käytä esimerkkiä kokeillessasi
ei-arkaluonteisia arvoja.

Käytä `--tool-name add2` kokeillaksesi tuntematonta työkalua tai `--tool-arg a=1 c=2`
jättääksesi pakollisen argumentin pois `b`. Inspector voi hylätä tuntemattomat nimet ennen kutsun välittämistä;
suora kutsu saavuttaa palvelimen `isError: true` tuloksen. Virheelliset
argumentit palauttavat työkalun virheen, jossa on Zodin diagnostiikka, eivät onnistunutta
aritmeettista tulosta.

Katso [jaetusta protokollatestikokoelmasta](../../../tests/javascript/README.md) tiedot
raakamuotoisen tiedonsiirron tarkistuksista ja viralliseen lähdekoodiin perustuvasta Inspector-varavaihtoehdosta silloin, kun rekisteri
ei sisällä lukittua versiota.

## Vianmääritys

Jos komento ei löydä rakennettua tiedostoa tai pakettia, suorita `npm ci` ja
`npm run build` tässä hakemistossa ennen uutta yritystä.

## Testaa ymmärrystäsi

Mitä tapahtuu, kun kutsuja jättää pakollisen argumentin antamatta? Validoija ilmoittaa
työkalun virheestä sen sijaan, että palauttaisi aritmeettisen tuloksen.

## Yhteenveto

Rekisteri kuvaa työkalut ja validoi niiden argumentit ennen kutsun välittämistä.

## Seuraavaksi

Palaa [edistyneeseen palvelinoppituntiin](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->