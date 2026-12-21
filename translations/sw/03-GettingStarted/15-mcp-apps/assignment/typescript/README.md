# Kazi ya programu ya Mchezo wa Jiwe, Karatasi na Mkasi

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hii ni kianzishi cha stdio, si seti ya faili za kunakili kwenye mradi mwingine.

## Mambo utakayojifunza

Panua uwasilishaji wa matokeo ya zana katika programu ya MCP.

## Masharti ya Awali

Pitia [somo la MCP Apps](../../README.md) na utumie Node.js 26.14.0 LTS
ukiwa na nakala kamili ya hazina.

## Jenga na endesha

Kutoka kwenye saraka hii:

```sh
cd my-app
npm ci
npm run build
```

Kutoka `my-app`, sanidi mwenyeji wa kisasa unaoweza kutumia MCP Apps ili kuanzisha seva
kwa kutumia `node --import tsx main.ts`, au tumia Inspector kuianzisha na kuiita:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Matokeo yanaonyesha ushindi, kushindwa, au sare; chaguo la seva ni la nasibu.
Mwenyeji au Inspector huanzisha seva kupitia ingizo na towe sanifu
(stdio), kwa hivyo usiendeshe tofauti `npm start` kwa muunganisho huo.

## Panua programu

Zana ya `play-rps` huunganisha na kifurushi kilichojumuishwa cha `ui://get-time/mcp-app.html` rasilimali.
Panua uwasilishaji wa matokeo katika `src/mcp-app.ts`, kisha ujenge upya. Tumia
[mfano kamili wa HTTP](../../code/typescript/README.md) ili kuunganisha kwa
mwenyeji wa kivinjari aliyejumuishwa badala ya kusanidi mwenyeji wa stdio wa kompyuta ya mezani.

## Utatuzi wa matatizo

Ikiwa rasilimali ya UI haiwezi kupakia, ijenge upya kutoka `my-app` ili kuzalisha HTML yake.
Ikiwa Inspector haiwezi kusakinisha kutoka kwenye sajili yako, tazama
[mbadala wa ujenzi kutoka chanzo](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Angalia uelewa wako

Je, kiolezo hiki cha kuanzia cha stdio kinajumuisha mwenyeji wa kivinjari? Hapana. Tumia HTTP iliyounganishwa kama
mfano, pamoja na mwenyeji wake, kwa majaribio ya kivinjari.

## Muhtasari

Mwenyeji huonyesha rasilimali ya programu iliyounganishwa na `play-rps` zana.

## Nini kinafuata

Linganisha mabadiliko yako na [mfano kamili wa HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->