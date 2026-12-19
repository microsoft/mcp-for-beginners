# Mteja wa Python MCP

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha mteja anayeanzisha na kuwasiliana na seva ya MCP ya ndani.

## Utakachojifunza

Gundua uwezo wa seva, soma rasilimali, na utumie zana.

## Mahitaji ya awali

Tumia CPython **3.13.17** na **mcp==2.3.0**.

## Sanidi na uendeshe

Kutoka saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Kwenye macOS au Linux, washa kwa kutumia `source .venv/bin/activate`.
Mteja huanza `server.py` kupitia stdio kwa kutumia `sys.executable`, hugundua
seva, huorodhesha zana na rasilimali, husoma `greeting://World`, na kuita
`add(1, 7)`. Matokeo ya zana ni `{"result": 8}`.
Stdio inamaanisha michakato hubadilishana ujumbe kupitia ingizo na towe sanifu;
`sys.executable` hutambulisha mkalimani wa Python anayeendesha mteja.

## Unachojifunza

`Client(..., mode="2026-07-28")` huzuia kurudi kiotomatiki kwenye utaratibu wa zamani wa
kuanzisha mawasiliano (mabadilishano ya awali ya majadiliano ya itifaki). Hali ya Pinned huhifadhi kwenye akiba
matokeo bandia ya ugunduzi: thamani inayozalishwa
ndani ya kifaa badala ya kupokelewa kutoka kwa seva. Kwa hiyo,
`session.discover()` inaweza kurejesha jibu bila kuwasiliana na seva. Mteja
hutumia waziwazi `send_discover("2026-07-28")`huthibitisha `DiscoverResult`na
hutumia matokeo yaliyorejeshwa kwa maombi yanayofuata.
Vitu vya matokeo vilivyo na aina huonyesha `.tools`, `.resources`na `.resource_templates`;
si orodha za kawaida tu.

Kutoka kwenye saraka kuu ya hazina, endesha
[majaribio ya Python ya pamoja](../../../tests/python/README.md).
Pia huendesha programu ya mteja kutoka kwenye saraka tofauti ya kufanya kazi.

Kwa zoezi la hiari la kutafuta msimbo kwenye kompyuta ya ndani, angalia
[kutafuta msimbo kupitia stdio](./code-lookup/README.md). Linachunguza tofauti
kati ya kuchagua folda, ruhusa za mchakato, na ufichuaji wa data ya modeli.

Mchoro wa chanzo: [usafirishaji wa mteja rasmi wa SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuleta `mcp`, washa mazingira ambayo ulisakinisha
mahitaji. Ikiwa ugunduzi hautafaulu, angalia matokeo ya hitilafu na uhakikishe kuwa
faili za mteja na seva zipo katika saraka hii ya suluhisho.

## Angalia uelewa wako

Kwa nini mteja huyu hutuma ombi la ugunduzi lililo wazi? Hali ya ubandikaji pekee inaweza
kurudisha matokeo ya sintetiki yaliyohifadhiwa kwenye akiba badala ya kuwasiliana na seva.

## Muhtasari

Mteja huanzisha seva, hugundua uwezo wake, na kuita zana.

## Nini kinafuata

Endelea na [somo la mteja wa LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->