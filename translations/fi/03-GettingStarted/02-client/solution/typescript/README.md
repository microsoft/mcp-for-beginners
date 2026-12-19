# Esimerkin suorittaminen

Tämä oppitunti noudattaa [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita asiakas, joka käynnistää paikallisen MCP-palvelimen ja viestii sen kanssa.

## Mitä opit

Nouda kehote, lue resurssi ja kutsu työkalua.

## Edellytykset

Tarvitset [Node.js](https://nodejs.org/) 26.14.0 LTS. Käytä tuettua LTS-versiota.
Tämä esimerkki liittyy [asiakasoppituntiin](../../README.md).
Suorita alla olevat komennot tästä hakemistosta.

## -1- Asenna riippuvuudet

```bash
npm ci
```

## -2- Käännä esimerkki

```bash
npm run build
```

Tämä kääntää palvelimen (`src/index.ts`) ja asiakkaan (`src/client.ts`)
hakemistoon `build/`.

## -3- Suorita asiakas

```sh
npm run client
```

Asiakas käynnistää palvelimen vakiosyötteen ja -tulosteen kautta (stdio), joten sinun
ei tarvitse erillistä palvelinterminaalia. Se hakee kehotteen (uudelleenkäytettävän viestin),
luettelee resurssimallit (resurssiosoitteiden kaavat), lukee
`greeting://hello` , kutsuu `add` ja lopuksi poistuu.

Tuloksen pitäisi olla samankaltainen kuin tässä:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Työkalun tulos voi sisältää lisämetatietoja.

## Vianmääritys

Jos asiakas ei löydä palvelinta, suorita `npm ci` ja `npm run build` ensin tässä
hakemistossa. Asiakas käynnistää `build/index.js` itsensä.

## Testaa ymmärrystäsi

Tarvitsetko erillisen palvelinterminaalin? Et. Asiakas käynnistää stdio-palvelimen.

## Yhteenveto

Asiakas käynnistää palvelimen, käyttää sen kehotetta, resurssia ja työkalua ja sulkee sen sitten.

## Seuraavaksi

Jatka [LLM-asiakasoppituntiin](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->