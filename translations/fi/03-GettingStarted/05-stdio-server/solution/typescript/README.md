# TypeScript-stdio-palvelin

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita paikallinen MCP-palvelin, joka viestii vakiosyötteen ja -tulosteen kautta.
Isäntä käynnistää palvelimen aliprosessina ja vaihtaa rakenteisia JSON-RPC-
pyyntöjä ja vastauksia näiden virtojen kautta.

## Mitä opit

Etsi työkaluja ja kutsu niitä stdio-siirron avulla.

## Edellytykset

Käytä Node.js 26.14.0 LTS:ää ja modulaarista SDK:ta 2.4.0.
Tämä esimerkki liittyy [stdio-oppituntiin](../../README.md).

## Asennus ja suoritus

Suorita tästä hakemistosta:

```sh
npm ci
npm run build
npm run inspector
```

Valitse Inspectorissa moderni protokollaversio. Vain CLI-tarkistusta varten:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Työkaluluettelo sisältää `add`, `multiply`, `get_greeting`, ja `get_server_info`.
Esimerkiksi, `add` jossa `a` asetettuna arvoon `2` ja `b` asetettuna arvoon `3` palauttaa
`2 + 3 = 5`.

Jos pakettirekisteristäsi ei löydy Inspector 2.18.0:aa, käytä
[lähdekoodista kääntämisen ohjeita](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-pohjaisena vaihtoehtona.

Kutsu `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, ja `get_server_info()`.
`serveStdio(createServer)` hoitaa löydön ja modernit pyyntökuoret
(kunkin pyynnön mukana kulkevat tiedot). SDK lisää siirtotason `resultType`
ja välimuistikenttiä, jotka kuvaavat vastauksen täydellisyyttä ja uudelleenkäyttöä; kutsujat eivät
alusta MCP-istuntoa. Käynnistysdiagnostiikka tulostetaan stderr-virtaan, ei koskaan stdout-virtaan.

`npm start` odottaa JSON-RPC-syötettä eikä avaa HTTP-porttia. Isäntä
käynnistää tämän prosessin yleensä itse. Käytä isäntää, joka tukee `2026-07-28`
löytämistä, ja lukitse tämä versio sen sijaan, että olettaisit SDK:n oletusarvon.

## Vianmääritys

Jos Inspector ei käynnistä palvelinta, tarkista, että `npm ci` ja `npm run build`
on suoritettu tässä hakemistossa ennen uutta yritystä.

## Tarkista ymmärryksesi

Avaako `npm start` HTTP-portin? Ei. Palvelin odottaa stdio-viestejä.

## Yhteenveto

MCP-isäntä käynnistää palvelimen aliprosessina ja vaihtaa viestejä stdio-yhteyden kautta.

## Seuraavaksi

Jatka aiheeseen [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->