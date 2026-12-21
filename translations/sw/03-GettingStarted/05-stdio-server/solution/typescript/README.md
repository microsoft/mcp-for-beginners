# Seva ya stdio ya TypeScript

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya MCP ya ndani inayowasiliana kupitia ingizo na towe sanifu.
Mwenyeji huanzisha seva kama mchakato mdogo na hubadilishana
maombi na majibu ya JSON-RPC yaliyopangwa kupitia mitiririko hiyo.

## Utajifunza nini

Gundua na uite zana kwa kutumia usafirishaji wa stdio.

## Mahitaji ya awali

Tumia Node.js 26.14.0 LTS na SDK ya moduli 2.4.0.
Mfano huu unaambatana na [somo la stdio](../../README.md).

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```sh
npm ci
npm run build
npm run inspector
```

Chagua enzi ya kisasa ya itifaki katika Inspector. Kwa ukaguzi wa CLI pekee:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Orodha ya zana inajumuisha `add`, `multiply`, `get_greeting`, na `get_server_info`.
Kwa mfano, `add` ikiwa `a` imewekwa kuwa `2` na `b` imewekwa kuwa `3` hurejesha
`2 + 3 = 5`.

Ikiwa sajili ya vifurushi vyako haiwezi kupata Inspector 2.18.0, tumia
[maelekezo ya kujenga kutoka kwenye msimbo chanzo](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kama njia mbadala ya CLI pekee.

Tumia `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, na `get_server_info()`.
`serveStdio(createServer)` hushughulikia ugunduzi na miundo ya kisasa ya maombi
(maelezo yanayoambatana na kila ombi). SDK huongeza sehemu za wire `resultType`
na sehemu za akiba zinazoeleza ukamilifu na matumizi tena ya majibu; watumiaji hawaanzishi
kipindi cha MCP. Uchunguzi wa uanzishaji huenda kwenye stderr, kamwe si stdout.

`npm start` inasubiri ingizo la JSON-RPC na haifungui mlango wa HTTP. Mwenyeji
kwa kawaida huanzisha mchakato huu yenyewe. Tumia mwenyeji anayeunga mkono `2026-07-28`
ugunduzi na ubainishe toleo hilo badala ya kudhani toleo-msingi la SDK.

## Utatuzi wa matatizo

Ikiwa Inspector haiwezi kuanzisha seva, hakikisha kwamba `npm ci` na `npm run build`
zimekamilika katika saraka hii kabla ya kujaribu tena.

## Jaribu uelewa wako

Je, `npm start` hufungua mlango wa HTTP? Hapana. Seva husubiri ujumbe wa stdio.

## Muhtasari

Mwenyeji wa MCP huanzisha seva kama mchakato mdogo na hubadilishana ujumbe kupitia stdio.

## Hatua inayofuata

Endelea na [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->