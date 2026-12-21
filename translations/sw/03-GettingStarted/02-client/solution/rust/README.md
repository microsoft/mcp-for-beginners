# Mteja wa kikokotoo cha Rust

Somo hili linatumia [Maalumisho ya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mfano huu unatumia SDK rasmi ya Rust `rmcp` 3.12.1.

Endesha mteja anayeanzisha seva ya kikokotoo ya Rust ya ndani.

## Utajifunza nini

Gundua seva na uite zana yake ya kujumlisha kupitia stdio.

## Mahitaji ya awali

Tumia Rust 1.100.1 (toleo la 2024). Mteja huyu huanzisha
[seva ya kwanza ya Rust](../../../01-first-server/solution/rust/README.md) kwa kutumia
`cargo run --quiet --locked`; hakuna haja ya kusakinisha .NET.
Tumia nakala kamili ya hazina na utekeleze amri kutoka kwenye saraka hii.
Pitia [somo la kwanza la mteja](../../README.md).

## -1- Sakinisha vitegemezi na uunde mradi

```bash
cargo build --locked
```

## -2- Endesha mfano

```bash
cargo run --locked
```

Huhitaji kuanzisha seva mwenyewe. Mteja huorodhesha `add` zana
na kuripoti `Result: 5`; kumbukumbu za seva pia huonekana kwenye stderr. Maelezo mengine ya ugunduzi
hutegemea seva.

Mteja huchagua waziwazi hali ya ugunduzi badala ya hali ya uanzishaji ya awali ya SDK
. Kila ombi hujumuisha toleo lake na uwezo wa mteja;
seva hukataa matoleo yasiyotumika.

## -3- Jaribu mfano

```bash
cargo test --locked
```

Jaribio la haraka huanzisha mteja huyu, ambaye hugundua seva halisi ya Rust, huorodhesha
zana zake, na kuita `add`.

## Ulichojifunza

Anzisha seva kama mchakato-mwana na utumie ugunduzi, uorodheshaji wa zana na miito ya zana
kupitia stdio.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuanzisha seva, hakikisha kwamba Rust na Cargo vinapatikana
na kwamba suluhisho la seva ya kwanza lililounganishwa lipo katika nakala ya hazina yako.

## Jipime uelewa wako

Je, unaanzisha seva kando? Hapana. Mteja huiendesha kama mchakato
mwana.

## Muhtasari

Mteja huanzisha seva ya Rust na kuita zana yake ya kujumlisha.

## Hatua inayofuata

Endelea na [somo la mteja wa LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->