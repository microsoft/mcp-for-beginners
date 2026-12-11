# Go 與 Ruby 參考筆記

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些是參考筆記，不是學習單元。課程沒有 Go 或 Ruby
解答，因此沒有內容可用來對照共用逐字稿。每則
筆記回答遷移團隊通常會提出的一個問題，並附上能解答該問題的
版本連結。

> [!NOTE]
> **未經驗證:** 這次實驗室未安裝或執行 Go 或 Ruby。以下每項
> 陳述皆引自或改寫自連結所指向的標記版本原始碼與
> 版本說明。

## Go 1.9.0：具狀態的 HTTP 會悄悄協商降級

Go SDK 1.9.0 是一個修正與強化版本。其
[版本說明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
表示「不會新增協定版本： `2026-07-28` 仍是最新版本
SDK 協商的版本」。對 2026-07-28 的支援是在
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
中加入，而該版本指出要檢查的設定：

> 可串流 HTTP 傳輸只會在協定版本為
> `2026-07-28` 僅在 `StreamableHTTPOptions.Stateless = true`。如果你想
> 透過 HTTP 提供新協定，請設定 `Stateless = true`；如果你想
> 保留具狀態的工作階段，你的用戶端將會協商降級至 `2025-11-25`.

這個欄位是 `Stateless bool` 在 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其註解將它與無工作階段的 MCP 聯繫起來
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。在
無狀態模式中，處理常式只接受 `POST`，而 `GET` 和 `DELETE` 會取得
`405 Method Not Allowed` (L157, L414-423).

**對本實驗室的重要性.** 具狀態的 Go 伺服器不會讓新式
用戶端失敗。它會回應，而用戶端會使用 2025-11-25。Python SDK 2.3.0 甚至
對此情況有一則註解：伺服器回應 `server/discover` 但
未宣告任何新式版本時 (「go-sdk 的具狀態可串流預設值會
這麼做」) 會取得 `initialize` 後援版本 (`mcp/client/_probe.py` L104-111)。這就是
本實驗室的 `require_modern()` 防護所捕捉的無聲降級。如果你要
遷移 Go HTTP 伺服器，請設定 `Stateless = true` 並檢查追蹤記錄，而不只是
建置結果。

## Ruby 1.13.0：供多個處理程序使用的訂閱匯流排

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
新增可插拔的訂閱匯流排
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。它
要解決的是擴展性問題： `subscriptions/listen` 串流位於
接受它的處理程序中，因此由其他工作者或
複本發布的變更永遠無法送達該串流。PR 稱這是「現代生命週期中
最後一個跨處理程序狀態」。

- 將匯流排傳入可串流 HTTP 傳輸，並使用 `subscription_bus:`
  關鍵字
  ([`streamable_http_transport.rb` v1.13.0 的 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  它必須回應 `publish` 和 `subscribe`，否則傳輸會引發
  `ArgumentError` (L380-382).
- 預設值 `MCP::Server::SubscriptionBus` 是在處理程序內運作
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 《 [訂閱指南](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  》介紹了以 Redis 為後端的匯流排。SDK 沒有附帶任何訊息代理配接器。

**與 Python 比較.** 《
[訂閱課程](../../19-subscriptions/README.md) 》使用 Python 的
`InMemorySubscriptionBus` ，並指出負載平衡器後方的複本需要
一個 `SubscriptionBus` 由共用發布／訂閱服務提供支援。Ruby PR
表示它移植了與 Python 的 `SubscriptionBus` 及 TypeScript 的
`ServerEventBus`相同的擴充點。三者的設計問題都相同：哪個
處理程序持有串流，而在其他地方發生的變更要如何傳送到該處理程序？

## 層級不代表功能承諾

在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)上，Go 和 Ruby
都是 Tier 1。《 [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
》指出，Tasks 等協定擴充功能「並非任何層級的必要條件」。請查閱
各版本的說明，確認是否具備你需要的功能。

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->