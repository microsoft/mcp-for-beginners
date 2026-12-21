# ಉತ್ಪಾದನಾ ಅಂತರದ ಸಂಕ್ಷಿಪ್ತ ವರದಿ: ಅನುಷ್ಠಾನ ವರದಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ವರದಿ ದಿನಾಂಕ:** 2026-12-05.
**ಸಂಕ್ಷಿಪ್ತ ವರದಿ:** "ಆರಂಭಿಕರಿಗಾಗಿ MCP: ಪ್ರಸ್ತುತ ಕೋರ್ಸ್ ಉತ್ಪಾದನಾ ಬಳಕೆಗೆ ಅಗತ್ಯವಾದ ವಿಷಯಗಳನ್ನು ಎಲ್ಲಿ ಒಳಗೊಂಡಿಲ್ಲ",
ಪರಿಶೀಲಿಸಲಾಗಿದೆ `063e064` ಸ್ಥಿರ ಪರಿಷ್ಕರಣೆ 2026-07-28 ಆಧರಿಸಿ.
**ಶಾಖೆಯ ಆಧಾರ:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**ವ್ಯಾಪ್ತಿ:** ಮಾಡ್ಯೂಲ್‌ಗಳು 00–12, ರೂಟ್ ದಾಖಲೆಗಳು ಮತ್ತು CIಯಲ್ಲಿನ ಇಂಗ್ಲಿಷ್ ಮೂಲಗಳು. ಇದರೊಳಗಿನ ಯಾವುದೇ ಫೈಲ್
`translations/` ಅಥವಾ `translated_images/` ಸಂಪಾದಿಸಲಾಗಿಲ್ಲ.

> [!NOTE]
> ಈ ವರದಿಯು ಇದಲ್ಲಿನ ತೆರೆದ ಅಂತರಗಳ ಹೇಳಿಕೆಗಳನ್ನು ಮೀರಿಸುತ್ತದೆ:
> [2026-07-28ರ ವಲಸೆ ಪಟ್ಟಿ](mcp-2026-07-28-migration.md) ಎರಡೂ
> ಭಿನ್ನಾಭಿಪ್ರಾಯ ಹೊಂದಿರುವಲ್ಲಿ. ಆ ಪಟ್ಟಿಯನ್ನು ದಿನಾಂಕಿತ ಆಡಿಟ್ ಇತಿಹಾಸವಾಗಿ ಬದಲಾಯಿಸದೆ ಉಳಿಸಲಾಗಿದೆ.

## ಫಲಿತಾಂಶಗಳನ್ನು ಓದುವುದು ಹೇಗೆ

**ಕಾಣೆಯಾಗಿದ್ದ ಕ್ಲೈಂಟ್/ಸರ್ವರ್ ಗೇಟ್ ಅನ್ನು ಈಗ ಅಳವಡಿಸಲಾಗಿದೆ.** ಯೋಜನೆಯ ಹೊಂದಾಣಿಕೆ
ಡಿಸೆಂಬರ್ 5ರಂದು ನಡೆಸಿದ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಮೂಲ ಗೇಟ್ ಸರ್ವರ್‌ಗಳನ್ನು ಮಾತ್ರ ಪರೀಕ್ಷಿಸುತ್ತಿತ್ತು ಎಂದು ಕಂಡುಬಂತು. ಮುಂದಿನ ಹಂತದಲ್ಲಿ
ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 32 ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು ಮತ್ತು ಒಂದು ನಕಾರಾತ್ಮಕ ಕ್ಲೈಂಟ್ ಅನ್ನು ಸೇರಿಸಲಾಗಿದೆ; ಜೊತೆಗೆ
ಸಾಕ್ಷ್ಯವನ್ನು ಉಳಿಸಲಾಗಿದೆ. ಬೋಧನಾ/ಫಿಕ್ಚರ್
ಮಾನದಂಡಗಳ ಪ್ರಕಾರ 36 ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಸಾಲುಗಳು OK ಆಗಿವೆ; ಇದು ಉತ್ಪಾದನಾ-ಸಿದ್ಧತೆಯ ಪ್ರಮಾಣೀಕರಣವಲ್ಲ. ಐದು ಪ್ರಮಾಣಿತ
ಸರ್ವರ್ ವೈಫಲ್ಯಗಳನ್ನು ಸರಿಪಡಿಸಲಾಗಿದೆ; **29 ಸ್ಪಷ್ಟವಾಗಿ
ಪಾಠದ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ ಅಳವಡಿಸಿಲ್ಲ ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ**.

- **ಪರೀಕ್ಷಿಸಲಾಗಿದೆ** ಎಂದರೆ, ಕೆಳಗಿನ ಪರಿಸರದಲ್ಲಿ ನಡವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸುವ ಚೆಕ್-ಇನ್ ಮಾಡಲಾದ ಪರೀಕ್ಷೆ ಇದ್ದು ಅದು ಯಶಸ್ವಿಯಾಗಿದೆ ಎಂದರ್ಥ.
  ಪರಿಸರದಲ್ಲಿ.
- **ಬೋಧಿಸಲಾಗಿದೆ** ಎಂದರೆ ಪಾಠವು ನಿಯಮವನ್ನು ವಿವರಿಸುತ್ತದೆ, ಆದರೆ ಕೋರ್ಸ್‌ನ ಯಾವುದೇ ಮಾದರಿಯಲ್ಲಿ ಅದನ್ನು
  ಕಾರ್ಯಗತಗೊಳಿಸಿ ಪರೀಕ್ಷಿಸುವ ವ್ಯವಸ್ಥೆ ಇಲ್ಲ. ಕಾರಣವನ್ನು ತಿಳಿಸಲಾಗಿದೆ.
- **ಪರಿಶೀಲಿಸದ** ಎಂದರೆ ಕಾರಣದೊಂದಿಗೆ, ನಡೆಸದ ಪರಿಶೀಲನೆ ಎಂದರ್ಥ.
- ಅಂತರ ಮ್ಯಾಟ್ರಿಕ್ಸ್‌ನಲ್ಲಿನ OK ಸ್ಥಿತಿ ಎಂದರೆ ಸಂಕ್ಷಿಪ್ತ ವರದಿಯು ಶಿಫಾರಸು ಮಾಡಿದ ಕ್ರಮವನ್ನು
  ಕೈಗೊಳ್ಳಲಾಗಿದೆ ಮತ್ತು ಅದರ ಫಿಕ್ಚರ್ ಅಥವಾ ಪರೀಕ್ಷೆ ಯಶಸ್ವಿಯಾಗಿದೆ ಎಂದರ್ಥ. ಇದು ಕೋರ್ಸ್‌ನಲ್ಲಿನ ಪ್ರತಿಯೊಂದು
  ಅನುಷ್ಠಾನವನ್ನೂ ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

## ಪರಿಸರ

