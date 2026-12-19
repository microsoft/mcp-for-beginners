# Module 07 驗證證據

**已核查:** 2026-12-03. **範圍:** 英文來源及新的本機 Python
樣本只在 `07-LessonsfromEarlyAdoption` 中執行。本記錄並不認證
其他模組、翻譯版本、外部伺服器或正式環境部署。

## 結果

替代用的 Python 伺服器及用戶端會根據官方
`mcp==2.3.0` 套件執行。 <strong>九項整合測試全部通過</strong> 在全新環境還原
已釘選的直接依賴項後執行。測試會使用實際的
stdio 子程序及原始現代請求，而非模擬 SDK。

三個業務情境僅供說明。先前聲稱的客戶
成果及合規保證，在文章中沒有證據支持，現已刪除。
真實客戶成果仍屬 <strong>未經驗證</strong>.

## 調查結果及替代內容的證據

以下原始來源連結已固定至經審閱的基準版本，
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`而非會持續變動的分支。

| 調查結果 | 原始證據 | 解決方案及證據 |
| --- | --- | --- |
| 07-01：缺乏來源支持的採用者及數字成果 | [支援成效](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) 聲稱成本降低 30%、一致性提升 45%； [財務成效](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 聲稱部署速度加快 40%。這些數字均沒有附上研究、客戶歸屬、資料集或量度方法。 | <strong>未經驗證</strong>, 並非經量度的結果。 [README.md](README.md) 現已指出這些情境屬虛構，保留其領域經驗教訓，並說明如何量度成果。沒有提出替代效能數字。 |
| 07-02：Python 程式片段並非可執行的官方 SDK 範例 | [原有匯入項目及處理常式](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) 使用 `modelcontextprotocol.create_server`, `ServerConfig`，以及未有定義的應用程式處理常式。在乾淨的官方 SDK 環境中， `find_spec("modelcontextprotocol")` 已成功匯入。 `None`; `mcp.server.mcpserver.MCPServer` 已成功匯入。 | 已替換為 [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 及 [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)，以 [官方註冊範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)為基礎，並附有真實 stdio 測試。 |
| 07-03：醫療保健程式片段及合規保證缺乏可執行依據 | [原有 C# 程式片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) 使用 `MCPHostClient`, `EncryptionLevel.Medical`，並且 `HIPAACompliantAuthProvider` 沒有套件/專案實作，卻聲稱完全符合 HIPAA。 | 已替換為經執行的合成醫療保健參考工具。臨床實用性及合規狀況仍屬 <strong>未經驗證</strong>; 未進行臨床或法律評估。沒有聲稱已編譯被刪除的程式片段。 |
| 07-04：財務程式片段缺乏可執行的實作 | [原有 Java 程式片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) 引用 `org.mcp`, `SOCCompliantAccessControl`，以及沒有來源或建置資訊清單的應用程式專屬供應程式。 | 已替換為透過 MCP 執行的有限範圍十進制算術。測試涵蓋已知結果、零/及完整概率與回收、最大風險承擔、半仙四捨五入，以及無效輸入。舊程式片段的 Java 編譯狀況屬 <strong>未經驗證</strong>; 本模組並沒有完整的 Java 專案。 |
| 07-05：重構的 Playwright 及 Azure 範例並非可執行的發布者實作 | [原有瀏覽器程式碼](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) 使用 `createServer` 來自 `modelcontextprotocol`; [Azure 章節](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) 介紹受管理的代管服務及一個 `mcp.microsoft.com/v1` 沒有實作的自訂資源。 | 已替換為發布者來源連結及明確的實驗範圍。 [Playwright 來源](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) 指出其實際套件。 [Azure 來源](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 區分服務工具與遠端代管服務。兩種外部實作均未有執行。 |
| 07-06：設定指示包含不相符的套件及過時的主機指引 | [原有供應商指南](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) 將 VS Code 設定指向 `settings.json`；第 278、319 及 338 行使用舊版 MarkItDown、Playwright 及 Dev Box 套件名稱。 | [修訂後的指南](microsoft-mcp-servers.md) 連結至最新的主機指引及已釘選的發布者證據。文件所列的正確名稱為 Python `markitdown-mcp`、npm `@playwright/mcp`及目錄中列出的 `@microsoft/devbox-mcp`。安裝狀況仍屬 <strong>未經驗證</strong>; 已移除未釘選的一鍵式指令，而非在未作說明下替換。 |
| 07-07：舊版 Foundry 指令並非目前服務指引 | [原有 Foundry 設定](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) 會安裝實驗性 Git 型實作。 | 該 [發布者通知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 明確標示相關資訊已過時，並指引讀者使用遠端預覽版。指南現已保留這項區別。預覽版是否可用及其協定支援狀況仍屬 <strong>未經驗證</strong>. |
| 07-08：外部伺服器描述誇大相容性及成果 | [原有概覽](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) 在沒有量度數據下聲稱有實際成效； [瀏覽器軼事](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) 聲稱產生的測試首次執行便通過，但沒有可執行的成品。 | 每項外部整合現均明確標示其 <strong>未經驗證</strong> 協定/執行範圍。來源描述並非探索結果、安全認證或生產力量度證據。已移除無法取得的 SQL 網誌歸屬資訊及缺乏支持的軼事。 |

這些是文件及樣本可重現性方面的調查結果。本記錄
不會公開私有漏洞資訊，也不會聲稱已進行全面的
安全評估。

## 來源及版本核查

該 [最新規格網址](https://modelcontextprotocol.io/specification/latest)
在本次審閱期間重新導向至 `2026-07-28.md` 。
[版本化變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
定義了測試所使用的無狀態請求、探索、結果中繼資料、快取欄位及
錯誤代碼變更。

官方 Python SDK 標籤 `v2.3.0` 透過 GitHub 的 Git 參考 API
解析至提交 `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
已安裝套件回報的版本為 `2.3.0`。註冊、提示、
探索及採用情況的來源連結載於 [範例 README](samples/python/README.md).
領域測試資料及公式是原創教學程式碼。

