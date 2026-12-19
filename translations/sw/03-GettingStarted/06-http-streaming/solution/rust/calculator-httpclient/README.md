# Mteja wa Rust wa Streamable HTTP

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha mteja wa Rust akiwasiliana na seva tofauti ya kikokotoo iliyo kwenye kompyuta yako.

## Utajifunza nini

Kugundua na kuita zana ya MCP kupitia Streamable HTTP.

## Mahitaji ya awali

Tumia SDK rasmi ya Rust `rmcp` 3.12.1 na nakala kamili ya hazina iliyo na
seva inayohusiana.
Tumia Rust 1.100.1 (toleo la 2024).
Pitia somo la [Streamable HTTP](../../../README.md).

## -1- Endesha seva ya Streamable HTTP

Ukiwa kwenye saraka hii ya mteja, fungua terminali na uendeshe:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Acha terminali ya seva ikiwa wazi. Fungua terminali nyingine kwenye saraka hii ya mteja
kwa hatua zinazofuata.

## -2- Sakinisha vitegemezi na ujenge mradi

```bash
cargo build --locked
```

## -3- Endesha mfano

```bash
cargo run --locked
```

Mteja huorodhesha zana ya `add` na kuripoti `Result: 5`. Maelezo mengine ya ugunduzi
hutegemea seva.

Anwani-msingi ya mwisho ni `http://127.0.0.1:8000/mcp`. Ili kuchagua seva nyingine ya ndani
pitisha URL yake: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Mteja huchagua waziwazi hali ya ugunduzi. SDK hutuma toleo la itifaki na uwezo wa mteja katika kila ombi,
katika kila ombi la `_meta`, pamoja na vichwa vya kawaida vya
`Mcp-Method` na `Mcp-Name` vichwa. Hakuna mabadilishano ya awali ya kuanzisha muunganisho wala kitambulisho cha kipindi
kinachotumika.

## -4- Jaribu mfano

```bash
cargo test --locked
```

Jaribio huendesha mteja huyu dhidi ya kifaa bandia cha loopback na hukagua metadata halisi ya
ombi na vichwa, ugunduzi, uorodheshaji na ujumuishaji.

## Ulichojifunza

Kugundua na kuita zana kupitia Streamable HTTP isiyo na hali.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha kwamba seva inayohusiana inaendeshwa kwenye
URL uliyompa mteja na kwamba mlango hautumiwi na mchakato mwingine.

## Jipime

Je, mteja wa HTTP huanzisha seva? Hapana. Anzisha seva kwenye terminali tofauti
kabla ya kuendesha mteja.

## Muhtasari

Mteja hugundua na kuita seva ya kikokotoo kupitia HTTP.

## Kinachofuata

Endelea na [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->