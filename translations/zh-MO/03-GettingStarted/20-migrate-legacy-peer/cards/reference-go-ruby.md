# Go 與 Ruby 參考筆記

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些是參考筆記，並非實作課程。本課程沒有 Go 或 Ruby
解答，因此無法在共用逐字稿上執行任何內容。每則
筆記都解答移植團隊常問的一個問題，並連結至說明該問題的
版本。

> [!NOTE]
> **未經驗證:** 本實驗室沒有安裝或執行 Go 或 Ruby。以下每項
> 陳述均引述或轉述自所連結的標記版本原始碼及
> 發行說明。

## Go 1.9.0：有狀態 HTTP 悄然協商降級

Go SDK 1.9.0 是一個以修正及加固為主的版本。其
[發行說明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
指出它「沒有新增協定修訂版本： `2026-07-28` 仍是最新版本
SDK 會協商使用的版本」。對 2026-07-28 的支援在
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
加入，而該版本列明了要檢查的設定：

> 可串流 HTTP 傳輸只會在協定版本為
> `2026-07-28` 時接受請求。如果 `StreamableHTTPOptions.Stateless = true`你想
> 透過 HTTP 提供新協定，請設定 `Stateless = true`；如果你想
> 保留有狀態工作階段，用戶端便會協商降級至 `2025-11-25`.

此欄位在 `Stateless bool` 中是 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其註解指出此設定與無狀態 MCP 有關
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。在
無狀態模式下，處理常式只接受 `POST`，而 `GET` 和 `DELETE` 會取得
`405 Method Not Allowed` (L157、L414-423).

**這對本實驗室的重要性.** 有狀態的 Go 伺服器不會令現代化
用戶端失敗。它會作出回應，而用戶端會使用 2025-11-25。Python SDK 2.3.0 甚至
有一則註解說明這種情況：伺服器作出回應 `server/discover` 但
沒有宣告任何現代版本 (「go-sdk 的有狀態 streamable 預設會
這樣做」) 便會使用 `initialize` 後備版本 (`mcp/client/_probe.py` L104-111)。這就是
本實驗室的防護機制所捕捉到的 `require_modern()` 靜默降級。如果你要
移植 Go HTTP 伺服器，請設定 `Stateless = true` 並檢查追蹤記錄，而不只是
建置結果。

## Ruby 1.13.0：供多個程序使用的訂閱匯流排

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
新增了可插拔的訂閱匯流排
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。它解決的是擴展性問題：
資料流存在於 `subscriptions/listen` 接受它的程序中，因此由另一個工作程序或
複本發佈的變更永遠無法傳送至該資料流。該 PR 稱這是「現代生命週期中
最後一項跨程序狀態」。
」

- 將匯流排傳入 Streamable HTTP 傳輸時，使用 `subscription_bus:`
  關鍵字參數
  ([`streamable_http_transport.rb` v1.13.0 的 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  它必須回應 `publish` 及 `subscribe`，否則傳輸會引發
  `ArgumentError` (L380-382).
- 預設情況下 `MCP::Server::SubscriptionBus` 會在程序內運作
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 《 [訂閱指南](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  》示範了以 Redis 為後端的匯流排。SDK 沒有隨附任何訊息代理程式介接器。

**與 Python 作比較.** 《
[訂閱課程](../../19-subscriptions/README.md) 》使用 Python 的
`InMemorySubscriptionBus` ，並指出負載平衡器後方的複本需要
一個 `SubscriptionBus` 以共用發佈／訂閱服務為後端的匯流排。Ruby PR
稱它移植了與 Python 的 `SubscriptionBus` 及 TypeScript 的
`ServerEventBus`相同的介接點。三者的設計問題相同：哪個
程序持有資料流，而在其他地方發生的變更要如何傳送至該資料流？

## 級別並不代表功能承諾

在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)中，Go 和 Ruby
同屬 Tier 1。《 [SDK 級別頁面](https://modelcontextprotocol.io/community/sdk-tiers)
》指出，Tasks 等協定擴充功能「並非任何級別的必要要求」。請查閱
各版本的發行說明，確認是否具備所需功能。

返回 [課程概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->