外部功能描述已根據以下發布者來源核查：

| 發布者儲存庫 | 已審閱修訂版本 | 來源 |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) 及 [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [棄用通知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL 及 Microsoft 365 Agents Toolkit 的描述均歸因於
Microsoft 目錄，而非對其實作的檢視。
沒有聲稱曾執行這十項外部整合中的任何一項。

## 重現本機檢查

在 PowerShell 中由儲存庫根目錄執行：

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
儲存空間內，沒有提交至儲存庫。指令使用該環境的
絕對 Python 可執行檔；上方的相對路徑版本則是
供貢獻者使用的等效工作流程。

| 檢查項目 | 觀察結果 |
| --- | --- |
| 執行環境 | Windows x64、CPython `3.13.17` |
| 全新還原依賴項 | 結束碼 0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 結束碼 0； `No broken requirements found.` |
| Python 編譯 | 結束碼 0 |
| Pytest | 結束碼 0； `9 passed` |
| 文件所述用戶端 | 結束碼 0；觀察到的欄位如下 |
| Markdown lint | 結束碼 0；CLI `0.24.2`、引擎 `0.42.2` |

觀察到的用戶端欄位 (節錄，並非完整輸出):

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

- 在停用快取的情況下，實際從伺服器探索，然後進行具型別的
  功能檢查、工具、資源及提示。
- 兩個支援主題及人工審核標記、固定的醫療保健測試資料，
  以及 `"12.00"` 預期損失結果。
- 五個財務邊界案例，包括零/及完整損失限額、最大
  風險承擔，以及半仙金額按半入規則取整。
- 對未知項目的明確錯誤/缺少測試資料引數及十四個無效
  財務值，包括非有限值、負值、超出範圍、
  精度過高、類型錯誤、科學記號及尾隨換行符的輸入。
- 缺少資源的 JSON-RPC `-32602`.
- 將完整的文件所述用戶端作為獨立程序執行。
- 原始 stdio 探索及清單 <strong>不需要初始化</strong>, 必要結果
  及快取欄位、伺服器身分中繼資料，以及不支援版本的錯誤 `-32022`.

原始請求的序列化方式獨立於高階用戶端。
這並非全面的協定相符性測試。

## 獨立 Inspector CLI 檢查

在 2026-12-03，官方 Inspector CLI 回報的版本為 `2.17.0` ，並
成功列出新伺服器的工具，並以 <strong>現代</strong> 模式呼叫工具。
唯讀來源檢出內容已核實為
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js 回報 `v26.14.0`。這是針對該 **從來源建置的 CLI**,
的證據，而非已發布的 npm 套件、瀏覽器介面或對 Inspector 程式碼樹的審核。

兩次呼叫的結束碼均為零。 `tools/list` 回傳三個工具：
`lookup_support_article`, `get_training_case`，以及 `estimate_demo_expected_loss`.
呼叫 `estimate_demo_expected_loss` 回傳 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`，以及 `formula_version="demo-el-v1"`.

以下指令使用與上文相同的 Python 環境。設定 `$node` 為
Node 可執行檔， `$inspector` 為來源建置的
`clients\cli\build\index.js`，並設定 `$artifacts` 為現有的私有暫存
目錄，當中包含 `inspector-client.json` 及 `{}`。設定及狀態均保存在該暫存目錄內，不會放進其他使用者的 Inspector 設定。
保存在該暫存目錄內，不會放進其他使用者的 Inspector 設定。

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

`--tool-args-json` 會將十進制輸入保留為字串，而非依賴
鍵/值強制轉換。每項指令都會啟動自己的 stdio 伺服器程序。
記錄的執行已將完整的結果 JSON 檔案及對應的
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`，以及
`module07-inspector-loss.stderr.log` 儲存在工作階段成品儲存空間。已檢查剖析後的
結果，確認恰好有三項工具，並成功取得合成的
預期損失結果 `"12.00"`.

這為本機伺服器增加了跨用戶端證據，但並未核實
外部整合、HTTP、介面工作流程或完整協定相符性。

## 限制及持續驗證

**未經驗證:** HTTP 傳輸及標頭、遠端 OAuth/授權、雲端
部署、瀏覽器工作流程、EHR/資料庫整合、供應商呼叫、
臨床成效、風險模型有效性、合規狀況、外部伺服器
修訂版本、非 Windows 執行，以及 CPython 以外的執行階段版本
`3.13.17`。本機測試資料測試並不要求或涵蓋上述任何項目。

依賴項採用直接版本釘選，並非完整的傳遞依賴鎖定檔。
日後能否取得套件及在乾淨環境中還原，均需要新的證據。
通過這些檢查並不能證明日後仍然新鮮或安全。

驗證規範包括 `requirements-test.txt`、上方的 pytest
指令，以及文件所述的用戶端指令。此規範已交予
負責協調的根目錄 CI 負責人；本次僅限模組的變更不會修改根目錄工作流程，
亦不會聲稱這些工作流程已執行。

需要正常自動重新翻譯的英文變更：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`，以及
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
下的檔案 `translations/` 或 `translated_images/` 均沒有變更。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->