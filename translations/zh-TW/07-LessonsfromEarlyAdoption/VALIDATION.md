# Module 07 驗證證據

**檢查日期:** 2026-12-03. **範圍:** 英文原文與新的本機 Python
範例僅在 `07-LessonsfromEarlyAdoption` 下執行。本紀錄不認證
其他模組、翻譯版本、外部伺服器或正式環境部署。

## 結果

替換後的 Python 伺服器與用戶端會使用官方
`mcp==2.3.0` 套件執行。 <strong>九項整合測試均通過</strong> 在全新環境中還原
已鎖定的直接相依套件後。測試涵蓋實際的
stdio 子程序與原始現代請求，而非模擬的 SDK。

這三個商業情境僅供說明。文章中先前聲稱的客戶
成果與合規保證缺乏證據支持，現已移除。
實際客戶成效仍 <strong>未經驗證</strong>.

## 調查結果與替代內容的證據

以下原始來源連結固定在經審查的基準版本，
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`而非持續變動的分支。

| 調查結果 | 原始證據 | 處理方式與證據 |
| --- | --- | --- |
| 07-01：採用者與數值成果缺乏來源 | [支援成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) 聲稱成本降低 30%、一致性提升 45%； [財務成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 聲稱部署速度快 40%。這些數字未附任何研究、客戶歸屬、資料集或衡量方法。 | <strong>未經驗證</strong>, 並非經測量的結果。 [README.md](README.md) 現已標明情境為虛構，保留其領域層面的啟示，並說明如何衡量成果。不會提出替代性的效能數據。 |
| 07-02：Python 片段不是可執行的官方 SDK 範例 | [原始匯入與處理常式](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) 使用 `modelcontextprotocol.create_server`, `ServerConfig`，以及未定義的應用程式處理常式。在乾淨的官方 SDK 環境中， `find_spec("modelcontextprotocol")` 回傳值 `None`; `mcp.server.mcpserver.MCPServer` 可成功匯入。 | 已替換為 [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 與 [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)，以 [官方註冊範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)為依據，並附上實際的 stdio 測試。 |
| 07-03：醫療照護片段與合規保證缺乏可執行的依據 | [原始 C# 片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) 使用 `MCPHostClient`, `EncryptionLevel.Medical`，並且 `HIPAACompliantAuthProvider` 未提供套件/專案實作，卻聲稱完全符合 HIPAA。 | 已替換為經執行的合成醫療照護參考工具。臨床實用性與合規性仍 <strong>未經驗證</strong>; 未進行臨床或法律評估。也未聲稱已編譯遭移除的片段。 |
| 07-04：財務片段缺乏可執行的實作 | [原始 Java 片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) 參照 `org.mcp`, `SOCCompliantAccessControl`以及缺少原始碼或建置資訊清單的應用程式專用提供者。 | 已替換為透過 MCP 執行的有限範圍十進位算術。測試涵蓋已知結果、零/與完整機率及復原、最大曝險、半美分四捨五入，以及無效輸入。舊片段的 Java 編譯狀態 <strong>未經驗證</strong>; 此模組中不存在完整的 Java 專案。 |
| 07-05：重建的 Playwright 與 Azure 範例不是可執行的發佈者實作 | [原始瀏覽器程式碼](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) 使用 `createServer` 來自 `modelcontextprotocol`; [Azure 章節](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) 介紹受管理的代管服務與 `mcp.microsoft.com/v1` 未附實作的自訂資源。 | 已替換為發佈者來源連結與具體的實驗範圍。 [Playwright 來源](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) 指出其實際套件。 [Azure 來源](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 區分服務工具與遠端代管。兩者的外部實作都未經執行。 |
| 07-06：設定說明包含不相符的套件與過時的主機指引 | [原始廠商指南](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) 將 VS Code 設定指向 `settings.json`；第 278、319 與 338 行則嵌入舊版 MarkItDown、Playwright 與 Dev Box 套件名稱。 | [修訂後的指南](microsoft-mcp-servers.md) 連結至目前的主機指引與固定版本的發佈者證據。正確且有文件記載的名稱為 Python `markitdown-mcp`、npm `@playwright/mcp`以及目錄中所列的 `@microsoft/devbox-mcp`。安裝狀態仍 <strong>未經驗證</strong>; 已移除未鎖定版本的一鍵安裝命令，而非悄悄替換。 |
| 07-07：舊版 Foundry 命令不是目前服務的指引 | [原始 Foundry 設定](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) 會安裝實驗性的 Git 型實作。 | 該 [發佈者公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 明確標示該資訊已過時，並引導讀者前往遠端預覽。指南現已保留此區別。預覽是否可用及其通訊協定支援狀態仍 <strong>未經驗證</strong>. |
| 07-08：外部伺服器描述誇大相容性與成果 | [原始概述](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) 未經測量便聲稱有實際影響； [瀏覽器使用者經驗談](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) 聲稱產生的測試第一次執行就通過，但未提供可執行的成品。 | 現在每項外部整合都明確標示 <strong>未經驗證</strong> 通訊協定/執行範圍。來源描述不等於探索結果、安全認證或經測量的生產力證據。已移除無法取得的 SQL 部落格來源歸屬與缺乏支持的使用者經驗談。 |

這些是文件與範例可重現性方面的調查結果。本紀錄
不會公開私人漏洞資訊，也不宣稱已進行完整的
安全性評估。

## 來源與版本檢查

本次審查期間， [最新規格網址](https://modelcontextprotocol.io/specification/latest)
重新導向至 `2026-07-28.md` 。
[版本化變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
定義了測試所用的無狀態請求、探索、結果中繼資料、快取欄位與
錯誤碼變更。

官方 Python SDK 標籤 `v2.3.0` 透過 GitHub 的 Git 參照 API
解析至提交 `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
已安裝的套件回報版本為 `2.3.0`。註冊、提示、
探索與採用方式的來源連結位於 [範例 README](samples/python/README.md).
領域測試資料與公式為原創教學程式碼。