| ಸಾಧನ | ಬಳಸಿದ ಆವೃತ್ತಿ | ರೆಪೊಸಿಟರಿಯ ಗುರಿ |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ಬಿಲ್ಡ್ ಯಂತ್ರದಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲ; ನಿಖರ ಪ್ಯಾಚ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸದ ಸ್ಥಿತಿ) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣಾ ಪರೀಕ್ಷೆ | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ಇಲ್ಲಿ `c37eec8` | ನೋಡಿ [ಅನುಸರಣಾ ಪಿನ್](#open-decisions-and-defaults) |

ಎಲ್ಲ ಸ್ಥಳೀಯ ರನ್‌ಗಳನ್ನು Windows 11ನಲ್ಲಿ ನಡೆಸಲಾಗಿದೆ. ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಆಂತರಿಕ ಮಿರರ್ ಬಳಸಿ ಮರುಸ್ಥಾಪಿಸಲಾಗಿದೆ; ಆದ್ದರಿಂದ
ಸಾರ್ವಜನಿಕ npm ಅಥವಾ PyPI ಮರುಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ.

ಮೇಲಿನ ಸ್ಥಳೀಯ ಪರಿಸರವು ಇದರಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿದೆ:
[ಗಮನಿಸಿದ GitHub Actions ರನ್‌ಗಳು](#observed-github-actions).
[ದಿನಾಂಕಿತ ದೂರಸ್ಥ ಅವಲೋಕನಗಳು](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ಯಾವುದೇ ರುಜುವಾತುಗಳು ಅಥವಾ ಟೂಲ್ ಕರೆಗಳಿಲ್ಲದೆ ಅದೇ Python ಕ್ಲೈಂಟ್ ಅನ್ನು ಬಳಸಿದವು.

## ವಿಭಾಗ 10ರ ಪುನರುತ್ಪಾದನೆ

| ಆಜ್ಞೆ | ಫಲಿತಾಂಶ |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 ಪರೀಕ್ಷೆಗಳು OK; localhost/127.0.0.1 Origin ಸ್ವೀಕಾರ ಮತ್ತು ಬಾಹ್ಯ-Origin ನಿರಾಕರಣೆ ಸೇರಿದಂತೆ |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 ಪರೀಕ್ಷೆಗಳು OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 ಯಶಸ್ವಿ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 ಯಶಸ್ವಿ |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 ಯಶಸ್ವಿ |

ದೂರಸ್ಥ ಅವಲೋಕನ ಬದಲಾವಣೆಗಳ ನಂತರ ಡಿಸೆಂಬರ್ 5ರಂದು ಈ ಐದು ಆಜ್ಞೆಗಳನ್ನೂ ಮತ್ತೆ ನಡೆಸಲಾಯಿತು.
loopback-Origin ಬದಲಾವಣೆಯ ನಂತರ, 3.17 ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಎರಡೂ ಅಪ್‌ಸ್ಟ್ರೀಮ್
ಸರ್ವರ್ ರನ್‌ಗಳನ್ನು ಮತ್ತೆ ನಡೆಸಲಾಯಿತು: ಪಾಠದ ಸರ್ವರ್‌ನಲ್ಲಿ ತಿಳಿದಿರುವ 29, ಅನಿರೀಕ್ಷಿತ 0 ಮತ್ತು ಹಳೆಯದಾದ 0
ಬೇಸ್‌ಲೈನ್ ಪರಿಶೀಲನೆಗಳಿವೆ; ಉಲ್ಲೇಖ ಫಿಕ್ಚರ್ ಬೇಸ್‌ಲೈನ್ ಇಲ್ಲದೆ ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 37 ಸನ್ನಿವೇಶಗಳಲ್ಲಿ ಯಶಸ್ವಿಯಾಗಿದೆ.
ವಿಸ್ತೃತ ವಲಸೆ ಸೂಟ್ ಪ್ರತ್ಯೇಕವಾಗಿ ಯಶಸ್ವಿಯಾಯಿತು: **25 ಪರೀಕ್ಷೆಗಳು,
21 ಉಪಪರೀಕ್ಷೆಗಳು**; ಅದರ ಐದು ಅವಲೋಕನ ಪರೀಕ್ಷೆಗಳು loopback ಅಥವಾ ಸ್ಥಿರಗೊಳಿಸಿದ ಫ್ರೇಮ್‌ಗಳನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ.

3.18 HTTP ಸಿದ್ಧತಾ ಪ್ರೋಬ್ ಈಗ ಮೊದಲ ತಂಪಾದ ರನ್‌ನಲ್ಲಿ ಸಮಯ ಮೀರಿಸುವುದಿಲ್ಲ. ಈ ತಿದ್ದುಪಡಿ
ಇಲ್ಲಿದೆ [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ಯಾವುದೇ ಅಸರ್ಷನ್ ಅನ್ನು ದುರ್ಬಲಗೊಳಿಸಲಾಗಿಲ್ಲ.

### ಮಾದರಿ CI ಮತ್ತು ಭಾಷಾ ಸೂಟ್‌ಗಳು

ಮಾದರಿ ರನ್ನರ್ [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ಆಗಿದೆ; ಇದನ್ನು ಚಾಲನೆ ಮಾಡುವುದು
ಮೂಲಕ [`samples.json`](../../../.github/samples.json). ಅದರ ಸ್ವಂತ ಯೂನಿಟ್ ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ (55 OK,
ದೂರಸ್ಥ ಕ್ಯಾಪ್ಚರ್ ಬದಲಾದಾಗ ಆಫ್‌ಲೈನ್ ವಲಸೆ ಸೂಟ್ ಆಯ್ಕೆಯಾಗುವುದೂ ಸೇರಿದಂತೆ).
ಇವು ಪ್ರತಿ ಸೂಟ್‌ನ ಫಲಿತಾಂಶಗಳು; ಇಡೀ ಕೋರ್ಸ್‌ನ ಉತ್ತೀರ್ಣ ಪ್ರಮಾಣವಲ್ಲ.

| ಪರಿಸರ ವ್ಯವಸ್ಥೆ | ಫಲಿತಾಂಶ | ನಡೆಸಿಲ್ಲ, ಮತ್ತು ಕಾರಣ |
| --- | --- | --- |
| npm (TypeScript) | ಯಶಸ್ವಿ | ಯಾವುದೂ ಇಲ್ಲ |
| pip (Python) | ಯಶಸ್ವಿ | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ಪರಿಶೀಲಿಸದ (AI Toolkit ಹೋಸ್ಟ್ ಅಗತ್ಯವಿದೆ). ಮಾಡ್ಯೂಲ್ 05ರ ಸೂಟ್ ಆಜ್ಞೆ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ (33 ಯಶಸ್ವಿ), ಆದರೆ ಮಿರರ್ ಹಿಂದುಳಿದಿರುವುದರಿಂದ ಅದರ CI ಸ್ಥಾಪನೆ ಪರಿಶೀಲಿಸಿಲ್ಲ `openai==3.61.0`, ಅಪ್‌ಸ್ಟ್ರೀಮ್ Dependabot ಪಿನ್ |
| NuGet (.NET) | ಯಶಸ್ವಿ | ಯಾವುದೂ ಇಲ್ಲ |
| Maven (Java) | ಯಶಸ್ವಿ | ಯಾವುದೂ ಇಲ್ಲ |
| Cargo (Rust) | ಯಶಸ್ವಿ | `03-llm-client` ಮತ್ತು `06-http-streaming` HTTP ಸರ್ವರ್‌ಗೆ C ಕಂಪೈಲರ್ ಅಗತ್ಯವಿದೆ `ring`/`aws-lc-sys`; ಈ ಯಂತ್ರದಲ್ಲಿ ಪರಿಶೀಲಿಸಿಲ್ಲ |
| ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣಾ ಪರೀಕ್ಷೆ | ಮುಂದಿನ ಸ್ಥಳೀಯ ರನ್‌ಗಳು: ಅಗತ್ಯವಿರುವ 32 ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ (402 ಪರಿಶೀಲನೆಗಳು); ಅಗತ್ಯವಿರುವ 37 ಫಿಕ್ಚರ್-ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ; ಎರಡೂ ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು ನಿರೀಕ್ಷಿಸಿದಂತೆಯೇ ವಿಫಲವಾಗುತ್ತವೆ; ಪ್ರಮಾಣಿತ ಸರ್ವರ್‌ನಲ್ಲಿ ತಿಳಿದಿರುವ 29, ಅನಿರೀಕ್ಷಿತ 0, ಹಳೆಯದಾದ 0 ವೈಫಲ್ಯಗಳಿವೆ | ಹಿಂದಿನ GitHub Actions `def2bac38` ಸರ್ವರ್‌ಗಳನ್ನು ಮತ್ತು 34 ಪ್ರಮಾಣಿತ ವೈಫಲ್ಯಗಳನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿತ್ತು; ಇದು ಮುಂದಿನ ಹಂತಕ್ಕೆ ಸಾಕ್ಷಿಯಲ್ಲ |

ಸರಳ `pytest` ನಲ್ಲಿ `05-AdvancedTopics` ಲ್ಯಾಬ್ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಸಂಗ್ರಹಿಸಲು
ಪುನರಾವರ್ತಿತವಾಗಿ ಹುಡುಕುತ್ತಿತ್ತು; ಅಲ್ಲಿ `client.py` ಮತ್ತು `server.py` ಹೆಸರುಗಳು ಒಂದಕ್ಕೊಂದು ಘರ್ಷಿಸುತ್ತವೆ.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ಈಗ ಅದನ್ನು ಮಿತಿಗೊಳಿಸುತ್ತದೆ
ಮಾಡ್ಯೂಲ್ ಸೂಟ್‌ಗೆ; CI ಆಜ್ಞೆಯೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ. ಲ್ಯಾಬ್‌ಗಳಿಗೆ ತಮ್ಮದೇ ಆದ
`unittest` ಆಜ್ಞೆಗಳಿವೆ.

### ಗಮನಿಸಿದ GitHub Actions

ಈ [ಅನುಸರಣಾ ರನ್](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿತು **2026-12-05 ರಂದು 01:58:02 UTCಕ್ಕೆ** ಇದಕ್ಕಾಗಿ
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. ಅದರ ಲಾಗ್‌ಗಳಲ್ಲಿ ಕಾಣಿಸುವುದು:

- ಪ್ರಮಾಣಿತ ಸರ್ವರ್: ಬೇಸ್‌ಲೈನ್‌ನಲ್ಲಿರುವ 34 ತಿಳಿದ ವೈಫಲ್ಯಗಳು, ಅನಿರೀಕ್ಷಿತ 0, ಹಳೆಯದಾದ 0.
- ಫಿಕ್ಚರ್ ಸರ್ವರ್: ಅಗತ್ಯ ಪರಿಶೀಲನೆಗಳಲ್ಲಿ ಯಾವುದೇ ವೈಫಲ್ಯವಿಲ್ಲ.
- ನಕಾರಾತ್ಮಕ ಫಿಕ್ಚರ್: ನಿರೀಕ್ಷಿತ ಮೂರು ಆವೃತ್ತಿ ಪರಿಶೀಲನೆಗಳಲ್ಲಷ್ಟೇ exit 1.

ಅದೇ ಪರಿಷ್ಕರಣೆಯ [ಮಾದರಿ CI ರನ್](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿತು **2026-12-05 ರಂದು 02:08:12 UTCಕ್ಕೆ**:
ಎಲ್ಲಾ **58 ಜಾಬ್‌ಗಳು** ಯಶಸ್ವಿಯಾದವು (ಆಯ್ಕೆ ಜೊತೆಗೆ 57 ಮಾದರಿ ಜಾಬ್‌ಗಳು). ಇದರಲ್ಲಿ
TypeScript ದೃಢೀಕರಣ ಪರೀಕ್ಷೆಗಳು, ವೈರ್ ಡ್ರೈವರ್‌ಗಳು, Python/.NET ಕಾಂಟ್ರಾಕ್ಟ್‌ಗಳು ಮತ್ತು Java/Rust ಸೂಟ್‌ಗಳು ಸೇರಿವೆ.
ವರ್ಕ್‌ಫ್ಲೋ ಚಾಲನೆಯಾದದ್ದು `ubuntu-24.04`; ಹೊಸ ಆಫ್‌ಲೈನ್ ದೂರಸ್ಥ-ಅವಲೋಕನ ಪರೀಕ್ಷೆಗಳನ್ನೂ ಒಳಗೊಂಡ ಪಾಠ 3.20ರ ಐದು ಭಾಷಾ ಜಾಬ್‌ಗಳು
ಯಶಸ್ವಿಯಾದವು. ಇವು ವರ್ಕ್‌ಫ್ಲೋ-ಜಾಬ್‌ನ
ಫಲಿತಾಂಶಗಳು; ಇಡೀ ಕೋರ್ಸ್‌ನ ಪರೀಕ್ಷಾ-ಪ್ರಕರಣ ಉತ್ತೀರ್ಣ ಪ್ರಮಾಣವಲ್ಲ.

ಈ ರನ್‌ಗಳು ಇಲ್ಲಿನ ಹಿಂದಿನ ಸಾಕ್ಷ್ಯವನ್ನು ಮೀರಿಸುತ್ತವೆ: `da9ffd081`, ವರದಿಯ
ಹಿಂದಿನ ಬಾಕಿ ಉಳಿದಿದ್ದ Linux ಪರಿಶೀಲನೆ ಕುರಿತ ಎಚ್ಚರಿಕೆಯೂ ಸೇರಿದಂತೆ. ಇವು ಹೇಳಲಾದ ಪರಿಷ್ಕರಣೆಗೆ ಮಾತ್ರ ಸಾಕ್ಷಿಯಾಗುತ್ತವೆ;
ಸರದಿಯಲ್ಲಿರುವ ಜಾಬ್ ಆಗಲಿ ಅಥವಾ ಹಿಂದಿನ ಪರಿಷ್ಕರಣೆಯ ಯಶಸ್ಸಾಗಲಿ ಹೊಸ ಕಮಿಟ್ ಅನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

### ಅನುಸರಣಾ ಪರಿಶೀಲನೆಯ ಮುಂದುವರಿಕೆ, ಡಿಸೆಂಬರ್ 5

ಹೊಸ [ಕ್ಲೈಂಟ್ ಗೇಟ್](../.github/conformance/README.md#sdk-client-and-negative-client)
ನಲ್ಲಿ ಯಾವುದೇ ವೈಫಲ್ಯ ಬೇಸ್‌ಲೈನ್ ಇಲ್ಲ. ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 32 ಸನ್ನಿವೇಶಗಳು ಯಶಸ್ವಿಯಾಗಿವೆ; ಇವುಗಳಲ್ಲಿ
issuer-ನಕಾರಾತ್ಮಕ ಪ್ರಕರಣಗಳು, scope step-up, ಮೆಟಾಡೇಟಾ, ಹೆಡರ್ ಮಿರರಿಂಗ್ ಮತ್ತು MRTR ಸೇರಿವೆ.
ಹೆಚ್ಚುವರಿ ಏಳು ಮಾಹಿತಿ ಸನ್ನಿವೇಶಗಳಿಗೆ ಈ ಡ್ರೈವರ್ ಸ್ಪಷ್ಟವಾಗಿ ಬೆಂಬಲ ನೀಡುವುದಿಲ್ಲ; ಅವುಗಳ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ವೈಫಲ್ಯಗಳನ್ನು
ಪ್ರತ್ಯೇಕವಾಗಿ ಉಳಿಸಲಾಗಿದೆ.

ಮೆಟಾಡೇಟಾ ಕಾಣೆಯಾಗಿರುವ ಕ್ಲೈಂಟ್ ವಿಫಲವಾಗುವುದು
`request-metadata:sep-2575-client-populates-meta`ಮಾತ್ರ. ಏಳು ರನ್ನರ್ ಪರೀಕ್ಷೆಗಳು
ಫಲಿತಾಂಶಗಳು ಕಾಣೆಯಾಗಿರುವುದು, ನಿರೀಕ್ಷಿಸದ ಯಶಸ್ಸುಗಳು ಮತ್ತು ತಪ್ಪಾದ ವೈಫಲ್ಯಗಳನ್ನು ಒಳಗೊಂಡಿವೆ. ಎರಡು ನೈಜ-ಗೇಟ್‌ವೇ ಪರೀಕ್ಷೆಗಳು
ಸರಿಪಡಿಸಿದ subscription stream ಮತ್ತು identity metadata ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ. §10ರ ಎಲ್ಲಾ ಐದು
ಆಜ್ಞೆಗಳ ಪಾಸ್ ಎಣಿಕೆಗಳು ಬದಲಾವಣೆಗಳ ನಂತರವೂ ದಾಖಲಾಗಿದ್ದಂತೆಯೇ ಉಳಿದಿವೆ.

ಬಫರ್ ಮಾಡಿದ listen ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸರಿಪಡಿಸಿ, ಪ್ರತಿರೂಪ ಆವೃತ್ತಿ ಮೆಟಾಡೇಟಾವನ್ನು ಸೇರಿಸಿ, ಮತ್ತು 3.17ರ HTTP ಭಾಷಾ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ
loopback-only Origins ಅನ್ನು ಅನುಮತಿಸಿದ ನಂತರ ಪ್ರಮಾಣಿತ ಬೇಸ್‌ಲೈನ್ 34ರಿಂದ 29ಕ್ಕೆ ಇಳಿಯಿತು.
HTTP ಭಾಷಾ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ.
ಉಳಿದ ಪ್ರತಿಯೊಂದು ದಾಖಲೆಯನ್ನೂ ಹೀಗೆ ಗುರುತಿಸಲಾಗಿದೆ: `not implemented in lesson scope`;
ಎರಡು-ಟೂಲ್ ಬಾಸ್ಕೆಟ್ ಮಾದರಿಯು ಆ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಫಿಕ್ಚರ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.
ಪ್ರತ್ಯೇಕವಾಗಿ, ಪೂರ್ಣ ಉಲ್ಲೇಖ ಫಿಕ್ಚರ್ ಯಾವುದೇ ಬೇಸ್‌ಲೈನ್ ಇಲ್ಲದೆ ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ 37 ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳಲ್ಲಿ ಯಶಸ್ವಿಯಾಗಿದೆ.
ಆ ಫಿಕ್ಚರ್ ಫಲಿತಾಂಶವು ಪಾಠದ ಮಾದರಿಯನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

ಪಿನ್ ಮಾಡಲಾದ `json-schema-ref-no-deref` ಕ್ಲೈಂಟ್ ಮಾಕ್‌ಗೆ ಸ್ಪಷ್ಟವಾಗಿ
ಆಯ್ಕೆಮಾಡಿದ ಹಳೆಯ lifecycle ಅಗತ್ಯವಿದೆ. ಅದರ ಯಶಸ್ಸು ಸುರಕ್ಷಿತ `$ref` ನಿರ್ವಹಣೆಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ; ಜುಲೈ wire
ಬೆಂಬಲವನ್ನಲ್ಲ. ಡ್ರೈವರ್ ಈ ವಿನಾಯಿತಿಯನ್ನು ಇತರ wire ಸಾಕ್ಷ್ಯಗಳ ಜೊತೆಗೆ ದಾಖಲಿಸುತ್ತದೆ.

## ನವೀಕರಿಸಿದ ಅಂತರ ಮ್ಯಾಟ್ರಿಕ್ಸ್

ಪ್ರತಿಯೊಂದು ಸಾಲಿನಲ್ಲೂ ಸಂಕ್ಷಿಪ್ತ ವರದಿಯಲ್ಲಿದ್ದ ವಲಯದ ಪದಪ್ರಯೋಗವನ್ನು ಉಳಿಸಲಾಗಿದೆ. ವರದಿಯ ಸಾಲು ಸಂಖ್ಯೆಗಳು
ಆಡಿಟ್ ಮಾಡಿದ ಕಮಿಟ್‌ಗೆ ಸಂಬಂಧಿಸಿವೆ.

| ವಿಶೇಷಣದ ವಲಯ | ಹಿಂದೆ | ಈಗ | ಸಾಕ್ಷ್ಯ | ಉಳಿದ ಅಂಶ ಅಥವಾ ತಡೆಗಟ್ಟು |
| --- | --- | --- | --- | --- |
| ಆಧುನಿಕ ವಿನಂತಿ ಎನ್ವಲಪ್ ಮತ್ತು ಆವೃತ್ತಿ ದೋಷಗಳು | OK | OK | ಟಿಪ್ಪಣಿಗಳಿರುವ ಎನ್ವಲಪ್ [ಮೊದಲ ಸರ್ವರ್‌ನಲ್ಲಿ](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ಪರಿಶೀಲನೆಗಳು `-32022` ಇದರೊಂದಿಗೆ `supported`/`requested` | ಯಾವುದೂ ಇಲ್ಲ |
| ಕ್ಲೈಂಟ್ ಮೊದಲು ಕಂಡುಹಿಡಿಯಬೇಕೇ? | ತಪ್ಪು | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ಈಗ "ಈ ಕ್ಲೈಂಟ್ ಮೊದಲು ಕಂಡುಹಿಡಿಯುತ್ತದೆ" ಎಂದು ಹೇಳುತ್ತದೆ ಮತ್ತು ಎರಡು ಮಾನ್ಯ ಮೊದಲ ವಿನಂತಿಗಳನ್ನು ತೋರಿಸುತ್ತದೆ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ಕಳುಹಿಸುತ್ತದೆ `tools/list` ಐದು ಭಾಷೆಗಳಲ್ಲಿ ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯಾಗಿ | ಯಾವುದೂ ಇಲ್ಲ |
| ಗುರುತು ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ದೃಢೀಕರಣದ ನಡುವಿನ ವ್ಯತ್ಯಾಸ | ಅಸಂಗತ | OK | [ಭದ್ರತೆ](../02-Security/README.md) ಮತ್ತು [ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳು](../01-CoreConcepts/README.md) ಗುರುತು SHOULD ಆಗಿದೆ ಮತ್ತು ಮಾದರಿಯ ಸಂಪ್ರದಾಯವಾಗಿದೆ ಎಂಬುದರಲ್ಲಿ ಒಪ್ಪುತ್ತವೆ. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ಯಾವುದೂ ಇಲ್ಲ |
| Stdio ಹೊಂದಾಣಿಕೆ ಮತ್ತು fallback | ಮೇಲ್ಮೈಮಟ್ಟದ | OK | ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳು [ಪಾಠ 3.20ರಲ್ಲಿ](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 ಪರೀಕ್ಷೆಗಳು; ದೂರಸ್ಥ-ಅವಲೋಕನ ಸುರಕ್ಷತೆಗಳೂ ಸೇರಿವೆ) ಜೊತೆಗೆ TypeScript, C#, Rust ಮತ್ತು Java ಪೋರ್ಟ್‌ಗಳು. ಅನುಮತಿ ದೋಷಗಳನ್ನು fallbackನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡಲಾಗಿದೆ | ದೂರಸ್ಥ ಅವಲೋಕನಗಳು ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಜುಲೈ ಬೆಂಬಲವನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ |
| ಯಾವುದೇ ಸೆಷನ್‌ಗಳಿಲ್ಲ; ಸರ್ವರ್ ನೀಡಿದ ಹ್ಯಾಂಡಲ್‌ಗಳು | OK | OK | "ಕ್ಲೇಮ್ ಟಿಕೆಟ್" ಪದಪ್ರಯೋಗ [3.17](../03-GettingStarted/17-stateless-core/README.md)ನಲ್ಲಿ; ಕರೆತರುವ Aಯ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಕರೆತರುವ Bಗೆ ನಿರಾಕರಿಸಲಾಗಿದೆ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ಯಾವುದೂ ಇಲ್ಲ |
| ಅಗತ್ಯ HTTP ಹೆಡರ್‌ಗಳು ಮತ್ತು ಹಳೆಯ GET | OK | OK | ನಕಾರಾತ್ಮಕ ಹೆಡರ್ ಪ್ರಕರಣಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡಲಾಗಿದೆ [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), ಇದೂ ಸೇರಿದಂತೆ `test_tools_list_without_mcp_name_passes` | ಯಾವುದೂ ಇಲ್ಲ |
| ಕಸ್ಟಮ್ ಪ್ಯಾರಾಮೀಟರ್ ಮಿರರಿಂಗ್ ಮತ್ತು ಗೇಟ್‌ವೇ ನೀತಿ | ಮೇಲ್ಮೈಮಟ್ಟದ | OK | [ಗೇಟ್‌ವೇ ಲ್ಯಾಬ್](../05-AdvancedTopics/mcp-gateway-policy/README.md): ರಹಸ್ಯವಲ್ಲದ ಟಿಪ್ಪಣಿಗಳಿರುವ `region`, ಮಾನ್ಯ/ಅಮಾನ್ಯ ಟಿಪ್ಪಣಿಗಳು, ಬಾಡಿ ಹೊಂದಿಕೆಯಾಗದಿರುವುದು; Python (44 ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ಐಚ್ಛಿಕ APIM ನೀತಿಯನ್ನು ನೇರ ಗೇಟ್‌ವೇಯಲ್ಲಿ ಅನ್ವಯಿಸಿಲ್ಲ (ಪರಿಶೀಲಿಸದ; ಪಾವತಿಸಿದ ಸಂಪನ್ಮೂಲಗಳಿಲ್ಲ) |
| SSE ಪ್ರತಿಕ್ರಿಯೆ ಕೈಬಿಡುವಿಕೆ, ಮರುಪ್ರಯತ್ನಗಳು | ಮೇಲ್ಮೈಮಟ್ಟದ | OK | ಗೇಟ್‌ವೇಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆ ಕೈಬಿಡುವ ಪರೀಕ್ಷೆಗಳು (ಹೊಸ ವಿನಂತಿ IDಯಿಂದ ಬರಹವನ್ನು ಮರುಕಳಿಸಲಾಗುವುದಿಲ್ಲ); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ನೈಜ-ಸಮಯದ ಟ್ರೇಸ್‌ಗಳು](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ನೈಜ-ಸಮಯದ ಟ್ರೇಸ್‌ಗಳು ಇನ್-ಮೆಮೊರಿ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ |
| Subscriptions ಮತ್ತು ವಿನಂತಿ ಅಧಿಸೂಚನೆಗಳು | ಮೇಲ್ಮೈಮಟ್ಟದ | OK | [ಪಾಠ 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, ಫಿಲ್ಟರ್, subscription ID, ಬೇರ್ಪಡಿಸಿ ಮತ್ತೆ ಆಲಿಸುವುದು, `test_graceful_close_then_relisten_and_refetch`; [ವೈರ್ ರೆಕಾರ್ಡರ್](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python ಮಾತ್ರ |
| ಕ್ಯಾಶ್ ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ಸ್ಥಿರ ಟೂಲ್ ಕ್ರಮ | OK | OK | 3.17 ಪರಿಶೀಲನೆಗಳು; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ಯಾವುದೂ ಇಲ್ಲ |
| ಖಾಸಗಿ ಕ್ಯಾಶ್, ಪುಟೀಕರಣ, prompt-cache ವೆಚ್ಚದ ಲೆಕ್ಕಾಚಾರ | ಮೇಲ್ಮೈಮಟ್ಟದ | OK | [ಕ್ಯಾಶಿಂಗ್ ಲ್ಯಾಬ್](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: ತಂಪಾದ/ಬೆಚ್ಚಗಿನ/ಅವಧಿ ಮೀರಿದ ಎಣಿಕೆಗಳು, ವಿಭಿನ್ನ ಕರ್ಸರ್‌ಗಳು, ಕರೆತರುವವರ ಬದಲಾವಣೆ, ಒಂದು `listChanged` ಅಮಾನ್ಯಗೊಳಿಸುವಿಕೆ, MRTR ಅನ್ನು ಎಂದಿಗೂ ಕ್ಯಾಶ್ ಮಾಡುವುದಿಲ್ಲ, prompt-prefix ಸ್ಥಿರತೆಯನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಅಳೆಯಲಾಗಿದೆ); [TypeScript ಪೋರ್ಟ್](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | prompt-prefix ಸ್ಥಿರತೆಯನ್ನು ಬೈಟ್‌ಗಳಲ್ಲಿ ಅಳೆಯಲಾಗುತ್ತದೆ; ಪ್ರೊವೈಡರ್‌ನ ಕ್ಯಾಶ್ ಹಿಟ್‌ಗಳಲ್ಲಿ ಅಲ್ಲ |
| ಸಂಪನ್ಮೂಲ ಮತ್ತು ಕಾಯ್ದಿರಿಸಿದ ದೋಷಗಳು | ಸರಿ | ಸರಿ | ಇದರಲ್ಲಿನ ದೋಷಗಳ ತ್ವರಿತ ಉಲ್ಲೇಖ [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) ಒಳಗೊಂಡಿದೆ `-32021`, ಹಳೆಯ-ಸರ್ವರ್ `-32002` ಮತ್ತು ಕಾಯ್ದಿರಿಸಿದ ವ್ಯಾಪ್ತಿ | ಯಾವುದೂ ಇಲ್ಲ |
| ತೆಗೆದುಹಾಕಲಾದ ವಿಧಾನಗಳು ಮತ್ತು ಅಸಮ್ಮತಿಗೊಂಡ Logging | ಸರಿ | ಸರಿ | ಉಲ್ಲೇಖ ಕಾರ್ಡ್‌ನಲ್ಲಿನ ಲಾಗ್-ಮಟ್ಟದ ಟಿಪ್ಪಣಿ; `ping` ಮತ್ತು `logging/setLevel` ಹಿಂತಿರುಗುತ್ತದೆ `404` ಜೊತೆಗೆ `-32601` ನಲ್ಲಿ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ಯಾವುದೂ ಇಲ್ಲ |
| MCP ಹಂತದಲ್ಲಿನ ಟ್ರೇಸ್ ಪ್ರಸರಣ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | W3C `traceparent`/`tracestate`/`baggage` ಗೇಟ್‌ವೇ ಪರೀಕ್ಷೆಗಳಲ್ಲಿನ ದೃಢೀಕರಣಗಳು; ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳಾದ್ಯಂತ ಪರಸ್ಪರ ಸಂಬಂಧಿತ ಟ್ರೇಸ್‌ಗಳು [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ಯಾವುದೇ exporter backend ಅನ್ನು ಚಲಾಯಿಸಲಾಗುವುದಿಲ್ಲ |
| MRTR ಮತ್ತು `resultType` | ಸರಿ | ಸರಿ | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) ತಿಳಿಯದ ಮೌಲ್ಯವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ ಮತ್ತು “ಇಲ್ಲದಿರುವುದು ಎಂದರೆ ಪೂರ್ಣ” ಎಂಬುದನ್ನು ಹಿಂದಿನ peers‌ಗಳಿಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| URL-ಮೋಡ್ elicitation | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ನಿಖರ ಗಮ್ಯಸ್ಥಾನ, ಸಮ್ಮತಿ, ಪೂರ್ವಪಡೆಯುವಿಕೆ ಇಲ್ಲ, frames‌ನಲ್ಲಿ ರಹಸ್ಯವಿಲ್ಲ, ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಮರುಪ್ರಯತ್ನ, `elicitation/complete`ಇಲ್ಲ; Java ಸಮಾನತೆ [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ಯಾವುದೇ browser ಅನ್ನು ಪ್ರಾರಂಭಿಸಲಾಗುವುದಿಲ್ಲ; ಗಮ್ಯಸ್ಥಾನವು loopback fixture ಆಗಿದೆ |
| Roots/ಹೊಂದಾಣಿಕೆಯ ಪರಿಕಲ್ಪನೆಗಳಾಗಿ Sampling | ಸರಿ | ಸರಿ | [3.14](../03-GettingStarted/14-sampling/README.md) ತನ್ನ URL ಮತ್ತು redirect ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) ಸ್ಪಷ್ಟವಾದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಮೊದಲು ನೀಡುತ್ತದೆ; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “ಮಾದರಿಯನ್ನು ನೇರವಾಗಿ ಕರೆಯಿರಿ” ಎಂಬುದಾಗಿದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| ಸಾಮಾನ್ಯ extension ಮಾತುಕತೆ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | ಇದರಲ್ಲಿನ extension ಜೊತೆಗೆ ಮತ್ತು ಇಲ್ಲದೆ ಒಂದೇ ವಿನಂತಿ [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ಮತ್ತು [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA ಬೆಂಬಲವಿಲ್ಲದಾಗಿನ ಪರ್ಯಾಯ | ಯಾವುದೂ ಇಲ್ಲ |
| Extension ಬಿಡುಗಡೆ ನೀತಿ | ಹಳೆಯದು | ಸರಿ | Experimental, Beta ಮತ್ತು Stable; ಹಾಗೆಯೇ package, wire ಮತ್ತು host ಬೆಂಬಲದ ಕುರಿತು [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಯಾವುದೂ ಇಲ್ಲ |
| Async Tasks | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md): ಆಯ್ಕೆಯಾಗಿ ಸಕ್ರಿಯಗೊಳಿಸುವುದು, ತಕ್ಷಣದ ಕಾರ್ಯ ಮತ್ತು task ನಡುವಿನ ವ್ಯತ್ಯಾಸ, ಮರುಪ್ರಾರಂಭ, jitter ಜೊತೆಗೆ polling, `tasks/update`, ಅಂತಿಮ ಫಲಿತಾಂಶ, ರದ್ದತಿ ಉದ್ದೇಶ, ತಪ್ಪಾದ caller; Python (21 ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks ನಿರ್ದಿಷ್ಟತೆಯನ್ನು ಇಲ್ಲಿ ನಿಗದಿಪಡಿಸಲಾಗಿದೆ `ext-tasks@cc9aaac`; TypeScript ಅಥವಾ Rust Tasks ಪ್ರಯೋಗಾಲಯವಿಲ್ಲ |
| MCP Apps | ಸರಿ | ಸರಿ | ಇದರಲ್ಲಿನ UI ಇಲ್ಲದ Host ಹೋಲಿಕೆ [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ಯಾವುದೂ ಇಲ್ಲ |
| Enterprise ನಿರ್ವಹಿತ ದೃಢೀಕರಣ ಮತ್ತು M2M extension | ಕಾಣೆಯಾಗಿದೆ | ಸರಿ | [Enterprise ಐಚ್ಛಿಕ ಪಾಠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ಏಳು HTTP ಸಂಭಾಷಣೆಗಳ ಪ್ರತಿಲಿಪಿಗಳು, Python (33 ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು TypeScript (13); ಮೂರು ವಿಭಿನ್ನ ಪ್ರೇಕ್ಷಕರು, ತಪ್ಪಾದ ಪ್ರೇಕ್ಷಕರನ್ನು ತಿರಸ್ಕರಿಸುವುದು ಮತ್ತು ಬೆಂಬಲವಿಲ್ಲದಾಗಿನ ಪರ್ಯಾಯ | ಸ್ಥಳೀಯ issuers ಮಾತ್ರ: ನೈಜ Entra ಮತ್ತು Okta, SAML assertions ಮತ್ತು fixture‌ನ `server/discover` ಪರಿಶೀಲಿಸದವು |
| Skills, Server Cards, Events | ಕಾಣೆಯಾಗಿದೆ | ಸರಿ | [ಹೋಲಿಕೆ ಪುಟ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) ಹಂತ ಮತ್ತು ದಿನಾಂಕದೊಂದಿಗೆ; ಇದರಲ್ಲಿನ ಒಂದು ಸೀಮಿತ ಐಚ್ಛಿಕ ಪಾಠ [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 ಪರೀಕ್ಷೆಗಳು); ಇದರಲ್ಲಿನ card ಮತ್ತು skill ಪರಿಶೀಲನೆಗಳು [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills ಅನ್ನು host ಬದಿಯಲ್ಲಿ ಮಾತ್ರ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ |
| OAuth, ಸಂಪನ್ಮೂಲ metadata, CIMD/DCR | ಸರಿ | ಸರಿ | ಇದರಲ್ಲಿನ ನೋಂದಣಿ ಕ್ರಮವನ್ನು ತಿಳಿಸಲಾಗಿದೆ [ಭದ್ರತೆ](../02-Security/README.md); DCR ಪರ್ಯಾಯ ಪರೀಕ್ಷೆಯನ್ನು ಉಳಿಸಲಾಗಿದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| RFC 9207 ಮಿಶ್ರಣ ಪರಿಶೀಲನೆಗಳು | ಸರಿ | ಸರಿ | ಪಾಠವು ಇದಕ್ಕೆ ಲಿಂಕ್ ಮಾಡುತ್ತದೆ `flow.test.ts` ಪ್ರಕರಣವನ್ನು ಮತ್ತು ಮೂರು issuers‌ಗಳನ್ನು ಹೆಸರಿಸುತ್ತದೆ | ಯಾವುದೂ ಇಲ್ಲ |
| Scopes ಮತ್ತು ಹಂತೋನ್ನತಿ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | Scopes‌ಗಳ ಒಕ್ಕೂಟ, ಮಿತಿಗೊಳಿಸಿದ ಮರುಪ್ರಯತ್ನಗಳು, ನಿರಾಕರಣೆಯಾದರೂ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರವೇಶ ಉಳಿಯುತ್ತದೆ: ಗೇಟ್‌ವೇ ಹಂತೋನ್ನತಿ ಪರೀಕ್ಷೆಗಳು | PKCE browser ಹರಿವು ಇಲ್ಲ (ಪರಿಶೀಲಿಸದ) |
| Refresh tokens ಮತ್ತು ಮಾರ್ಗ-ಆಧಾರಿತ issuer ಅನ್ವೇಷಣೆ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | Enterprise ಪರೀಕ್ಷೆಗಳಲ್ಲಿನ ಮಾರ್ಗ ಹೊಂದಿರುವ issuer ಅನ್ವೇಷಣೆಯ ಕ್ರಮ ಮತ್ತು ನಿರಾಕರಿಸಲಾದ refresh token; ಇವೆರಡೂ ಪ್ರವೇಶವನ್ನು ವಿಸ್ತರಿಸುವುದಿಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ |
| Token passthrough, deputy, SSRF, handle ಕಳವು | ಸರಿ | ಸರಿ | ಆಧುನಿಕ endpoints‌ಗಾಗಿ “State-handle hijacking” [ಭದ್ರತೆ](../02-Security/README.md) | ಯಾವುದೂ ಇಲ್ಲ |
| Tool ವಿಷಪ್ರಯೋಗ, ಒಳಸೇರಿಸಿದ tool ಔಟ್‌ಪುಟ್, ಪೂರೈಕೆ ಸರಪಳಿ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | ಇದರಲ್ಲಿನ offline gate [ಅನ್ವೇಷಣೆ-ಮತ್ತು-ವಿಶ್ವಾಸ](../06-CommunityContributions/discover-vs-trust/README.md): ಬದಲಾದ ವಿವರಣೆಗೆ ಹೊಸ ಅನುಮೋದನೆ ಅಗತ್ಯ, ಔಟ್‌ಪುಟ್ ದತ್ತಾಂಶವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ; tool-ವಿನ್ಯಾಸ ಪರಿಶೀಲನೆಗಳು | ಯಾವುದೂ ಇಲ್ಲ |
| Registry/ಅನ್ವೇಷಣೆ/ಪ್ರಕಟಣೆ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | ಸ್ಥಳೀಯ `server.json` ನಿಗದಿಪಡಿಸಿದ schema ವಿರುದ್ಧ ಮೌಲ್ಯೀಕರಿಸಲಾಗಿದೆ; package ಗುರುತು ಮತ್ತು namespace ಹೊಂದಾಣಿಕೆ ಮಾಡಲಾಗಿದೆ; ಸಾರ್ವಜನಿಕ ಸಲ್ಲಿಕೆ ಇಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ |
| Inspector, contracts ಮತ್ತು regression | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | [`conformance.yml`](../../../.github/workflows/conformance.yml) ಈಗ 32 ಅಗತ್ಯ SDK client ಸನ್ನಿವೇಶಗಳು ಮತ್ತು 37 ಅಗತ್ಯ fixture-server ಸನ್ನಿವೇಶಗಳು, ಉಳಿಸಿಕೊಂಡ wire ದಾಖಲೆಗಳು, ಹಾಗೂ ಎರಡೂ ಪಾತ್ರಗಳಿಗೆ ನಿಖರ-ವಿಫಲತೆ ಋಣಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳನ್ನು ಒಳಗೊಂಡಿದೆ; [ಅನುಸರಣಾ ಫಲಿತಾಂಶಗಳು](#conformance-follow-up-december-5) | ಅಧಿಕೃತ server‌ನಲ್ಲಿ 29 ಪರಿಶೀಲನೆಗಳು ಹೀಗೆ ಗುರುತಿಸಲ್ಪಟ್ಟಿವೆ `not implemented in lesson scope`; fixture‌ನ ದೋಷರಹಿತ ಫಲಿತಾಂಶವು ಅದಕ್ಕೆ ಪ್ರಮಾಣಪತ್ರ ನೀಡುವುದಿಲ್ಲ. ಒಂದು upstream client mock ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ legacy ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ; ಈ driver ಬೆಂಬಲಿಸದ ಏಳು ಮಾಹಿತಿ ಸನ್ನಿವೇಶಗಳಿವೆ. Inspector 2.17.0 ಪರಿಶೀಲಿಸದ ಸ್ಥಿತಿಯಲ್ಲಿದೆ |
| Scale-out, serverless ಮತ್ತು ವೆಚ್ಚ/ವಿಳಂಬ | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | [ಎರಡು-replica ಪ್ರಯೋಗಾಲಯ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಗಳು, ಹಂಚಿದ store, ಮರುಬಳಕೆಯ replica, ವಿಳಂಬ ಮತ್ತು ಪರಸ್ಪರ ಸಂಬಂಧಿತ ಟ್ರೇಸ್‌ಗಳು (7 ಪರೀಕ್ಷೆಗಳು) | ACA deployment ಐಚ್ಛಿಕ ಪಾಠವಾಗಿದೆ; ಇದನ್ನು ಚಲಾಯಿಸಲಾಗಿಲ್ಲ (ಪರಿಶೀಲಿಸದ; ಪಾವತಿಸಬೇಕಾದದ್ದು) |
| Tool ವಿನ್ಯಾಸ ಮತ್ತು ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು | ಮೇಲ್ಮಟ್ಟದ | ಸರಿ | [Tool ವಿನ್ಯಾಸ](../08-BestPractices/tool-design/README.md) (37 ಪರೀಕ್ಷೆಗಳು): array ಮತ್ತು scalar ಔಟ್‌ಪುಟ್‌ಗಳು, schema ವೈಫಲ್ಯ, ಮಿತಿಗೊಳಿಸಿದ ಸಂಯೋಜನೆ, ಸ್ಥಳೀಯ ಬಳಕೆಗೆ ಮಾತ್ರ `$ref` | ಮಾದರಿಯ tool ಆಯ್ಕೆಯು ನೇರ ಮಾದರಿಯಲ್ಲ, ನಿರ್ಣಾಯಕ stub ಅನ್ನು ಬಳಸುತ್ತದೆ |
| ಖಾಲಿ pagination cursor | ಸರಿ | ಸರಿ | ಖಾಲಿ ಮತ್ತು ಬಿಟ್ಟುಹೋದ cursor‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಪರೀಕ್ಷಿಸಲಾಗಿದೆ [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ಯಾವುದೂ ಇಲ್ಲ |
| ಭಾಷೆಗಳಾದ್ಯಂತ ವಲಸೆ | ಅಸಂಗತ | ಸರಿ | ಒಂದು [ಹಂಚಿದ wire ಸಂಭಾಷಣೆ](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [ಕಾರ್ಡ್‌ಗಳು](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ಪ್ರತಿ ಭಾಷೆಗೆ; [ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) ಜೊತೆಗೆ [ದಿನಾಂಕಿತ Learn ದಾಖಲಾತಿಗಳು](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ಮತ್ತು ನಿರೀಕ್ಷಿತ ಬೆಂಬಲವಿಲ್ಲದ ಆಧುನಿಕ probe | Go ಮತ್ತು Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿಗಳು ಮಾತ್ರ; Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ revisions ಪರಿಶೀಲಿಸದ ಸ್ಥಿತಿಯಲ್ಲಿವೆ |
| ಕೊಡುಗೆದಾರರ ಮಾರ್ಗದರ್ಶನ ಮತ್ತು ಸಾಕ್ಷ್ಯದ ಇತ್ತೀಚಿನತನ | ಹಳೆಯದು | ಸರಿ | [AGENTS.md](../AGENTS.md) 00–12 ಅನ್ನು ಬಳಸುತ್ತದೆ, C ಯ# 2.4.1 ಸಾಲು ಮತ್ತು ಸ್ಪಷ್ಟವಾದ supersession ನಿಯಮವನ್ನು | ಯಾವುದೂ ಇಲ್ಲ |

## ನಿಯಮಾತ್ಮಕ ಪರಿಶೀಲನಾ ಪಟ್ಟಿಯ ವ್ಯಾಪ್ತಿ

| ಪರಿಶೀಲನಾ ಪಟ್ಟಿ ಅಂಶ | ಪಾಠ | ಪರೀಕ್ಷೆ | ಫಲಿತಾಂಶ |
| --- | --- | --- | --- |
| M1 ಯಾವುದೇ sessions ಇಲ್ಲ; handles ಅನುಮತಿಯನ್ನು ನೀಡುವುದಿಲ್ಲ | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ಭದ್ರತೆ](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller Bಗೆ caller Aಯ handle ಬಳಕೆ ನಿರಾಕರಿಸಲಾಗಿದೆ); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M2 initialize ಇಲ್ಲ; ಪ್ರತಿ ವಿನಂತಿಗೆ `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ಮೊದಲ server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M3 `server/discover`; stdio probe ನಿಯಮಗಳು | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ಮತ್ತು ports | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (Python) |
| M5 ಇಲ್ಲ `ping`/`logging/setLevel`; ಪ್ರತಿ ವಿನಂತಿಗೆ `logLevel` | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M6 Tasks ಆಯ್ಕೆಯಾಗಿ ಸಕ್ರಿಯ; get/ನವೀಕರಿಸು/ರದ್ದುಮಾಡು | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M7 MRTR `input_required`, ಹೊಸ ID, opaque ಮತ್ತು ಮಿತಿಗೊಳಿಸಿದ ಸ್ಥಿತಿ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M8 `resultType`; ತಿಳಿಯದದ್ದನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ; ಹಳೆಯ peers‌ಗಳಿಗೆ ಮಾತ್ರ ಇಲ್ಲದಿರುವುದು ಅನ್ವಯಿಸುತ್ತದೆ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| M9 SSE ಪುನರಾರಂಭವಿಲ್ಲ; ಹೊಸ ID; ಅಪ್ಲಿಕೇಶನ್-ಮಟ್ಟದ replay ಸುರಕ್ಷತೆ | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m1 Extension ಮಾತುಕತೆ | [Tasks ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ಐಚ್ಛಿಕ ಪಾಠ](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m2 W3C trace ಕೀಗಳು `_meta` | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [ಎರಡು replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m3 ನಿರ್ಣಾಯಕ `tools/list` ಕ್ರಮ | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ರುಜುವಾತುಗಳಲ್ಲ | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗಾಲಯ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m5 `ttlMs`/`cacheScope`; ಖಾಸಗಿ caches; TTL ಎಂದರೆ polling ಅಲ್ಲ | [Caching ಪ್ರಯೋಗಾಲಯ](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m6 ಕಾಣೆಯಾದ ಸಂಪನ್ಮೂಲ `-32602`; ಹಳೆಯದನ್ನು ಸ್ವೀಕರಿಸು `-32002` | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; ಸ್ವೀಕರಿಸುವುದು `-32002` ಕಲಿಸಲಾಗುತ್ತದೆ (ಹಳೆಯ resource server fixture ಇಲ್ಲ) |
| m7 RFC 9207 `iss` | [ಭದ್ರತೆ](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; enterprise ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m8 DCR `application_type` | [ಭದ್ರತೆ](../02-Security/README.md), [enterprise ಸಂಭಾಷಣೆ 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR ಪರೀಕ್ಷೆ; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m9 issuer ಆಧಾರಿತವಾಗಿ ಗುರುತಿಸಲಾದ Credentials | [ಭದ್ರತೆ](../02-Security/README.md) | `flow.test.ts`; enterprise Python ಮತ್ತು TypeScript ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m10 JSON Schema 2020-12; ಯಾವುದೇ JSON ಮೌಲ್ಯ; ನೆಟ್‌ವರ್ಕ್ ಇಲ್ಲ `$ref`; ಮಿತಿಗೊಳಿಸಿದ ಸಂಯೋಜನೆ | [ಪರಿಕರ ವಿನ್ಯಾಸ](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 ಔಟ್‌ಪುಟ್-ಸ್ಕೀಮಾ ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m11 ಇಲ್ಲ `elicitation/complete`; ಸೂಕ್ಷ್ಮ ಇನ್‌ಪುಟ್‌ಗಾಗಿ URL ಮೋಡ್ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| m12 ದೋಷ ಹಂಚಿಕೆ | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` ಗೇಟ್‌ವೇ, `-32021` ಕಾರ್ಯಗಳು, `-32022` 3.17 | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; "ಎಂದಿಗೂ ಹೊರಡಿಸಬೇಡಿ `-32002` ಅಥವಾ `-32042`" ಎಂದು ಬೋಧಿಸಲಾಗಿದೆ |
| D1 Roots, Sampling, ಪ್ರೋಟೋಕಾಲ್ ಲಾಗಿಂಗ್ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: ನಲ್ಲಿ ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್ ನಿರಾಕರಣೆ `test_advanced.py`; ಪ್ರತಿ ವಿನಂತಿಗೆ `logLevel` ನಲ್ಲಿ [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; 2027-07-28 ಅರ್ಹತಾ ದಿನಾಂಕವನ್ನು ಬೋಧಿಸಲಾಗಿದೆ, ತೆಗೆದುಹಾಕುವ ಭರವಸೆಯಲ್ಲ |
| D2 ಹಳೆಯ HTTP+SSE | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಪಾರಂಪರಿಕ bare `404` ನಲ್ಲಿ `05-AdvancedTopics/tests/conftest.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ಯಾವುದೂ ಇಲ್ಲ | ಬೋಧಿಸಲಾಗಿದೆ: ಪ್ರಸ್ತುತ ಯಾವುದೇ ಮಾದರಿ Sampling ಕಳುಹಿಸುವುದಿಲ್ಲ |
| D4 DCR ಹೊಂದಾಣಿಕೆ ಮಾತ್ರ | [ಭದ್ರತೆ](../02-Security/README.md) | DCR fallback ಪರೀಕ್ಷೆಯನ್ನು ಉಳಿಸಲಾಗಿದೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| PR 2710 ಸಂಖ್ಯಾತ್ಮಕ ಮಿತಿಗಳು | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಯಾವುದೂ ಇಲ್ಲ | ರನ್‌ಟೈಮ್ ಮೇಲ್ಮೈ ಇಲ್ಲದ ಸ್ಕೀಮಾ ಜನರೇಟರ್ ಸರಿಪಡಿಸುವಿಕೆ ಎಂದು ಬೋಧಿಸಲಾಗಿದೆ |
| SEP-2596 ಜೀವನಚಕ್ರ, SEP-1850 ಪ್ರಕ್ರಿಯೆ | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md) | ಯಾವುದೂ ಇಲ್ಲ | RPCಗಳಾಗಿ ಅಲ್ಲ, ಪ್ರಕ್ರಿಯೆಯಾಗಿ ಬೋಧಿಸಲಾಗಿದೆ |
| SEP-2207 ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೈ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ನಿರಾಕರಿಸಿದ ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಪರೀಕ್ಷೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| SEP-2350 ಸ್ಕೋಪ್ ಸಂಗ್ರಹಣೆ | [ಗೇಟ್‌ವೇ ಪ್ರಯೋಗ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ಹಂತ-ಏರಿಕೆ ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| SEP-2351 AS ಮೆಟಾಡೇಟಾ ಕ್ರಮ | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೈ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ಪಥವಿರುವ issuer ಪರೀಕ್ಷೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| PR 2463 ಪಟ್ಟಿ = ಅಧಿಕೃತ ಸೆಟ್; ಖಾಲಿಯಾಗಿರಬಹುದು | [2026-07-28 ಮಾರ್ಗದರ್ಶಿ](../01-CoreConcepts/mcp-2026-07-28.md), [ಕ್ಯಾಶಿಂಗ್ ಪ್ರಯೋಗ](../04-PracticalImplementation/caching/README.md) | ಕರೆದವರ ಬದಲಾವಣೆ `test_caching.py` | ಬೋಧಿಸಲಾಗಿದೆ; ಪ್ರತಿ-ಕರೆದವರ ಪಟ್ಟಿಗಳನ್ನು ಅಭ್ಯಾಸ ಮಾಡಲಾಗಿದೆ, ಖಾಲಿ ಅಧಿಕೃತ ಪಟ್ಟಿಯನ್ನು ಮಾಡಿಲ್ಲ |
| ಪುಟೀಕರಣ: ಖಾಲಿ ಕರ್ಸರ್, ಒಂದು ಸ್ಕೋಪ್, ಜಿಟ್ಟರ್/ಬ್ಯಾಕ್‌ಆಫ್ | [ಪುಟೀಕರಣ](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| ರದ್ದುಗೊಳಿಸುವಿಕೆ ಮತ್ತು HTTP ಫ್ರೇಮಿಂಗ್ | [ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ಖಾಲಿ) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| SSE ಕೀಪ್-ಅಲೈವ್‌ಗಳು, `X-Accel-Buffering: no` | [ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| stdio ಜೀವಿತಾವಧಿ, ಸ್ಥಗಿತಗೊಳಿಸುವಿಕೆ, ವಿನಂತಿ-ID ವಿಶಿಷ್ಟತೆ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [ರಿಯಲ್‌ಟೈಮ್](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin ಮುಚ್ಚುವಿಕೆ ಪರೀಕ್ಷೆಗಳು; ವಿನಂತಿ-ID ಪರೀಕ್ಷೆ [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| ಫಾರ್ಮ್‌ಗಳಲ್ಲಿ ರಹಸ್ಯಗಳಿಲ್ಲ; Roots ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ; ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಳು 100ಕ್ಕೆ ಸೀಮಿತ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ಫ್ರೇಮ್‌ನಲ್ಲಿನ ರಹಸ್ಯ ಪರೀಕ್ಷೆಗಳು `test_url_mode.py` | ಫಾರ್ಮ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; 100 ಮಿತಿಯನ್ನು ಬೋಧಿಸಲಾಗಿದೆ (ಯಾವುದೇ ಕೋರ್ಸ್ ಮಾದರಿಯು ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ) |
| SEP-2484 ಒಂದು SEP ಗೇಟ್ | [Conformance README](../.github/conformance/README.md) | ಯಾವುದೂ ಇಲ್ಲ | ಬೋಧಿಸಲಾಗಿದೆ |
| ವಿಸ್ತರಣೆ: Apps (ಸ್ಥಿರ) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ಈಗಿರುವ Apps ಹೋಸ್ಟ್ ಪ್ರಾಜೆಕ್ಟ್ | UI ಇಲ್ಲದ ಹೋಸ್ಟ್ ಹೋಲಿಕೆಯೊಂದಿಗೆ ಬೋಧಿಸಲಾಗಿದೆ |
| ವಿಸ್ತರಣೆ: EMA, Client Credentials (ಸ್ಥಿರ) | [ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೈ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (ಸ್ಥಳೀಯ issuers) |
| ವಿಸ್ತರಣೆ: Tasks (ಬೀಟಾ) | [Tasks ಪ್ರಯೋಗ](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ಕಾರ್ಯ ID ಆಗಿದೆ; ರದ್ದುಗೊಳಿಸುವುದು ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ |
| ವಿಸ್ತರಣೆ: Skills, Server Cards, Events (ಬೀಟಾ) | [ಹೋಲಿಕೆ ಪುಟ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (ಆಯ್ಕೈ) |
| ವಿಸ್ತರಣೆ: ಪ್ರಾಯೋಗಿಕ | [ಹೋಲಿಕೆ ಪುಟ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ಯಾವುದೂ ಇಲ್ಲ | ಬೋಧಿಸಲಾಗಿದೆ: ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಪಿನ್ ಮಾಡಿ, ಆಯ್ಕೈಗಳು ಮಾತ್ರ |

## ಬದಲಾವಣೆಗಳ ಸಾರಾಂಶ

| ಸಂಕ್ಷಿಪ್ತ ವಿಭಾಗ | ವಿಷಯ | ಏನು ಬದಲಾಗಿದೆ | ಫೈಲ್‌ಗಳು | ಪರೀಕ್ಷೆಗಳು | ಫಲಿತಾಂಶ |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ಕೊರತೆ 1: ಖಾಸಗಿ ಕ್ಯಾಶಿಂಗ್ | ಎರಡು ಪ್ರಿನ್ಸಿಪಲ್‌ಗಳ ಕ್ಯಾಶ್ ಕ್ಲೈಂಟ್; ಒಂದು `listChanged` ಅಮಾನ್ಯಗೊಳಿಸುವಿಕೆ; MRTR ಅನ್ನು ಎಂದಿಗೂ ಕ್ಯಾಶ್ ಮಾಡುವುದಿಲ್ಲ | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ಉತ್ತೀರ್ಣ |
| §1, §6.2 | ಕೊರತೆ 2: ಆಲಿಸುವಿಕೆ ಮತ್ತು ಚೇತರಿಕೆ | ಎರಡು ಸೆರೆಹಿಡಿದ ಸ್ಟ್ರೀಮ್‌ಗಳು, ಮರು-ಆಲಿಸುವಿಕೆ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯೊಂದಿಗೆ ಪಾಠ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ಉತ್ತೀರ್ಣ |
| §1, §6.3 | ಕೊರತೆ 3: ಶಾಶ್ವತ Tasks | Python ಮತ್ತು Cಯಲ್ಲಿ Tasks ಪ್ರಯೋಗ# (2.4.1 Tasks ಪ್ಯಾಕೇಜ್) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ಉತ್ತೀರ್ಣ |
| §1, §6.5 | ಕೊರತೆ 4: ಗೇಟ್‌ವೇ | `x-mcp-header` ಪ್ರತಿಬಿಂಬಿಸುವಿಕೆ, ದೃಢೀಕೃತ ನೀತಿ, ಹಂತ-ಏರಿಕೆ ಮತ್ತು W3C ಟ್ರೇಸ್ | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ಉತ್ತೀರ್ಣ |
| §1, §6.7 | ಕೊರತೆ 5: ವಲಸೆ ಗೇಟ್ | ಐದು ಭಾಷೆಗಳಲ್ಲಿ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳೊಂದಿಗೆ ಪಾಠ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ಉತ್ತೀರ್ಣ |
| §2 | SDK ವಲಸೆ ಕಾರ್ಡ್‌ಗಳು | TypeScript, Python, C#, Rust ಮತ್ತು Java ಕಾರ್ಡ್‌ಗಳು; Go/Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿ; ಶ್ರೇಣಿ ಮತ್ತು ಟೂಲಿಂಗ್ ಟಿಪ್ಪಣಿಗಳು | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | ಪಾಠ 3.20 ಸೂಟ್‌ಗಳು | ಉತ್ತೀರ್ಣ |
| §2, §4 | C# 2.4.1 | ರಿಗ್ರೆಶನ್ ರನ್‌ಗಳ ನಂತರ ಪಿನ್‌ಗಳನ್ನು 2.4.0ರಿಂದ ಬದಲಾಯಿಸಲಾಗಿದೆ; Tasks ಪ್ಯಾಕೇಜ್ ಸೇರಿಸಲಾಗಿದೆ | `.csproj` modules 03–05ರಲ್ಲಿರುವ ಫೈಲ್‌ಗಳು | NuGet ಸೂಟ್‌ಗಳು | ಉತ್ತೀರ್ಣ |
| §3 | ಕೊರತೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಸಾಲುಗಳು | ಉಳಿದ ಟಿಪ್ಪಣಿಗಳೊಂದಿಗೆ ಈಗ ಎಲ್ಲಾ 36 ಸಾಲುಗಳು OK | ನೋಡಿ [ಕೊರತೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್](#updated-gap-matrix) | ಪಟ್ಟಿಯಂತೆ | ಉತ್ತೀರ್ಣ |
| §4 | 3.18 ಸಿದ್ಧತಾ ಪ್ರೋಬ್ | ಪ್ರೋಬ್ ನೈಜ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ ಕಾಯುತ್ತದೆ; ಯಾವುದೇ ದೃಢೀಕರಣವನ್ನು ದುರ್ಬಲಗೊಳಿಸಿಲ್ಲ | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 ರನ್ | ಉತ್ತೀರ್ಣ |
| §4 | Java ಮತ್ತು Rust ಸಮಾನತೆ | ಕೋರ್-ಮಾತ್ರ Java 3.17/3.18 ಫಿಕ್ಚರ್‌ಗಳು ಮತ್ತು Java 3.20 ಹಳೆಯ-ಪೀರ್ ಪೋರ್ಟ್; Discover ಆಯ್ಕೆಯೊಂದಿಗೆ Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven ಮತ್ತು Cargo ಸೂಟ್‌ಗಳು | ಉತ್ತೀರ್ಣ |
| §4 | ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಯ ಕುರಿತ ಎಚ್ಚರಿಕೆಗಳು | ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನ ಪರಿಷ್ಕರಣೆ ದೃಢೀಕರಿಸಲ್ಪಟ್ಟಿಲ್ಲ ಎಂದು Foundry ಪುಟಗಳು ತಿಳಿಸುತ್ತವೆ | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ಯಾವುದೂ ಇಲ್ಲ (ಗದ್ಯ) | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | ಹಳೆಯ ನ್ಯಾವಿಗೇಶನ್ ಲೇಬಲ್‌ಗಳನ್ನು ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ, URLಗಳನ್ನು ಉಳಿಸಲಾಗಿದೆ; ಜೀವನಚಕ್ರದ ವಾಕ್ಯಗಳನ್ನು ಮರುಬರೆಯಲಾಗಿದೆ | ಪಾಠದ READMEಗಳು | ಯಾವುದೂ ಇಲ್ಲ (ಗದ್ಯ) | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §5 | ರಿಯಲ್‌ಟೈಮ್ ಮತ್ತು ಸೈಡ್‌ಕಾರ್ಡ್‌ಗಳು | "ನಂತರ ಮತ್ತೆ ಕೇಳಿ", "ಬದಲಾದಾಗ ತಿಳಿಸಿ", "ಹೇಗೆ ನಡೆಯುತ್ತಿದೆ ಎಂದು ತಿಳಿಸಿ" — ಪಕ್ಕಪಕ್ಕದಲ್ಲಿ; ಪ್ರತಿ ಒಂದಕ್ಕೂ ಒಂದು ವೈಫಲ್ಯ ಟ್ರೇಸ್ | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ಉತ್ತೀರ್ಣ |
| §6.4 | URL-ಮೋಡ್ ಒಪ್ಪಿಗೆ | ಫಾರ್ಮ್ ವಿರುದ್ಧ URL ಮೋಡ್, ನಿಖರ ಗಮ್ಯಸ್ಥಾನ, ಒಪ್ಪಿಗೆ, ಮುಂಚಿತವಾಗಿ ಪಡೆಯದಿರುವುದು, ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಮರುಪ್ರಯತ್ನ | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ಉತ್ತೀರ್ಣ |
| §6.6 | Discover ಎಂದರೆ ವಿಶ್ವಾಸವಲ್ಲ | Registry, Server Cards, `server/discover` ಮತ್ತು `tools/list` ಹೋಲಿಸಲಾಗಿದೆ; ಸ್ಥಳೀಯ `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ಉತ್ತೀರ್ಣ |
| §6.8 | ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೈ | ಬಳಕೆದಾರರ ನಿಯೋಜನೆ, M2M, EMA ID-JAG, ಮೂರು ಪ್ರೇಕ್ಷಕರು, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ಉತ್ತೀರ್ಣ |
| §6.9 | ಎರಡು ಪ್ರತಿಕೃತಿಗಳು | ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಗಳು, ಹಂಚಿದ ಸ್ಟೋರ್, ಮರುಬಳಕೆಯಾದ ಪ್ರತಿಕೃತಿ, ಲೇಟೆನ್ಸಿ ಮತ್ತು ಟ್ರೇಸ್‌ಗಳು | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ಉತ್ತೀರ್ಣ; ACA ಪರಿಶೀಲಿಸದಿರುವುದು |
| §3 | ಪರಿಕರ ವಿನ್ಯಾಸ | ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು ಮತ್ತು ಸ್ಕೀಮಾ ಸುರಕ್ಷತೆ | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ಉತ್ತೀರ್ಣ |
| §3 | ಬೀಟಾ ವಿಸ್ತರಣೆಗಳು | ಹಂತ-ಲೇಬಲ್ ಇರುವ ಹೋಲಿಕೆ ಮತ್ತು ಒಂದು Events ಆಯ್ಕೈ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ಉತ್ತೀರ್ಣ |
| §3, §7 | Conformance ಗೇಟ್ | ಪಿನ್ ಮಾಡಿದ ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ ಸೂಟ್‌ಗಳು; ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು; ಸ್ಟ್ರೀಮಿಂಗ್/ಗುರುತು/ಅಧಿಕೃತ ಸರ್ವರ್‌ನಲ್ಲಿ ಮೂಲದ ದುರಸ್ತಿ | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [ಗೇಟ್‌ವೇ](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು, 37 ಫಿಕ್ಚರ್-ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳು, ಎರಡೂ ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು ಮತ್ತು ಗೇಟ್‌ವೇ ರಿಗ್ರೆಶನ್ ಪರೀಕ್ಷೆಗಳು | ಫಿಕ್ಚರ್‌ಗಳು ದೋಷವಿಲ್ಲದೆ ಉತ್ತೀರ್ಣ; ಪಾಠದ ಮಾದರಿಯಲ್ಲಿ ಸ್ಪಷ್ಟವಾಗಿ ವ್ಯಾಪ್ತಿ ಸೂಚಿಸಿದ 29 ಮೂಲಭೂತ ಪರಿಶೀಲನೆಗಳು ಉಳಿದಿವೆ |
| §7 ನಂತರ | ದಿನಾಂಕವಿರುವ ದೂರಸ್ಥ ಅವಲೋಕನಗಳು | ನಿರಾಕರಿಸಲಾದ ಜುಲೈ discovery ಪ್ರೋಬ್ ಮತ್ತು ಸ್ವತಂತ್ರವಾಗಿ ಆಯ್ದ ಹಳೆಯ ಸಂಪರ್ಕವು 2025-06-18 ಅನ್ನು ಮಾತುಕತೆಯಲ್ಲಿ ನಿಗದಿಪಡಿಸಿದುದನ್ನು ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ; ರುಜುವಾತುಗಳು ಅಥವಾ ಟೂಲ್ ಕರೆಗಳಿಲ್ಲ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ಐದು `RemoteObservationTests` 25-ಪರೀಕ್ಷೆಗಳ ವಲಸೆ ಸೂಟ್‌ನಲ್ಲಿ; ಸ್ಥಳೀಯ ಪೀರ್‌ಗಳು ಮತ್ತು ಉಳಿಸಿಕೊಂಡ ಫ್ರೇಮ್‌ಗಳು ಮಾತ್ರ | ಉತ್ತೀರ್ಣ; ದೂರಸ್ಥ ಜುಲೈ ಬೆಂಬಲದ ಕುರಿತು ಯಾವುದೇ ದೃಢೀಕರಣವಿಲ್ಲ |
| §8 | ವ್ಯಾಪ್ತಿ | ಪ್ರತಿ ಪರಿಶೀಲನಾ ಪಟ್ಟಿಯ ಅಂಶವನ್ನು ಮ್ಯಾಪ್ ಮಾಡಲಾಗಿದೆ | ನೋಡಿ [ವ್ಯಾಪ್ತಿ](#coverage-of-the-normative-checklist) | ಪಟ್ಟಿಯಂತೆ | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §0.7 | ಕೊಡುಗೆದಾರರ ಮಾರ್ಗದರ್ಶನ | 00–12 ವ್ಯಾಪ್ತಿ, ದಿನಾಂಕವಿರುವ SDK ಪಟ್ಟಿ, ಬದಲಿಗೊಳಿಸುವ ನಿಯಮ | [AGENTS.md](../AGENTS.md), [ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](../changelog.md) | ಯಾವುದೂ ಇಲ್ಲ (ಗದ್ಯ) | ಪೂರ್ಣಗೊಂಡಿದೆ |
| §10 | ಸಂಗ್ರಹಣೆಯ ಸರಿಪಡಿಸುವಿಕೆ | Bare `pytest` module 05ರಲ್ಲಿ module ಸೂಟ್ ಮಾತ್ರ ರನ್ ಮಾಡುತ್ತದೆ | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 ಉತ್ತೀರ್ಣ | ಉತ್ತೀರ್ಣ |

## ಪೂರ್ಣಗೊಳಿಸಿದಾಗಿನ ಮಾರ್ಗಸೂಚಿ ವ್ಯಾಖ್ಯಾನಗಳು

| ಹಂತ | ಪೂರ್ಣಗೊಳಿಸಿದಾಗಿನ ವ್ಯಾಖ್ಯಾನ | ಸ್ಥಿತಿ |
| --- | --- | --- |
| ಈಗ | ಕಲಿಯುವವರ ಹಾದಿಯಲ್ಲಿ ಸಾರ್ವತ್ರಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಥವಾ ಮೊದಲ-ಕರೆ ಎಂಬ ಹೇಳಿಕೆ ಇಲ್ಲ | ಪೂರೈಸಲಾಗಿದೆ: Inspector ಮತ್ತು client ಪಾಠಗಳನ್ನು ಮರುಬರೆದಿದೆ; ಹಂಚಿಕೆಯ transcript ಕಳುಹಿಸುತ್ತದೆ `tools/list` ಮೊದಲನೆಯದು |
| ಈಗ | ಕೀಲಿಗಳು ಪ್ರಿನ್ಸಿಪಲ್‌ಗಳ ನಡುವೆ ಹಂಚಿಕೊಂಡರೆ ಕ್ಯಾಶ್ ಪರೀಕ್ಷೆ ವಿಫಲವಾಗುತ್ತದೆ | ಪೂರೈಸಲಾಗಿದೆ: `test_caching.py` ವಿಭಜನೆ ಮತ್ತು caller-switch ಪರೀಕ್ಷೆಗಳು |
| ಈಗ | CI ನಿಖರ upstream ಆವೃತ್ತಿ, ಪರಿಷ್ಕರಣೆ ಮತ್ತು ಸನ್ನಿವೇಶವನ್ನು ಹೆಸರಿಸುತ್ತದೆ; ನಕಾರಾತ್ಮಕ ಫಿಕ್ಚರ್ ಕೆಲಸವನ್ನು ವಿಫಲಗೊಳಿಸುತ್ತದೆ | ಪೂರೈಸಲಾಗಿದೆ: `conformance.yml` ಆವೃತ್ತಿ, ಪರಿಷ್ಕರಣೆ ಮತ್ತು ಅಗತ್ಯಗಳ ಸೆಟ್ ಅನ್ನು ಪಿನ್ ಮಾಡುತ್ತದೆ; `broken_server.py` ವಿಫಲಗೊಳ್ಳುತ್ತದೆ `sep-2575`. [GitHub Actions ಪುರಾವೆ](#observed-github-actions) ಸೂಚಿಸಿದ ಪರಿಷ್ಕರಣೆಯಲ್ಲಿ |
| ಈಗ | .NET ಪ್ಯಾಚ್ ಮೌಲ್ಯಮಾಪನಗೊಂಡಿದೆ | ಪೂರೈಸಲಾಗಿದೆ: 2.4.1 ಪರಿಶೀಲಿಸಲಾಗಿದೆ ಮತ್ತು ಪಿನ್‌ಗಳನ್ನು ನವೀಕರಿಸಲಾಗಿದೆ |
| ಮುಂದಿನದು | ಎರಡು ಪ್ರತ್ಯೇಕ ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ದಾಖಲಿಸಲಾಗಿದೆ | ಪೂರೈಸಲಾಗಿದೆ: 3.19 ವೈರ್ ರೆಕಾರ್ಡರ್ |
| ಮುಂದಿನದು | ಕ್ಲೈಂಟ್ ಮರುಪ್ರಾರಂಭವಾದರೂ ಒಂದು ಕಾರ್ಯ ಉಳಿಯುತ್ತದೆ; ಸ್ಪಷ್ಟವಾಗಿ ಸಕ್ರಿಯಗೊಳಿಸದಿದ್ದರೆ Tasks ಬಳಸಲಾಗುವುದಿಲ್ಲ | ಪೂರೈಸಲಾಗಿದೆ: `test_tasks.py` |
| ಮುಂದಿನದು | ಹೆಡರ್/ಬಾಡಿಯ ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಗುರುತನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿದೆ | ಪೂರೈಸಲಾಗಿದೆ: ಗೇಟ್‌ವೇ ಪರೀಕ್ಷೆಗಳು |
| ಮುಂದಿನದು | ಯಾವುದೇ ಪರೀಕ್ಷೆಗೆ ಉತ್ಪಾದನಾ ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ | ಪೂರೈಸಲಾಗಿದೆ: ಸ್ಥಳೀಯ issuers, loopback peers ಮತ್ತು ಸ್ಥಿರಗೊಳಿಸಿದ ಡೇಟಾ ಮಾತ್ರ |
| ನಂತರ | ಪ್ರತಿಯೊಂದು ಕೋಶಕ್ಕೂ ಸಾಕ್ಷ್ಯ ಅಥವಾ UNVERIFIED ಕಾರಣವಿರುವ ಸಾಮರ್ಥ್ಯ ಮ್ಯಾಟ್ರಿಕ್ಸ್ | ಪೂರೈಸಲಾಗಿದೆ: [ಸಾಮರ್ಥ್ಯ ಮ್ಯಾಟ್ರಿಕ್ಸ್](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| ನಂತರ | ದಿನಾಂಕವಿರುವ ದೂರಸ್ಥ ಅವಲೋಕನಗಳು | ಸಾರ್ವಜನಿಕ Learn ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಪೂರೈಸಲಾಗಿದೆ: [UTC ದಿನಾಂಕವಿರುವ ಫ್ರೇಮ್‌ಗಳು ಮತ್ತು ಮರುಉತ್ಪಾದನೆ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ನಿರೀಕ್ಷಿತ ಬೆಂಬಲವಿಲ್ಲದ July ಪ್ರೋಬ್ ಅನ್ನು 2025-06-18 ಕ್ಯಾಟಲಾಗ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ. Foundry ಮತ್ತು ಸಂವಾದಾತ್ಮಕ ಹೋಸ್ಟ್‌ಗಳು UNVERIFIED ಆಗಿಯೇ ಉಳಿದಿವೆ |
| ನಂತರ | ಪ್ರಕಟಣೆಯ ಬಳಿಕ Beta ವಿಸ್ತರಣೆಗಳು ಮತ್ತು March 2027 ಗುರಿಯನ್ನು ಮರುಪರಿಶೀಲಿಸಿ | ಸಂಕ್ಷಿಪ್ತ ಸೂಚನೆಯಂತೆ ಟ್ಯಾಗ್ ಮಾಡಲಾದ ಸ್ಥಿರ ಪರಿಷ್ಕರಣೆ ಲಭ್ಯವಾಗುವವರೆಗೆ ಮುಂದೂಡಲಾಗಿದೆ |

### ಹೊಂದಾಣಿಕೆಗೊಳಿಸಿದ ಅನುಷ್ಠಾನ ಸ್ವೀಕಾರ

Now ಹಂತದ ಸರ್ವರ್ ಸ್ಮೋಕ್ ಗೇಟ್ §3ರ ಸಂಪೂರ್ಣ ಶಿಫಾರಸಾಗಿರಲಿಲ್ಲ. ಈ
ಮುಂದುವರಿದ ಕೆಲಸವು ಸನ್ನಿವೇಶ-ಆಧಾರಿತ SDK ಕ್ಲೈಂಟ್, ಅಗತ್ಯವಿರುವ ಎಲ್ಲ 32 ಕ್ಲೈಂಟ್
ಸನ್ನಿವೇಶಗಳು, ಪ್ರತ್ಯೇಕ ಕ್ಲೈಂಟ್ CI ಕೆಲಸ ಮತ್ತು ಉಳಿಸಿಕೊಂಡ ಫಲಿತಾಂಶಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ. ಈ
[ಹೊಂದಾಣಿಕೆಯ ಮಿತಿಗಳು](../.github/conformance/README.md#read-the-results-with-care)
ಇನ್ನೂ ಪೂರ್ಣ ಫಿಕ್ಸ್ಚರ್ ವ್ಯಾಪ್ತಿಯನ್ನು ಅಧಿಕೃತ ಬ್ಯಾಸ್ಕೆಟ್ ಸರ್ವರ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತವೆ; ಹಾಗೆಯೇ
ಬೆಂಬಲವಿಲ್ಲದ ಮಾಹಿತಿ ಸನ್ನಿವೇಶಗಳನ್ನು ಅಗತ್ಯ ವೈಫಲ್ಯಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತವೆ.

ಹಿಂದೆ ತೆರೆಯಲ್ಪಟ್ಟಿದ್ದ ಅನುಷ್ಠಾನ ನಮೂದುಗಳನ್ನು ಅವುಗಳ ಕಮಿಟ್‌ಗಳು
ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಸಾಕ್ಷ್ಯಗಳೊಂದಿಗೆ ಹೊಂದಾಣಿಕೆ ಮಾಡಲಾಗಿದೆ. ಬಳಕೆದಾರರ ಕೋರಿಕೆಯಂತೆ ಅನುವಾದ ಟ್ರ್ಯಾಕಿಂಗ್ ಅನ್ನು ಹೊರಗಿಡಲಾಗಿದೆ
ಏಕೆಂದರೆ ಅನುವಾದಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಲ್ಪಡುತ್ತವೆ.

## ಬಾಕಿ ಇರುವ ನಿರ್ಧಾರಗಳು ಮತ್ತು ಡೀಫಾಲ್ಟ್‌ಗಳು

ನಿರ್ವಹಣಾಕಾರರು ಈ ಡೀಫಾಲ್ಟ್‌ಗಳನ್ನು ದೃಢೀಕರಿಸಬೇಕು.

1. **ಅಗತ್ಯ ಇಂಟರ್‌ಆಪರೇಬಿಲಿಟಿ ಗೇಟ್:** Python ಜೊತೆಗೆ TypeScript. ಅಧಿಕೃತ
   ಹೊಂದಾಣಿಕೆ ಗುರಿ lesson 3.17 Python ಸರ್ವರ್ ಆಗಿದೆ.
2. **ಖಾತರಿಪಡಿಸಿದ ವಿಸ್ತರಣೆಗಳು:** Apps (ಸ್ಥಿರ) ಮತ್ತು Tasks (Beta). ಉಳಿದೆಲ್ಲವೂ
   ಐಚ್ಛಿಕವಾಗಿದೆ.
3. **ಪಾವತಿಸಿದ ಕ್ಲೌಡ್ ನಿಯೋಜನೆ:** ಐಚ್ಛಿಕ ಆಯ್ಕೆ ಮಾತ್ರ, ಮೌಲ್ಯಮಾಪನದ ಫಲಿತಾಂಶವಲ್ಲ.
4. **ಪ್ರತಿಯೊಂದು ಕೋಶಕ್ಕೂ ಭರವಸೆ ಇಲ್ಲ:** Java ವಿಸ್ತರಣೆಗಳ ಮಿತಿಗಳು, ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಎರಡು
   ಮಿತಿಗಳು ಮತ್ತು ಕಾಣೆಯಾದ Go ಮಾಡ್ಯೂಲ್ ಅನ್ನು ಸಾಮರ್ಥ್ಯ ಮ್ಯಾಟ್ರಿಕ್ಸ್‌ನಲ್ಲಿ ತಿಳಿಸಲಾಗಿದೆ.
5. **ಹೊಂದಾಣಿಕೆ ಪಿನ್:** ಸಂಕ್ಷಿಪ್ತ ಸೂಚನೆಯಲ್ಲಿ v0.1.16 ಹೆಸರಿಸಲಾಗಿತ್ತು; ಅದು July
   ಅಗತ್ಯಗಳ ಸಮೂಹಕ್ಕಿಂತ ಹಿಂದಿನದು. ಗೇಟ್ ಪಿನ್ ಮಾಡುವುದು `0.2.0-alpha.12` ಇಲ್ಲಿ `c37eec8` ಜೊತೆಗೆ
   `--requirements 2026-07-28`ಗೆ. ಇದನ್ನು ಮೊದಲ ಸ್ಥಿರ ಬಿಡುಗಡೆಯಿಂದ ಬದಲಾಯಿಸಿ; ಅದು
   July ಅಗತ್ಯಗಳ ಸಮೂಹವನ್ನು ಒಳಗೊಂಡಿರಬೇಕು.

### ನಿರ್ವಹಣಾಕಾರರ ಟಿಪ್ಪಣಿಗಳು

- TypeScript, C# ಮತ್ತು Rust `Auto` ಹಿಂತಿರುಗುತ್ತವೆ `initialize` stdio ನಂತರ
  `-32010`ಗೆ. ಲ್ಯಾಬ್‌ಗಳು ಆ ಹಿನ್ನಡೆಯನ್ನು ತಡೆಯುತ್ತವೆ; ಈ ರಕ್ಷಣೆ ಅಭ್ಯಾಸದ ಭಾಗ,
  ವಿಶೇಷಣದ ನಿಯಮವಲ್ಲ. ಇನ್ನೂ ಯಾವುದೇ upstream ಸಮಸ್ಯೆಯನ್ನು ದಾಖಲಿಸಿಲ್ಲ.
- ಕೆಲವು ಲಾಕ್‌ಫೈಲ್‌ಗಳಲ್ಲಿ ಆಂತರಿಕ npm ಪ್ರಾಕ್ಸಿಯ `resolved` URLಗಳು ಕಾಣಿಸುತ್ತವೆ.
- Aspire ಮತ್ತು Foundry ಮಾದರಿಗಳು ಇನ್ನೂ ಹಳೆಯ MCP ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಪರೋಕ್ಷವಾಗಿ ಪಡೆಯುತ್ತವೆ.
- `openai==3.61.0` (upstream Dependabot ಪಿನ್) ಬಿಲ್ಡ್ ಯಂತ್ರದ
  ಮಿರರ್‌ನಲ್ಲಿ ಇರಲಿಲ್ಲ; module 05ರ CI ಸ್ಥಾಪನೆಯನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಮರುಉತ್ಪಾದಿಸಲಾಗಲಿಲ್ಲ.
- markdownlint (ಡೀಫಾಲ್ಟ್ ನಿಯಮಗಳು) ಮೂಲ
  ಕಮಿಟ್‌ಗೆ ಹೋಲಿಸಿದರೆ ಸಾಲಿನ ಉದ್ದವನ್ನು ಹೊರತುಪಡಿಸಿ ಯಾವುದೇ ಹೊಸ ನಿಯಮ ಉಲ್ಲಂಘನೆಗಳನ್ನು ತೋರಿಸುವುದಿಲ್ಲ (MD013, ಈಗಿರುವ ಮೂಲಮಟ್ಟ) ಮತ್ತು ಒಂದು MD034 ಉಲ್ಲಂಘನೆ
  `08-BestPractices/tool-design/README.md`ನಲ್ಲಿ ಇದೆ. ಆ ಸರಳ ಇಮೇಲ್ ಅನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಹಾಗೆಯೇ ಉಳಿಸಲಾಗಿದೆ:
  `test_lesson_readme_lists_every_fixture_request` README ಪ್ರತಿಯೊಂದು ಫಿಕ್ಸ್ಚರ್ ವಿನಂತಿಯನ್ನು
  ಅಕ್ಷರಶಃ ಒಳಗೊಂಡಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುತ್ತದೆ.

## UNVERIFIED ಅಂಶಗಳು

| ಅಂಶ | ಕಾರಣ |
| --- | --- |
| Python 3.13.17 ಬಳಸಿದ ಸ್ಥಳೀಯ Windows ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಗಳು | ಸ್ಥಳೀಯವಾಗಿ 3.13.14 ಮಾತ್ರ ಲಭ್ಯವಿತ್ತು; ಗಮನಿಸಿದ Linux ವರ್ಕ್‌ಫ್ಲೋ 3.13.17ಗಾಗಿ ಸಂರಚಿಸಲಾಗಿದೆ |
| ಸಾರ್ವಜನಿಕ npm ಮತ್ತು PyPI ಮರುಸ್ಥಾಪನೆಗಳು | ಮರುಸ್ಥಾಪನೆಗಳು ಆಂತರಿಕ ಮಿರರ್ ಬಳಸಿದವು |
| ಕ್ಲೈಂಟ್ ಗೇಟ್‌ನ ಮಾಹಿತಿ ಸನ್ನಿವೇಶಗಳು | ಅನುಷ್ಠಾನಗೊಳಿಸದ ಏಳು ವಿಸ್ತರಣೆಗಳ/ಬಿಡುಗಡೆಯ ನಂತರದ ಪ್ರಕರಣಗಳನ್ನು ಬೆಂಬಲವಿಲ್ಲದವುಗಳೆಂದು ಉಳಿಸಲಾಗಿದೆ; Julyಗಾಗಿ ಅಂಕ ನೀಡಲಾಗುವುದಿಲ್ಲ. ಅಗತ್ಯ ಸನ್ನಿವೇಶಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ |
| Inspector 2.17.0 | ಸಂವಾದಾತ್ಮಕ ಬ್ರೌಸರ್ ಸೆಷನ್ ಅಗತ್ಯವಿದೆ |
| APIM ನೀತಿ | ಅನ್ವಯಿಸಲಾಗಿಲ್ಲ; ಪಾವತಿಸಿದ ಗೇಟ್‌ವೇ ಅಗತ್ಯವಿರುತ್ತದೆ |
| ACA ಎರಡು-ಪ್ರತಿಕೃತಿ ನಿಯೋಜನೆ | ಐಚ್ಛಿಕ ಪಾವತಿಸಿದ ಆಯ್ಕೆ |
| ನೈಜ Entra ಅಥವಾ Okta, SAML, PKCE ಬ್ರೌಸರ್ ಹರಿವು | ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ಸ್ಥಳೀಯ issuers ಮಾತ್ರ |
| C ಕಂಪೈಲರ್ ಅಗತ್ಯವಿರುವ ಸ್ಥಳೀಯ Windows Rust ಮಾದರಿಗಳು | ಸ್ಥಳೀಯ ಯಂತ್ರದಲ್ಲಿ ಕಂಪೈಲರ್ ಇಲ್ಲ; ನಿರ್ದಿಷ್ಟ ಪರಿಷ್ಕರಣೆಯಲ್ಲಿನ ಅವುಗಳ ಮಾದರಿ CI ಕೆಲಸಗಳು Linux‌ನಲ್ಲಿ ಯಶಸ್ವಿಯಾದವು |
| Module 10 AI Toolkit ಹೋಸ್ಟ್ ಏಕೀಕರಣ | ಅದರ ಆಫ್‌ಲೈನ್ ಮಾದರಿ CI ಕೆಲಸ ಯಶಸ್ವಿಯಾಯಿತು; ಆದರೆ ಅದು ನೈಜ AI Toolkit ಹೋಸ್ಟ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ |
| Foundry ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಪರಿಷ್ಕರಣೆಗಳು ಮತ್ತು ಸಂವಾದಾತ್ಮಕ-ಹೋಸ್ಟ್ ಇಂಟರ್‌ಆಪರೇಬಿಲಿಟಿ | ದಿನಾಂಕವಿರುವ ದೂರಸ್ಥ ಅವಲೋಕನವು ಸಾರ್ವಜನಿಕ Learn ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು Python SDK ಕ್ಲೈಂಟ್ ಅನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿದೆ; ಯಾವುದೇ tenant ಎಂಡ್‌ಪಾಯಿಂಟ್, ನೈಜ ರುಜುವಾತು, Inspector ಅಥವಾ VS Code ಬಳಸಲಾಗಿಲ್ಲ |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` ನೈಜ peer‌ನಿಂದ | ಸೂಟ್ ನೇರವಾಗಿ SDK ಬಳಸುತ್ತದೆ; ಆ ದೋಷಗಳನ್ನು ಕಳುಹಿಸುವ ಸ್ಥಿರಗೊಳಿಸಿದ peer ಇಲ್ಲ, ಆದ್ದರಿಂದ ಅವುಗಳನ್ನು stub transport ಮೂಲಕ ಒಳಗೊಳ್ಳಲಾಗಿದೆ |
| ಇದಕ್ಕಿಂತ ಮುಂದಿನ Tasks ವಿಶೇಷಣ `ext-tasks@cc9aaac` | Beta ವಿಸ್ತರಣೆ ಬದಲಾಗಬಹುದು |
| TypeScript ಅಥವಾ Rust Tasks; Rust 3.18; Python ಅಲ್ಲದ subscriptions | ಸಂಕ್ಷಿಪ್ತ ಸೂಚನೆಯಲ್ಲಿ ಅಗತ್ಯವಿರುವ ಭಾಷೆಗಳ ವ್ಯಾಪ್ತಿಗೆ ಹೊರತಾಗಿದೆ |

## ಅನುವಾದದ ಮುಂದುವರಿದ ಕೆಲಸ

ಬಳಕೆದಾರರ ಕೋರಿಕೆಯಂತೆ ಹೊರಗಿಡಲಾಗಿದೆ: ಅನುವಾದಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಲ್ಪಡುತ್ತವೆ.
ಅನುವಾದಿತ ಫೈಲ್‌ಗಳು ಅಥವಾ ಅನುವಾದ ಸಂರಚನೆಗಳಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆ ಮಾಡಲಾಗಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->