# Ingizo la mizunguko mingi ya kwenda na kurudi katika TypeScript

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze visaidizi vya elicitation vyenye aina, hali iliyosainiwa, ingizo la mtumiaji lililo wazi, na jaribio la kurudia
kwa kutumia ID mpya. Soma [mipaka ya utambulisho na uchezaji upya](../../README.md#protect-continuation-state).

## Mahitaji ya awali na usanidi

Tumia Node.js 26.14.0 na Python 3.13.17 kwa kitekelezaji cha majaribio cha maktaba sanifu.
Katika saraka hii:

```powershell
npm ci
npm run build
```

Vifurushi vya mteja vya moduli/seva/msingi vimefungwa kwa toleo la 2.4.0, adapta ya Node kwa
2.1.2, Zod kwa 4.6.7, na TypeScript kwa 6.0.3. Kiwango cha chini cha usaidizi cha SDK ya moduli
ni 2.0.0; sampuli hii hutumia lengo jipya zaidi la hazina.

The `cross-spawn` override hufunga commit ya toleo la upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, kwa kufuata desturi ya hazina
ya utegemezi uliorekebishwa wa kuzindua michakato kwenye Windows. npm huthibitisha
uadilifu wa kumbukumbu ya lockfile; hakuna haja ya kukwepa TLS.

## Endesha

```powershell
npm run client
```

Tarajia `input_required: original request has ended`. Andika `brief` unapoombwa
unapoombwa. Kipengele `complete:` kina safu ya maudhui `brief note about MCP`.
Rudia kwa kutumia `decline` au `cancel`; tarajia matokeo ya hitilafu yasiyo na dokezo.

Kwa HTTP, iache seva hii ikiendelea kufanya kazi:

```powershell
npm start -- --http
```

Katika terminali nyingine:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Mwingiliano ni uleule. Simamisha seva kwa Ctrl+C.

## Thibitisha

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Tarajia majaribio matano yapite na `preview_note` zana. Majaribio huzindua na kusimamisha
seva zao zenyewe. Inspector hukagua ugunduzi; majaribio ya mteja wa SDK hujaribu
mzunguko mzima wa kwenda na kurudi. Tazama [vyanzo vya API na ushahidi](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->