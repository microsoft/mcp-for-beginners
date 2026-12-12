# 可執行的進階 MCP 範例

這些範例以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 與
`azure-ai-ml` **1.35.2**, 完整固定版本列於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)。測試使用 `pytest` **9.2.0**.
多輪往返請求 (MRTR) 讓伺服器在用戶端
重試操作並附上回應之前請求輸入。

請依照 [模組設定](../README.md#run-and-validate) 來建立並啟用
虛擬環境。從 `05-AdvancedTopics`，請執行：

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| 來源 | 課程 | 外部服務 |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 與 [用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) | 情境處理、路由、多媒體、進度、資源、提示、MRTR | 無；公開的合成測試資料 |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | 無狀態 Streamable HTTP、Host/Origin 檢查 | 無；僅有算術運算，限本機且未經驗證 |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 有界串流介接器與清理 | 無；程序內 SDK 佇列 |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | 直接以提供者取代 Sampling | 已設定的 Foundry 模型部署 |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 經審查的 Azure ML 工作與已註冊模型工具 | 已設定的工作區、工作與模型 |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 兩個立場相反的代理程式，與一位法官，共用 MCP 證據 | 注入的提供者用戶端 |
| [搜尋伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) | 四個 SerpAPI 工具 | 供即時執行使用的 SerpAPI 金鑰 |
| [Foundry 橋接器](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 透過現代 MCP 呼叫經核准的代理程式函式 | 已設定的 Foundry 專案 |

測試會模擬付費/雲端服務供應商在其邊界處的行為，絕不將其作為正式環境
備援。本機測試不會測試即時 Azure/Foundry、SerpAPI 或
分散式訊息代理；這些項目需要已佈建的資源和憑證。沒有任何
通過的本機測試代表雲端授權或容量方面的保證。

情境伺服器的身分綁定採用啟動它的作業系統使用者，僅適用於
本機 stdio。請勿將它公開為共用的 HTTP 服務。請使用
[OAuth 範例](../mcp-oauth2-demo/README.md) 與
[安全性指南](../mcp-security/README.md) 來保護遠端資源。

底層 SDK API 的說明，請參閱
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
與 [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

返回 [模組索引](../README.md) 以選擇課程及其練習。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->