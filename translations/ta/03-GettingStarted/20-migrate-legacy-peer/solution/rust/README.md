# Rust-இல் பழைய peer பயிற்சி

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்த Cargo திட்டம் பாடத்தின் பழைய peer/நவீன peer பயிற்சியை
அதிகாரப்பூர்வ Rust SDK, `rmcp` 3.12.1 மூலம் இயக்குகிறது. சோதனைகள் உறையவைக்கப்பட்ட Python peer-களைத் தொடங்கி
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)ஒவ்வொரு rmcp lifecycle முறையிலும் இணைத்து, பதிவு செய்கின்றன
ஒவ்வொரு JSON-RPC செய்தியையும். எந்தத் திருத்தம் இயங்கியது என்பதை அவை நிரூபிக்கின்றன; அமைதியான
தரமிறக்கத்தில் தோல்வியடைந்து, ஆதரிக்கப்படாத அம்சத்தைச் செயலிழந்த அம்சத்திலிருந்து வேறுபடுத்திக் காட்டுகின்றன.
முதலில் படிக்கவும்: [பாடத்தை](../../README.md) மற்றும்
[Rust இடம்பெயர்வு அட்டையை](../../cards/rust.md) படிக்கவும்.

## முன்தேவைகள்

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). இந்த crate
  `rmcp = "=3.12.1"`-ஐக் குறிப்பிட்ட பதிப்பில் பயன்படுத்துகிறது; மேலும் `Cargo.lock` சேர்க்கப்பட்டுள்ளது, ஆகவே எப்போதும் இதை அனுப்பவும்
  `--locked`.
- Python 3.13, `PATH` இவ்வாறு `python`. peer-கள் நிலையான நூலகத்தை மட்டுமே பயன்படுத்துகின்றன;
  எனவே நிறுவ எதுவும் இல்லை. வேறு interpreter-ஐப் பயன்படுத்த, `PYTHON`
  சுற்றுச்சூழல் மாறியை அதன் பாதையாக அமைக்கவும்.

HTTP சோதனைகள் TLS இல்லாத rmcp-இன் reqwest போக்குவரத்தைப் பயன்படுத்துகின்றன; எனவே உருவாக்கத்துக்கு
C கம்பைலர் தேவையில்லை. Windows GNU toolchain-இல், பின்வரும் குறிப்புகளைப் பின்பற்றவும்:
[Windows GNU toolchain குறிப்புகள்](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
பாடம் 17-இல் உள்ளவை.

## சோதனைகளை இயக்குதல்

இந்தக் கோப்புறையிலிருந்து:

```powershell
cargo test --locked
```

ஒவ்வொரு சோதனை binary-க்கும் ஒன்று என, நான்கு முடிவு வரிகளை எதிர்பார்க்கவும்:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` சுமார் 13 வினாடிகள் எடுக்கும்; ஏனெனில் `Auto` 10 வினாடிகள் காத்திருக்கிறது
அமைதியான peer-க்காக, பின்னர் மாற்று முறைக்குச் செல்லும். ஒவ்வொரு தொடக்கமும் கால வரம்புக்குள் இயங்குகிறது;
எனவே செயலிழந்த peer, சோதனையைத் தொங்கவிடாமல் தோல்வியடையச் செய்கிறது.

## திட்டத்தில் உள்ளவை

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) உதவிக் கருவிகளைக் கொண்டுள்ளது. அவை இதைப் பிரதிபலிக்கின்றன:
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` எந்த rmcp client போக்குவரத்தையும் சுற்றி, ஒவ்வொரு செய்தியையும்
    `Trace`-இல் எழுதுகிறது; இது `{"dir", "message"}` Python trace-களின் வடிவிலேயே இருக்கும்.
  - `connect` அழைக்கிறது `serve_with_lifecycle` உள்ளே `tokio::time::timeout`.
  - `refuse_downgrade` rmcp 2026-07-28-ஐத் தேர்ந்தெடுக்காவிட்டால் தோல்வியடைகிறது.
  - `prove_revision` மற்றும் `require_modern` trace-ஐ மட்டும் வைத்து எந்த
    திருத்தம் இயங்கியது என்பதைத் தீர்மானிக்கின்றன.
  - `try_tool` மற்றும் `try_resources` திருப்பி அளிக்கின்றன `ok`, `unsupported`, அல்லது `failed`.
  - `check_output` சரிபார்க்கிறது `structuredContent` கருவியின்
    `outputSchema`உடன். இதில் அடங்குபவை: `type`, `properties`, `required`, மற்றும் `items`,
    இந்தப் பாடத்தின் கருவிக்குப் போதுமானது. உற்பத்திச் சூழலில் முழுமையான JSON Schema சரிபார்ப்பியைப் பயன்படுத்தவும்.
    உற்பத்திச் சூழலில்.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) எப்படி என்பதை உள்ளடக்குகிறது `Discover` ஒரு திருத்தத்தைத் தேர்ந்தெடுக்கிறது. `Auto`
  ஒரு திருத்தத்தைத் தேர்ந்தெடுக்கிறது.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP பதில்களை உள்ளடக்குகிறது.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ஆதரிக்கப்படாத மற்றும் தோல்வியடைந்த
  முடிவுகள், வெளியீட்டு schema ஆகியவற்றை உள்ளடக்குகிறது.

