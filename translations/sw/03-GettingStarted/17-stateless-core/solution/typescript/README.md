# Kiini kisicho na hali katika TypeScript

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze majadiliano ya kisasa, metadata ya kila mwito, vishikio vilivyo wazi, na ugawaji wa zamu
wa uelekezaji. Soma [somo na onyo kuhusu utambulisho wa eneo la ndani pekee](../../README.md)
kabla ya kuendesha hali ya HTTP.

## Mahitaji ya awali na usanidi

Tumia Node.js 26.14.0 na Python 3.13.17 kwa kiendesha majaribio cha maktaba sanifu.
Katika saraka hii:

```powershell
npm ci
npm run build
```

Mteja wa moduli/seva/vifurushi vya msingi vimefungwa kwenye toleo la 2.4.0, adapta ya Node kwenye
2.1.2, Zod kwenye 4.6.7, na TypeScript kwenye 6.0.3. Kiwango cha chini cha usaidizi wa SDK ya moduli
ni 2.0.0; sampuli hutumia lengo jipya zaidi la hazina.

Sehemu ya `cross-spawn` override hufunga commit ya toleo la upstream la 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, kwa kufuata desturi ya hazina
ya utegemezi uliorekebishwa wa kuanzisha michakato kwenye Windows. npm huthibitisha uadilifu wa
kumbukumbu ya lockfile; hakuna haja ya kukwepa TLS.

## Endesha

```powershell
npm run client
```

Mteja hujaribu seva halisi ya STDIO kwa kutumia mazungumzo ya kiotomatiki ya kisasa pekee.
Tarajia ugunduzi, majina mawili ya zana, na matokeo yenye `guide`.

Kwa HTTP, iache seva hii ikiendelea kufanya kazi:

```powershell
npm start -- --http
```

Katika dirisha jingine la terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Tarajia `guide` katika matokeo. Majaribio huthibitisha kuwa nakala iliyorejeshwa ni tofauti
na nakala iliyotumika kuunda. Simamisha seva kwa Ctrl+C.

## Thibitisha

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Tarajia majaribio matano yaliyofaulu kutoka `test_protocol.py`, kisha jaribio moja lililofaulu kutoka
ya pamoja `test_transcript.py`, na zana mbili zilizoorodheshwa. Majaribio huanzisha na kusimamisha
seva zao wenyewe. Chanzo cha API na mipaka ya ushahidi vimeelezwa katika [somo](../../README.md#inspector-and-source-provenance).

## Kwa nini seva hufunika usafirishaji wa stdio

Vipimo vinasema seva **LAZIMA** ijibu ombi ambalo toleo lake la itifaki
hailitekelezi kwa `UnsupportedProtocolVersionError` (`-32022`), na kwamba
inakubali au kukataa kila ombi kivyake
([Majadiliano ya toleo la itifaki](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
Katika SDK 2.4.0, `serveStdio` hukagua toleo wakati tu muunganisho unapofunguliwa.
Baada ya ombi la kwanza la kisasa, hupitisha maombi yanayofuata bila kuyakagua.

`server.ts` kwa hiyo hupitisha ndogo `VersionCheckedStdio` ya usafirishaji kwa
`serveStdio`. Hurejesha `-32022` kwa ombi lolote linalodai toleo lisilotumika
la toleo, na hupeleka mbele kila kitu kingine. Nakala ya pamoja ya mazungumzo ya
`unsupported-version` hatua hushindwa bila hicho. Kidhibiti cha HTTP hukagua kila
ombi tayari, kwa hiyo hakihitaji kifuniko.
[kadi ya uhamishaji ya TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ina maelezo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->