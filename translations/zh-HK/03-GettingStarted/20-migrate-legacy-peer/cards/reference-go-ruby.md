# Go 與 Ruby 參考備註

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些是參考備註，並非學習路線。課程沒有 Go 或 Ruby
解答，因此沒有內容可用來對照共用逐字稿。每則
備註都會回答遷移團隊通常會問的一個問題，並連結至解答該問題的
版本。

> [!NOTE]
> **未經核實:** 這個實驗室沒有安裝或執行 Go 或 Ruby。以下每項
> 陳述均摘錄或轉述自所連結的標記版本原始碼及
> 發行說明。

## Go 1.9.0：有狀態 HTTP 靜靜地協商降級

Go SDK 1.9.0 是修正及強化版本。其
[發行說明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
表示「沒有新增協定修訂版本： `2026-07-28` 仍然是最新版本
SDK 會協商」。對 2026-07-28 的支援於
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
推出，而該版本指出要檢查的設定：

> 串流式 HTTP 傳輸只會接受協定版本為
> `2026-07-28` 的請求，前提是 `StreamableHTTPOptions.Stateless = true`。如果你想
> 透過 HTTP 提供新協定，請設定 `Stateless = true`；如果你想
> 保留有狀態工作階段，你的用戶端會協商降級至 `2025-11-25`.

該欄位是 `Stateless bool` 在 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其註解將它與無狀態 MCP 聯繫起來
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。在
無狀態模式下，處理常式只會接受 `POST`，而 `GET` 及 `DELETE` 會取得
`405 Method Not Allowed` (L157、L414-423).

**這對本實驗室有何重要.** 有狀態 Go 伺服器不會令現代
用戶端失敗。它會作出回應，而用戶端會使用 2025-11-25。Python SDK 2.3.0 甚至
也有針對這種情況的註解：伺服器作出回應， `server/discover` 但
沒有宣告任何現代版本， (「go-sdk 的有狀態串流式預設值會
這樣做」) 便會採用 `initialize` 後備版本 (`mcp/client/_probe.py` L104-111)。這正是
本實驗室的 `require_modern()` 防護機制會捕捉到的靜默降級。如果你
要遷移 Go HTTP 伺服器，請設定 `Stateless = true` 並檢查追蹤記錄，而不只是
建置結果。

## Ruby 1.13.0：供多個程序使用的訂閱匯流排

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
新增了可插拔的訂閱匯流排
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。它
要解決的是擴展問題：一個 `subscriptions/listen` 串流會留在
接收它的程序中，因此其他工作程序或副本發佈的變更永遠無法傳送到該串流。PR 稱這是「現代生命週期中唯一剩下的
跨程序狀態」。
」

- 將匯流排傳入 Streamable HTTP 傳輸時，請使用 `subscription_bus:`
  關鍵字
  ([`streamable_http_transport.rb` v1.13.0 的 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  它必須回應 `publish` 及 `subscribe`，否則傳輸會引發
  `ArgumentError` (L380-382).
- 預設值 `MCP::Server::SubscriptionBus` 是在程序內
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 「 [訂閱指南](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  示範了以 Redis 為後端的匯流排。SDK 並沒有隨附任何訊息代理程式介接器。

**與 Python 比較.** 「
[訂閱課程](../../19-subscriptions/README.md) 使用 Python 的
`InMemorySubscriptionBus` 並指出，負載平衡器後方的副本需要
一個 `SubscriptionBus` 由共用發佈訂閱服務支援的項目。Ruby PR
表示它移植了與 Python 的 `SubscriptionBus` 及 TypeScript 的
`ServerEventBus`相同的接合點。三者的設計問題相同：哪個
程序持有串流，而在其他地方作出的變更要如何傳送到該串流？

## 級別並非功能承諾

在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk)上，Go 和 Ruby
同屬 Tier 1。「 [SDK 級別頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出，Tasks 等協定擴充功能「並非任何級別的必要項目」。請查閱
各版本的發行說明，確認是否包含你需要的功能。

返回 [課程概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->