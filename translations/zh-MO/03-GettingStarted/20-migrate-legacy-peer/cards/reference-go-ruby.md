# Go 和 Ruby 參考筆記

> 本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些是參考筆記，並非課程環節。本課程沒有 Go 或 Ruby
解答，因此沒有內容可用來對照共用逐字稿。每則
筆記解答遷移團隊通常會提出的一個問題，並附上相關
版本的連結。

> [!NOTE]
> **未經驗證:** 本實驗並未安裝或執行 Go 或 Ruby。以下所有
> 陳述均引述或轉述自連結所指向的標記版本原始碼及
> 版本說明。

## Go 1.9.0：有狀態 HTTP 會悄然降級協商

Go SDK 1.9.0 是一個修正及強化版本。其
[版本說明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
指出：「不會新增協定版本： `2026-07-28` 仍是
SDK 協商的最新版本」。對 2026-07-28 的支援是在
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
加入，而該版本說明指出要檢查此設定：

> 可串流 HTTP 傳輸只會在協定版本為
> `2026-07-28` 時接受請求。如果你想 `StreamableHTTPOptions.Stateless = true`透過 HTTP 提供新協定，請設定
> ；如果你想 `Stateless = true`保留有狀態工作階段，客戶端便會協商降級至
> 。 `2025-11-25`.

此欄位在 `Stateless bool` 中的名稱是 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其註解將此欄位與無狀態 MCP 關聯起來
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。在
無狀態模式下，處理常式只接受 `POST`，而 `GET` 和 `DELETE` 會取得
`405 Method Not Allowed` (L157、L414-423).

**這對本實驗的重要性.** 有狀態的 Go 伺服器不會令新式
客戶端失敗。它會作出回應，而客戶端便會使用 2025-11-25。Python SDK 2.3.0 甚至
對此情況有一則註解：伺服器回應了 `server/discover` 但
沒有宣告任何新式版本時， (「go-sdk 的有狀態串流預設設定會這樣處理」
，並會取得) 後備版本 `initialize` L104-111 (`mcp/client/_probe.py` 。這正是本實驗的)防護機制會捕捉到的
靜默降級。如果你要 `require_modern()` 遷移 Go HTTP 伺服器，請設定
並檢查追蹤記錄，而不只是 `Stateless = true` 建置結果。
建置結果。

## Ruby 1.13.0：支援多個程序的訂閱匯流排

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
新增了可插拔的訂閱匯流排
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。它
要解決的是擴展性問題：一個 `subscriptions/listen` 串流會留在接受連線的程序中，因此由另一個工作者或
複本發佈的變更無法傳到該串流。PR 稱這是「現代生命週期中
最後一項跨程序狀態」
。

- 將匯流排透過 `subscription_bus:`
  關鍵字參數
  ([`streamable_http_transport.rb` v1.13.0 的 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  傳入可串流 HTTP 傳輸。它必須回應 `publish` 和 `subscribe`，否則傳輸會引發
  `ArgumentError` (L380-382).
- 預設匯流排 `MCP::Server::SubscriptionBus` 是在程序內運作
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 《 [訂閱指南](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  》示範了以 Redis 為後端的匯流排。SDK 並未隨附任何訊息代理配接器。

**與 Python 比較.** 《
[訂閱課程](../../19-subscriptions/README.md) 》使用 Python 的
`InMemorySubscriptionBus` ，並指出負載平衡器後方的複本需要
一個 `SubscriptionBus` 由共用發佈訂閱服務支援的匯流排。Ruby PR
表示它移植了與 Python 的 `SubscriptionBus` 和 TypeScript 的
`ServerEventBus`相同的擴充點。三者的設計問題都一樣：哪個
程序持有串流，以及在其他地方作出的變更要如何傳到串流？

## 級別並非功能承諾

在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)中，Go 和 Ruby
同屬 Tier 1。《 [SDK 級別頁面](https://modelcontextprotocol.io/community/sdk-tiers)
》指出，Tasks 等協定擴充功能「任何級別都不要求支援」。請查閱
各版本的說明，確認是否具備所需功能。

返回 [課程概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->