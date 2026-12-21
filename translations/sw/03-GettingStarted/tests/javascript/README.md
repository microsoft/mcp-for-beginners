# Ukaguzi wa itifaki ya JavaScript na TypeScript

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Utajifunza

Tumia marejeleo haya ya hiari, ya kiwango cha kati pamoja na
[Kujaribu na kutatua hitilafu](../../08-testing/README.md).
Muda wake umejumuishwa katika makadirio ya dakika 45–90 ya somo hilo, bila kujumuisha usanidi.
Utaendesha majaribio ya mfano, kisha uhakikishe kama seva zinajibu ipasavyo
kwa mteja halisi wa MCP.

## Mahitaji ya awali

Kamilisha [Seva ya kwanza ya TypeScript](../../01-first-server/solution/typescript/README.md).
Kwa mapitio ya zana, rasilimali na vidokezo, tazama
[Dhana za msingi](../../../01-CoreConcepts/README.md).
Tumia Node.js 26.14.0 LTS na npm. Amri zilizo hapa chini hutumia Bash (Git Bash kwenye
Windows) kutoka kwenye mzizi wa hazina. Soma [Module 02](../../../02-Security/README.md)
kabla ya kufanya kazi na mifano ya uthibitishaji. Majaribio hayahitaji vitambulisho halisi.

## Jinsi ukaguzi unavyofanya kazi

Kila mfano una vitegemezi vyake. Kitekelezaji cha pamoja huingiza SDK 2.4.0
kutoka kwenye mfano wa first-server badala ya kusakinisha nakala nyingine. Adapta ya Node
ni 2.1.2; mifano inayotumia kiendelezi cha MCP Apps hufunga toleo la 2.0.4.

## Hatua ya 1: Sakinisha na ujenge

Sakinisha vifurushi halisi vilivyoainishwa katika kila lockfile kabla ya kujenga. Kizindua cha mzazi cha
[MCP Apps](../../15-mcp-apps/README.md) pia hujengwa `my-app` kwa hiyo, vyote
vinahitaji vifurushi vyake kwanza. Tekeleza kizuizi hiki katika Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Hatua ya 2: Jaribu mifano moja moja

Tekeleza majaribio yenyewe ya mifano kutoka kwenye mzizi wa hazina:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Hatua ya 3: Jaribu seva pamoja

Tekeleza seti ya pamoja ya itifaki mara moja, kutoka kwenye mzizi wa hazina:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Tafuta kutokuwa na hitilafu katika muhtasari wa mwisho wa majaribio wa Node. Ikiwa kitekelezaji kinaripoti
kifurushi cha SDK kinachokosekana au `build/index.js`, angalia ni mfano upi ambao hitilafu
inataja. Kamilisha mizunguko yote miwili katika hatua ya 1 kabla ya kutekeleza tena hatua ya 3.

Kitekelezaji huwasha seva tisa zinazotumia ingizo na towe sanifu (stdio),
malengo matatu ya HTTP, na mwenyeji wa majaribio wa MCP Apps. Wateja wake hutumia
`2026-07-28` marekebisho bila kurudi nyuma kutumia toleo la zamani. Hugundua
vipengele, huorodhesha na kuita zana, na kusoma rasilimali, violezo na vidokezo
pale vinapopatikana. Ukaguzi mwingine hukagua ujumbe moja kwa moja: kwa mfano,
toleo lisilotumika hurejesha `-32022` na rasilimali inayokosekana hurejesha `-32602`.

Seti hiyo hiyo hutranspili na kutekeleza standalone halisi
`02-client/client_example_typescript.ts`, pamoja na kuendesha basic iliyojengwa
mteja.

Ukaguzi wa HTTP hushughulikia vichwa vya uelekezaji, ukaguzi wa Host na Origin ya ndani,
hitilafu za uthibitishaji, na ukaguzi wa tokeni kutoka
[Uthibitishaji rahisi](../../11-simple-auth/README.md):
wigo, mtumiaji, mtoaji, hadhira na muda wa kuisha. Pia hukagua
kutokuwepo kwa vichwa vya kipindi cha itifaki na kuthibitisha kwamba hakuna
mtiririko wa GET wa standalone.
Zoezi la JWT hutumia majina ya faili yaliyotolewa waziwazi, si hali ya muunganisho.
Maabara ya JWT ya standalone ni zoezi la kutia sahihi tokeni, si seva ya MCP.

Majaribio ya model-client huiga mtoa huduma huku yakiendesha seva halisi ya MCP.
Hakuna vitambulisho vya wingu, uwekaji, au huduma zinazotozwa vinavyohitajika.
Utoaji wa kivinjari, miito ya moja kwa moja kwa mtoa huduma, miunganisho ya nje ya kihariri, na
kontena/uwekaji wa wingu vinahitaji uthibitishaji tofauti.

## Inspector

Tumia Inspector 2.18.0 pamoja na `--protocol-era modern`. Ikiwa sajili inarudisha 404
kwa toleo hili, jenga
[toleo rasmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
badala ya kutumia kifurushi cha zamani. Majaribio ya SDK si uendeshaji wa Inspector.

Inspector hurahisisha matokeo inayoonyesha. Majaribio ya pamoja pia hukagua
sehemu katika ujumbe asilia wa itifaki.

## Hakiki uelewa wako

Je, jaribio la model-client likifaulu linamaanisha kwamba mtoa huduma wako wa moja kwa moja amesanidiwa?
Hapana. Jibu la modeli huigwa; mteja bado huita seva halisi ya ndani ya
MCP.

## Muhtasari na hatua inayofuata

Majaribio mahususi hukagua mifano moja moja. Seti ya pamoja hukagua
ujumbe ambao wateja na seva hubadilishana. Rudi kwenye
[Kujaribu na kutatua hitilafu](../../08-testing/README.md) ili kupanga jaribio lako mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->