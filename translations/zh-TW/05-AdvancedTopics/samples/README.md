# 可執行的進階 MCP 範例

這些範例以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 以及
`azure-ai-ml` **1.35.2**, 並搭配
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)。測試使用 `pytest` **9.2.0**.
多輪往返要求 (MRTR) 讓伺服器在用戶端
重試操作並取得回應之前，先要求輸入。

請依照 [模組設定](../README.md#run-and-validate) 建立並啟用
虛擬環境。請從 `05-AdvancedTopics`執行：

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| 來源 | 課程 | 外部服務 |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 和 [用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) | 情境處理、路由、媒體、進度、資源、提示、MRTR | 無；公開的合成測試資料 |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | 無狀態 Streamable HTTP、Host/Origin 檢查 | 無；僅算術運算、本機且未經驗證 |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 有界串流介接器與清理 | 無；程序內 SDK 佇列 |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | 直接替換 Sampling 的提供者 | 已設定的 Foundry 模型部署 |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 經審查的 Azure ML 作業與已註冊模型工具 | 已設定的工作區、作業和模型 |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 兩位立場相反的代理程式透過共用 MCP 證據進行辯論，再由裁判判定 | 注入的提供者用戶端 |
| [搜尋伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) | 四個 SerpAPI 工具 | 即時執行需要 SerpAPI 金鑰 |
| [Foundry 橋接器](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 透過新版 MCP 呼叫經核准的代理程式函式 | 已設定的 Foundry 專案 |

測試會在付費/雲端提供者的邊界處模擬它們，絕不將它們作為正式環境的
備援方案。本機測試不會執行 Azure/Foundry、SerpAPI 或
分散式訊息代理；這些都需要已佈建的資源和認證。通過本機測試並不代表
已取得雲端授權或具備雲端容量。

情境伺服器將啟動它的作業系統使用者作為身分綁定，僅適用於
本機 stdio。請勿將它公開為共用 HTTP 服務。請參閱
[OAuth 範例](../mcp-oauth2-demo/README.md) 和
[安全性指南](../mcp-security/README.md) 以保護遠端資源。

如需底層 SDK API 的資訊，請參閱
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
和 [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

返回 [模組索引](../README.md) 以選擇課程及其練習。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->