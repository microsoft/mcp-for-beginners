# 路由 MCP 工具請求

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和 `mcp` **2.3.0** 模組的
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含設定、下載
和雲端資源佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
路由會選擇處理請求的目的地。
當服務達到容量上限時，背壓會減緩或拒絕新工作。
冪等作業可以重複執行，而不會造成額外效果。

## 學習目標

- 為已知服務實作依內容路由。
- 區分應用程式路由與 HTTP 方法/名稱路由。
- 規劃負載平衡機制，納入期限、健康檢查與背壓。
- 在選擇後端之前套用授權。

## 執行範例

這個 [進階伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 會透過官方 MCP SDK 提供
`route_query` 這項工具。其主題列舉會選擇
兩個已知後端之一 `weather` 或 `security`，並同時傳回文字與
來源識別碼。不支援的目的地會因結構描述驗證失敗。

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

用戶端會列印通訊協定探索結果和固定資料文件；它不會
呼叫 `route_query`。測試會呼叫該工具並傳入 `security` ，並檢查
結果的 `source` 是否為 `security`；也會檢查任意 URL 是否遭到拒絕。
遭到拒絕。請查看 pytest 的通過/失敗摘要。如果 `mcp` 無法匯入，
請在 [模組設定](../README.md#run-and-validate).

中啟用環境。 [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
會顯示模型如何選擇這項工具，並明確設定允許清單及核准程序，
之後主機才會執行呼叫。模型無法提供任意
目的地 URL，也無法變更允許使用的工具。

## 路由層

| 層級 | 職責 |
| --- | --- |
| MCP HTTP 傳輸 | 比對 `Mcp-Method`/`Mcp-Name` 與作業 |
| 應用程式政策 | 檢查身分、權限、輸入和目的地 |
| 內容路由器 | 為所要求的主題選擇符合資格的後端 |
| 負載平衡器 | 在已授權的後端中選擇正常運作的複本 |
| 提供者用戶端 | 限制請求；使用服務專屬憑證 |

路由標頭不是身分聲明。請勿使用模型產生的標頭
繞過政策。主題或文件名稱用來選擇內容，而非權限。

## 安全地擴展決策機制

在導入模型分類器之前，先使用明確的路由規則。
使用已標記的查詢來衡量分類器的錯誤率、延遲和成本。如果
分類器無法有把握地做出選擇，請明確回覆不支援該請求，
或透過
[多輪往返請求 (MRTR)](../mcp-protocol-features/README.md)要求澄清。在
MRTR 中，伺服器會要求提供輸入，而用戶端則在收到回覆後重試。
請勿在未告知的情況下，將敏感資料傳送給其他提供者。

在已授權的後端內，根據實測的佇列深度、延遲和健康狀態
進行負載平衡。限制併發數和重試次數；具有外部
副作用的工具呼叫必須具備冪等性，才能進行故障轉移。斷路器必須回報
服務無法使用，而不是回傳捏造的結果。

MCP 不再提供用於維持親和性的通訊協定工作階段。請將必要的
跨呼叫狀態存放在已授權的共用後端，並傳遞
[由伺服器產生的控制代碼](../mcp-root-contexts/README.md)。探索結果與工具
目錄不得因連線而異。

## 練習

新增第三個允許清單中的主題，接著測試其路由，以及對
任意 URL 的拒絕情形。設計一個雙複本後端，並制定其期限、
併發上限、健康狀態政策和重試規則。本機範例不會
測量負載或測試分散式故障轉移；在依賴這些機制之前，請先針對你的
部署進行測試。

## 檢查與回顧

在此範例中，模型能否選擇任意後端 URL？不能。此工具
只接受 `weather` 和 `security` 主題。路由會在政策檢查後選擇
目的地；路由選擇本身並非授權。

## 接下來

**上一課:** [明確脈絡](../mcp-root-contexts/README.md) ·
**下一課:** [直接呼叫模型](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->