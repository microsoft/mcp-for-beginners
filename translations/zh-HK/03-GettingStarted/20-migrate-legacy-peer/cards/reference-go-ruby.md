# Go 和 Ruby 參考筆記

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些是參考筆記，並非教學單元。課程沒有 Go 或 Ruby
解答，因此這裏沒有內容可用來對照共用的逐字稿。每則
筆記都回答一個遷移團隊通常會提出的問題，並附上相關
版本的連結。

> [!NOTE]
> **未經驗證:** 本實驗沒有安裝或執行 Go 或 Ruby。以下每項
> 陳述均摘錄或改述自所連結的標記版本原始碼及
> 版本說明。

## Go 1.9.0：有狀態 HTTP 會在不知不覺間協商降級

Go SDK 1.9.0 是一個修正及強化版本。其
[版本說明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
指出它「不會新增協定修訂版本： `2026-07-28` 仍是最新版本
SDK 會進行協商」。對 2026-07-28 的支援在
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
推出，而該版本指出要檢查這項設定：

> 可串流 HTTP 傳輸只會接受協定版本為
> `2026-07-28` 的請求。只有在 `StreamableHTTPOptions.Stateless = true`。如果你想
> 透過 HTTP 提供新協定，請設定 `Stateless = true`；如果你想
> 保留有狀態工作階段，你的用戶端就會協商降級至 `2025-11-25`.

該欄位是 `Stateless bool` ，位於 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其註解指出這與無工作階段的 MCP 有關
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。在
無狀態模式下，處理常式只會接受 `POST`，而 `GET` 和 `DELETE` 會取得
`405 Method Not Allowed` (L157、L414-423).

**這對本實驗的重要性.** 有狀態的 Go 伺服器不會令新式
用戶端失敗。它會作出回應，而用戶端會使用 2025-11-25 版本。Python SDK 2.3.0 甚至
有一則註解說明這種情況：伺服器作出回應， `server/discover` 但
沒有宣告任何新式版本 (「go-sdk 的有狀態可串流預設設定會
這樣做」) 會取得 `initialize` 後備版本 (`mcp/client/_probe.py` L104-111)。」這正是
本實驗的 `require_modern()` 防護機制會捕捉到的靜默降級。如果你要
遷移 Go HTTP 伺服器，請設定 `Stateless = true` 並檢查追蹤記錄，而不只是
建置結果。

## Ruby 1.13.0：供多個處理程序使用的訂閱匯流排

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
新增了可插拔的訂閱匯流排
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。它
要解決的是擴展問題：一條 `subscriptions/listen` 串流會留在
接受它的處理程序中，因此由另一個工作程序或
複本發佈的變更永遠無法傳送到該串流。PR 稱這是「現代生命週期中
最後一項跨處理程序狀態」。

- 將匯流排傳入可串流 HTTP 傳輸，使用 `subscription_bus:`
  關鍵字參數
  ([`streamable_http_transport.rb` v1.13.0 的 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  它必須支援 `publish` 和 `subscribe`，否則傳輸會引發
  `ArgumentError` (L380-382).
- 預設匯流排 `MCP::Server::SubscriptionBus` 僅限處理程序內使用
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 該 [訂閱指南](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  示範如何使用 Redis 匯流排。SDK 沒有隨附任何訊息代理程式配接器。

**與 Python 比較.** 這個
[訂閱課程](../../19-subscriptions/README.md) 使用 Python 的
`InMemorySubscriptionBus` ，並指出負載平衡器後方的複本需要
一個 `SubscriptionBus` 由共用發佈－訂閱服務支援的匯流排。Ruby PR
表示它移植了與 Python 的 `SubscriptionBus` 及 TypeScript 的
`ServerEventBus`相同接合點。三者的設計問題都一樣：
哪個處理程序持有串流，而在其他地方作出的變更又如何傳送到該串流？

## 支援級別不代表功能承諾

在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)中，Go 和 Ruby
同屬 Tier 1。 [SDK 支援級別頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出，Tasks 等協定擴充功能「任何支援級別都不要求提供」。請查看
各版本的說明，確認是否包含你需要的功能。

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->