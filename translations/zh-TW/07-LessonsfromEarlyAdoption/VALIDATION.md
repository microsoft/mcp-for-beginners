# 模組 07 驗證證據

**檢查日期:** 2026-12-03. **範圍:** 英文來源與新的本機 Python
範例僅限於 `07-LessonsfromEarlyAdoption` 。本紀錄不認證
其他模組、翻譯版本、外部伺服器或正式環境部署。

## 結果

替換後的 Python 伺服器和用戶端會搭配官方
`mcp==2.3.0` 套件執行。 <strong>九項整合測試均通過</strong> 還原
已固定版本的直接相依套件至全新環境後。這些測試實際使用
stdio 子程序和原始現代請求，而非模擬的 SDK。

這三個商業情境僅供說明。先前宣稱的客戶
成果和合規保證，在
文章中沒有證據支持，因此已移除。實際客戶成果仍 <strong>未經驗證</strong>.

## 發現事項與替換內容的證據

以下原始來源連結已固定至審查時的基準版本，
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`而非會持續變動的分支。

| 發現事項 | 原始證據 | 處理方式與證據 |
| --- | --- | --- |
| 07-01：採用者與數值成果缺乏來源 | [支援成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) 聲稱成本降低 30%、一致性提升 45%； [財務成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 聲稱部署速度提升 40%。這些數字沒有附上研究、客戶歸屬、資料集或測量方法。 | <strong>未經驗證</strong>, 並非測量所得的結果。 [README.md](README.md) 現在會指出這些情境為虛構案例，保留其中的領域知識，並說明如何測量成果。未宣稱任何替代性的效能數據。 |
| 07-02：Python 程式片段不是可執行的官方 SDK 範例 | [原始匯入項目與處理常式](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) 使用 `modelcontextprotocol.create_server`, `ServerConfig`，且包含未定義的應用程式處理常式。在乾淨的官方 SDK 環境中， `find_spec("modelcontextprotocol")` 已成功 `None`; `mcp.server.mcpserver.MCPServer` 匯入。 | 已替換為 [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 與 [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)，以 [官方註冊範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)為依據，並附上實際的 stdio 測試。 |
| 07-03：醫療照護程式片段與合規保證缺乏可執行依據 | [原始 C# 程式片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) 使用 `MCPHostClient`, `EncryptionLevel.Medical`，以及 `HIPAACompliantAuthProvider` 未提供套件/專案實作的項目，接著宣稱完全符合 HIPAA。 | 已替換為實際執行的合成醫療照護參考工具。臨床實用性與合規狀態仍 <strong>未經驗證</strong>; 未進行臨床或法律評估。也未宣稱已編譯已移除的程式片段。 |
| 07-04：財務程式片段缺乏可執行實作 | [原始 Java 程式片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) 參照 `org.mcp`, `SOCCompliantAccessControl`，以及沒有原始碼或建置資訊清單的應用程式專屬提供者。 | 已替換為透過 MCP 執行且範圍受限的十進位算術。測試涵蓋已知結果、零/與完整機率及復原、最大曝險額、半分位捨入和無效輸入。舊程式片段的 Java 編譯狀態 <strong>未經驗證</strong>; 因為此模組中沒有完整的 Java 專案。 |
| 07-05：重建的 Playwright 與 Azure 範例並非可執行的發布者實作 | [原始瀏覽器程式碼](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) 使用 `createServer` 中的 `modelcontextprotocol`; [Azure 區段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) 介紹受控代管服務以及一個 `mcp.microsoft.com/v1` 沒有實作的自訂資源。 | 已替換為發布者來源連結及明確的實驗範圍界線。 [Playwright 來源](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) 指出其實際套件。 [Azure 來源](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 則區分服務工具與遠端代管。這兩項外部實作都未實際執行。 |
| 07-06：設定指示包含不符的套件與過時的主機指引 | [原始廠商指南](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) 將 VS Code 設定導向 `settings.json`；第 278、319 和 338 行內含過時的 MarkItDown、Playwright 和 Dev Box 套件名稱。 | [修訂後的指南](microsoft-mcp-servers.md) 連結至現行主機指引與固定版本的發布者證據。正確記載的識別名稱為 Python `markitdown-mcp`、npm `@playwright/mcp`以及目錄中列出的 `@microsoft/devbox-mcp`。安裝狀態仍為 <strong>未經驗證</strong>; 已移除未固定版本的一鍵式命令，而非未經說明就替換。 |
| 07-07：舊版 Foundry 命令不是現行服務指引 | [原始 Foundry 設定](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) 會安裝實驗性的 Git 型實作。 | 該 [發布者公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 明確指出該資訊已過時，並引導讀者前往遠端預覽。指南現在保留了這項區別。預覽是否可用及其通訊協定支援狀態仍 <strong>未經驗證</strong>. |
| 07-08：外部伺服器描述誇大相容性與成果 | [原始概覽](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) 未經測量就宣稱實際影響； [瀏覽器使用經驗](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) 則聲稱產生的測試第一次執行就通過，卻沒有可執行的成品。 | 每項外部整合現在都有明確的 <strong>未經驗證</strong> 通訊協定/執行範圍界線。來源描述不代表探索結果、安全認證或經測量的生產力證據。已移除無法取得的 SQL 部落格歸屬資訊與缺乏支持的軼聞。 |

這些是文件與範例可重現性的發現。本紀錄
不會公開非公開的弱點資訊，也不聲稱已完成全面的
安全性評估。

## 來源與版本檢查

該 [最新規格網址](https://modelcontextprotocol.io/specification/latest)
在本次審查時重新導向至 `2026-07-28.md` 。該
[版本化變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
定義了測試所使用的無狀態請求、探索、結果中繼資料、快取欄位及
錯誤碼變更。

官方 Python SDK 標籤 `v2.3.0` 透過 GitHub 的 Git 參照 API
解析至提交 `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
已安裝的套件回報版本 `2.3.0`。註冊、提示、
探索及採用情形的來源連結都列於 [範例 README](samples/python/README.md).
領域測試資料與公式為原創教學程式碼。

