# Kuendesha mfano huu

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha mteja anayeanzisha na kuwasiliana na seva ya MCP ya ndani.

## Mambo utakayojifunza

Pata kidokezo, soma rasilimali na uite zana.

## Mahitaji ya awali

Unahitaji [Node.js](https://nodejs.org/) 26.14.0 LTS. Tumia toleo la LTS linaloungwa mkono.
Mfano huu unaambatana na somo la [mteja](../../README.md).
Endesha amri zilizo hapa chini kutoka saraka hii.

## -1- Sakinisha vitegemezi

```bash
npm ci
```

## -2- Jenga mfano

```bash
npm run build
```

Hii hukompili seva (`src/index.ts`) na mteja (`src/client.ts`)
kuwa `build/`.

## -3- Endesha mteja

```sh
npm run client
```

Mteja huanzisha seva kupitia ingizo na towe la kawaida (stdio), kwa hivyo wewe
huhitaji kituo tofauti cha seva. Hupata kidokezo (ujumbe unaoweza kutumika tena),
huorodhesha violezo vya rasilimali (mifumo ya anwani za rasilimali), husoma
`greeting://hello` rasilimali, huita `add` zana, kisha hutoka.

Unapaswa kuona matokeo yanayofanana na:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Matokeo ya zana yanaweza kujumuisha metadata ya ziada.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kupata seva, endesha `npm ci` na `npm run build` kwanza kwenye saraka hii. Mteja huzindua
yenyewe. `build/index.js` yenyewe.

## Jipime uelewa

Je, unahitaji kituo tofauti cha seva? Hapana. Mteja huanzisha seva ya stdio.

## Muhtasari

Mteja huanzisha seva, hutumia kidokezo, rasilimali na zana yake, kisha huifunga.

## Kinachofuata

Endelea na somo la [mteja wa LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->