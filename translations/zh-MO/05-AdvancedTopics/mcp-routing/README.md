# 路由 MCP 工具請求

本課適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和 `mcp` **2.3.0** 來自模組的
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
以及雲端資源配置。請完成 [Module 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
路由會選擇負責處理請求的目的地。
當服務達到其容量上限時，背壓會減慢或拒絕新工作。
冪等操作可以重複執行，而不會產生額外效果。

## 學習目標

- 實作以內容為依據、路由至已知服務的功能。
- 區分應用程式路由與 HTTP 方法/名稱路由。
- 規劃負載平衡，並設定期限、健康檢查及背壓。
- 在選擇後端之前執行授權。

## 執行範例

這個 [進階伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 會公開
`route_query` 此工具透過官方 MCP SDK 提供。其主題列舉會選擇
兩個已知後端之一 `weather` 或 `security`，並同時傳回文字及
來源識別碼。不支援的目的地會在結構描述驗證時被拒絕。

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

客戶端會顯示通訊協定探索結果及固定範例文件；它不會
呼叫 `route_query`。測試會使用以下內容呼叫該工具 `security` 並檢查
結果的 `source` 是否為 `security`；亦會檢查任意 URL 是否會被
拒絕。預期 pytest 顯示通過/失敗摘要。如果 `mcp` 無法匯入，
請在 [模組設定](../README.md#run-and-validate).

這個 [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
會展示模型如何選擇此工具，並在主機執行呼叫之前明確設定允許清單及審批程序。
模型不能提供任意
目的地 URL，亦不能更改允許使用的工具。

## 路由層

| 層級 | 職責 |
| --- | --- |
| MCP HTTP 傳輸 | 配對 `Mcp-Method`/`Mcp-Name` 至相應操作 |
| 應用程式政策 | 檢查身分、權限、輸入及目的地 |
| 內容路由器 | 為請求的主題選擇符合條件的後端 |
| 負載平衡器 | 在獲授權的後端中選擇健康的複本 |
| 供應商客戶端 | 限制請求；使用服務專用憑證 |

路由標頭並非身分聲明。不要使用由模型產生的標頭
規避政策。主題或文件名稱只用來選擇內容，不代表權限。

## 安全地擴展決策流程

在引入基於模型的分類器之前，先使用明確的路由規則。
根據已標記的查詢，評估分類器的錯誤率、延遲及成本。如果
分類器無法有把握地作出選擇，便應明確拒絕不支援的請求，
或透過
[多輪往返請求 (MRTR)](../mcp-protocol-features/README.md)要求澄清。在
MRTR 中，伺服器會要求提供輸入，而客戶端會在收到回應後重試。
不要在未明確告知的情況下，將敏感資料傳送至其他供應商。

在獲授權的後端內，根據實際量度的佇列深度、延遲及健康狀況
進行負載平衡。限制並行數及重試次數；涉及外部副作用的工具呼叫，
必須具備冪等性，才可進行故障切換。斷路器必須回報
服務不可用，而非傳回虛構結果。

MCP 不再提供用於維持親和性的協定工作階段。必須將
跨呼叫狀態儲存在獲授權的共用後端，並傳遞由
[伺服器產生的控制代碼](../mcp-root-contexts/README.md)。探索結果及工具
目錄不得因連線而有所不同。

## 練習

新增第三個列入允許清單的主題，然後測試其路由及對
任意 URL 的拒絕處理。設計一個雙複本後端，並說明其期限、
並行數上限、健康政策及重試規則。本機範例不會
量度負載或測試分散式故障切換；在依賴這些機制之前，請先在你的
部署環境中進行測試。

## 檢查與回顧

在此範例中，模型能否選擇任意後端 URL？不能。此工具
只接受 `weather` 及 `security` 主題。路由會在政策檢查後選擇目的地；路由選擇本身並不代表已獲授權。
—

## 下一步

**上一頁:** [明確的上下文](../mcp-root-contexts/README.md) ·
**下一頁:** [直接呼叫模型](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->