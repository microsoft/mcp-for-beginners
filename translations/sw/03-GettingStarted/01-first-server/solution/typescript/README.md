# Kuendesha mfano huu

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Utajifunza nini

Kuanzisha seva na kukagua zana, rasilimali na kidokezo chake.

## Mahitaji ya awali

Unahitaji [Node.js](https://nodejs.org/) 26.14.0 LTS, inayojumuisha `npm` na `npx`. Tumia toleo la LTS linalotumika.
Mfano huu unaambatana na [seva yako ya kwanza](../../README.md). Unatoa
zana ya kujumlisha, rasilimali ya salamu na kidokezo cha kukagua msimbo. Tekeleza amri
zilizo hapa chini kutoka kwenye saraka hii.

## Dhana

Zana hutekeleza kitendo, rasilimali hutoa data, na kidokezo hutoa
ujumbe unaoweza kutumika tena. Stdio husafirisha ujumbe wa MCP kupitia ingizo na
toleo sanifu la mchakato.

## -1- Sakinisha vitegemezi

```bash
npm ci
```

## -2- Jenga mfano

```bash
npm run build
```

Hii hukompaila `src/index.ts` kuwa `build/index.js`.

## -3- Endesha mfano

```bash
npm start
```

Seva hutumia usafirishaji wa stdio, kwa hiyo haichapishi chochote na husubiri mteja kwenye stdin. Bonyeza `Ctrl+C` ili kuisimamisha.

## -4- Jaribu mfano

Huhitaji kuacha seva ya hatua ya 3 ikiendelea: kikaguzi huanzisha nakala yake yenyewe ya seva. Tekeleza amri ifuatayo:

```bash
npm run inspector
```

Hii inapaswa kuanzisha seva ya wavuti yenye kiolesura cha kuona kinachokuruhusu kujaribu mfano.

Mara seva inapounganishwa:

- jaribu kuorodhesha zana na uendeshe `add`, kwa hoja 2 na 4, unapaswa kuona 6 kwenye matokeo.
- nenda kwenye rasilimali na violezo vya rasilimali kisha uchague `greeting`, andika jina na unapaswa kuona salamu yenye jina ulilotoa.
- nenda kwenye vidokezo kisha uchague `review-code`, andika msimbo fulani na unapaswa kuona kidokezo kinachoomba ukague msimbo huo.

### Kujaribu katika hali ya CLI

Kikaguzi ulichoendesha ni programu ya Node.js. Unaweza pia kukizindua katika hali ya CLI kwa kutekeleza amri ifuatayo:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Hii huorodhesha zana za seva. Matokeo yanajumuisha zana ya `add` yenye
`a` na `b` ingizo za nambari, kama ilivyo hapa chini; metadata ya ziada inaweza kuonekana:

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

Ili kuomba zana, andika:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Maandishi yaliyorejeshwa yanajumuisha `3`, kama ilivyo hapa chini; metadata ya ziada
inaweza kuonekana:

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

Ili kusoma rasilimali ya salamu, andika:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Maudhui yaliyorejeshwa yanajumuisha salamu, kama ilivyo hapa chini; metadata ya ziada
inaweza kuonekana:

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
> Soma zaidi kuhusu [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Utatuzi wa matatizo

Ikiwa sajili yako ya npm haiwezi kupata Inspector 2.18.0, tumia
[maelekezo ya kujenga kutoka chanzo](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ili kujenga CLI yake badala yake. CLI iliyojengwa kutoka chanzo ni tofauti na kiolesura cha wavuti.

## Kagua uelewa wako

Je, Inspector inahitaji seva ya hatua ya 3 iendelee kufanya kazi? Hapana. Inspector
huanzisha seva yake yenyewe.

## Muhtasari

Seva hutoa zana, kiolezo cha rasilimali na kidokezo kupitia stdio.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->