# Go 與 Ruby 參考備註

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些是參考備註，不是一個課程路徑。課程沒有 Go 或 Ruby 的
解答，因此沒有可用來對照共用逐字稿的內容。每則
備註回答一個遷移團隊通常會提出的問題，並附上能回答該問題的
版本連結。

> [!NOTE]
> **未經驗證:** 本次實驗室未安裝或執行 Go 或 Ruby。以下每項
> 陳述皆摘錄或改寫自所連結的標記版本原始碼與
> 版本說明。

## Go 1.9.0：有狀態 HTTP 會悄然協商降版

Go SDK 1.9.0 是一個修正與強化版本。其
[版本說明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
指出「沒有新增協定版本： `2026-07-28` 仍是最新版本
SDK 會協商的版本」。對 2026-07-28 的支援是在
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
中加入，而該版本說明列出要檢查的設定：

> 可串流 HTTP 傳輸會接受協定版本為
> `2026-07-28` 的請求，只有在 `StreamableHTTPOptions.Stateless = true`。如果你想
> 透過 HTTP 提供新協定，請設定 `Stateless = true`；如果你想要
> 保留有狀態工作階段，客戶端將協商降至 `2025-11-25`.

此欄位是 `Stateless bool` 位於 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其註解將它與無狀態 MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))連結。在
無狀態模式中，處理常式只接受 `POST`，而 `GET` 以及 `DELETE` 會取得
`405 Method Not Allowed` (L157、L414-423).

**這對本實驗室的重要性.** 有狀態的 Go 伺服器不會讓新式
客戶端失敗。它會回應，而客戶端會使用 2025-11-25。Python SDK 2.3.0 甚至
有一則註解說明這種情況：伺服器回應 `server/discover` 但
未公布任何新式版本 (「go-sdk 的有狀態可串流預設值會執行
這個動作」) 因而取得 `initialize` 備援版本 (`mcp/client/_probe.py` L104-111)。這就是
本實驗室的 `require_modern()` 防護機制會捕捉的靜默降版。如果你
遷移 Go HTTP 伺服器，請設定 `Stateless = true` 並檢查追蹤記錄，而不只是
建置結果。

## Ruby 1.13.0：供多個程序使用的訂閱匯流排

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
新增可插拔的訂閱匯流排
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。它要解決的
是擴展性問題： `subscriptions/listen` 串流存在於
接受它的程序中，因此由另一個工作者或
複本發布的變更永遠無法傳送給它。PR 稱這是「現代生命週期中
唯一尚存的跨程序狀態」。

- 將匯流排傳入可串流 HTTP 傳輸，並使用 `subscription_bus:`
  關鍵字
  ([`streamable_http_transport.rb` v1.13.0 的 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  它必須回應 `publish` 以及 `subscribe`，否則傳輸會引發
  `ArgumentError` (L380-382).
- 預設值 `MCP::Server::SubscriptionBus` 是程序內的
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 該 [訂閱指南](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  描述以 Redis 為後端的匯流排。SDK 未附帶任何訊息代理配接器。

**與 Python 比較.** 這個
[訂閱課程](../../19-subscriptions/README.md) 使用 Python 的
`InMemorySubscriptionBus` ，並指出負載平衡器後方的複本需要
一個 `SubscriptionBus` 以共用發布-訂閱服務為後端的。Ruby PR
說明它移植了與 Python 的 `SubscriptionBus` 以及 TypeScript 的
`ServerEventBus`相同的介面。三者的設計問題都相同：哪個
程序持有串流，而在其他地方所做的變更要如何傳送到該處？

## 層級並非功能承諾

在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)中，Go 和 Ruby
都是 Tier 1。 [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出，Tasks 等協定擴充功能「任何層級都不要求」。請查看
各版本說明，確認是否包含你需要的功能。

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->