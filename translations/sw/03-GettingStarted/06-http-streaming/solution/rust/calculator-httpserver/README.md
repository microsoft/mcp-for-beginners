# Seva ya Rust ya Streamable HTTP

Somo hili linahusu [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya kikokotoo cha Rust kwenye kompyuta yako kupitia Streamable HTTP.

## Utajifunza nini

Kutoa na kujaribu zana ya kujumlisha kupitia HTTP.

## Mahitaji ya awali

Tumia SDK rasmi ya Rust `rmcp` 3.12.1 na Node.js kwa Inspector.
Tumia Rust 1.100.1 (toleo la edition 2024).
Endesha amri zilizo hapa chini ukiwa kwenye saraka hii.
Pitia [somo la Streamable HTTP](../../../README.md).

## -1- Sakinisha vitegemezi na uunde mradi

```bash
cargo build --locked
```

## -2- Endesha mfano

```bash
cargo run --locked
```

Seva husikiliza kwenye `http://127.0.0.1:8000` na hutoa MCP kupitia Streamable HTTP
kwenye `/mcp`. Andaa CLI ya Inspector 2.18.0 iliyoundwa kutoka kwenye msimbo wa chanzo kama ilivyoelezwa kwenye
[maelekezo ya seva ya kwanza](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
kisha ijaribu katika hali ya itifaki ya kisasa:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Wito wa zana hurejesha maandishi `6` yenye `isError: false`. Katika PowerShell, tumia
`$env:INSPECTOR_CLI` badala ya `"$INSPECTOR_CLI"` na ubadilishe kila
`\` ya mwisho kwa alama ya backtick.

Huu ni mfano wa mafunzo unaotumika ndani ya kompyuta yako bila uthibitishaji, si uwekaji wa uzalishaji.
Hufungamana na loopback pekee na hukagua kichwa cha `Host` . Maombi ya kivinjari yenye kichwa cha
`Origin` hukubaliwa; wateja wa mstari wa amri wasio na `Origin` hicho wanaruhusiwa.

Kila ombi hubeba muktadha wake wa itifaki ndani ya `_meta` na kichwa cha kawaida cha
`Mcp-Method` ; (`Mcp-Name` kwa miito ya zana). Seva hutumia majibu yasiyo na hali, si mazungumzo ya kuanzisha, vitambulisho vya kipindi, au mtiririko wa matukio wa GET.
majibu, si mazungumzo ya kuanzisha, vitambulisho vya kipindi, au mtiririko wa matukio wa GET.

## -3- Jaribu mfano

```bash
cargo test --locked
```

Majaribio hufungamana na mlango wa loopback ambao hautumiki na hujaribu ugunduzi, uorodheshaji na kujumlisha
kwa kutumia mteja rasmi wa Rust na maombi ghafi ya HTTP. Hukagua aina za matokeo,
vidokezo vya akiba vya orodha, matoleo yasiyotumika, asili na wapangishaji wa kivinjari waliokataliwa,
na kutokuwepo kwa kitambulisho cha kipindi na sehemu ya mwisho ya GET.

## Umejifunza nini

Kutoa zana ya kikokotoo kupitia Streamable HTTP isiyo na hali na muktadha wa kila ombi.

## Utatuzi wa matatizo

Ikiwa Inspector haiwezi kuunganishwa, hakikisha kuwa seva inaendeshwa kwenye mlango wa 8000 na
kwamba hakuna mchakato mwingine unaotumia mlango huo.

## Jipime

Je, seva ya loopback ni uwekaji wa uzalishaji? Hapana. Haiwaidhinishi
wapigaji na imekusudiwa kwa mafunzo ya ndani ya kompyuta.

## Muhtasari

Seva hutoa zana ya kujumlisha ya ndani ya kompyuta kupitia HTTP bila uthibitishaji.

## Kinachofuata

Endelea na [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->