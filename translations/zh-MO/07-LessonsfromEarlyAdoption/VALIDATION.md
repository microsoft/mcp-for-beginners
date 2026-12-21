# 第 07 模組驗證證據

**檢查日期:** 2026-12-03. **範圍:** 英文原文及新的本機 Python
僅在 `07-LessonsfromEarlyAdoption` 範例。本記錄不證明
其他模組、已翻譯副本、外部伺服器或正式環境部署的情況。

## 結果

替換後的 Python 伺服器及用戶端會使用官方
`mcp==2.3.0` 套件進行測試。 <strong>九項整合測試全部通過</strong> 將
固定版本的直接依賴套件還原至全新環境後。測試會使用實際的
stdio 子程序及原始現代請求，而非模擬 SDK。

三個業務情境僅供說明。文章中先前聲稱的客戶
成果及合規保證，並無證據支持，現已從
文章中移除。實際客戶成果仍屬 <strong>未經核實</strong>.

## 調查結果及替換內容的證據

以下原始來源連結均固定至已審查的基準版本，
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`而非會持續變動的分支。

| 調查結果 | 原始證據 | 處理方式及證據 |
| --- | --- | --- |
| 07-01：缺乏來源的採用者及數值成果 | [支援成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) 聲稱成本降低 30%、一致性提升 45%； [財務成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 聲稱部署速度提高 40%。這些數字均沒有附上研究、客戶歸屬、資料集或量度方法。 | <strong>未經核實</strong>, 並非經量度的結果。 [README.md](README.md) 現已指出這些情境是虛構的，同時保留其領域知識，並說明可如何量度成果。沒有聲稱任何替代效能數據。 |
| 07-02：Python 程式片段並非可執行的官方 SDK 範例 | [原始匯入語句及處理常式](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) 使用 `modelcontextprotocol.create_server`, `ServerConfig`，並包含未定義的應用程式處理常式。在乾淨的官方 SDK 環境中， `find_spec("modelcontextprotocol")` 可 `None`; `mcp.server.mcpserver.MCPServer` 成功匯入。 | 已替換為 [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 及 [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)，以 [官方註冊範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)為依據，並加入實際 stdio 測試。 |
| 07-03：醫療保健程式片段及合規保證缺乏可執行的依據 | [原始 C# 程式片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) 使用 `MCPHostClient`, `EncryptionLevel.Medical`，並且 `HIPAACompliantAuthProvider` 沒有套件/專案實作，卻聲稱完全符合 HIPAA。 | 已替換為經執行的合成醫療保健參考工具。臨床效用及合規情況仍屬 <strong>未經核實</strong>; 未有進行臨床或法律評估。亦未聲稱已編譯已移除的程式片段。 |
| 07-04：財務程式片段缺乏可執行的實作 | [原始 Java 程式片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) 引用 `org.mcp`, `SOCCompliantAccessControl`及應用程式專屬提供者，但沒有來源或建置資訊清單。 | 已替換為透過 MCP 進行的有限範圍十進位算術。測試涵蓋已知結果、零/及完整機率與復原、最大風險敞口、半仙取整，以及無效輸入。舊程式片段的 Java 編譯情況屬 <strong>未經核實</strong>; 此模組沒有完整的 Java 專案。 |
| 07-05：重建的 Playwright 及 Azure 範例並非可執行的發布者實作 | [原始瀏覽器程式碼](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) 使用 `createServer` ； `modelcontextprotocol`; [Azure 部分](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) 則介紹受管理的代管服務及一項 `mcp.microsoft.com/v1` 自訂資源，但沒有實作。 | 已替換為發布者來源連結及具體的實驗界限。 [Playwright 來源](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) 指出其實際套件。 [Azure 來源](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 則區分服務工具與遠端代管服務。兩項外部實作均未有執行。 |
| 07-06：設定指示包含不相符的套件及過時的主機指引 | [原始供應商指南](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) 將 VS Code 設定指向 `settings.json`；第 278、319 及 338 行則嵌入舊版 MarkItDown、Playwright 及 Dev Box 套件名稱。 | [修訂後的指南](microsoft-mcp-servers.md) 連結至現行主機指引及已固定版本的發布者證據。正確記錄的名稱為 Python `markitdown-mcp`、npm `@playwright/mcp`及目錄中列出的 `@microsoft/devbox-mcp`。安裝情況仍屬 <strong>未經核實</strong>; 已移除未固定版本的一鍵指令，而非在未作說明的情況下以其他指令取代。 |
| 07-07：舊版 Foundry 指令並非現行服務指引 | [原始 Foundry 設定](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) 會安裝實驗性的 Git 型實作。 | 該 [發布者通知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 明確標示相關資訊已過時，並引導讀者前往遠端預覽。指南現已保留此區分。預覽是否可用及是否支援相關協定仍屬 <strong>未經核實</strong>. |
| 07-08：外部伺服器描述誇大相容性及成果 | [原始概述](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) 在沒有量度數據的情況下聲稱具有實際影響； [瀏覽器軼事](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) 則聲稱生成的測試首次執行便通過，但沒有可執行的產物。 | 每項外部整合現均明確列出 <strong>未經核實</strong> 的協定/執行界限。來源描述不等同於探索結果、安全認證或經量度的生產力證據。無法取得的 SQL 網誌歸屬及缺乏支持的軼事均已移除。 |

以上屬文件及範例可重現性方面的調查結果。本記錄
不會公開私人漏洞資訊，亦不聲稱已進行全面的
安全評估。

## 來源及版本檢查

本次審查期間， [最新規格網址](https://modelcontextprotocol.io/specification/latest)
重新導向至 `2026-07-28.md` 。
[有版本標記的變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
說明了測試所用的無狀態請求、探索、結果中繼資料、快取欄位及
錯誤代碼變更。

官方 Python SDK 標籤 `v2.3.0` 透過 GitHub 的 Git 參照 API
解析至提交 `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
已安裝套件回報的版本為 `2.3.0`。註冊、提示、
探索及採用方面的來源連結均列於 [範例 README](samples/python/README.md).
領域測試資料及公式均為原創教學程式碼。

