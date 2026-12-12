# 可執行的進階 MCP 範例

這些範例以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 以及
`azure-ai-ml` **1.35.2**, 完整的固定版本資訊位於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
多輪往返請求 (MRTR) 讓伺服器可在用戶端
收到回應後重試操作之前，先請求輸入。

請按照 [模組設定指南](../README.md#run-and-validate) 以建立並啟用
虛擬環境。從 `05-AdvancedTopics`執行：

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| 來源 | 課程 | 外部服務 |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 及 [用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) | 內容處理器、路由、多媒體、進度、資源、提示、MRTR | 無；公開的合成測試資料 |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | 無狀態 Streamable HTTP、Host/Origin 檢查 | 無；僅執行算術運算，於本機執行且未經驗證 |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 有界串流介面卡及清理 | 無；程序內的 SDK 佇列 |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | 直接替換 Sampling 的供應商 | 已配置的 Foundry 模型部署 |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 經審核的 Azure ML 工作及已註冊模型工具 | 已配置的工作區、工作及模型 |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 兩個立場相反的代理程式及一位裁判，共用 MCP 證據 | 注入的供應商用戶端 |
| [搜尋伺服器](../../../../05-AdvancedTopics/web-search-mcp/server.py) | 四個 SerpAPI 工具 | 供即時執行使用的 SerpAPI 金鑰 |
| [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 透過現代 MCP 呼叫獲批准的代理程式函式 | 已配置的 Foundry 專案 |

測試會在付費/雲端服務供應商的邊界處模擬它們，絕不將其用作正式環境的
後備方案。本機測試不會測試即時 Azure/Foundry、SerpAPI 或
分散式訊息代理；這些服務需要已配置的資源及憑證。本機測試沒有
通過，並不代表已獲得雲端授權或具備雲端容量。

內容伺服器的身分綁定使用啟動程序的作業系統使用者，只適用於
本機 stdio。請勿將其公開為共用 HTTP 服務。請使用
[OAuth 範例](../mcp-oauth2-demo/README.md) 及
[安全指引](../mcp-security/README.md) 以保護遠端資源。

如需底層 SDK API，請參閱
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry 函式呼叫](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
及 [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

返回 [模組索引](../README.md) 以選擇課程及其練習。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->