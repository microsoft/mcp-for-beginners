# Aja MCP App -esimerkki

Tämä oppitunti kohdistuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä paikallinen MCP-palvelin, joka tarjoaa vuorovaikutteisia sovellusliittymiä yhteensopivalle
isäntäsovellukselle.

## Mitä opit

Käynnistä palvelin, yhdistä isäntä ja tarkastele työkalun tulosta sekä sen käyttöliittymää.

## Edellytykset

Suorita [MCP Apps -oppitunti](../../README.md), käytä Node.js 26.14.0 LTS:ää ja
aloita täydellisestä tietovaraston kloonista. Tarvitset VS Coden, jossa on Copilot, tai
mukana toimitetun perusisännän ja selaimen.

## Asenna

1. Siirry kansioon *my-app* kansio
1. Suorita `npm ci` asentaaksesi lukitut käyttöliittymän ja taustajärjestelmän riippuvuudet.

Rakenna taustajärjestelmän määritykset ja käyttöliittymä ennen palvelimen käynnistämistä:

```sh
npm run build
```

Koonti tarkistaa taustajärjestelmän tyypit ja kirjoittaa käyttöliittymäpaketin kohteeseen `dist/mcp-app.html`.
Luotua tulostetta ei tallenneta versionhallintaan. Suorita `npm test` rakentaaksesi uudelleen ja käyttääksesi
palvelinta ilman käyttöliittymiä tukevaa isäntää.

## Käynnistä taustajärjestelmä

`npm start` käynnistää kaksi prosessia: Vite rakentaa sovelluksen käyttöliittymän uudelleen (`mcp-app.html`)
muutosten yhteydessä, ja `tsx` käynnistää palvelimen (`main.ts`). Komentosarja toimii myös
Windowsissa.

Tässä sovelluksessa on kaksi osaa: taustajärjestelmä ja isäntäosa.

Käynnistä taustajärjestelmä suorittamalla:

```sh
npm start
```

Tämä käynnistää taustajärjestelmän osoitteessa `http://127.0.0.1:3001/mcp`. Se tarjoaa `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, ja sovellus
nimeltään `ping` ((ei käytöstä poistettu protokollan ping-menetelmä)). Kaikki paitsi `ping`
linkittyvät käyttöliittymäresurssiin (`ui://...`) jonka isäntä renderöi.

Esimerkki kuuntelee vain loopback-osoitetta ja sallii selaimen alkuperät `http://127.0.0.1:8080`
ja `http://localhost:8080`. Älä aseta välitettyä porttia julkiseksi. Etäkäyttöönotto
edellyttää luotettuja Host- ja/Origin-asetuksia, HTTPS:ää ja
todennusta; käyttöönotto ei kuulu tähän paikalliseen harjoitukseen.

## Vaihtoehto 1: Testaa sovellusta Visual Studio Codessa

Kun taustajärjestelmä on käynnissä, valitse **Copilot** VS Coden istunnon kohteeksi.
Suorita **MCP: Add Server**, valitse **HTTP**, ja syötä
`http://127.0.0.1:3001/mcp`. Anna palvelimelle nimi, valitse **Global** >
**Copilot Global**, ja tarkista mahdolliset luottamuskehotteet.

Pyydä Copilotia käyttämään palvelimen `get-faq` työkalua ja tarkastele työkalun tulosta.
MCP Apps -yhteensopiva isäntä voi renderöidä siihen liittyvän käyttöliittymän, kuten tässä
aiemmassa VS Code -esimerkissä:

![FAQ-käyttöliittymä, jossa näkyy takuuvastaus ja kyselykenttä.](../../../../../../translated_images/fi/vscode-ui.f2771dcfce25ca0f.webp)

## Vaihtoehto 2: Testaa sovellusta isännällä

Tämä oppitunti sisältää kopion perusisännästä sijainnista
<https://github.com/modelcontextprotocol/ext-apps> osoitteessa
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Se asentuu ja rakentuu itsenäisesti, joten sinun ei tarvitse kloonata alkuperäistä
tietovarastoa. Siinä on lisää isäntiä, jos haluat kokeilla muita.

Pidä edellisen vaiheen taustajärjestelmä käynnissä ja avaa sitten erillinen pääte:

1. Siirry hakemistoon *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Asenna riippuvuudet:

    ```sh
    npm ci
    ```

1. Rakenna ja käynnistä isäntä:

    ```sh
    npm start
    ```

    Tämä palvelee isäntää osoitteessa `http://localhost:8080` (ja sen hiekkalaatikkoa portissa
    8081). Avaa se selaimessa; se yhdistää taustajärjestelmään osoitteessa
    `http://127.0.0.1:3001/mcp`. Isäntä näyttää palvelin- ja työkalunvalitsimen:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/fi/mcp-app.50dd20a779bea32f.webp)

Mukana toimitettu isäntä lukitsee version `2026-07-28` eikä yritä uudelleen vanhalla SSE-
siirtotavalla. Käytä Node.js 26.14.0 LTS:ää ja MCP Apps -isäntää, joka tukee tätä
protokollaversiota.

## Testaa sovellusta

Kokeile sovellusta seuraavasti:

- Valitse **Kutsu työkalua** -painike, kun `get-time` on valittuna. Palautettu
  aikaleima vaihtelee:

    ![Työkalun tulos, jossa näkyy aikaleima ja käyttöliittymän latausilmaisin.](../../../../../../translated_images/fi/tool-result.cfec4814ce8e0146.webp)

Tarkista työkalun tulos ja renderöity käyttöliittymä ennen jatkamista.

## Vianmääritys

Jos isäntä ei saa yhteyttä, tarkista, että taustajärjestelmä on yhä käynnissä osoitteessa
`http://127.0.0.1:3001/mcp`. Jos käyttöliittymä ei tule näkyviin, varmista, että
isäntäsi tukee MCP Appsia, ja tarkastele työkalun tulosta.

## Testaa ymmärrystäsi

Tarjoaako paikallinen sovellusesimerkki tuotantokäyttöön sopivan todennuksen? Ei. Se sitoutuu
loopback-osoitteeseen ja tarvitsee lisäsuojauksia ennen etäkäyttöönottoa.

## Yhteenveto

MCP Apps -isäntä voi renderöidä työkaluun liittyvän käyttöliittymäresurssin.

## Seuraavaksi

Tutustu [basic host](../../ext-apps/examples/basic-host/README.md) oppiaaksesi
miten se renderöi sovellusten käyttöliittymiä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->