外部功能描述已根據以下發布者來源核查：

| 發布者儲存庫 | 已審查修訂版本 | 來源 |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [目錄](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) 及 [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [棄用通知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL 及 Microsoft 365 Agents Toolkit 的描述均歸於
Microsoft 目錄，並非基於對其實作的檢查。
本記錄並未聲稱執行過十項外部整合中的任何一項。

## 重現本機檢查

在 PowerShell 中，從儲存庫根目錄執行：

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

在記錄的執行過程中，虛擬環境置於工作階段成品
儲存空間，而非提交至儲存庫。指令使用該
環境的 Python 絕對路徑；上述相對路徑版本則是
貢獻者可採用的等效工作流程。

| 檢查項目 | 觀察結果 |
| --- | --- |
| 執行環境 | Windows x64、CPython `3.13.17` |
| 全新還原依賴套件 | 結束碼 0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 結束碼 0； `No broken requirements found.` |
| Python 編譯 | 結束碼 0 |
| Pytest | 結束碼 0； `9 passed` |
| 已記錄的用戶端 | 結束碼 0；以下列出觀察到的欄位 |
| Markdown 檢查 | 結束碼 0；CLI `0.24.2`、引擎 `0.42.2` |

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

- 在停用快取後，實際從伺服器探索內容，然後進行具型別的
  功能檢查、工具、資源及提示。
- 兩個支援主題及人工審查標記、固定的醫療保健測試資料，
  以及 `"12.00"` 預期損失結果。
- 五個財務邊界案例，包括零/及完整損失範圍、最大
  風險敞口，以及半仙金額的四捨五入行為。
- 對未知/、缺少測試資料的引數，以及十四種無效
  財務值明確回報錯誤，包括非有限值、負值、超出範圍、
  精度過高、型別錯誤、科學記數法及尾隨換行字元。
- 缺少資源時的 JSON-RPC `-32602`.
- 以獨立程序執行完整文件所述的用戶端。
- 未初始化時的原始 stdio 探索及清單 **，**, 必要的結果
  及快取欄位、伺服器身分中繼資料，以及不支援版本的 `-32022`.

原始請求與高階用戶端的序列化方式互相獨立。
這並非全面的協定相容性測試。

## 獨立 Inspector CLI 檢查

2026-12-03，官方 Inspector CLI 回報的版本為 `2.17.0` ，並
成功列出及呼叫新伺服器的工具，採用 <strong>現代</strong> 模式。
已驗證唯讀來源檢出版本位於
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js 回報 `v26.14.0`。這是針對該 **從來源碼建置的 CLI**,
的證據，並非已發布的 npm 套件、瀏覽器介面，亦非對 Inspector 樹狀結構的審核。

兩次執行的結束碼均為零。 `tools/list` 回傳三項工具：
`lookup_support_article`, `get_training_case`及 `estimate_demo_expected_loss`.
呼叫 `estimate_demo_expected_loss` 回傳 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`及 `formula_version="demo-el-v1"`.

以下指令使用與上述相同的 Python 環境。設定 `$node` 為
Node 可執行檔、 `$inspector` 為來源建置的
`clients\cli\build\index.js`，並設定 `$artifacts` 為現有的私人暫存
目錄，其中包含 `inspector-client.json` 及 `{}`。設定及狀態均保留在該暫存目錄中，不會放入其他使用者的 Inspector 設定。
會將十進位輸入保留為字串，而非依賴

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

`--tool-args-json` 鍵
值強制轉換。每項指令都會啟動各自的 stdio 伺服器程序。/記錄的執行過程將完整結果 JSON 檔案及相應的
一併
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`儲存於工作階段成品儲存空間。已檢查解析後的
`module07-inspector-loss.stderr.log` 結果，確認恰有三項工具，並成功取得合成的
預期損失結果
。 `"12.00"`.

這為本機伺服器補充了跨用戶端證據，但並未驗證
外部整合、HTTP、介面工作流程或完整協定相容性。

## 限制及持續驗證

**未經核實:** HTTP 傳輸及標頭、遠端 OAuth/授權、雲端
部署、瀏覽器工作流程、EHR/資料庫整合、提供者呼叫、
臨床成效、風險模型有效性、合規情況、外部伺服器
修訂版本、非 Windows 執行環境，以及 CPython 以外的執行環境
`3.13.17`。本機測試資料測試並未要求或測試以上任何項目。

依賴套件均為直接依賴版本固定，並非完整的傳遞依賴鎖定檔。
日後的套件可用性及全新環境還原情況，均需要新的證據。
通過這些檢查並不能證明日後仍保持新近或安全。

驗證準則包括 `requirements-test.txt`、上述 pytest
指令及文件所述的用戶端指令。此準則已交予
負責協調根目錄 CI 的人員；此模組層級的變更不會修改根目錄工作流程，
亦不聲稱這些工作流程已執行。

需要正常自動重新翻譯的英文變更：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`及
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
下列目錄中的檔案 `translations/` 或 `translated_images/` 均未有更改。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->