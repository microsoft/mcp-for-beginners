# Madala taseme tööriistakäsitlejad

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivitage kohalik server tüübistatud tööriistaregistri ja madala taseme päringukäsitlejatega.

## Mida õpite

Loetlege tööriistad ja kontrollige nende argumente enne käsitleja käivitamist.

## Eeldused

Kasutage Node.js 26.14.0 LTS-i ja modulaarset SDK-d 2.4.0. See näide hoiab tüübistatud
tööriistaregistrit ja paigaldab madala taseme stringimeetodite käsitlejad `tools/list`
ja `tools/call` kuni `McpServer.server`. Zod kontrollib argumente enne, kui
tagasikutsed käivitatakse; SDK lisab nüüdisaegse päringu- ja vastuseümbrise.
Vaadake [täpsema serveri õppetundi](../../README.md) esmalt.

## Paigaldamine, ehitamine ja käivitamine

Sellest kataloogist:

```sh
npm ci
npm run build
npm start
```

Server kirjutab käivitamise diagnostika stderr-väljundisse ja ootab JSON-RPC-d
stdin-ist. Vaikimine stdout-is ei tähenda tõrget. Peatage see klahvikombinatsiooniga **Ctrl+C**.

## Testimine

```sh
npm test
```

Test ehitab näite, kontrollib aritmeetikakutseid ja JSON-skeeme
ning kutsub mõlemat tööriista läbi ametliku SDK kliendi, mille versioon on fikseeritud väärtusele `2026-07-28`.

Inspector 2.18.0-ga:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Loend sisaldab `add` ja `subtract`, millest kumbki nõuab arvulist `a` ja `b`.
Kutse tagastab tekstilise tulemuse, mis sisaldab tagasikutse vastust `3`.
Tööriista tulemus sisaldab ka antud argumente; kasutage näite proovimisel mittetundlikke
väärtusi.

Kasutage `--tool-name add2` tundmatu tööriista proovimiseks või `--tool-arg a=1 c=2`
nõutud argumendi välja jätmiseks `b`. Inspector võib tundmatud nimed enne suunamist tagasi lükata;
otsene kutse jõuab serveri `isError: true` tulemuseni. Vigased
argumendid annavad Zodi diagnostikaga tööriistavea, mitte eduka
aritmeetilise tulemuse.

Vaadake [ühiskasutatavat protokollikomplekti](../../../tests/javascript/README.md) toorprotokolli kontrollideks ja
ametlikust allikast pärineva Inspectori varuvariandi kasutamiseks, kui register
ei sisalda fikseeritud väljalaset.

## Tõrkeotsing

Kui käsk ei leia ehitatud faili või paketti, käivitage `npm ci` ja
`npm run build` selles kataloogis enne uuesti proovimist.

## Kontrolli oma arusaamist

Mis juhtub, kui helistaja jätab kohustusliku argumendi esitamata? Valideerija teatab
tööriistaveast, mitte ei tagasta aritmeetilist tulemust.

## Kokkuvõte

Register kirjeldab tööriistu ja kontrollib nende argumente enne suunamist.

## Järgmiseks

Naaske [täpsema serveri õppetunni juurde](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->