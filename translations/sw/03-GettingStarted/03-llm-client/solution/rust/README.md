# Kuendesha sampuli hii

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sampuli hii hutumia SDK rasmi ya Rust `rmcp` 3.12.1.

Endesha mteja anayeunganisha modeli na seva ya kikokotozi ya ndani.

## Mambo utakayojifunza

Kuruhusu modeli ichague zana na kurudisha matokeo ya zana ili kutoa jibu la mwisho.

## Mahitaji ya awali

Tumia Rust 1.100.1 (toleo la 2024); tazama [mwongozo rasmi wa usakinishaji](https://www.rust-lang.org/tools/install).
Tumia nakala kamili ya hazina iliyo na seva jirani ya Rust na utumizi wa modeli ya Microsoft
Foundry. Endesha amri kutoka saraka hii. Maombi kwa mtoa huduma
yanaweza kutozwa.
Maelekezo ya hesabu yasiyobadilika na ufafanuzi wa zana hutumwa kwa mtoa huduma, kama
vile matokeo ya zana wakati modeli inapochagua zana. Tumia mifano isiyo na taarifa nyeti
ukibadilisha maelekezo.

Mteja huwasiliana na modeli iliyowekwa ya Microsoft Foundry kupitia endpoint ya Azure OpenAI
v1.

> [!NOTE]
> Thamani inayopitishwa kama `model` ni jina la utumizi wako la Foundry, si lazima liwe jina la
> modeli ya msingi.

## -0- Sanidi Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Unda sampuli

```bash
cargo build --locked
```

## -2- Endesha sampuli

```bash
cargo run --locked
```

Mteja huwasha seva ya MCP ya kikokotozi kutoka `01-first-server/solution/rust`
yenyewe (kwa kutumia `cargo run`), hupata orodha yake ya zana, kisha huiomba modeli iliyowekwa
ijumlishe nambari mbili. Modeli ikichagua `add`, mteja huonyesha jina na hoja zinazopendekezwa
ili ziidhinishwe. Ingiza `y` ili kuiendesha
; jibu jingine lolote, au kuendesha bila terminali shirikishi, hukataa
mwito huo. Kuidhinisha hakumaanishi kuwa zana ni salama. Ikiidhinishwa, mteja
hutuma matokeo kwa modeli na kuchapisha jibu la mwisho. Maneno na tabia ya modeli
vinaweza kutofautiana. Matokeo yanaweza kufanana na:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Muunganisho wa MCP hutumia `server/discover` bila kuanzisha mawasiliano ya awali.
SDK huambatisha toleo na uwezo wa mteja kwenye kila ombi.

## -3- Jaribu bila vitambulisho vya wingu

```bash
cargo test --locked
```

Jaribio hutumia kiigaji cha ndani cha endpoint ya modeli na seva halisi ya MCP ya Rust.
Hukagua kuwa zana iliyochaguliwa na modeli inakataliwa ikiwa ingizo si la mwingiliano.
Msaidizi wa uidhinishaji pia hujaribiwa kwa majibu yaliyoidhinishwa, yaliyokataliwa na matupu.
Haiwasiliani na Azure wala haihitaji ufunguo. Uendeshaji wa moja kwa moja wa Foundry
unahitaji utumizi na vitambulisho vyako.

## Ulichojifunza

Badilisha skima za zana za MCP kuwa ufafanuzi wa vitendaji vya modeli na urudishe matokeo ya zana kwa modeli.

## Utatuzi wa matatizo

Ikiwa seva haiwezi kuwashwa, hakikisha kuwa nakala kamili inajumuisha seva jirani ya Rust
. Kwa hitilafu za mtoa huduma, kagua endpoint, utumizi na ufunguo kwenye
terminali hiyo hiyo bila kushiriki ufunguo.

## Jipime uelewa wako

Je, `cargo test` huwasiliana na modeli ya wingu? Hapana. Hutumia kiigaji cha ndani cha modeli.

## Muhtasari

Mteja huendesha zana iliyochaguliwa na modeli na kurudisha matokeo kwa modeli.

## Hatua inayofuata

Endelea na [kwa kutumia seva katika VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->