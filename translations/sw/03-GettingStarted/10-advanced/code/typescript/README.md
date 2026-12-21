# Vidhibiti vya zana vya kiwango cha chini

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya ndani yenye sajili ya zana zenye aina zilizobainishwa na vidhibiti vya maombi vya kiwango cha chini.

## Utajifunza nini

Orodhesha zana na uthibitishe hoja zake kabla ya kuita kidhibiti.

## Mahitaji ya awali

Tumia Node.js 26.14.0 LTS na SDK ya moduli 2.4.0. Mfano huu hutumia sajili ya zana yenye aina
na husakinisha vidhibiti vya kiwango cha chini vya mbinu za mfuatano wa herufi kwa `tools/list`
na `tools/call` hadi `McpServer.server`. Zod huthibitisha hoja kabla ya
mialiko kuendeshwa; SDK huongeza bahasha ya kisasa ya ombi na jibu.
Pitia [somo la seva ya kina](../../README.md) kwanza.

## Sakinisha, jenga na endesha

Kutoka kwenye saraka hii:

```sh
npm ci
npm run build
npm start
```

Seva huandika taarifa za uanzishaji kwenye stderr na kusubiri JSON-RPC kwenye
stdin. Kutokuwa na matokeo kwenye stdout haimaanishi kuwa kuna hitilafu. Izime kwa **Ctrl+C**.

## Jaribu

```sh
npm test
```

Jaribio hujenga mfano, hukagua miito ya hesabu na miundo ya JSON,
na kuita zana zote mbili kupitia mteja rasmi wa SDK aliyofungwa kwenye `2026-07-28`.

Ukitumia Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Orodha ina `add` na `subtract`, kila moja likihitaji thamani za nambari za `a` na `b`.
Wito hurejesha matokeo ya maandishi yenye jibu la kidhibiti `3`.
Matokeo ya zana pia yanajumuisha hoja zilizotolewa; tumia thamani zisizo nyeti
unapojaribu mfano huu.

Tumia `--tool-name add2` kujaribu zana isiyojulikana, au `--tool-arg a=1 c=2`
kuacha nje hoja inayohitajika `b`. Inspector inaweza kukataa majina yasiyojulikana kabla ya kuyapeleka kwa vidhibiti;
wito wa moja kwa moja hufikia matokeo ya `isError: true` . Hoja zisizo halali
hurejesha hitilafu ya zana iliyo na uchunguzi wa Zod, badala ya matokeo ya
hesabu yaliyofaulu.

Tazama [seti ya majaribio ya itifaki inayoshirikiwa](../../../tests/javascript/README.md) kwa
ukaguzi wa mawasiliano ghafi na njia mbadala ya Inspector kutoka chanzo rasmi wakati sajili
haina toleo lililobainishwa.

## Utatuzi wa matatizo

Ikiwa amri haiwezi kupata faili iliyojengwa au kifurushi, endesha `npm ci` na
`npm run build` kwenye saraka hii kabla ya kujaribu tena.

## Jipime uelewa wako

Nini hutokea mpigaji simu anapoacha hoja inayohitajika? Kithibitishaji huripoti
hitilafu ya zana badala ya kurejesha matokeo ya hesabu.

## Muhtasari

Sajili hufafanua zana na kuthibitisha hoja zake kabla ya kuzisambaza.

## Kinachofuata

Rudi kwenye [somo la seva ya kina](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->