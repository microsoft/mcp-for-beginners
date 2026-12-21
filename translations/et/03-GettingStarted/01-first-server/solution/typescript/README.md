# Selle näite käivitamine

See õppetund järgib [MCP spetsifikatsiooni 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mida õpid

Käivita server ja tutvu selle tööriista, ressursi ja promptiga&#46;

## Eeldused

Vajad [Node.js](https://nodejs.org/) 26&#46;14&#46;0 LTS&#45;i, mis sisaldab `npm` ja `npx`&#46; Kasuta toetatud LTS&#45;väljalaset&#46;
See näide täiendab juhendit [sinu esimene server](../../README.md)&#46; See pakub
liitmistööriista, tervitusressurssi ja koodiülevaatuse prompti&#46; Käivita käsud
allpool sellest kataloogist&#46;

## Mõisted

Tööriist sooritab toimingu, ressurss pakub andmeid ja prompt annab
korduvkasutatava sõnumi&#46; Stdio edastab MCP&#45;sõnumeid protsessi standardse
sisendi ja väljundi kaudu&#46;

## &#45;1&#45; Sõltuvuste installimine

```bash
npm ci
```

## &#45;2&#45; Näite koostamine

```bash
npm run build
```

See kompileerib `src/index.ts` kausta `build/index.js`.

## &#45;3&#45; Näite käivitamine

```bash
npm start
```

Server kasutab stdio&#45;edastust, seega ei väljasta midagi ja ootab klienti standard&#45;sisendis&#46; Vajuta `Ctrl+C` selle peatamiseks&#46;

## &#45;4&#45; Näite testimine

3&#46; sammu serverit ei pea töös hoidma&#58; inspector käivitab serverist oma eksemplari&#46; Käivita järgmine käsk&#58;

```bash
npm run inspector
```

See peaks käivitama veebiserveri visuaalse kasutajaliidesega, mis võimaldab näidet testida&#46;

Kui server on ühendatud&#58;

- proovi loetleda tööriistu ja käivita `add`, argumentidega 2 ja 4 peaks tulemuseks olema 6&#46;
- ava ressursid ja ressursimallid ning vali `greeting`, sisesta nimi ja näed tervitust sinu antud nimega&#46;
- mine promptide juurde ja vali `review-code`, sisesta kood ning peaksid nägema prompti, mis palub selle üle vaadata&#46;

### Testimine CLI&#45;režiimis

Käivitatud inspector on Node&#46;js&#45;i rakendus&#46; Võid selle käivitada ka CLI&#45;režiimis, käivitades järgmise käsu&#58;

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

See loetleb serveri tööriistad&#46; Väljund sisaldab `add` tööriista numbriliste
`a` ja `b` sisenditega, nagu allpool; lisanduda võib täiendavaid metaandmeid&#58;

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Tööriista käivitamiseks sisesta&#58;

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Tagastatud tekst sisaldab `3`, nagu allpool; lisanduda võib
täiendavaid metaandmeid&#58;

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Tervitusressursi lugemiseks sisesta&#58;

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Tagastatud sisu sisaldab tervitust, nagu allpool; lisanduda võib täiendavaid
metaandmeid&#58;

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Loe lisateavet [MCP Inspectori kohta](https://github.com/modelcontextprotocol/inspector).

## Tõrkeotsing

Kui sinu npm&#45;i registrist ei leia Inspector 2&#46;18&#46;0, kasuta
[lähtekoodist koostamise juhiseid](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
selle asemel CLI koostamiseks&#46; Lähtekoodist koostatud CLI erineb veebiliidesest&#46;

## Kontrolli oma arusaamist

Kas Inspector vajab, et 3&#46; sammu server töötaks edasi? Ei&#46; Inspector
käivitab ise serveri&#46;

## Kokkuvõte

Server pakub stdio kaudu tööriista, ressursimalli ja prompti&#46;

## Edasi

Jätka juhendiga [sinu esimene klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->