外部功能描述是根據以下發布者來源核對：

| 發布者儲存庫 | 審查的修訂版本 | 來源 |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) 與 [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [棄用公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL 與 Microsoft 365 Agents Toolkit 的描述均歸於
Microsoft 目錄，而非對其實作進行檢視的結果。
未宣稱曾執行這十項外部整合中的任何一項。

## 重現本機檢查

在存放庫根目錄的 PowerShell 中執行：

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

在記錄的執行中，虛擬環境放在工作階段成品
儲存空間，而未提交至存放庫。命令使用該
環境的絕對 Python 執行檔；上方的相對路徑版本是
等效的貢獻者工作流程。

| 檢查項目 | 觀察結果 |
| --- | --- |
| 執行環境 | Windows x64、CPython `3.13.17` |
| 全新還原相依套件 | 結束代碼 0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 結束代碼 0； `No broken requirements found.` |
| Python 編譯 | 結束代碼 0 |
| Pytest | 結束代碼 0； `9 passed` |
| 文件中的用戶端 | 結束代碼 0；以下列出觀察到的欄位 |
| Markdown lint | 結束代碼 0；CLI `0.24.2`, 引擎 `0.42.2` |

觀察到的用戶端欄位 (摘錄，並非完整輸出):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

這些 [整合測試](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 證明：

- 停用快取後，實際從伺服器探索，再進行具型別的
  功能檢查、工具、資源與提示。
- 兩個支援主題與人工審查標記、固定的醫療照護測試資料，
  以及 `"12.00"` 預期損失結果。
- 五個財務邊界案例，包括零/與完整損失範圍、最大
  曝險額，以及半分之一美分時採用四捨五入規則的行為。
- 針對未知項目明確回報錯誤/缺少的測試資料引數，以及十四種無效的
  財務值，包括非有限值、負值、超出範圍、
  精度過高、型別錯誤、科學記號及尾隨換行字元輸入。
- 缺少資源時的 JSON-RPC `-32602`.
- 以獨立程序執行完整的文件所述用戶端。
- 原始 stdio 探索與清單 <strong>不需要初始化</strong>, 必要的結果
  與快取欄位、伺服器識別中繼資料，以及不支援版本的 `-32022`.

原始請求不受高階用戶端序列化方式影響。
這並非完整的通訊協定相容性測試。

## 獨立 Inspector CLI 檢查

2026-12-03，官方 Inspector CLI 回報版本 `2.17.0` 並且
成功以 <strong>現代</strong> 模式列出並呼叫新伺服器的工具。
唯讀原始碼簽出已在
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js 回報 `v26.14.0`。這是對該 **從原始碼建置的 CLI**,
的證據，而非已發布的 npm 套件、瀏覽器 UI 或對 Inspector 程式碼樹的稽核。

兩次呼叫的結束代碼均為零。 `tools/list` 回傳三個工具：
`lookup_support_article`, `get_training_case`，以及 `estimate_demo_expected_loss`.
呼叫 `estimate_demo_expected_loss` 回傳 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`，以及 `formula_version="demo-el-v1"`.

以下命令使用與上方相同的 Python 環境。設定 `$node` 為
Node 執行檔， `$inspector` 為原始碼建置版本的
`clients\cli\build\index.js`，以及 `$artifacts` 指向現有的私人暫存
目錄，其中包含 `inspector-client.json` ，並搭配 `{}`。設定與狀態會留在該暫存目錄，
而非其他使用者的 Inspector 設定中。

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` 會將十進位輸入保留為字串，而不依賴
鍵/值轉換。每個命令都會啟動自己的 stdio 伺服器程序。
記錄的執行將完整的結果 JSON 檔案及相應的
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`，以及
`module07-inspector-loss.stderr.log` 儲存於工作階段成品儲存空間。解析後的
結果經確認恰有三個工具，且成功取得合成的
預期損失結果 `"12.00"`.

這為本機伺服器增加了跨用戶端證據。這並未驗證
外部整合、HTTP、UI 工作流程或完整的通訊協定相容性。

## 限制與持續驗證

**未經驗證:** HTTP 傳輸與標頭、遠端 OAuth/授權、雲端
部署、瀏覽器工作流程、EHR/資料庫整合、提供者呼叫、
臨床成效、風險模型有效性、合規性、外部伺服器
修訂版本、非 Windows 執行環境，以及 CPython 以外的執行階段
`3.13.17`。本機測試資料測試未要求或涵蓋上述項目。

相依套件只固定直接相依項目的版本，並非完整的傳遞相依套件鎖定檔。
未來套件是否可用，以及未來能否在乾淨環境中成功還原，都需要新的證據。
通過這些檢查並不能證明未來仍維持最新或安全。

驗證約定包含 `requirements-test.txt`、上述 pytest
命令，以及文件所述的用戶端命令。這些內容已提供給
協調根目錄 CI 的負責人；此僅限模組的變更不會編輯根目錄工作流程，
也不宣稱這些工作流程已執行。

需由一般自動化重新翻譯的英文變更：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`，以及
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
以下檔案未經變更： `translations/` 或 `translated_images/` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->