peer-கள் இவை:

| Peer | நடத்தை |
| --- | --- |
| `auth_error_peer.py` உடன் `WEATHER_TOKEN=let-me-in` | கண்டிப்பான 2026-07-28 சேவையகம். இது மறுக்கிறது `initialize` உடன் `-32022`. token இல்லாமல், `get_forecast` திருப்பி அளிக்கிறது `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 2025-11-25-இல் உறையவைக்கப்பட்ட, `tools` திறன் மட்டுமே கொண்ட சேவையகம். `<reply>` அது எவ்வாறு பதிலளிக்கிறது என்பதை அமைக்கிறது `server/discover`. |
| `broken_peer.py --mode silent` | கோரிக்கைகளைப் படித்து, ஒருபோதும் பதிலளிக்காது. |
| `http_peer.py --discover-status <status>` | 2025-11-25-இல் உறையவைக்கப்பட்ட Streamable HTTP சேவையகம்; இது பதிலளிக்கிறது `server/discover` உடன் `<status>`. |

## ஒவ்வொரு சோதனையும் நிரூபிப்பது

| சோதனை | அது நிரூபிப்பது | விவரக்குறிப்பு விதி |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28-ஐத் தேர்ந்தெடுக்கிறது. wire-இல் இருப்பது `server/discover`, `tools/list`, `tools/call`, இதில் `initialize`. `get_forecast` திருப்பி அளிக்கிறது `structuredContent` அதன் `outputSchema`உடன் பொருந்துவதை, மேலும் `require_modern` trace-ஐ ஏற்றுக்கொள்கிறது. | இரு காலகட்டங்களையும் ஆதரிக்கும் client "**வேண்டும்** இதன் மூலம் ஆய்வு செய்ய `server/discover` வேறு எந்தக் கோரிக்கையையும் அனுப்புவதற்கு முன்" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | இதற்கு எதிராக `-32601`, `-32602`, மேலும் `-32000`, `Discover` மட்டுமே அனுப்பிய பிறகு peer-இன் பிழையைத் திருப்பி அளிக்கிறது `server/discover`. `Auto` அனுப்புகிறது `initialize` 2025-11-25-இல், மேலும் 2025-11-25-ஐத் தேர்ந்தெடுக்கிறது; `refuse_downgrade` அதைப் பிடிக்கிறது. ஒரு `{}` முடிவு, இரண்டு முறைகளையும் நிறுத்துகிறது; அதில் `ExpectedInitResult`உள்ளது. நவீன peer-க்கு எதிராக, `Auto` 2026-07-28-ஐயும் தேர்ந்தெடுக்கிறது. | "மாற்று முறை **கூடாது** ஒரே ஒரு குறிப்பிட்ட பிழைக் குறியீட்டை அடிப்படையாகக் கொண்டிருக்க" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). பழைய சேவையகத்துக்கு எதிராக நவீனத்தை மட்டும் ஆதரிக்கும் client தோல்வியடைகிறது: "stdio-வில், client-கள் **வேண்டும்** முதலில் `server/discover` உறுதியாகத் தோல்வியடைய; பின்னர் client பயனருக்கு நடைமுறைக்கு ஏற்ற பிழையைத் தெரிவிக்கிறது" ([பதிப்பு நிர்ணயம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | இல்லாமல் `legacy_version`, மாற்று முறை `initialize` 2026-07-28-ஐக் கோருகிறது; ஆனால் `ClientConfig` பதிப்பு. பழைய peer இன்னும் 2025-11-25-க்கு பதிலளிக்கிறது. | SDK நடத்தை. இதைப் பார்க்கவும்: [அட்டை](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | கருவி அழைப்பு வெற்றியடைந்தாலும், trace பாதுகாப்புச் சரிபார்ப்பு 2025-11-25 trace-ஐ நிராகரிக்கிறது. தோல்வியடைந்த `Discover` நிரூபிக்கப்படாத trace-ஐ விட்டுச் செல்கிறது; அதையும் பாதுகாப்புச் சரிபார்ப்பு நிராகரிக்கிறது. | அதே பதிப்பு நிர்ணய விதி: நடைமுறைக்கு ஏற்ற பிழையைத் தெரிவிக்கவும்; அமைதியாகத் தொடர்ந்து இயங்க வேண்டாம். |
| `silent_peers_are_bounded` | `Auto` 10 வினாடிகள் அமைதிக்குப் பிறகு மாற்று முறைக்குச் செல்கிறது. `Discover` தானாக ஒருபோதும் முடிவடையாது; எனவே அழைப்பவரின் கால வரம்பு (இங்கே 3 வினாடிகள்) அதை நிறுத்துகிறது. இதற்குப் பிறகு `Auto` மாற்று முறைக்குச் செல்கிறது; அது காத்திருக்கிறது `initialize` தனக்கென கால வரம்பு ஏதுமின்றி; எனவே செயலிழந்த peer-ஐ அழைப்பவரின் கால வரம்பு மட்டுமே நிறுத்தும் (இங்கே 13 வினாடிகள்). | "நியாயமான காலக்கெடுவுக்குள் பதிலளிக்காத" peer பழையது ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | ஒரு 401 அல்லது 403 பதில் `server/discover` இரண்டு முறைகளையும் நிறுத்துகிறது; அதில் `WWW-Authenticate` இலிருந்து வரும் challenge உள்ளது `auth_challenge()`. எதுவும் அனுப்புவதில்லை `initialize`. | 401 மற்றும் 403 ஆகியவை இதிலிருந்து வருகின்றன: [அங்கீகாரம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), பதிப்பு நிர்ணயத்திலிருந்து அல்ல; எனவே அவை காலகட்டத்துக்கான சான்றுகள் அல்ல (பாடக் கொள்கை). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp, காலியான 400 பதிலை `-32600`. `Discover` திருப்பி அளிக்கிறது; `Auto` 2025-11-25-க்கு மாற்று முறைக்குச் செல்கிறது. | இரு காலகட்டங்களையும் ஆதரிக்கும் client "**செய்யலாம்** நவீனக் கோரிக்கையை முதலில் முயன்று, சேவையகம் எந்தக் காலகட்டத்தைச் செயல்படுத்துகிறது என்பதைக் கண்டறிய. இதில் `400 Bad Request`, client **வேண்டும்** மாற்று முறைக்குச் செல்லும் முன் பதில் உள்ளடக்கத்தை ஆய்வு செய்ய" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | பழைய peer-இல் `resources` திறனும் இல்லை; `get_alerts` கருவியும் இல்லை. இரண்டும் `unsupported`, மேலும் wire-இல் `resources/list` எதுவும் இல்லை; ஒன்றே ஒன்று `tools/call`, இதற்காக `get_forecast`. | இரு தரப்பினரும் **வேண்டும்** "வெற்றிகரமாகப் பேச்சுவார்த்தை மூலம் ஒப்புக்கொள்ளப்பட்ட திறன்களை மட்டுமே பயன்படுத்த" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token இல்லாமல், `get_forecast` திருப்பி அளிக்கிறது `-32010`. முடிவு `failed`, client 2026-07-28-இலேயே இருக்கும்; இரு முறைகளிலும் எதுவும் அனுப்பாது `initialize`. | காலகட்டத்தை probe மட்டுமே தீர்மானிக்கிறது. தோல்வியடைந்த அழைப்பு என்பது ஆராயத் தவறியதைக் குறிக்கும் (பாடக் கொள்கை). |
| `a_guarded_discover_fails_both_modes` | peer மறுக்கும்போது `server/discover` உடன் `-32010`, `Discover` திருப்பி அளிக்கிறது `-32010`. `Auto` அதைப் பழையதாகக் கருதி, அனுப்புகிறது `initialize`, மேலும் திருப்பி அளிக்கிறது `LegacyFallbackFailed` உடன் `-32010` மற்றும் கண்டிப்பான peer-இன் `-32022`. | அங்கீகரிக்கப்பட்ட நவீனப் பிழையைத் தவிர வேறெதுவும் "பழைய சேவையகத்தைக் குறிக்கும்" ([பதிப்பு நிர்ணயம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). பாடத்தின் கொள்கை அனுமதி மறுக்கப்பட்ட பிழையில் மாற்று முறைக்குச் செல்லாது; Rust-இல் அதற்குப் `Discover` பயன்படுத்தவும். |
| `output_that_breaks_the_schema_is_a_failure` | உடன் `--bad-output`, rmcp-இன் `call_tool` தவறானதைத் திருப்பி அளிக்கிறது `structuredContent` வெற்றியாக. `try_tool` அறிவிக்கிறது `failed`, இரு காலகட்டங்களிலும். | "சேவையகங்கள் **கட்டாயம்** இந்த schema-வுக்கு இணங்கும் கட்டமைக்கப்பட்ட முடிவுகளை வழங்க வேண்டும். Client-கள் **வேண்டும்** இந்த schema-வுக்கு எதிராக கட்டமைக்கப்பட்ட முடிவுகளைச் சரிபார்க்க" ([கருவிகள்](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

இதிலுள்ள இரண்டு unit test-கள் `src/lib.rs` சரிபார்க்கின்றன `check_output` மற்றும்
`prove_revision` 2026-07-28 `_meta` பதிப்பு இல்லாத கோரிக்கையைக் குறிக்கிறது

## rmcp என்ன செய்கிறது, எதைச் செய்வதில்லை

இந்த நடத்தைகளை rmcp 3.12.1-இல் கவனித்தோம். மூலக் குறியீட்டு வரிகள் இங்கே உள்ளன:
[Rust இடம்பெயர்வு அட்டை](../../cards/rust.md).

- `Discover` ஒருபோதும் மாற்று முறைக்குச் செல்லாது. இது peer-இன் பிழையைத் திருப்பி அளிக்கும்; தனக்கென
  கால வரம்பு எதுவும் இல்லை.
- `Auto` நவீனப் பிழைகளைத் தவிர, probe-க்கு வரும் எந்த JSON-RPC பிழையிலும் மாற்று முறைக்குச் செல்கிறது
  பிழைகள் `-32022`, `-32021`, மற்றும் `-32020`. சோதனைகள் இதை நிரூபிக்கின்றன `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), மற்றும் `-32010`. 10 வினாடிகள் அமைதிக்குப் பிறகும் மாற்று முறைக்குச் செல்கிறது.
  அந்தக் கால வரம்பை உள்ளமைக்க முடியாது.
