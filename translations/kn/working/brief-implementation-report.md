# ಉತ್ಪಾದನಾ ಅಂತರದ ಸಂಕ್ಷಿಪ್ತ ವರದಿ: ಅನುಷ್ಠಾನ ವರದಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ವರದಿ ದಿನಾಂಕ:** 2026-12-05.
**ಸಂಕ್ಷಿಪ್ತ ವರದಿ:** "ಆರಂಭಿಕರಿಗಾಗಿ MCP: ಪ್ರಸ್ತುತ ಕೋರ್ಸ್ ಉತ್ಪಾದನಾ ಬಳಕೆಗೆ ಏಕೆ ಸಾಲದು",
ಪರಿಶೀಲನೆ ಮಾಡಿದ್ದು `063e064` ಸ್ಥಿರ ಪರಿಷ್ಕರಣೆ 2026-07-28ಕ್ಕೆ ಹೋಲಿಸಿ.
**ಶಾಖೆಯ ಮೂಲ:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**ವ್ಯಾಪ್ತಿ:** ಮಾಡ್ಯೂಲ್‌ಗಳು 00–12ರ ಇಂಗ್ಲಿಷ್ ಮೂಲಗಳು, ಮೂಲ ದಾಖಲೆಗಳು ಮತ್ತು CI. ಇದರೊಳಗಿನ ಯಾವುದೇ ಫೈಲ್
`translations/` ಅಥವಾ `translated_images/` ಸಂಪಾದಿಸಲಾಗಿಲ್ಲ.

> [!NOTE]
> ಈ ವರದಿಯು ಇಲ್ಲಿನ ತೆರೆದ ಅಂತರಗಳ ಹೇಳಿಕೆಗಳನ್ನು ಬದಲಿಸುತ್ತದೆ:
> [2026-07-28ರ ವಲಸೆ ದಾಸ್ತಾನು](mcp-2026-07-28-migration.md) ಈ ಎರಡೂ
> ಭಿನ್ನವಾಗಿರುವ ಕಡೆಗಳಲ್ಲಿ. ಆ ದಾಸ್ತಾನನ್ನು ದಿನಾಂಕಿತ ಆಡಿಟ್ ಇತಿಹಾಸವಾಗಿ ಬದಲಾಯಿಸದೆ ಉಳಿಸಲಾಗಿದೆ.

## ಫಲಿತಾಂಶಗಳನ್ನು ಓದುವ ವಿಧಾನ

**ಕಾಣೆಯಾಗಿದ್ದ ಕ್ಲೈಂಟ್/ಸರ್ವರ್ ಗೇಟ್ ಈಗ ಅನುಷ್ಠಾನಗೊಂಡಿದೆ.** ಯೋಜನೆಯ ಹೊಂದಾಣಿಕೆ
ಡಿಸೆಂಬರ್ 5ರಂದು ನಡೆಸಿದ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಮೂಲ ಗೇಟ್ ಸರ್ವರ್‌ಗಳನ್ನು ಮಾತ್ರ ಪರೀಕ್ಷಿಸುತ್ತಿತ್ತು ಎಂದು ಕಂಡುಬಂತು. ನಂತರದ ಕಾರ್ಯದಲ್ಲಿ
ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 32 ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು ಮತ್ತು ಒಂದು ನಕಾರಾತ್ಮಕ ಕ್ಲೈಂಟ್ ಸೇರಿಸಲಾಗಿದ್ದು,
ಸಾಕ್ಷ್ಯವನ್ನು ಉಳಿಸಲಾಗಿದೆ. 36 ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಸಾಲುಗಳು ಕೆಳಗಿನ ಬೋಧನಾ/ಫಿಕ್ಸ್ಚರ್
ಮಾನದಂಡಗಳ ಪ್ರಕಾರ ಸರಿ; ಇದು ಉತ್ಪಾದನಾ ಸಿದ್ಧತೆಯ ಪ್ರಮಾಣಪತ್ರವಲ್ಲ. ಐದು ಮಾನಕ
ಸರ್ವರ್ ವೈಫಲ್ಯಗಳನ್ನು ಸರಿಪಡಿಸಲಾಗಿದೆ; **29 ಇನ್ನೂ ಸ್ಪಷ್ಟವಾಗಿ
ಪಾಠದ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ ಅನುಷ್ಠಾನಗೊಂಡಿಲ್ಲ**.

- **ಪರೀಕ್ಷಿಸಲಾಗಿದೆ** ಎಂದರೆ, ಕೆಳಗಿನ ಪರಿಸರದಲ್ಲಿ ನಡವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸುವ ಚೆಕ್-ಇನ್ ಪರೀಕ್ಷೆಯಿದ್ದು ಅದು ಪಾಸಾಗಿದೆ ಎಂದರ್ಥ.
  ಪರಿಸರದಲ್ಲಿ.
- **ಬೋಧಿಸಲಾಗಿದೆ** ಎಂದರೆ ಪಾಠವು ನಿಯಮವನ್ನು ವಿವರಿಸುತ್ತದೆ, ಆದರೆ ಕೋರ್ಸ್‌ನ ಯಾವುದೇ ಮಾದರಿಯಲ್ಲಿ ಅದಕ್ಕೆ
  ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಮೇಲ್ಮೈ ಇಲ್ಲ. ಕಾರಣವನ್ನು ತಿಳಿಸಲಾಗಿದೆ.
- **ಪರಿಶೀಲಿಸದ** ಎಂದರೆ, ಕಾರಣದೊಂದಿಗೆ ನಡೆಸದ ಚೆಕ್.
- ಅಂತರ ಮ್ಯಾಟ್ರಿಕ್ಸ್‌ನಲ್ಲಿನ ಸರಿ ಸ್ಥಿತಿ ಎಂದರೆ, ಸಂಕ್ಷಿಪ್ತ ವರದಿಯ ಶಿಫಾರಸಾದ ಕ್ರಮವನ್ನು
  ಕೈಗೊಳ್ಳಲಾಗಿದೆ ಮತ್ತು ಅದರ ಫಿಕ್ಸ್ಚರ್ ಅಥವಾ ಪರೀಕ್ಷೆ ಪಾಸಾಗಿದೆ ಎಂದರ್ಥ. ಇದು ಕೋರ್ಸ್‌ನಲ್ಲಿನ ಪ್ರತಿಯೊಂದು
  ಅನುಷ್ಠಾನವನ್ನೂ ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

## ಪರಿಸರ