外部功能描述是依據以下發佈者來源進行查核：

| 發佈者儲存庫 | 審查的版本 | 來源 |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) 與 [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [棄用公告](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL 與 Microsoft 365 Agents Toolkit 的描述均引述自
Microsoft 目錄，並非來自對其實作的檢視。
未宣稱曾執行十項外部整合中的任何一項。

## 重現本機檢查

在 PowerShell 中從儲存庫根目錄執行：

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

本次記錄的執行中，虛擬環境放在工作階段成品
儲存空間，而未提交至儲存庫。命令使用該環境的
Python 絕對路徑；上方的相對路徑版本則是
對應的貢獻者工作流程。

| 檢查項目 | 觀察結果 |
| --- | --- |
| 執行環境 | Windows x64、CPython `3.13.17` |
| 全新還原相依套件 | 結束碼 0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 結束碼 0； `No broken requirements found.` |
| Python 編譯 | 結束碼 0 |
| Pytest | 結束碼 0； `9 passed` |
| 文件所述的用戶端 | 結束碼 0；下方列出觀察到的欄位 |
| Markdown lint | 結束碼 0；CLI `0.24.2`、引擎 `0.42.2` |

觀察到的用戶端欄位 (節錄內容，並非完整輸出):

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

- 停用快取後，從伺服器實際探索功能，接著進行具型別的
  功能檢查、工具、資源與提示。
- 兩種支援主題與人工審查標記、固定的醫療照護測試資料，
  以及 `"12.00"` 預期損失結果。
- 五種財務邊界案例，包括零/與完整損失上限、最大
  曝險，以及半美分時採用四捨五入進位的行為。
- 對未知/、缺少測試資料參數以及十四種無效
  財務值明確回報錯誤，包括非有限值、負值、超出範圍、
  精度過高、型別錯誤、科學記號與尾隨換行字元輸入。
- 缺少資源時的 JSON-RPC `-32602`.
- 以獨立程序執行完整的文件所述用戶端。
- 不需初始化即可進行原始 stdio 探索與清單列舉 <strong>的必要結果</strong>, 與快取欄位、伺服器識別中繼資料，以及不支援的版本
  錯誤。 `-32022`.

原始請求獨立於高階用戶端的序列化方式。
這並非完整的通訊協定相容性測試。

## 獨立 Inspector CLI 檢查

2026-12-03，官方 Inspector CLI 回報的版本為 `2.17.0` ，並
成功以 <strong>現代</strong> 模式列出並呼叫新伺服器的工具。
唯讀原始碼簽出版本已確認為
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
。Node.js 回報 `v26.14.0`。這是針對該 **由原始碼建置的 CLI**,
的證據，不代表已驗證發佈至 npm 的套件、瀏覽器 UI，或稽核 Inspector 原始碼樹。

兩次呼叫的結束碼皆為零。 `tools/list` 回傳三個工具：
`lookup_support_article`, `get_training_case`以及 `estimate_demo_expected_loss`.
呼叫 `estimate_demo_expected_loss` 回傳 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`以及 `formula_version="demo-el-v1"`.

以下命令使用與上方相同的 Python 環境。設定 `$node` 為
Node 可執行檔， `$inspector` 為原始碼建置版本的
`clients\cli\build\index.js`，並將 `$artifacts` 設為現有的私人暫存
目錄，其中包含 `inspector-client.json` 及 `{}`。設定檔與狀態資料都會留在
該暫存目錄中，而不會放入其他使用者的 Inspector 設定。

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
鍵/值的強制轉型。每個命令都會啟動自己的 stdio 伺服器程序。
本次記錄的執行將完整結果 JSON 檔案及對應的
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`、與
`module07-inspector-loss.stderr.log` 保存在工作階段成品儲存空間中。解析後的
結果已確認恰有三個工具，且成功產生合成的
預期損失結果： `"12.00"`.

這為本機伺服器增加了跨用戶端的證據，但不驗證
外部整合、HTTP、UI 工作流程或完整的通訊協定相容性。

## 限制與持續驗證

**未經驗證:** HTTP 傳輸與標頭、遠端 OAuth/授權、雲端
部署、瀏覽器工作流程、EHR/資料庫整合、提供者呼叫、
臨床成效、風險模型有效性、合規性、外部伺服器
修訂、非 Windows 執行，以及 CPython 以外的執行階段
`3.13.17`版本。這些項目都不是本機測試資料測試的必要條件，也未經測試。

相依套件僅鎖定直接套件的版本，並非完整的遞移相依套件鎖定檔。
未來套件是否可用，以及未來能否在乾淨環境中還原，都需要新的證據。
通過這些檢查不代表未來仍能保持新穎或安全。

驗證範圍由 `requirements-test.txt`、上方的 pytest
命令與文件所述的用戶端命令構成。此驗證範圍已提供給
負責協調根目錄 CI 的人員；此僅限模組的變更不會修改根目錄工作流程，
也不宣稱那些工作流程已執行。

需透過一般自動化流程重新翻譯的英文變更：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`、以及
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
底下的任何檔案 `translations/` 或 `translated_images/` 皆未變更。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->