- இதற்குப் பிறகு `Auto` மாற்று முறைக்குச் செல்கிறது; `initialize` கோரிக்கைக்கு கால வரம்பு இல்லை. இதைச் சுற்றி
  தொடக்கத்தை `tokio::time::timeout` இரு முறைகளிலும் அமைக்கவும்.
- இல்லாத வெற்றிப் பதில் `DiscoverResult`போன்ற `{}`, இரு முறைகளையும் நிறுத்துகிறது
  உடன் `ExpectedInitResult`. பாடத்தின் stdio அட்டவணை அந்தப் பதிலை
  பழையதாகக் கருதுகிறது; ஆகவே `Auto` பாடம் அனுமதிக்கும் இடத்தில் மாற்று முறைக்குச் செல்வதில்லை.
- HTTP வழியாக, 401 அல்லது 403 போக்குவரத்துப் பிழையாகவே இருக்கும்; எனவே `Auto` தரமிறக்குவதில்லை
  . `auth_challenge()` திருப்பி அளிக்கிறது `WWW-Authenticate` இரண்டுக்கும் மதிப்பு;
  ஆனால் `is_authorization_required()` ஆகும் `true` 401-க்கு மட்டுமே.
- rmcp சரிபார்ப்பதில்லை `structuredContent` இதற்கு எதிராக `outputSchema` இல்
  அதை நீங்களே சரிபார்க்கவும்; `try_tool` அவ்வாறு செய்கிறது.

## சரிபார்க்கப்படாதது

- **பிற தளங்கள்.** சோதனைகளை Windows-இல் மட்டும், இந்த
  `x86_64-pc-windows-gnu` toolchain-ஐப் பயன்படுத்தி இயக்கினோம். Linux, macOS, மற்றும் MSVC உருவாக்கங்கள்
  இயக்கப்படவில்லை.
- **வடிவமைத்தலும் lint-களும்.** `rustfmt` மற்றும் `clippy` சரிபார்ப்புக்கான toolchain-இல் நிறுவப்படவில்லை; எனவே
  மற்றும் `cargo fmt --check` இயக்கப்படவில்லை `cargo clippy` மற்றும்
  இயக்கப்படவில்லை.
- **சோதிக்கப்படாதவை.** சோதனைகள் பின்வருவனவற்றைச் சோதிப்பதில்லை: `-32022` மீண்டும் முயற்சி,
  `-32020` அல்லது `-32021` probe-இல் உள்ள MRTR `input_required` சுற்றுகள், அல்லது
  Tasks extension. இந்தப் பாடத்தில் உள்ள எந்த உறையவைக்கப்பட்ட peer-மும் அந்தப் பதில்களை உருவாக்குவதில்லை.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->