| ಉಪಕರಣ | ಬಳಸಿದ ಆವೃತ್ತಿ | ರೆಪೊಸಿಟರಿಯ ಗುರಿ |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ಬಿಲ್ಡ್ ಯಂತ್ರದಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲ; ನಿಖರ ಪ್ಯಾಚ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಿಲ್ಲ) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣಾ ಪರೀಕ್ಷೆ | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ಇಲ್ಲಿ `c37eec8` | ನೋಡಿ [ಅನುಸರಣೆ ಪಿನ್](#open-decisions-and-defaults) |

ಎಲ್ಲ ಸ್ಥಳೀಯ ರನ್‌ಗಳನ್ನು Windows 11ನಲ್ಲಿ ನಡೆಸಲಾಗಿದೆ. ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಆಂತರಿಕ ಮಿರರ್‌ನಿಂದ ಮರುಸ್ಥಾಪಿಸಲಾಗಿದೆ, ಆದ್ದರಿಂದ
ಸಾರ್ವಜನಿಕ npm ಅಥವಾ PyPI ಮರುಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿಲ್ಲ.

ಮೇಲಿನ ಸ್ಥಳೀಯ ಪರಿಸರವು ಇದರಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿದೆ:
[ಗಮನಿಸಿದ GitHub Actions ರನ್‌ಗಳು](#observed-github-actions).
[ದಿನಾಂಕಿತ ದೂರಸ್ಥ ಗಮನಿಕೆಗಳು](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ಅದೇ Python ಕ್ಲೈಂಟ್ ಅನ್ನು ಬಳಸಿದವು; ಯಾವುದೇ ರುಜುವಾತುಗಳು ಅಥವಾ ಉಪಕರಣ ಕರೆಗಳಿಲ್ಲ.

## ವಿಭಾಗ 10ರ ಮರುಉತ್ಪಾದನೆ

| ಆಜ್ಞೆ | ಫಲಿತಾಂಶ |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | localhost ಸೇರಿದಂತೆ 5 ಪರೀಕ್ಷೆಗಳು ಸರಿ/127.0.0.1 Origin ಸ್ವೀಕಾರ ಮತ್ತು ಬಾಹ್ಯ-Origin ನಿರಾಕರಣೆ |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 ಪರೀಕ್ಷೆಗಳು ಸರಿ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 ಪಾಸಾಗಿದೆ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 ಪಾಸಾಗಿದೆ |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 ಪಾಸಾಗಿದೆ |

ದೂರಸ್ಥ ಗಮನಿಕೆಗಳ ಬದಲಾವಣೆಗಳ ನಂತರ ಡಿಸೆಂಬರ್ 5ರಂದು ಈ ಐದು ಆಜ್ಞೆಗಳನ್ನು ಮತ್ತೊಮ್ಮೆ ನಡೆಸಲಾಯಿತು.
loopback-Origin ಬದಲಾವಣೆಯ ನಂತರ, 3.17 ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಎರಡೂ ಅಪ್‌ಸ್ಟ್ರೀಮ್
ಸರ್ವರ್ ರನ್‌ಗಳನ್ನು ಮತ್ತೆ ನಡೆಸಲಾಯಿತು: ಪಾಠದ ಸರ್ವರ್‌ನಲ್ಲಿ 29 ತಿಳಿದಿರುವ, 0 ಅನಿರೀಕ್ಷಿತ ಮತ್ತು 0 ಹಳೆಯ
ಮೂಲ-ಪರಿಶೀಲನೆಗಳಿವೆ; ಉಲ್ಲೇಖ ಫಿಕ್ಸ್ಚರ್ ಎಲ್ಲಾ 37 ಅಗತ್ಯ ಸನ್ನಿವೇಶಗಳನ್ನು
ಮೂಲರೇಖೆಯಿಲ್ಲದೆ ಪಾಸಾಗಿದೆ. ವಿಸ್ತೃತ ವಲಸೆ ಸೂಟ್ ಪ್ರತ್ಯೇಕವಾಗಿ ಪಾಸಾಯಿತು: **25 ಪರೀಕ್ಷೆಗಳು,
21 ಉಪಪರೀಕ್ಷೆಗಳು**; ಅದರ ಐದು ಗಮನಿಕೆ ಪರೀಕ್ಷೆಗಳು loopback ಅಥವಾ ಸ್ಥಿರ ಫ್ರೇಮ್‌ಗಳನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ.

3.18 HTTP ಸಿದ್ಧತಾ ಪ್ರೋಬ್ ಈಗ ಮೊದಲ ಬಾರಿಗೆ ತಣ್ಣನೆಯ ಸ್ಥಿತಿಯಲ್ಲಿ ರನ್ ಮಾಡಿದಾಗ ಕಾಲಮೀರಿಕೆ ಆಗುವುದಿಲ್ಲ. ಸರಿಪಡಿಸುವಿಕೆ
ಇಲ್ಲಿದೆ [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ಯಾವುದೇ ಅಸರ್ಷನ್ ದುರ್ಬಲಗೊಳಿಸಿಲ್ಲ.

### ಮಾದರಿ CI ಮತ್ತು ಭಾಷಾ ಸೂಟ್‌ಗಳು

ಮಾದರಿ ರನ್ನರ್ [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ಆಗಿದೆ; ಇದನ್ನು ಚಾಲನೆ ಮಾಡುವುದು
ಇದರ ಮೂಲಕ [`samples.json`](../../../.github/samples.json)ಇದರ ಸ್ವಂತ ಯೂನಿಟ್ ಪರೀಕ್ಷೆಗಳು ಪಾಸಾಗಿವೆ (55 ಸರಿ,
ದೂರಸ್ಥ ಕ್ಯಾಪ್ಚರ್ ಬದಲಾದಾಗ ಆಫ್‌ಲೈನ್ ವಲಸೆ ಸೂಟ್ ಆಯ್ಕೆಯಾಗುವುದೂ ಸೇರಿ).
ಇವು ಪ್ರತಿ ಸೂಟ್‌ನ ಫಲಿತಾಂಶಗಳು; ಕೋರ್ಸ್‌ನ ಒಟ್ಟಾರೆ ಪಾಸ್ ದರವಲ್ಲ.

| ಪರಿಸರ ವ್ಯವಸ್ಥೆ | ಫಲಿತಾಂಶ | ನಡೆಸಿಲ್ಲ, ಕಾರಣ |
| --- | --- | --- |
| npm (TypeScript) | ಪಾಸ್ | ಯಾವುದೂ ಇಲ್ಲ |
| pip (Python) | ಪಾಸ್ | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ಪರಿಶೀಲಿಸಿಲ್ಲ (AI Toolkit ಹೋಸ್ಟ್ ಅಗತ್ಯವಿದೆ). ಮಾಡ್ಯೂಲ್ 05ರ ಸೂಟ್ ಆಜ್ಞೆ ಪಾಸಾಗಿದೆ (33 ಪಾಸಾಗಿದೆ), ಆದರೆ ಮಿರರ್ ಹಿಂದುಳಿದಿರುವುದರಿಂದ ಅದರ CI ಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿಲ್ಲ `openai==3.61.0`, ಅಪ್‌ಸ್ಟ್ರೀಮ್ Dependabot ಪಿನ್ |
| NuGet (.NET) | ಪಾಸ್ | ಯಾವುದೂ ಇಲ್ಲ |
| Maven (Java) | ಪಾಸ್ | ಯಾವುದೂ ಇಲ್ಲ |
| Cargo (Rust) | ಪಾಸ್ | `03-llm-client` ಮತ್ತು `06-http-streaming` HTTP ಸರ್ವರ್‌ಗೆ C ಕಂಪೈಲರ್ ಅಗತ್ಯವಿದೆ `ring`/`aws-lc-sys`; ಈ ಯಂತ್ರದಲ್ಲಿ ಪರಿಶೀಲಿಸಿಲ್ಲ |
| ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣಾ ಪರೀಕ್ಷೆ | ನಂತರದ ಸ್ಥಳೀಯ ರನ್‌ಗಳು: ಅಗತ್ಯವಿರುವ 32 ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು ಪಾಸಾಗಿವೆ (402 ಪರಿಶೀಲನೆಗಳು); ಅಗತ್ಯವಿರುವ 37 ಫಿಕ್ಸ್ಚರ್-ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳು ಪಾಸಾಗಿವೆ; ಎರಡೂ ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು ನಿರೀಕ್ಷೆಯಂತೆ ವಿಫಲವಾಗಿವೆ; ಮಾನಕ ಸರ್ವರ್‌ನಲ್ಲಿ 29 ತಿಳಿದಿರುವ, 0 ಅನಿರೀಕ್ಷಿತ, 0 ಹಳೆಯ ವೈಫಲ್ಯಗಳಿವೆ | ಹಿಂದಿನ GitHub Actions `def2bac38` ಸರ್ವರ್‌ಗಳನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿತ್ತು ಮತ್ತು 34 ಮಾನಕ ವೈಫಲ್ಯಗಳಿದ್ದವು; ಇದು ನಂತರದ ಕಾರ್ಯಕ್ಕೆ ಸಾಕ್ಷ್ಯ ನೀಡುವುದಿಲ್ಲ |

ಸರಳ `pytest` ನಲ್ಲಿ `05-AdvancedTopics` ಲ್ಯಾಬ್ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಸಂಗ್ರಹಿಸಲು ಬಳಸಲಾಗುತ್ತಿತ್ತು
ಪುನರಾವರ್ತಿತವಾಗಿ, ಅಲ್ಲಿ `client.py` ಮತ್ತು `server.py` ಹೆಸರುಗಳು ಒಂದಕ್ಕೊಂದು ಡಿಕ್ಕಿಯಾಗುತ್ತವೆ.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ಈಗ ಅದನ್ನು ಮಿತಿಗೊಳಿಸುತ್ತದೆ
ಮಾಡ್ಯೂಲ್ ಸೂಟ್‌ಗೆ, CI ಆಜ್ಞೆಗೆ ಹೊಂದುವಂತೆ. ಲ್ಯಾಬ್‌ಗಳಿಗೆ ತಮ್ಮದೇ ಆದ
`unittest` ಆಜ್ಞೆಗಳಿವೆ.

### ಗಮನಿಸಿದ GitHub Actions

ಈ [ಅನುಸರಣೆ ರನ್](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿತು **2026-12-05ರಂದು 01:58:02 UTCಕ್ಕೆ** ಇದಕ್ಕಾಗಿ
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. ಅದರ ಲಾಗ್‌ಗಳು ಹೀಗೆ ತೋರಿಸುತ್ತವೆ:

- ಮಾನಕ ಸರ್ವರ್: ಮೂಲರೇಖೆಯಲ್ಲಿ 34 ತಿಳಿದಿರುವ ವೈಫಲ್ಯಗಳು, 0 ಅನಿರೀಕ್ಷಿತ, 0 ಹಳೆಯವು.
- ಫಿಕ್ಸ್ಚರ್ ಸರ್ವರ್: ಅಗತ್ಯವಿರುವ ಯಾವುದೇ ಪರಿಶೀಲನೆ ವಿಫಲವಾಗಿಲ್ಲ.
- ನಕಾರಾತ್ಮಕ ಫಿಕ್ಸ್ಚರ್: ನಿರೀಕ್ಷಿಸಿದ ನಿಖರ ಮೂರು ಆವೃತ್ತಿ ಪರಿಶೀಲನೆಗಳಲ್ಲಷ್ಟೇ ನಿರ್ಗಮನ ಕೋಡ್ 1.

ಅದೇ ಪರಿಷ್ಕರಣೆಯ [ಮಾದರಿ CI ರನ್](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿತು **2026-12-05ರಂದು 02:08:12 UTCಕ್ಕೆ**:
ಎಲ್ಲಾ **58 ಕಾರ್ಯಗಳು** ಯಶಸ್ವಿಯಾದವು (ಆಯ್ಕೆ ಜೊತೆಗೆ 57 ಮಾದರಿ ಕಾರ್ಯಗಳು). ಇದರಲ್ಲಿ
TypeScript ದೃಢೀಕರಣ ಪರೀಕ್ಷೆಗಳು, wire ಡ್ರೈವರ್‌ಗಳು, Python/.NET ಒಪ್ಪಂದಗಳು ಮತ್ತು Java/Rust ಸೂಟ್‌ಗಳು ಸೇರಿವೆ.
ವರ್ಕ್‌ಫ್ಲೋ ಇದರಲ್ಲಿ ನಡೆಯಿತು `ubuntu-24.04`; ಹೊಸ ಆಫ್‌ಲೈನ್ ದೂರಸ್ಥ-ಗಮನಿಕೆ ಪರೀಕ್ಷೆಗಳೂ ಸೇರಿದಂತೆ ಐದು ಪಾಠ 3.20 ಭಾಷಾ ಕಾರ್ಯಗಳು,
ಪಾಸಾದವು. ಇವು ವರ್ಕ್‌ಫ್ಲೋ-ಕಾರ್ಯದ
ಫಲಿತಾಂಶಗಳು; ಕೋರ್ಸ್‌ನ ಒಟ್ಟು ಪರೀಕ್ಷಾ-ಪ್ರಕರಣಗಳ ಪಾಸ್ ದರವಲ್ಲ.

ಈ ರನ್‌ಗಳು ಇಲ್ಲಿನ ಹಿಂದಿನ ಸಾಕ್ಷ್ಯವನ್ನು ಬದಲಿಸುತ್ತವೆ `da9ffd081`, ವರದಿಯ
ಹಿಂದಿನ ಬಾಕಿಯಿದ್ದ Linux ಪರಿಶೀಲನೆ ಕುರಿತ ಎಚ್ಚರಿಕೆಯನ್ನೂ ಒಳಗೊಂಡಂತೆ. ಇವು ಹೇಳಿದ ಪರಿಷ್ಕರಣೆಗೆ ಮಾತ್ರ ಸಾಕ್ಷ್ಯ ನೀಡುತ್ತವೆ;
ಸರದಿಯಲ್ಲಿರುವ ಕೆಲಸವಾಗಲಿ ಅಥವಾ ಹಿಂದಿನ ಪರಿಷ್ಕರಣೆಯ ಯಶಸ್ವಿ ಫಲಿತಾಂಶವಾಗಲಿ ಹೊಸ ಕಮಿಟ್ ಅನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

### ಅನುಸರಣಾ ಪರಿಶೀಲನೆಯ ಮುಂದುವರಿಕೆ, ಡಿಸೆಂಬರ್ 5

ಹೊಸ [ಕ್ಲೈಂಟ್ ಗೇಟ್](../.github/conformance/README.md#sdk-client-and-negative-client)
ಯಾವುದೇ ವೈಫಲ್ಯ ಮೂಲರೇಖೆಯಿಲ್ಲ. ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 32 ಸನ್ನಿವೇಶಗಳು ಪಾಸಾಗಿವೆ; ಇದರಲ್ಲಿ
issuer-ನಕಾರಾತ್ಮಕ ಪ್ರಕರಣಗಳು, scope ಹೆಚ್ಚುವರಿ ದೃಢೀಕರಣ, ಮೆಟಾಡೇಟಾ, ಹೆಡರ್ ಪ್ರತಿಬಿಂಬಿಸುವಿಕೆ ಮತ್ತು MRTR ಸೇರಿವೆ.
ಹೆಚ್ಚುವರಿ ಏಳು ಮಾಹಿತಿ-ಮಾತ್ರದ ಸನ್ನಿವೇಶಗಳನ್ನು ಈ ಡ್ರೈವರ್ ಸ್ಪಷ್ಟವಾಗಿ ಬೆಂಬಲಿಸುವುದಿಲ್ಲ; ಅವುಗಳ
ಅಪ್‌ಸ್ಟ್ರೀಮ್ ವೈಫಲ್ಯಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಉಳಿಸಲಾಗಿದೆ.

ಮೆಟಾಡೇಟಾ ಇಲ್ಲದ ಕ್ಲೈಂಟ್ ವಿಫಲವಾಗುವುದು ಇದೊಂದರಲ್ಲಷ್ಟೇ
`request-metadata:sep-2575-client-populates-meta`. ಏಳು ರನ್ನರ್ ಪರೀಕ್ಷೆಗಳು
ಕಾಣೆಯಾದ ಫಲಿತಾಂಶಗಳು, ಅನಿರೀಕ್ಷಿತ ಪಾಸ್‌ಗಳು ಮತ್ತು ತಪ್ಪು ವೈಫಲ್ಯಗಳನ್ನು ಒಳಗೊಂಡಿವೆ. ಎರಡು ನೈಜ ಗೇಟ್‌ವೇ ಪರೀಕ್ಷೆಗಳು
ಸರಿಪಡಿಸಿದ subscription stream ಮತ್ತು ಗುರುತು ಮೆಟಾಡೇಟಾವನ್ನು ಒಳಗೊಂಡಿವೆ. ಎಲ್ಲಾ ಐದು §10
ಆಜ್ಞೆಗಳ ದಾಖಲಿತ ಪಾಸ್ ಎಣಿಕೆಗಳು ಬದಲಾವಣೆಗಳ ನಂತರವೂ ಉಳಿದಿವೆ.

ಬಫರ್ ಮಾಡಿದ listen ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸರಿಪಡಿಸಿದ ಬಳಿಕ, ಪ್ರತಿರೂಪದ ಆವೃತ್ತಿ ಮೆಟಾಡೇಟಾ ಸೇರಿಸಿದ ಬಳಿಕ ಮತ್ತು
3.17 HTTP ಭಾಷಾ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ loopback-ಮಾತ್ರ Originsಗೆ ಅವಕಾಶ ನೀಡಿದ ಬಳಿಕ, ಮಾನಕ ಮೂಲರೇಖೆ 34ರಿಂದ 29ವರೆಗೆ ಇಳಿದಿದೆ.
3.17 HTTP ಭಾಷಾ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ.
ಉಳಿದಿರುವ ಪ್ರತಿಯೊಂದು ನಮೂದಿಗೂ ಹೀಗೆ ಲೇಬಲ್ ಮಾಡಲಾಗಿದೆ `not implemented in lesson scope`;
ಎರಡು-ಉಪಕರಣಗಳ ಬಾಸ್ಕೆಟ್ ಮಾದರಿಯಲ್ಲಿ ಆ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಫಿಕ್ಸ್ಚರ್ ಸಾಮರ್ಥ್ಯಗಳು ಲಭ್ಯವಿಲ್ಲ.
ಪ್ರತ್ಯೇಕವಾಗಿ, ಸಂಪೂರ್ಣ ಉಲ್ಲೇಖ ಫಿಕ್ಸ್ಚರ್ ಎಲ್ಲಾ 37 ಅಗತ್ಯ ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳನ್ನು
ಮೂಲರೇಖೆಯಿಲ್ಲದೆ ಪಾಸಾಗಿದೆ. ಆ ಫಿಕ್ಸ್ಚರ್ ಫಲಿತಾಂಶವು ಪಾಠದ ಮಾದರಿಯನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

ಪಿನ್ ಮಾಡಿದ `json-schema-ref-no-deref` ಕ್ಲೈಂಟ್ ಮಾಕ್‌ಗೆ ಸ್ಪಷ್ಟವಾಗಿ
ಆಯ್ಕೆಮಾಡಿದ ಹಳೆಯ lifecycle ಅಗತ್ಯವಿದೆ. ಅದರ ಪಾಸ್ ಸುರಕ್ಷಿತ `$ref` ನಿರ್ವಹಣೆಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ; ಜುಲೈ wire
ಬೆಂಬಲವನ್ನಲ್ಲ. ಆ ವಿನಾಯಿತಿಯನ್ನು ಡ್ರೈವರ್ ತನ್ನ ಇತರ wire ಸಾಕ್ಷ್ಯಗಳ ಜೊತೆಗೆ ದಾಖಲಿಸುತ್ತದೆ.

## ನವೀಕರಿಸಿದ ಅಂತರ ಮ್ಯಾಟ್ರಿಕ್ಸ್

ಪ್ರತಿಯೊಂದು ಸಾಲಿನಲ್ಲೂ ಆ ಪ್ರದೇಶಕ್ಕೆ ಸಂಕ್ಷಿಪ್ತ ವರದಿಯಲ್ಲಿದ್ದ ಪದಪ್ರಯೋಗವನ್ನೇ ಉಳಿಸಲಾಗಿದೆ. ವರದಿಯ ಸಾಲು ಸಂಖ್ಯೆಗಳು
ಪರಿಶೀಲಿಸಿದ ಕಮಿಟ್ ಅನ್ನು ಸೂಚಿಸುತ್ತವೆ.

| ನಿರ್ದಿಷ್ಟತಾ ಪ್ರದೇಶ | ಹಿಂದೆ | ಈಗ | ಸಾಕ್ಷ್ಯ | ಉಳಿದಿರುವುದು ಅಥವಾ ತಡೆಕಾರಕ |
| --- | --- | --- | --- | --- |
| ಆಧುನಿಕ ವಿನಂತಿ ಹೊದಿಕೆ ಮತ್ತು ಆವೃತ್ತಿ ದೋಷಗಳು | ಸರಿ | ಸರಿ | ಇದರಲ್ಲಿನ ಟಿಪ್ಪಣಿ ಸಹಿತ ಹೊದಿಕೆ [ಮೊದಲ ಸರ್ವರ್](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ಪರಿಶೀಲನೆಗಳು `-32022` ಜೊತೆಗೆ `supported`/`requested` | ಯಾವುದೂ ಇಲ್ಲ |
| ಕ್ಲೈಂಟ್ ಮೊದಲು ಕಂಡುಹಿಡಿಯಬೇಕೇ? | ತಪ್ಪು | ಸರಿ | [ಇನ್ಸ್‌ಪೆಕ್ಟರ್](../03-GettingStarted/13-mcp-inspector/README.md) ಈಗ "ಈ ಕ್ಲೈಂಟ್ ಮೊದಲು ಕಂಡುಹಿಡಿಯುತ್ತದೆ" ಎಂದು ಹೇಳುತ್ತದೆ ಮತ್ತು ಎರಡು ಮಾನ್ಯ ಮೊದಲ ವಿನಂತಿಗಳನ್ನು ತೋರಿಸುತ್ತದೆ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ಕಳುಹಿಸುತ್ತದೆ `tools/list` ಐದು ಭಾಷೆಗಳಲ್ಲಿ ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯಾಗಿ | ಯಾವುದೂ ಇಲ್ಲ |
| ಗುರುತು ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ದೃಢೀಕರಣ | ಅಸಂಗತ | ಸರಿ | [Security](../02-Security/README.md) ಮತ್ತು [Core Concepts](../01-CoreConcepts/README.md) ಒಪ್ಪುತ್ತವೆ: ಗುರುತು ಒಂದು SHOULD ಆಗಿದ್ದು, ಮಾದರಿಯ ಸಂಪ್ರದಾಯವಾಗಿದೆ. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ಯಾವುದೂ ಇಲ್ಲ |
| Stdio ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಪರ್ಯಾಯ ವಿಧಾನ | ಅಪೂರ್ಣ | ಸರಿ | ಸ್ಥಿರ ಪೀರ್‌ಗಳು [ಪಾಠ 3.20ರಲ್ಲಿ](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 ಪರೀಕ್ಷೆಗಳು; ದೂರಸ್ಥ-ಗಮನಿಕೆ ಸುರಕ್ಷತಾ ಕ್ರಮಗಳೂ ಸೇರಿ) ಜೊತೆಗೆ TypeScript, C#, Rust ಮತ್ತು Java ಪೋರ್ಟ್‌ಗಳು. ಅನುಮತಿ ದೋಷಗಳನ್ನು ಪರ್ಯಾಯ ವಿಧಾನದಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಇರಿಸಲಾಗಿದೆ | ದೂರಸ್ಥ ಗಮನಿಕೆಗಳು ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಜುಲೈ ಬೆಂಬಲವನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ |
| ಸೆಷನ್‌ಗಳಿಲ್ಲ; ಸರ್ವರ್ ನೀಡಿದ ಹ್ಯಾಂಡಲ್‌ಗಳು | ಸರಿ | ಸರಿ | ಇದರಲ್ಲಿನ "Claim ticket" ಪದಪ್ರಯೋಗ [3.17](../03-GettingStarted/17-stateless-core/README.md); ಕರೆ ಮಾಡಿದ Aಯ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಕರೆ ಮಾಡಿದ Bಗೆ ನಿರಾಕರಿಸಲಾಗಿದೆ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ಯಾವುದೂ ಇಲ್ಲ |
| ಅಗತ್ಯ HTTP ಹೆಡರ್‌ಗಳು ಮತ್ತು ಹಳೆಯ GET | ಸರಿ | ಸರಿ | ಇದರಲ್ಲಿ ಮರುಬಳಕೆಯಾದ ನಕಾರಾತ್ಮಕ ಹೆಡರ್ ಪ್ರಕರಣಗಳು [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), ಇದೂ ಸೇರಿ `test_tools_list_without_mcp_name_passes` | ಯಾವುದೂ ಇಲ್ಲ |
| ಕಸ್ಟಮ್ ಪ್ಯಾರಾಮೀಟರ್ ಪ್ರತಿಬಿಂಬಿಸುವಿಕೆ ಮತ್ತು ಗೇಟ್‌ವೇ ನೀತಿ | ಅಪೂರ್ಣ | ಸರಿ | [ಗೇಟ್‌ವೇ ಲ್ಯಾಬ್](../05-AdvancedTopics/mcp-gateway-policy/README.md): ರಹಸ್ಯವಲ್ಲದ ಟಿಪ್ಪಣಿ ಸಹಿತ `region`, ಮಾನ್ಯ/ಅಮಾನ್ಯ ಟಿಪ್ಪಣಿಗಳು, ಬಾಡಿ ಹೊಂದಿಕೆಯಾಗದಿರುವುದು; Python (44 ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ಐಚ್ಛಿಕ APIM ನೀತಿಯನ್ನು ನೈಜ ಗೇಟ್‌ವೇಯಲ್ಲಿ ಅನ್ವಯಿಸಿಲ್ಲ (ಪರಿಶೀಲಿಸಿಲ್ಲ; ಪಾವತಿಸಿದ ಸಂಪನ್ಮೂಲಗಳಿಲ್ಲ) |
| SSE ಪ್ರತಿಕ್ರಿಯೆ ಕಳೆದುಹೋಗುವುದು, ಮರುಪ್ರಯತ್ನಗಳು | ಅಪೂರ್ಣ | ಸರಿ | ಗೇಟ್‌ವೇಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆ ಕಳೆದುಹೋಗುವ ಪರೀಕ್ಷೆಗಳು (ಹೊಸ ವಿನಂತಿ IDಯು ಬರವಣಿಗೆಯನ್ನು ಪುನರಾವರ್ತಿಸುವುದಿಲ್ಲ); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ನೈಜ-ಸಮಯದ ಟ್ರೇಸ್‌ಗಳು](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ನೈಜ-ಸಮಯದ ಟ್ರೇಸ್‌ಗಳು ಇನ್-ಮೆಮೊರಿ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ |
| Subscriptions ಮತ್ತು ವಿನಂತಿ ಅಧಿಸೂಚನೆಗಳು | ಅಪೂರ್ಣ | ಸರಿ | [ಪಾಠ 3.19](../03-GettingStarted/19-subscriptions/README.md): ದೃಢೀಕರಣ, ಫಿಲ್ಟರ್, subscription ID, ಸಂಪರ್ಕ ಕಡಿದು ಮತ್ತೆ ಆಲಿಸುವುದು, `test_graceful_close_then_relisten_and_refetch`; [wire ರೆಕಾರ್ಡರ್](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python ಮಾತ್ರ |
| ಕ್ಯಾಶ್ ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ಸ್ಥಿರ ಪರಿಕರ ಕ್ರಮ | ಸರಿ | ಸರಿ | 3.17 ಪರಿಶೀಲನೆಗಳು; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ಯಾವುದೂ ಇಲ್ಲ |
| ಖಾಸಗಿ ಕ್ಯಾಶ್, ಪುಟೀಕರಣ, prompt-cache ವೆಚ್ಚದ ಅರ್ಥಶಾಸ್ತ್ರ | ಅಪೂರ್ಣ | ಸರಿ | [ಕ್ಯಾಶಿಂಗ್ ಲ್ಯಾಬ್](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: ತಣ್ಣನೆಯ/ಬೆಚ್ಚಗಿನ/ಅವಧಿ ಮುಗಿದ ಎಣಿಕೆಗಳು, ವಿಭಿನ್ನ ಕರ್ಸರ್‌ಗಳು, ಕರೆದವರ ಬದಲಾವಣೆ, ಒಂದು `listChanged` ಅಮಾನ್ಯಗೊಳಿಸುವಿಕೆ, MRTR ಅನ್ನು ಎಂದಿಗೂ ಕ್ಯಾಶ್ ಮಾಡುವುದಿಲ್ಲ; prompt-prefix ಸ್ಥಿರತೆಯನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಅಳೆಯಲಾಗಿದೆ); [TypeScript ಪೋರ್ಟ್](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | prompt-prefix ಸ್ಥಿರತೆಯನ್ನು ಬೈಟ್‌ಗಳಲ್ಲಿ ಅಳೆಯಲಾಗುತ್ತದೆ; ಪೂರೈಕೆದಾರರ ಕ್ಯಾಶ್ ಹಿಟ್‌ಗಳಲ್ಲಿ ಅಲ್ಲ |
| ಸಂಪನ್ಮೂಲ ಮತ್ತು ಕಾಯ್ದಿರಿಸಿದ ದೋಷಗಳು | ಸರಿ | ಸರಿ | ದೋಷಗಳ ತ್ವರಿತ ಉಲ್ಲೇಖ [2026-07-28 ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ](../01-CoreConcepts/mcp-2026-07-28.md) ಒಳಗೊಂಡಿದೆ `-32021`, ಹಳೆಯ-ಸರ್ವರ್ `-32002` ಮತ್ತು ಕಾಯ್ದಿರಿಸಿದ ವ್ಯಾಪ್ತಿ | ಯಾವುದೂ ಇಲ್ಲ |
| ತೆಗೆದುಹಾಕಲಾದ ವಿಧಾನಗಳು ಮತ್ತು ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ Logging | ಸರಿ | ಸರಿ | ಉಲ್ಲೇಖ ಕಾರ್ಡ್‌ನಲ್ಲಿನ ಲಾಗ್-ಮಟ್ಟದ ಟಿಪ್ಪಣಿ; `ping` ಮತ್ತು `logging/setLevel` ಹಿಂತಿರುಗುವಿಕೆ `404` ಜೊತೆಗೆ `-32601` ಒಳಗೆ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ಯಾವುದೂ ಇಲ್ಲ |
| MCP ಹಾಪ್‌ನಲ್ಲಿನ ಟ್ರೇಸ್ ಪ್ರಸರಣ | ಮೇಲ್ನೋಟದ | ಸರಿ | W3C `traceparent`/`tracestate`/`baggage` ಗೇಟ್‌ವೇ ಪರೀಕ್ಷೆಗಳಲ್ಲಿನ ಸಮರ್ಥನೆಗಳು; ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳಾದ್ಯಂತ ಸಂಬಂಧಿತ ಟ್ರೇಸ್‌ಗಳು [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ಯಾವುದೇ ಎಕ್ಸ್‌ಪೋರ್ಟರ್ ಬ್ಯಾಕೆಂಡ್ ಚಾಲನೆಯಲ್ಲಿಲ್ಲ |
| MRTR ಮತ್ತು `resultType` | ಸರಿ | ಸರಿ | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) ತಿಳಿಯದ ಮೌಲ್ಯವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ ಮತ್ತು “ಗೈರು ಎಂದರೆ ಸಂಪೂರ್ಣ” ಎಂಬುದನ್ನು ಹಿಂದಿನ ಪೀರ್‌ಗಳಿಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| URL-ಮೋಡ್ ಎಲಿಸಿಟೇಶನ್ | ಮೇಲ್ನೋಟದ | ಸರಿ | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ನಿಖರ ಗಮ್ಯಸ್ಥಾನ, ಸಮ್ಮತಿ, ಪೂರ್ವಪಡೆಯುವಿಕೆ ಇಲ್ಲ, ಫ್ರೇಮ್‌ಗಳಲ್ಲಿ ರಹಸ್ಯವಿಲ್ಲ, ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಮರುಪ್ರಯತ್ನ, ಇಲ್ಲ `elicitation/complete`; Java ಸಮಾನತೆ [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ಯಾವುದೇ ಬ್ರೌಸರ್ ಆರಂಭಿಸಲಾಗುವುದಿಲ್ಲ; ಗಮ್ಯಸ್ಥಾನವು ಲೂಪ್‌ಬ್ಯಾಕ್ ಫಿಕ್ಚರ್ ಆಗಿದೆ |
| ರೂಟ್‌ಗಳು/ಹೊಂದಾಣಿಕೆ ಪರಿಕಲ್ಪನೆಗಳಾಗಿ ಸ್ಯಾಂಪ್ಲಿಂಗ್ | ಸರಿ | ಸರಿ | [3.14](../03-GettingStarted/14-sampling/README.md) ತನ್ನ URL ಮತ್ತು ಮರುನಿರ್ದೇಶನವನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) ಸ್ಪಷ್ಟ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡುತ್ತದೆ; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “ಮಾದರಿಯನ್ನು ನೇರವಾಗಿ ಕರೆಮಾಡಿ” ಆಗಿದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| ಸಾಮಾನ್ಯ ಎಕ್ಸ್‌ಟೆನ್ಶನ್ ಮಾತುಕತೆ | ಮೇಲ್ನೋಟದ | ಸರಿ | ನಲ್ಲಿ ಎಕ್ಸ್‌ಟೆನ್ಶನ್‌ನೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ಒಂದೇ ವಿನಂತಿ [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ಮತ್ತು [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA ಬೆಂಬಲವಿಲ್ಲದ ಪರ್ಯಾಯ ಕ್ರಮ | ಯಾವುದೂ ಇಲ್ಲ |
| ಎಕ್ಸ್‌ಟೆನ್ಶನ್ ಬಿಡುಗಡೆ ನೀತಿ | ಹಳೆಯದು | ಸರಿ | ಪ್ರಾಯೋಗಿಕ, ಬೀಟಾ ಮತ್ತು ಸ್ಥಿರ; ಹಾಗೆಯೇ ಪ್ಯಾಕೇಜ್, ವೈರ್ ಮತ್ತು ಹೋಸ್ಟ್ ಬೆಂಬಲ, ಇವು [2026-07-28 ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಯಾವುದೂ ಇಲ್ಲ |
| ಅಸಿಂಕ್ ಕಾರ್ಯಗಳು | ಮೇಲ್ನೋಟದ | ಸರಿ | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md): ಆಯ್ಕೆಯಾಗಿ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆ, ತಕ್ಷಣದ ಕಾರ್ಯ ಮತ್ತು ಟಾಸ್ಕ್, ಮರುಪ್ರಾರಂಭ, ಜಿಟ್ಟರ್‌ನೊಂದಿಗೆ ಪೋಲಿಂಗ್, `tasks/update`, ಅಂತಿಮ ಫಲಿತಾಂಶ, ರದ್ದುಗೊಳಿಸುವ ಉದ್ದೇಶ, ತಪ್ಪಾದ ಕರೆಗಾರ; Python (21 ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks ಸ್ಪೆಕ್ ಅನ್ನು ಇಲ್ಲಿ ಪಿನ್ ಮಾಡಲಾಗಿದೆ `ext-tasks@cc9aaac`; TypeScript ಅಥವಾ Rust Tasks ಪ್ರಯೋಗಾಲಯ ಇಲ್ಲ |
| MCP Apps | ಸರಿ | ಸರಿ | ನಲ್ಲಿ UI ಇಲ್ಲದ ಹೋಸ್ಟ್‌ನ ಹೋಲಿಕೆ [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ಯಾವುದೂ ಇಲ್ಲ |
| ಎಂಟರ್‌ಪ್ರೈಸ್ ನಿರ್ವಹಿತ ದೃಢೀಕರಣ ಮತ್ತು M2M ಎಕ್ಸ್‌ಟೆನ್ಶನ್ | ಕಾಣೆಯಾಗಿದೆ | ಸರಿ | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೆಯ ವಿಷಯ](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ಏಳು HTTP ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳು, Python (33 ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು TypeScript (13); ಮೂರು ವಿಭಿನ್ನ ಪ್ರೇಕ್ಷಕರು, ತಪ್ಪಾದ ಪ್ರೇಕ್ಷಕರನ್ನು ತಿರಸ್ಕರಿಸುವಿಕೆ ಮತ್ತು ಬೆಂಬಲವಿಲ್ಲದ ಪರ್ಯಾಯ ಕ್ರಮ | ಸ್ಥಳೀಯ ಇಶ್ಯೂಯರ್‌ಗಳು ಮಾತ್ರ: ನೈಜ Entra ಮತ್ತು Okta, SAML ಅಸರ್ಷನ್‌ಗಳು ಮತ್ತು ಫಿಕ್ಚರ್‌ನ `server/discover` ಪರಿಶೀಲಿಸದವು |
| Skills, Server Cards, Events | ಕಾಣೆಯಾಗಿದೆ | ಸರಿ | [ಹೋಲಿಕೆ ಪುಟ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) ಹಂತ ಮತ್ತು ದಿನಾಂಕದೊಂದಿಗೆ; ಇದರಲ್ಲಿನ ಒಂದು ಮಿತಿಗೊಳಿಸಿದ ಆಯ್ಕೆಯ ವಿಷಯ [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 ಪರೀಕ್ಷೆಗಳು); ಕಾರ್ಡ್ ಮತ್ತು ಸ್ಕಿಲ್ ಪರಿಶೀಲನೆಗಳು [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills ಅನ್ನು ಹೋಸ್ಟ್-ಸೈಡ್‌ನಲ್ಲಿ ಮಾತ್ರ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ |
| OAuth, ಸಂಪನ್ಮೂಲ ಮೆಟಾಡೇಟಾ, CIMD/DCR | ಸರಿ | ಸರಿ | ನೋಂದಣಿ ಕ್ರಮವನ್ನು ಇಲ್ಲಿ ತಿಳಿಸಲಾಗಿದೆ [ಭದ್ರತೆ](../02-Security/README.md); DCR ಪರ್ಯಾಯ ಪರೀಕ್ಷೆಯನ್ನು ಉಳಿಸಲಾಗಿದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| RFC 9207 ಮಿಕ್ಸ್-ಅಪ್ ಪರಿಶೀಲನೆಗಳು | ಸರಿ | ಸರಿ | ಪಾಠವು ಈ `flow.test.ts` ಪ್ರಕರಣಕ್ಕೆ ಲಿಂಕ್ ಮಾಡಿ ಮೂರು ಇಶ್ಯೂಯರ್‌ಗಳನ್ನು ಹೆಸರಿಸುತ್ತದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| ಸ್ಕೋಪ್‌ಗಳು ಮತ್ತು ಹಂತ-ಏರಿಕೆ | ಮೇಲ್ನೋಟದ | ಸರಿ | ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟ, ಮಿತಿಗೊಳಿಸಿದ ಮರುಪ್ರಯತ್ನಗಳು, ನಿರಾಕರಣೆಯಾದಾಗ ಈಗಿರುವ ಪ್ರವೇಶ ಉಳಿಯುತ್ತದೆ: ಗೇಟ್‌ವೇ ಹಂತ-ಏರಿಕೆ ಪರೀಕ್ಷೆಗಳು | PKCE ಬ್ರೌಸರ್ ಹರಿವು ಇಲ್ಲ (ಪರಿಶೀಲಿಸದ) |
| ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು ಮತ್ತು ಪಾತ್-ಆಧಾರಿತ ಇಶ್ಯೂಯರ್ ಪತ್ತೆ | ಮೇಲ್ನೋಟದ | ಸರಿ | ಎಂಟರ್‌ಪ್ರೈಸ್ ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಪಾತ್‌ಯುಕ್ತ ಇಶ್ಯೂಯರ್ ಪತ್ತೆ ಕ್ರಮ ಮತ್ತು ನಿರಾಕರಿಸಲಾದ ರಿಫ್ರೆಶ್ ಟೋಕನ್; ಇವೆರಡೂ ಪ್ರವೇಶವನ್ನು ವಿಸ್ತರಿಸುವುದಿಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ |
| ಟೋಕನ್ ಪಾಸ್‌ಥ್ರೂ, ಡೆಪ್ಯೂಟಿ, SSRF, ಹ್ಯಾಂಡಲ್ ಕಳವು | ಸರಿ | ಸರಿ | ನಲ್ಲಿ ಆಧುನಿಕ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿಗಾಗಿ “ಸ್ಥಿತಿ-ಹ್ಯಾಂಡಲ್ ಹೈಜಾಕಿಂಗ್” [ಭದ್ರತೆ](../02-Security/README.md) | ಯಾವುದೂ ಇಲ್ಲ |
| ಟೂಲ್ ವಿಷಪೂರಣ, ಸೇರಿಸಲಾದ ಟೂಲ್ ಔಟ್‌ಪುಟ್, ಪೂರೈಕೆ ಸರಪಳಿ | ಮೇಲ್ನೋಟದ | ಸರಿ | ಇಲ್ಲಿನ ಆಫ್‌ಲೈನ್ ಗೇಟ್ [ಪತ್ತೆಮಾಡುವುದು-ವಿಶ್ವಾಸಿಸುವುದಕ್ಕಿಂತ](../06-CommunityContributions/discover-vs-trust/README.md): ಬದಲಾದ ವಿವರಣೆಗೆ ಹೊಸ ಅನುಮೋದನೆ ಅಗತ್ಯ, ಔಟ್‌ಪುಟ್ ಡೇಟವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ; ಟೂಲ್-ವಿನ್ಯಾಸ ಪರಿಶೀಲನೆಗಳು | ಯಾವುದೂ ಇಲ್ಲ |
| ರೆಜಿಸ್ಟ್ರಿ/ಪತ್ತೆಮಾಡುವಿಕೆ/ಪ್ರಕಟಣೆ | ಮೇಲ್ನೋಟದ | ಸರಿ | ಸ್ಥಳೀಯ `server.json` ಪಿನ್ ಮಾಡಿದ ಸ್ಕೀಮಾಗೆ ವಿರುದ್ಧವಾಗಿ ಮೌಲ್ಯೀಕರಿಸಲಾಗಿದೆ; ಪ್ಯಾಕೇಜ್ ಗುರುತು ಮತ್ತು ನೇಮ್‌ಸ್ಪೇಸ್ ಹೊಂದಾಣಿಕೆ ಮಾಡಲಾಗಿದೆ; ಸಾರ್ವಜನಿಕ ಸಲ್ಲಿಕೆ ಇಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ |
| Inspector, ಒಪ್ಪಂದಗಳು ಮತ್ತು ರಿಗ್ರೆಶನ್ | ಮೇಲ್ನೋಟದ | ಸರಿ | [`conformance.yml`](../../../.github/workflows/conformance.yml) ಈಗ 32 ಕಡ್ಡಾಯ SDK ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು ಮತ್ತು 37 ಕಡ್ಡಾಯ ಫಿಕ್ಚರ್-ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳು, ಉಳಿಸಿದ ವೈರ್ ದಾಖಲೆಗಳು ಮತ್ತು ಎರಡೂ ಪಾತ್ರಗಳಿಗಾಗಿ ನಿಖರ-ವೈಫಲ್ಯದ ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳನ್ನು ಒಳಗೊಂಡಿದೆ; [ಅನುಸರಣಾ ಫಲಿತಾಂಶಗಳು](#conformance-follow-up-december-5) | ಅಧಿಕೃತ ಸರ್ವರ್‌ನಲ್ಲಿ 29 ಪರಿಶೀಲನೆಗಳು ಲೇಬಲ್ ಮಾಡಲ್ಪಟ್ಟಿವೆ `not implemented in lesson scope`; ಫಿಕ್ಚರ್‌ನ ದೋಷರಹಿತ ಫಲಿತಾಂಶವು ಅದನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ. ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಕ್ಲೈಂಟ್‌ನ ಒಂದು ಮಾಕ್ ಸ್ಪಷ್ಟವಾಗಿ ಹಳೆಯದು; ಈ ಡ್ರೈವರ್ ಏಳು ಮಾಹಿತಿ-ಮಾತ್ರ ಸನ್ನಿವೇಶಗಳನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ. Inspector 2.17.0 ಇನ್ನೂ ಪರಿಶೀಲಿಸದ ಸ್ಥಿತಿಯಲ್ಲಿದೆ |
| ಸ್ಕೇಲ್-ಔಟ್, ಸರ್ವರ್‌ಲೆಸ್ ಮತ್ತು ವೆಚ್ಚ/ವಿಳಂಬ | ಮೇಲ್ನೋಟದ | ಸರಿ | [ಎರಡು-ಪ್ರತಿಕೃತಿ ಪ್ರಯೋಗಾಲಯ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಗಳು, ಹಂಚಿದ ಸಂಗ್ರಹಣೆ, ಮರುಬಳಕೆಯಾದ ಪ್ರತಿಕೃತಿ, ವಿಳಂಬ ಮತ್ತು ಸಂಬಂಧಿತ ಟ್ರೇಸ್‌ಗಳು (7 ಪರೀಕ್ಷೆಗಳು) | ACA ನಿಯೋಜನೆ ಐಚ್ಛಿಕ ಆಯ್ಕೆಯ ವಿಷಯ; ಇದನ್ನು ನಡೆಸಲಾಗಿಲ್ಲ (ಪರಿಶೀಲಿಸದ; ಪಾವತಿಸಿದ) |
| ಟೂಲ್ ವಿನ್ಯಾಸ ಮತ್ತು ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು | ಮೇಲ್ನೋಟದ | ಸರಿ | [ಟೂಲ್ ವಿನ್ಯಾಸ](../08-BestPractices/tool-design/README.md) (37 ಪರೀಕ್ಷೆಗಳು): ಅರೇ ಮತ್ತು ಸ್ಕೇಲರ್ ಔಟ್‌ಪುಟ್‌ಗಳು, ಸ್ಕೀಮಾ ವೈಫಲ್ಯ, ಮಿತಿಗೊಳಿಸಿದ ಸಂಯೋಜನೆ, ಸ್ಥಳೀಯ-ಮಾತ್ರ `$ref` | ಮಾಡೆಲ್ ಟೂಲ್ ಆಯ್ಕೆಯು ಲೈವ್ ಮಾಡೆಲ್ ಬದಲಿಗೆ ನಿರ್ಣಾಯಕ ಸ್ಟಬ್ ಬಳಸುತ್ತದೆ |
| ಖಾಲಿ ಪುಟೀಕರಣ ಕರ್ಸರ್ | ಸರಿ | ಸರಿ | ನಲ್ಲಿ ಖಾಲಿ ಮತ್ತು ಬಿಟ್ಟುಕೊಟ್ಟ ಕರ್ಸರ್‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಪರೀಕ್ಷಿಸಲಾಗಿದೆ [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ಯಾವುದೂ ಇಲ್ಲ |
| ಭಾಷೆಗಳಾದ್ಯಂತ ವಲಸೆ | ಅಸಂಗತ | ಸರಿ | ಒಂದು [ಹಂಚಿದ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [ಕಾರ್ಡ್‌ಗಳು](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ಪ್ರತಿ ಭಾಷೆಯಲ್ಲಿ; [ಸಾಮರ್ಥ್ಯ ಮ್ಯಾಟ್ರಿಕ್ಸ್](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) ಜೊತೆಗೆ [ದಿನಾಂಕವಿರುವ Learn ಕ್ಯಾಪ್ಚರ್‌ಗಳು](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ಮತ್ತು ನಿರೀಕ್ಷಿತ ಬೆಂಬಲವಿಲ್ಲದ ಆಧುನಿಕ ಪ್ರೋಬ್ | Go ಮತ್ತು Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿಗಳು ಮಾತ್ರ; Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಪರಿಷ್ಕರಣೆಗಳು ಇನ್ನೂ ಪರಿಶೀಲಿಸದ ಸ್ಥಿತಿಯಲ್ಲಿವೆ |
| ಕೊಡುಗೆದಾರರ ಮಾರ್ಗದರ್ಶನ ಮತ್ತು ಸಾಕ್ಷ್ಯದ ತಾಜಾತನ | ಹಳೆಯದು | ಸರಿ | [AGENTS.md](../AGENTS.md) 00–12, C ಯ# 2.4.1 ಸಾಲು ಮತ್ತು ಸ್ಪಷ್ಟವಾದ ಬದಲಿಸಿಹಾಕುವ ನಿಯಮವನ್ನು ಬಳಸುತ್ತದೆ | ಯಾವುದೂ ಇಲ್ಲ |

## ನಿಯಮಾತ್ಮಕ ಪರಿಶೀಲನಾಪಟ್ಟಿಯ ವ್ಯಾಪ್ತಿ

| ಪರಿಶೀಲನಾಪಟ್ಟಿ ಅಂಶ | ಪಾಠ | ಪರೀಕ್ಷೆ | ಫಲಿತಾಂಶ |
| --- | --- | --- | --- |
| M1 ಯಾವುದೇ ಸೆಷನ್‌ಗಳಿಲ್ಲ; ಹ್ಯಾಂಡಲ್‌ಗಳು ಅಧಿಕೃತೀಕರಣವಲ್ಲ | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ಭದ್ರತೆ](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (ಕರೆಗಾರ B, ಕರೆಗಾರ A ಯ ಹ್ಯಾಂಡಲ್‌ನಿಂದ ನಿರಾಕರಿಸಲ್ಪಟ್ಟರು); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M2 ಇನಿಷಿಯಲೈಸ್ ಇಲ್ಲ; ಪ್ರತಿ-ವಿನಂತಿ `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ಮೊದಲ ಸರ್ವರ್](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M3 `server/discover`; stdio ಪ್ರೋಬ್ ನಿಯಮಗಳು | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ಮತ್ತು ಪೋರ್ಟ್‌ಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (Python) |
| M5 ಇಲ್ಲ `ping`/`logging/setLevel`; ಪ್ರತಿ-ವಿನಂತಿ `logLevel` | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M6 Tasks ಆಯ್ಕೆಯಾಗಿ ಸಕ್ರಿಯ; ಪಡೆಯುವುದು/ನವೀಕರಿಸುವುದು/ರದ್ದುಗೊಳಿಸುವುದು | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M7 MRTR `input_required`, ಹೊಸ ID, ಅಪಾರದರ್ಶಕ ಬಂಧಿತ ಸ್ಥಿತಿ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M8 `resultType`; ತಿಳಿಯದದ್ದನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ; ಗೈರು ಎಂಬುದು ಹಳೆಯ ಪೀರ್‌ಗಳಿಗೆ ಮಾತ್ರ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M9 SSE ಪುನರಾರಂಭವಿಲ್ಲ; ಹೊಸ ID; ಆ್ಯಪ್-ಮಟ್ಟದ ಮರುಚಲಾವಣೆ ಸುರಕ್ಷತೆ | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [ಸೈಡ್‌ಕಾರ್‌ಗಳು](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m1 ಎಕ್ಸ್‌ಟೆನ್ಶನ್ ಮಾತುಕತೆ | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md), [ಬೀಟಾ ಆಯ್ಕೆಯ ವಿಷಯ](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m2 W3C ಟ್ರೇಸ್ ಕೀಗಳು `_meta` | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [ಎರಡು ಪ್ರತಿಕೃತಿಗಳು](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m3 ನಿರ್ಣಾಯಕ `tools/list` ಕ್ರಮ | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ರುಜುವಾತುಗಳಲ್ಲ | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m5 `ttlMs`/`cacheScope`; ಖಾಸಗಿ ಕ್ಯಾಶ್‌ಗಳು; TTL ಎಂದರೆ ಪೋಲಿಂಗ್ ಅಲ್ಲ | [ಕ್ಯಾಶಿಂಗ್ ಪ್ರಯೋಗಾಲಯ](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m6 ಕಾಣೆಯಾದ ಸಂಪನ್ಮೂಲ `-32602`; ಹಳೆಯದನ್ನು ಸ್ವೀಕರಿಸಿ `-32002` | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; ಸ್ವೀಕರಿಸುವುದನ್ನು `-32002` ಬೋಧಿಸಲಾಗಿದೆ (ಹಳೆಯ ಸಂಪನ್ಮೂಲ ಸರ್ವರ್ ಫಿಕ್ಚರ್ ಇಲ್ಲ) |
| m7 RFC 9207 `iss` | [ಭದ್ರತೆ](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; ಎಂಟರ್‌ಪ್ರೈಸ್ ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m8 DCR `application_type` | [ಭದ್ರತೆ](../02-Security/README.md), [ಎಂಟರ್‌ಪ್ರೈಸ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR ಪರೀಕ್ಷೆ; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m9 ಇಶ್ಯೂಯರ್ ಆಧಾರಿತ ಕೀ ಹೊಂದಿರುವ ರುಜುವಾತುಗಳು | [ಭದ್ರತೆ](../02-Security/README.md) | `flow.test.ts`; ಎಂಟರ್‌ಪ್ರೈಸ್ Python ಮತ್ತು TypeScript ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m10 JSON Schema 2020-12; ಯಾವುದೇ JSON ಮೌಲ್ಯ; ನೆಟ್‌ವರ್ಕ್ ಇಲ್ಲ `$ref`; ಮಿತಿಗೊಳಿಸಿದ ಸಂಯೋಜನೆ | [ಸಾಧನ ವಿನ್ಯಾಸ](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 ಔಟ್‌ಪುಟ್-ಸ್ಕೀಮಾ ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m11 ಇಲ್ಲ `elicitation/complete`; ಸಂವೇದನಾಶೀಲ ಇನ್‌ಪುಟ್‌ಗಾಗಿ URL ಮೋಡ್ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m12 ದೋಷ ಹಂಚಿಕೆ | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` ಗೇಟ್‌ವೇ, `-32021` ಕಾರ್ಯಗಳು, `-32022` 3.17 | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; "ಎಂದಿಗೂ ಹೊರಡಿಸಬೇಡಿ `-32002` ಅಥವಾ `-32042`" ಎಂದು ಕಲಿಸಲಾಗುತ್ತದೆ |
| D1 ರೂಟ್‌ಗಳು, ಮಾದರಿ ಸಂಗ್ರಹಣೆ, ಪ್ರೋಟೋಕಾಲ್ ಲಾಗಿಂಗ್ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: ಇದರಲ್ಲಿ ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್ ನಿರಾಕರಣೆ `test_advanced.py`; ಪ್ರತಿ ವಿನಂತಿಗೆ `logLevel` ನಲ್ಲಿ [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; 2027-07-28 ಅರ್ಹತಾ ದಿನಾಂಕವನ್ನು ಕಲಿಸಲಾಗುತ್ತದೆ, ತೆಗೆದುಹಾಕುವ ಭರವಸೆಯಲ್ಲ |
| D2 ಹಳೆಯ HTTP+SSE | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಪಾರಂಪರಿಕ bare `404` ನಲ್ಲಿ `05-AdvancedTopics/tests/conftest.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| D3 ಮಾದರಿ ಸಂಗ್ರಹಣೆ `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ಯಾವುದೂ ಇಲ್ಲ | ಕಲಿಸಲಾಗುತ್ತದೆ: ಪ್ರಸ್ತುತ ಯಾವುದೇ ಮಾದರಿ Sampling ಅನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ |
| D4 DCR ಹೊಂದಾಣಿಕೆ-ಮಾತ್ರ | [ಭದ್ರತೆ](../02-Security/README.md) | DCR fallback ಪರೀಕ್ಷೆಯನ್ನು ಉಳಿಸಲಾಗಿದೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| PR 2710 ಸಂಖ್ಯಾತ್ಮಕ ಮಿತಿಗಳು | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಯಾವುದೂ ಇಲ್ಲ | ರನ್‌ಟೈಮ್ ಮೇಲ್ಮೈ ಇಲ್ಲದ ಸ್ಕೀಮಾ ಜನರೇಟರ್ ಸರಿಪಡಿಸುವಿಕೆ ಎಂದು ಕಲಿಸಲಾಗುತ್ತದೆ |
| SEP-2596 ಜೀವನಚಕ್ರ, SEP-1850 ಪ್ರಕ್ರಿಯೆ | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಯಾವುದೂ ಇಲ್ಲ | RPCಗಳಾಗಿ ಅಲ್ಲ, ಪ್ರಕ್ರಿಯೆಯಾಗಿ ಕಲಿಸಲಾಗುತ್ತದೆ |
| SEP-2207 ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೆಪಾಠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಪರೀಕ್ಷೆಯನ್ನು ನಿರಾಕರಿಸಲಾಗಿದೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| SEP-2350 ವ್ಯಾಪ್ತಿ ಸಂಗ್ರಹಣೆ | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ಹಂತ-ಹೆಚ್ಚಳ ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| SEP-2351 AS ಮೆಟಾಡೇಟಾ ಕ್ರಮ | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೆಪಾಠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ಪಥವಿರುವ ಇಶ್ಯೂರ್ ಪರೀಕ್ಷೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| PR 2463 ಪಟ್ಟಿ = ಅಧಿಕೃತಗೊಳಿಸಿದ ಸಮೂಹ; ಖಾಲಿಯಾಗಿರಬಹುದು | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md), [ಕ್ಯಾಶಿಂಗ್ ಪ್ರಯೋಗಾಲಯ](../04-PracticalImplementation/caching/README.md) | ಇಲ್ಲಿನ ಕರೆಗಾರ ಬದಲಾವಣೆ `test_caching.py` | ಕಲಿಸಲಾಗುತ್ತದೆ; ಪ್ರತಿ ಕರೆಗಾರನ ಪಟ್ಟಿಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ, ಆದರೆ ಖಾಲಿ ಅಧಿಕೃತ ಪಟ್ಟಿಯನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ |
| ಪುಟೀಕರಣ: ಖಾಲಿ ಕರ್ಸರ್, ಒಂದು ವ್ಯಾಪ್ತಿ, ಜಿಟ್ಟರ್/ಬ್ಯಾಕ್‌ಆಫ್ | [ಪುಟೀಕರಣ](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| ರದ್ದತಿ ಮತ್ತು HTTP ಫ್ರೇಮಿಂಗ್ | [ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ಖಾಲಿ) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| SSE keep-aliveಗಳು, `X-Accel-Buffering: no` | [ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| stdio ಜೀವನಾವಧಿ, ಶಟ್‌ಡೌನ್, ವಿನಂತಿ-IDಗಳ ಅನನ್ಯತೆ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [ರಿಯಲ್‌ಟೈಮ್](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-ಮುಚ್ಚುವಿಕೆ ಪರೀಕ್ಷೆಗಳು; ವಿನಂತಿ-ID ಪರೀಕ್ಷೆ ಇಲ್ಲಿದೆ [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| ಫಾರ್ಮ್‌ಗಳಲ್ಲಿ ರಹಸ್ಯಗಳಿಲ್ಲ; Roots ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ; completions ಗರಿಷ್ಠ 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ಫ್ರೇಮ್‌ನಲ್ಲಿನ ರಹಸ್ಯ ಪರೀಕ್ಷೆಗಳು ಇಲ್ಲಿವೆ `test_url_mode.py` | ಫಾರ್ಮ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; 100ರ ಮಿತಿಯನ್ನು ಕಲಿಸಲಾಗುತ್ತದೆ (ಯಾವುದೇ ಕೋರ್ಸ್ ಮಾದರಿಯು completion ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ) |
| SEP-2484 ಒಂದು SEP ದ್ವಾರವಾಗಿದೆ | [Conformance README](../.github/conformance/README.md) | ಯಾವುದೂ ಇಲ್ಲ | ಕಲಿಸಲಾಗುತ್ತದೆ |
| ವಿಸ್ತರಣೆ: Apps (ಸ್ಥಿರ) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ Apps ಹೋಸ್ಟ್ ಪ್ರಾಜೆಕ್ಟ್ | UI ಇಲ್ಲದ ಹೋಸ್ಟ್‌ನ ಹೋಲಿಕೆಯೊಂದಿಗೆ ಕಲಿಸಲಾಗುತ್ತದೆ |
| ವಿಸ್ತರಣೆ: EMA, Client Credentials (ಸ್ಥಿರ) | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೆಪಾಠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (ಸ್ಥಳೀಯ ಇಶ್ಯೂರ್‌ಗಳು) |
| ವಿಸ್ತರಣೆ: Tasks (ಬೀಟಾ) | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ಇದು task ID; ರದ್ದುಗೊಳಿಸುವುದು ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| ವಿಸ್ತರಣೆ: Skills, Server Cards, Events (ಬೀಟಾ) | [ಹೋಲಿಕೆ ಪುಟ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (ಆಯ್ಕೆಪಾಠ) |
| ವಿಸ್ತರಣೆ: ಪ್ರಾಯೋಗಿಕ | [ಹೋಲಿಕೆ ಪುಟ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ಯಾವುದೂ ಇಲ್ಲ | ಕಲಿಸಲಾಗುತ್ತದೆ: revisionಗಳನ್ನು pin ಮಾಡಿ; ಆಯ್ಕೆಪಾಠಗಳು ಮಾತ್ರ |

## ಬದಲಾವಣೆಗಳ ಸಾರಾಂಶ

| ಸಂಕ್ಷಿಪ್ತ ವಿಭಾಗ | ಐಟಂ | ಏನು ಬದಲಾಯಿತು | ಫೈಲ್‌ಗಳು | ಪರೀಕ್ಷೆಗಳು | ಫಲಿತಾಂಶ |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ಅಂತರ 1: ಖಾಸಗಿ ಕ್ಯಾಶಿಂಗ್ | ಎರಡು-ಪ್ರಿನ್ಸಿಪಲ್ ಕ್ಯಾಶ್ ಕ್ಲೈಂಟ್; ಒಂದು `listChanged` ಅಮಾನ್ಯಗೊಳಿಸುವಿಕೆ; MRTR ಎಂದಿಗೂ ಕ್ಯಾಶ್ ಆಗುವುದಿಲ್ಲ | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ಯಶಸ್ವಿ |
| §1, §6.2 | ಅಂತರ 2: ಆಲಿಸುವಿಕೆ ಮತ್ತು ಚೇತರಿಕೆ | ಎರಡು ದಾಖಲಿಸಿದ ಸ್ಟ್ರೀಮ್‌ಗಳು, ಮರು-ಆಲಿಸುವಿಕೆ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯಿರುವ ಪಾಠ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ಯಶಸ್ವಿ |
| §1, §6.3 | ಅಂತರ 3: ಶಾಶ್ವತ Tasks | Python ಮತ್ತು Cಯಲ್ಲಿನ Tasks ಪ್ರಯೋಗಾಲಯ# (2.4.1 Tasks ಪ್ಯಾಕೇಜ್) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ಯಶಸ್ವಿ |
| §1, §6.5 | ಅಂತರ 4: ಗೇಟ್‌ವೇ | `x-mcp-header` ಪ್ರತಿಬಿಂಬಿಸುವಿಕೆ, ದೃಢೀಕೃತ ನೀತಿ, ಹಂತ-ಹೆಚ್ಚಳ ಮತ್ತು W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ಯಶಸ್ವಿ |
| §1, §6.7 | ಅಂತರ 5: ವಲಸೆ ದ್ವಾರ | ಐದು ಭಾಷೆಗಳಲ್ಲಿ freeze ಮಾಡಿದ peers ಇರುವ ಪಾಠ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ಯಶಸ್ವಿ |
| §2 | SDK ವಲಸೆ ಕಾರ್ಡ್‌ಗಳು | TypeScript, Python, C#, Rust ಮತ್ತು Java ಕಾರ್ಡ್‌ಗಳು; Go/Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿ; ಶ್ರೇಣಿ ಮತ್ತು ಟೂಲಿಂಗ್ ಟಿಪ್ಪಣಿಗಳು | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | ಪಾಠ 3.20 ಸೂಟ್‌ಗಳು | ಯಶಸ್ವಿ |
| §2, §4 | C# 2.4.1 | ರಿಗ್ರೆಶನ್ ರನ್‌ಗಳ ನಂತರ pinಗಳನ್ನು 2.4.0ರಿಂದ ಸ್ಥಳಾಂತರಿಸಲಾಗಿದೆ; Tasks ಪ್ಯಾಕೇಜ್ ಸೇರಿಸಲಾಗಿದೆ | `.csproj` ಮಾಡ್ಯೂಲ್‌ಗಳು 03–05ರಲ್ಲಿನ ಫೈಲ್‌ಗಳು | NuGet ಸೂಟ್‌ಗಳು | ಯಶಸ್ವಿ |
| §3 | ಅಂತರ ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಸಾಲುಗಳು | ಉಳಿದ ಟಿಪ್ಪಣಿಗಳೊಂದಿಗೆ ಈಗ ಎಲ್ಲ 36 ಸಾಲುಗಳು ಸರಿ | ನೋಡಿ [ಅಂತರ ಮ್ಯಾಟ್ರಿಕ್ಸ್](#updated-gap-matrix) | ಪಟ್ಟಿಯಂತೆ | ಯಶಸ್ವಿ |
| §4 | 3.18 ಸಿದ್ಧತೆ ಪರೀಕ್ಷೆ | ಪರೀಕ್ಷೆಯು ನೈಜ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ ಕಾಯುತ್ತದೆ; ಯಾವುದೇ assertion ಅನ್ನು ದುರ್ಬಲಗೊಳಿಸಿಲ್ಲ | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 ರನ್ | ಯಶಸ್ವಿ |
| §4 | Java ಮತ್ತು Rust ಸಮಾನತೆ | ಕೋರ್-ಮಾತ್ರ Java 3.17/3.18 fixtures ಮತ್ತು Java 3.20 ಹಳೆಯ-peer port; Discover ಆಯ್ಕೆಯೊಂದಿಗೆ Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven ಮತ್ತು Cargo ಸೂಟ್‌ಗಳು | ಯಶಸ್ವಿ |
| §4 | ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಯ ಎಚ್ಚರಿಕೆಗಳು | ಹೋಸ್ಟ್ ಮಾಡಿದ endpoint‌ನ revision ದೃಢೀಕರಿಸಲ್ಪಟ್ಟಿಲ್ಲ ಎಂದು Foundry ಪುಟಗಳು ತಿಳಿಸುತ್ತವೆ | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ಯಾವುದೂ ಇಲ್ಲ (ಗದ್ಯ) | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | ಹಳೆಯ ನ್ಯಾವಿಗೇಶನ್ ಲೇಬಲ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ, URLಗಳನ್ನು ಉಳಿಸಲಾಗಿದೆ; ಜೀವನಚಕ್ರ ವಾಕ್ಯಗಳನ್ನು ಮರುಬರೆಯಲಾಗಿದೆ | ಪಾಠದ READMEಗಳು | ಯಾವುದೂ ಇಲ್ಲ (ಗದ್ಯ) | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §5 | ರಿಯಲ್‌ಟೈಮ್ ಮತ್ತು sidecarಗಳು | "ನಂತರ ಮತ್ತೆ ಕೇಳಿ", "ಬದಲಾದಾಗ ನನಗೆ ತಿಳಿಸಿ", "ಅದು ಹೇಗೆ ನಡೆಯುತ್ತಿದೆ ಎಂದು ನನಗೆ ತಿಳಿಸಿ"—ಒಟ್ಟಿಗೆ; ಪ್ರತಿಯೊಂದಕ್ಕೂ ಒಂದು ವೈಫಲ್ಯ trace | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ಯಶಸ್ವಿ |
| §6.4 | URL-ಮೋಡ್ ಸಮ್ಮತಿ | ಫಾರ್ಮ್ ವಿರುದ್ಧ URL ಮೋಡ್, ನಿಖರ ಗಮ್ಯಸ್ಥಾನ, ಸಮ್ಮತಿ, ಪೂರ್ವ-ಪಡೆಯುವಿಕೆ ಇಲ್ಲ, ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಮರುಪ್ರಯತ್ನ | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ಯಶಸ್ವಿ |
| §6.6 | Discover ಎಂದರೆ ನಂಬಿಕೆ ಅಲ್ಲ | Registry, Server Cards, `server/discover` ಮತ್ತು `tools/list` ಹೋಲಿಸಲಾಗಿದೆ; ಸ್ಥಳೀಯ `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ಯಶಸ್ವಿ |
| §6.8 | ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೆಪಾಠ | ಬಳಕೆದಾರರ ನಿಯೋಜನೆ, M2M, EMA ID-JAG, ಮೂರು ಪ್ರೇಕ್ಷಕರು, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ಯಶಸ್ವಿ |
| §6.9 | ಎರಡು ಪ್ರತಿಗಳು | ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಗಳು, ಹಂಚಿದ ಸಂಗ್ರಹಣೆ, ಮರುಬಳಕೆಯಾದ ಪ್ರತಿಕೃತಿ, ಲೇಟೆನ್ಸಿ ಮತ್ತು traceಗಳು | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ಯಶಸ್ವಿ; ACA ಪರಿಶೀಲಿಸದ |
| §3 | ಸಾಧನ ವಿನ್ಯಾಸ | ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು ಮತ್ತು ಸ್ಕೀಮಾ ಸುರಕ್ಷತೆ | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ಯಶಸ್ವಿ |
| §3 | ಬೀಟಾ ವಿಸ್ತರಣೆಗಳು | ಹಂತ-ಲೇಬಲ್‌ನ ಹೋಲಿಕೆ ಮತ್ತು ಒಂದು Events ಆಯ್ಕೆಪಾಠ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ಯಶಸ್ವಿ |
| §3, §7 | Conformance ದ್ವಾರ | Pin ಮಾಡಿದ ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ ಸೂಟ್‌ಗಳು; ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು; ಸ್ಟ್ರೀಮಿಂಗ್/ಗುರುತು/ಕ್ಯಾನೊನಿಕಲ್ ಸರ್ವರ್‌ನ ಮೂಲ-ಸರಿಪಡಿಸುವಿಕೆ | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [ಗೇಟ್‌ವೇ](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು, 37 fixture-server ಸನ್ನಿವೇಶಗಳು, ಎರಡೂ ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು ಮತ್ತು ಗೇಟ್‌ವೇ ರಿಗ್ರೆಶನ್ ಪರೀಕ್ಷೆಗಳು | Fixture ಯಾವುದೇ ಸಮಸ್ಯೆಯಿಲ್ಲದೆ ಪಾಸ್ ಆಗುತ್ತದೆ; ಪಾಠದ ಮಾದರಿಯಲ್ಲಿ ಸ್ಪಷ್ಟ ವ್ಯಾಪ್ತಿಯ 29 ಮೂಲಭೂತ ಪರಿಶೀಲನೆಗಳು ಉಳಿದಿವೆ |
| §7 ನಂತರ | ದಿನಾಂಕವಿರುವ ದೂರಸ್ಥ ವೀಕ್ಷಣೆಗಳು | ನಿರಾಕರಿಸಲಾದ ಜುಲೈ discovery ಪರೀಕ್ಷೆ ಮತ್ತು ಸ್ವತಂತ್ರವಾಗಿ ಆಯ್ಕೆಮಾಡಿದ, 2025-06-18 ಮಾತುಕತೆ ನಡೆಸಿದ ಹಳೆಯ ಸಂಪರ್ಕವನ್ನು ದಾಖಲಿಸಲಾಗಿದೆ; ರುಜುವಾತುಗಳಾಗಲಿ tool ಕರೆಗಳಾಗಲಿ ಇಲ್ಲ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ಐದು `RemoteObservationTests` 25-ಪರೀಕ್ಷೆಗಳ ವಲಸೆ ಸೂಟ್‌ನಲ್ಲಿ; ಸ್ಥಳೀಯ peers ಮತ್ತು ಉಳಿಸಿಕೊಂಡ frameಗಳು ಮಾತ್ರ | ಯಶಸ್ವಿ; ದೂರಸ್ಥ ಜುಲೈ ಬೆಂಬಲದ ಕುರಿತು ಯಾವುದೇ ಪ್ರತಿಪಾದನೆ ಇಲ್ಲ |
| §8 | ವ್ಯಾಪ್ತಿ | ಪ್ರತಿಯೊಂದು ಪರಿಶೀಲನಾ ಪಟ್ಟಿಯ ಅಂಶವನ್ನು ಮ್ಯಾಪ್ ಮಾಡಲಾಗಿದೆ | ನೋಡಿ [ವ್ಯಾಪ್ತಿ](#coverage-of-the-normative-checklist) | ಪಟ್ಟಿಯಂತೆ | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §0.7 | ಕೊಡುಗೆದಾರರ ಮಾರ್ಗದರ್ಶನ | 00–12 ವ್ಯಾಪ್ತಿ, ದಿನಾಂಕವಿರುವ SDK ಟೇಬಲ್, ಬದಲಿಗೊಳಿಸುವಿಕೆ ನಿಯಮ | [AGENTS.md](../AGENTS.md), [ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](../changelog.md) | ಯಾವುದೂ ಇಲ್ಲ (ಗದ್ಯ) | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §10 | ಸಂಗ್ರಹ ತಿದ್ದುಪಡಿ | bare `pytest` ಮಾಡ್ಯೂಲ್ 05ರಲ್ಲಿ ಮಾಡ್ಯೂಲ್ ಸೂಟ್ ಅನ್ನು ಮಾತ್ರ ಚಲಾಯಿಸುತ್ತದೆ | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 ಪಾಸ್ ಆಗಿವೆ | ಯಶಸ್ವಿ |

## ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯ ಮಾರ್ಗಸೂಚಿ ವ್ಯಾಖ್ಯಾನಗಳು

| ಹಂತ | ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯ ವ್ಯಾಖ್ಯಾನ | ಸ್ಥಿತಿ |
| --- | --- | --- |
| ಈಗ | ಕಲಿಯುವವರ ಮಾರ್ಗದಲ್ಲಿ ಸಾರ್ವತ್ರಿಕ handshake ಅಥವಾ ಮೊದಲ-ಕರೆ ಪ್ರತಿಪಾದನೆ ಇಲ್ಲ | ಪೂರೈಸಲಾಗಿದೆ: Inspector ಮತ್ತು ಕ್ಲೈಂಟ್ ಪಾಠಗಳನ್ನು ಮರುಬರೆದಿದೆ; ಹಂಚಿದ transcript ಕಳುಹಿಸುತ್ತದೆ `tools/list` ಮೊದಲನೆಯದನ್ನು |
| ಈಗ | ಪ್ರಿನ್ಸಿಪಲ್‌ಗಳ ನಡುವೆ ಕೀಲಿಗಳು ಹಂಚಿಕೊಂಡರೆ ಕ್ಯಾಶ್ ಪರೀಕ್ಷೆ ವಿಫಲವಾಗುತ್ತದೆ | ಪೂರೈಸಲಾಗಿದೆ: `test_caching.py` ವಿಭಜನೆ ಮತ್ತು ಕರೆಗಾರ-ಬದಲಾವಣೆ ಪರೀಕ್ಷೆಗಳು |
| ಈಗ | CI ನಿಖರವಾದ upstream ಆವೃತ್ತಿ, revision ಮತ್ತು ಸನ್ನಿವೇಶವನ್ನು ಹೆಸರಿಸುತ್ತದೆ; ನಕಾರಾತ್ಮಕ fixture ಕೆಲಸ ವಿಫಲವಾಗುವಂತೆ ಮಾಡುತ್ತದೆ | ಪೂರೈಸಲಾಗಿದೆ: `conformance.yml` ಆವೃತ್ತಿ, revision ಮತ್ತು ಅಗತ್ಯಗಳ ಸಮೂಹವನ್ನು pin ಮಾಡುತ್ತದೆ; `broken_server.py` ವಿಫಲವಾಗುತ್ತದೆ `sep-2575`. [GitHub Actions ಸಾಕ್ಷ್ಯ](#observed-github-actions) ಸೂಚಿಸಿದ revisionನಲ್ಲಿ |
| ಈಗ | .NET ಪ್ಯಾಚ್ ಮೌಲ್ಯಮಾಪನಗೊಂಡಿದೆ | ಪೂರೈಸಲಾಗಿದೆ: 2.4.1 ಪರಿಶೀಲಿಸಲಾಗಿದೆ ಮತ್ತು ಪಿನ್‌ಗಳನ್ನು ನವೀಕರಿಸಲಾಗಿದೆ |
| ಮುಂದೆ | ಎರಡು ಪ್ರತ್ಯೇಕ ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ | ಪೂರೈಸಲಾಗಿದೆ: 3.19 ವೈರ್ ರೆಕಾರ್ಡರ್ |
| ಮುಂದೆ | ಕ್ಲೈಂಟ್ ಮರುಪ್ರಾರಂಭವಾದರೂ ಕಾರ್ಯ ಉಳಿಯುತ್ತದೆ; ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ Tasks ಬಳಕೆಯಾಗುವುದಿಲ್ಲ | ಪೂರೈಸಲಾಗಿದೆ: `test_tasks.py` |
| ಮುಂದೆ | ಹೆಡರ್/ಬಾಡಿಯ ಸ್ಥಿರತೆ ಮತ್ತು ಗುರುತನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿದೆ | ಪೂರೈಸಲಾಗಿದೆ: ಗೇಟ್‌ವೇ ಪರೀಕ್ಷೆಗಳು |
| ಮುಂದೆ | ಯಾವುದೇ ಪರೀಕ್ಷೆಗೆ ಉತ್ಪಾದನಾ ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿಲ್ಲ | ಸ್ಥಳೀಯ issuers, loopback peers ಮತ್ತು ಸ್ಥಿರಗೊಳಿಸಿದ ಡೇಟಾ ಮಾತ್ರ |
| ನಂತರ | ಪ್ರತಿ ಕೋಶಕ್ಕೂ ಸಾಕ್ಷ್ಯ ಅಥವಾ UNVERIFIED ಕಾರಣವಿರುವ ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್ | ಪೂರೈಸಲಾಗಿದೆ: [ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| ನಂತರ | ದಿನಾಂಕ ನಮೂದಿಸಿದ ದೂರಸ್ಥ ಅವಲೋಕನಗಳು | ಸಾರ್ವಜನಿಕ Learn endpoint‌ಗಾಗಿ ಪೂರೈಸಲಾಗಿದೆ: [UTC ದಿನಾಂಕದ ಫ್ರೇಮ್‌ಗಳು ಮತ್ತು ಮರುಸೃಷ್ಟಿ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ನಿರೀಕ್ಷಿತವಾಗಿ ಬೆಂಬಲಿಸದ July probe ಅನ್ನು 2025-06-18 ಕ್ಯಾಟಲಾಗ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ. Foundry ಮತ್ತು ಸಂವಾದಾತ್ಮಕ ಹೋಸ್ಟ್‌ಗಳು ಇನ್ನೂ UNVERIFIED ಆಗಿವೆ |
| ನಂತರ | ಪ್ರಕಟಣೆಯ ನಂತರ Beta ವಿಸ್ತರಣೆಗಳು ಮತ್ತು March 2027 ಗುರಿಯನ್ನು ಮರುಪರಿಶೀಲಿಸಿ | ಸಂಕ್ಷಿಪ್ತ ಸೂಚನೆಯಂತೆ, ಟ್ಯಾಗ್ ಮಾಡಲಾದ ಸ್ಥಿರ ಪರಿಷ್ಕರಣೆ ಲಭ್ಯವಾಗುವವರೆಗೆ ಮುಂದೂಡಲಾಗಿದೆ |

### ಸಮನ್ವಯಗೊಳಿಸಿದ ಅನುಷ್ಠಾನ ಸ್ವೀಕೃತಿ

Now ಹಂತದ ಸರ್ವರ್ ಹೊಗೆ-ಪರೀಕ್ಷೆಯ ಗೇಟ್ ಮಾತ್ರ §3 ಶಿಫಾರಸಿನ ಸಂಪೂರ್ಣ ಭಾಗವಾಗಿರಲಿಲ್ಲ. ಈ
ಮುಂದಿನ ಹಂತವು ಸನ್ನಿವೇಶ-ಅರಿವುಳ್ಳ SDK ಕ್ಲೈಂಟ್, ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 32 ಕ್ಲೈಂಟ್
ಸನ್ನಿವೇಶಗಳು, ಪ್ರತ್ಯೇಕ ಕ್ಲೈಂಟ್ CI ಕೆಲಸ ಮತ್ತು ಉಳಿಸಿದ ಫಲಿತಾಂಶಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ. ಈ
[ಅನುಸರಣೆ ಮಿತಿಗಳು](../.github/conformance/README.md#read-the-results-with-care)
ಇನ್ನೂ ಪೂರ್ಣ-ಫಿಕ್ಸ್ಚರ್ ವ್ಯಾಪ್ತಿಯನ್ನು ಅಧಿಕೃತ ಬಾಸ್ಕೆಟ್ ಸರ್ವರ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತವೆ ಮತ್ತು
ಬೆಂಬಲಿಸದ ಮಾಹಿತಿ ಸನ್ನಿವೇಶಗಳನ್ನು ಅಗತ್ಯ ವೈಫಲ್ಯಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತವೆ.

ಹಿಂದೆ ತೆರೆದಿದ್ದ ಅನುಷ್ಠಾನ ನಮೂದುಗಳನ್ನು ಅವುಗಳ commit‌ಗಳು
ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಸಾಕ್ಷ್ಯಕ್ಕೆ ಹೋಲಿಸಿ ಸಮನ್ವಯಗೊಳಿಸಲಾಗಿದೆ. ಬಳಕೆದಾರರ ಕೋರಿಕೆಯಂತೆ ಅನುವಾದಗಳ ಟ್ರ್ಯಾಕಿಂಗ್ ಅನ್ನು ಹೊರಗಿಡಲಾಗಿದೆ
ಏಕೆಂದರೆ ಅನುವಾದಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚನೆಯಾಗುತ್ತವೆ.

## ತೆರೆದ ನಿರ್ಧಾರಗಳು ಮತ್ತು ಡೀಫಾಲ್ಟ್‌ಗಳು

ನಿರ್ವಹಣಾಧಿಕಾರಿಗಳು ಈ ಡೀಫಾಲ್ಟ್‌ಗಳನ್ನು ದೃಢೀಕರಿಸಬೇಕು.

1. **ಅಗತ್ಯ ಪರಸ್ಪರಕಾರ್ಯಸಾಧ್ಯತಾ ಗೇಟ್:** Python ಜೊತೆಗೆ TypeScript. ಅಧಿಕೃತ
   ಅನುಸರಣೆ ಗುರಿ lesson 3.17 Python ಸರ್ವರ್ ಆಗಿದೆ.
2. **ಖಚಿತಪಡಿಸಿದ ವಿಸ್ತರಣೆಗಳು:** Apps (ಸ್ಥಿರ) ಮತ್ತು Tasks (Beta). ಉಳಿದ ಎಲ್ಲವೂ
   ಐಚ್ಛಿಕವಾಗಿದೆ.
3. **ಪಾವತಿಸಬೇಕಾದ ಕ್ಲೌಡ್ ನಿಯೋಜನೆ:** ಐಚ್ಛಿಕ ಆಯ್ಕೆ; ಮೌಲ್ಯಮಾಪನದ ಫಲಿತಾಂಶವಲ್ಲ.
4. **ಪ್ರತಿ ಕೋಶಕ್ಕೂ ಭರವಸೆ ಇಲ್ಲ:** Java ವಿಸ್ತರಣೆಗಳ ಮಿತಿಗಳು, ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಎರಡು
   ಎಚ್ಚರಿಕೆಗಳು ಮತ್ತು ಕಾಣೆಯಾದ Go ಮಾಡ್ಯೂಲ್ ಅನ್ನು ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್‌ನಲ್ಲಿ ತಿಳಿಸಲಾಗಿದೆ.
5. **ಅನುಸರಣೆ ಪಿನ್:** ಸಂಕ್ಷಿಪ್ತ ಸೂಚನೆಯಲ್ಲಿ v0.1.16 ಹೆಸರಿಸಲಾಗಿತ್ತು; ಅದು July
   ಅಗತ್ಯಗಳ ಸಮೂಹಕ್ಕಿಂತ ಹಿಂದಿನದು. ಗೇಟ್ ಇದನ್ನು ಪಿನ್ ಮಾಡುತ್ತದೆ `0.2.0-alpha.12` ರಲ್ಲಿ `c37eec8` ಒಂದಿಗೆ
   `--requirements 2026-07-28`. ಇದನ್ನು July ಅಗತ್ಯಗಳ ಸಮೂಹವನ್ನು
   ಒಳಗೊಂಡಿರುವ ಮೊದಲ ಸ್ಥಿರ ಬಿಡುಗಡೆಗೆ ಬದಲಾಯಿಸಿ.

### ನಿರ್ವಹಣಾಧಿಕಾರಿಗಳ ಟಿಪ್ಪಣಿಗಳು

- TypeScript, C# ಮತ್ತು Rust `Auto` ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳುತ್ತವೆ `initialize` stdio ನಂತರ
  `-32010`. ಲ್ಯಾಬ್‌ಗಳು ಆ ಹಿಂಜಾರಿಕೆಯನ್ನು ತಡೆಯುತ್ತವೆ; ಈ ರಕ್ಷಣೆ ಅಭ್ಯಾಸಕ್ಕಾಗಿ,
  ಸ್ಪೆಕ್‌ನ ನಿಯಮವಲ್ಲ. ಇನ್ನೂ upstream ಸಮಸ್ಯೆ ದಾಖಲಿಸಿಲ್ಲ.
- ಆಂತರಿಕ npm ಪ್ರಾಕ್ಸಿ ಕೆಲವು lockfile‌ಗಳ `resolved` URL‌ಗಳಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.
- Aspire ಮತ್ತು Foundry ಮಾದರಿಗಳು ಇನ್ನೂ ಹಳೆಯ MCP ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಪರೋಕ್ಷವಾಗಿ ಎಳೆಯುತ್ತವೆ.
- `openai==3.61.0` (upstream Dependabot ಪಿನ್) ಬಿಲ್ಡ್ ಯಂತ್ರದ
  ಮಿರರ್‌ನಲ್ಲಿ ಇರಲಿಲ್ಲ; module 05 ರ CI ಸ್ಥಾಪನೆಯನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಮರುಸೃಷ್ಟಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.
- markdownlint (ಡೀಫಾಲ್ಟ್ ನಿಯಮಗಳು) ಮೂಲದ
  commit‌ಗೆ ಹೋಲಿಸಿದರೆ ಸಾಲಿನ ಉದ್ದ (MD013, ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಮೂಲಮಟ್ಟ) ಮತ್ತು
  `08-BestPractices/tool-design/README.md`ನಲ್ಲಿ ಒಂದು MD034 ಹೊರತುಪಡಿಸಿ, ಹೊಸ ನಿಯಮ ಉಲ್ಲಂಘನೆಗಳನ್ನು ತೋರಿಸುವುದಿಲ್ಲ. ಆ ಸರಳ ಇಮೇಲ್ ಅನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಹಾಗೆಯೇ ಉಳಿಸಲಾಗಿದೆ:
  `test_lesson_readme_lists_every_fixture_request` README ಪ್ರತಿ ಫಿಕ್ಸ್ಚರ್ ವಿನಂತಿಯನ್ನೂ
  ಅಕ್ಷರಶಃ ಒಳಗೊಂಡಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುತ್ತದೆ.

## UNVERIFIED ಅಂಶಗಳು

| ಅಂಶ | ಕಾರಣ |
| --- | --- |
| Python 3.13.17 ಬಳಸಿ ಸ್ಥಳೀಯ Windows ರನ್‌ಗಳು | ಸ್ಥಳೀಯವಾಗಿ 3.13.14 ಮಾತ್ರ ಲಭ್ಯವಿತ್ತು; ಗಮನಿಸಿದ Linux workflow ಅನ್ನು 3.13.17 ಗಾಗಿ ಸಂರಚಿಸಲಾಗಿದೆ |
| ಸಾರ್ವಜನಿಕ npm ಮತ್ತು PyPI ಮರುಸ್ಥಾಪನೆಗಳು | ಮರುಸ್ಥಾಪನೆಗಳಿಗೆ ಆಂತರಿಕ ಮಿರರ್ ಬಳಸಲಾಗಿದೆ |
| ಕ್ಲೈಂಟ್ ಗೇಟ್‌ನ ಮಾಹಿತಿ ಸನ್ನಿವೇಶಗಳು | ಅನುಷ್ಠಾನಗೊಳ್ಳದ ಏಳು ವಿಸ್ತರಣೆಗಳ/ಬಿಡುಗಡೆಯ ನಂತರದ ಪ್ರಕರಣಗಳನ್ನು ಬೆಂಬಲಿಸದವುಗಳೆಂದು ಉಳಿಸಲಾಗಿದೆ; July ಮೌಲ್ಯಮಾಪನದಲ್ಲಿ ಅಂಕ ನೀಡುವುದಿಲ್ಲ. ಅಗತ್ಯ ಸನ್ನಿವೇಶಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| Inspector 2.17.0 | ಸಂವಾದಾತ್ಮಕ ಬ್ರೌಸರ್ ಸೆಷನ್ ಅಗತ್ಯವಿದೆ |
| APIM ನೀತಿ | ಅನ್ವಯಿಸಿಲ್ಲ; ಇದಕ್ಕೆ ಪಾವತಿಸಬೇಕಾದ ಗೇಟ್‌ವೇ ಅಗತ್ಯ |
| ACA ಎರಡು-ಪ್ರತಿಕೃತಿ ನಿಯೋಜನೆ | ಐಚ್ಛಿಕ, ಪಾವತಿಸಬೇಕಾದ ಆಯ್ಕೆ |
| ನೈಜ Entra ಅಥವಾ Okta, SAML, PKCE ಬ್ರೌಸರ್ ಹರಿವು | ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ಸ್ಥಳೀಯ issuers ಮಾತ್ರ |
| C ಕಂಪೈಲರ್ ಅಗತ್ಯವಿರುವ ಸ್ಥಳೀಯ Windows Rust ಮಾದರಿಗಳು | ಸ್ಥಳೀಯ ಯಂತ್ರದಲ್ಲಿ ಕಂಪೈಲರ್ ಇಲ್ಲ; ಹೇಳಲಾದ ಪರಿಷ್ಕರಣೆಯಲ್ಲಿನ ಅವುಗಳ ಮಾದರಿ CI ಕೆಲಸಗಳು Linux‌ನಲ್ಲಿ ಯಶಸ್ವಿಯಾದವು |
| Module 10 AI Toolkit ಹೋಸ್ಟ್ ಏಕೀಕರಣ | ಅದರ ಆಫ್‌ಲೈನ್ ಮಾದರಿ CI ಕೆಲಸ ಯಶಸ್ವಿಯಾಯಿತು; ಆದರೆ ಅದು ನೈಜ AI Toolkit ಹೋಸ್ಟ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ |
| Foundry ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಪರಿಷ್ಕರಣೆಗಳು ಮತ್ತು ಸಂವಾದಾತ್ಮಕ-ಹೋಸ್ಟ್ ಪರಸ್ಪರಕಾರ್ಯಸಾಧ್ಯತೆ | ದಿನಾಂಕ ನಮೂದಿಸಿದ ದೂರಸ್ಥ ಅವಲೋಕನವು ಸಾರ್ವಜನಿಕ Learn endpoint ಮತ್ತು Python SDK ಕ್ಲೈಂಟ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ; ಯಾವುದೇ tenant endpoint, ನೈಜ ರುಜುವಾತು, Inspector ಅಥವಾ VS Code ಬಳಸಲಾಗಿಲ್ಲ |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` ನೈಜ peer‌ನಿಂದ | ಸೂಟ್ SDK ಅನ್ನು ನೇರವಾಗಿ ಬಳಸುತ್ತದೆ; ಆ ದೋಷಗಳನ್ನು ಯಾವುದೇ ಸ್ಥಿರಗೊಳಿಸಿದ peer ಕಳುಹಿಸುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಅವುಗಳಿಗೆ stub transport ಬಳಸಲಾಗಿದೆ |
| ಇದಕ್ಕಿಂತ ಮುಂದಿನ Tasks ಸ್ಪೆಕ್ `ext-tasks@cc9aaac` | Beta ವಿಸ್ತರಣೆ ಬದಲಾಗಬಹುದು |
| TypeScript ಅಥವಾ Rust Tasks; Rust 3.18; Python ಅಲ್ಲದ subscriptions | ಸಂಕ್ಷಿಪ್ತ ಸೂಚನೆಯಲ್ಲಿ ಅಗತ್ಯವಿರುವ ಭಾಷೆಗಳ ವ್ಯಾಪ್ತಿಗೆ ಹೊರತಾಗಿದೆ |

## ಅನುವಾದದ ಮುಂದಿನ ಹಂತ

ಬಳಕೆದಾರರ ಕೋರಿಕೆಯಂತೆ ಹೊರಗಿಡಲಾಗಿದೆ: ಅನುವಾದಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚನೆಯಾಗುತ್ತವೆ.
ಅನುವಾದಿತ ಫೈಲ್‌ಗಳು ಅಥವಾ ಅನುವಾದ ಸಂರಚನೆಯಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆ ಮಾಡಲಾಗಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->