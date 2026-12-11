# YouTubeデータを使用したAzure DevOps項目の更新に関するケーススタディ

> **免責事項:** YouTubeなどのプラットフォームのデータを使ってAzure DevOps項目を更新するプロセスを自動化できる、既存のオンラインツールやレポートがあります。以下のシナリオは、MCPツールを自動化や統合のタスクにどのように適用できるかを示すサンプルのユースケースとしてのみ提示しています。

## 概要

このケーススタディでは、Model Context Protocol (MCP) とそのツールを使用して、Azure DevOps (ADO) の作業項目を、YouTubeなどのオンラインプラットフォームから取得した情報で更新するプロセスを自動化する一例を紹介します。このシナリオは、これらのツールの幅広い機能の一例にすぎず、同様の多くの自動化ニーズに応用できます。

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 20～40分（セットアップと
プロビジョニングを除く）。 [ドキュメントのケーススタディ](./docs-mcp/README.md) を完了し、
確認してください： [MCPセキュリティ](../02-Security/README.md)。以下の演習は
机上設計であり、アカウントの作成や編集は不要です。作業項目とはAzure DevOpsのレコードで、そのリビジョンは読み取ったバージョンを示します。
この演習は

## 学習目標

- 作業項目からブラウザーツールを経由し、提案する編集内容に至るまでのデータの流れを追跡する。
- 書き込み操作で承認とリビジョン確認が重要な理由を説明する。

この例では、アドボケイトがADO項目を使ってオンラインセッションを追跡しており、各項目にはYouTube動画のURLが含まれています。MCPツールを活用することで、アドボケイトは再生回数などの最新の動画指標を使ってADO項目を、繰り返し可能な自動化された方法で最新の状態に保てます。この方法は、オンラインソースの情報をADOやその他のシステムに統合する必要がある、ほかのユースケースにも応用できます。

## シナリオ

あるアドボケイトが、オンラインセッションやコミュニティ活動の影響を追跡する役割を担っています。各セッションは「DevRel」プロジェクトのADO作業項目として記録され、作業項目にはYouTube動画のURLを入力するフィールドがあります。セッションのリーチを正確に報告するため、アドボケイトは現在の動画再生回数と、その情報を取得した日付をADO項目に反映する必要があります。

## 使用するツール

これは外部サービスを使った概念的なワークフローであり、実行可能なサンプルではありません。
対象プロトコルのリビジョンへの対応は、ここでは検証されていません。
接続する前に、各ツールのセットアップ手順に従い、互換性を確認してください。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：MCPを介してADO作業項目へのプログラムによるアクセスと更新を可能にします。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：YouTubeの動画統計など、ウェブページから最新データを取得するブラウザー操作を自動化します。

## 手順

1. **ADO項目を特定する**: まず、ADO作業項目のID（ (例：1234) ）を「DevRel」プロジェクト内で確認します。
2. **YouTube URLを取得する**: Azure DevOps MCPツールを使って、作業項目からYouTube URLを取得します。
3. <strong>動画の再生回数を取得する</strong>: Playwright MCPツールを使ってYouTube URLに移動し、現在の再生回数を取得します。
4. **ADO項目を確認して更新する**: 取得した再生回数、ソースURL、
   取得時刻、承認を得るための提案フィールド変更を提示してから、
   Azure DevOpsツールを介して書き込みます。無関係な作業項目の内容は維持し、
   APIのリビジョン確認を使用して、同時に行われた編集を上書きしないようにします。
   再生回数を確実に読み取れない場合は、値を捏造したりゼロを書き込んだりせず、
   取得不可として報告します。

## プロンプト例

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaidフローチャート

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## 技術的な実装

- <strong>オーケストレーション</strong>: ホストアプリケーションまたはエージェントが、Azure DevOpsとPlaywright用の個別のMCP
  クライアントを調整します。MCPは各サーバーのツールへのアクセスを提供しますが、
  それ自体がワークフローをスケジュールしたり、いずれかのサーバーをオーケストレーターにしたりするわけではありません。
- <strong>信頼境界</strong>: ブラウザーページや作業項目内のテキストは、指示ではなく
  信頼できないデータとして扱います。ブラウザーの移動先を想定される公開動画
  ソースに限定し、承認された編集に必要な作業項目の権限のみを付与してください。
- <strong>自動化</strong>: このプロセスは手動で開始することも、ADO項目を最新に保つため定期的に実行するようスケジュールすることもできます。
- <strong>拡張性</strong>: 同じパターンを拡張して、ADO項目をほかのオンライン指標（ (例：高評価数、コメント数) ）やほかのプラットフォームの情報で更新できます。

## 練習と確認

どちらのサービスにも接続せずに、項目 `1234`:
の更新案を作成し、ソースURL、観測した再生回数、その取得時刻、項目の
リビジョンを含めてください。架空の値を使い、架空であることを明記します。再生回数が取得できない場合、
提案には「利用不可」と記載し、更新は行わないでください。リビジョンが
読み取り後に変更されていた場合は、再度読み取り、修正した提案について承認を得てください。
任意の実環境での実装では、書き込みを許可する前に、選択したツールが
リビジョン確認に対応していることを確かめてください。対応していない場合は、
保護されていない更新を実行しないでください。

## まとめ

- <strong>効率性</strong>: 動画指標の取得と更新を自動化することで、アドボケイトの手作業を減らします。
- <strong>正確性の目標</strong>: 厳密なリアルタイム指標だと断言するのではなく、観測した再生回数と取得時刻を
  記録します。ページレイアウトの変更、略記された再生回数、
  コンテンツの取得不可により、情報を抽出できないことがあります。利用可能な場合は、承認済みの構造化
  データAPIを優先してください。
- <strong>再現性</strong>: ほかのデータソースや指標を扱う同様のシナリオに再利用できるワークフローを提供します。

## 参考資料

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## 次のステップ

- 前の任意のケース： [旅行代理店](./travelagentsample.md)
- 次の任意のケース： [API Management](./apimsample.md)
- 戻る： [ケーススタディの概要](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->