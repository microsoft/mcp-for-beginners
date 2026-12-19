# ケーススタディ：YouTubeデータを使用したAzure DevOps項目の更新

> **免責事項:** YouTubeなどのプラットフォームのデータを使ってAzure DevOps項目を更新するプロセスを自動化できる、既存のオンラインツールやレポートがあります。以下のシナリオは、MCPツールを自動化や統合のタスクにどのように適用できるかを示すサンプルユースケースとしてのみ提示しています。

## 概要

このケーススタディでは、Model Context Protocol (MCP) とそのツールを使って、Azure DevOps (ADO) の作業項目を、YouTubeなどのオンラインプラットフォームから取得した情報で更新するプロセスを自動化する方法の一例を紹介します。ここで説明するシナリオは、これらのツールが持つ幅広い機能の一例にすぎず、同様の多くの自動化ニーズに応用できます。

このレッスンの対象は、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 20～40分（セットアップおよび
プロビジョニングの時間を除く）。 [ドキュメントのケーススタディ](./docs-mcp/README.md) を完了し、
MCPセキュリティ [を確認してください](../02-Security/README.md)。以下の演習は
机上設計であり、アカウントの作成や編集は必要ありません。作業項目は
Azure DevOpsのレコードであり、そのリビジョンは読み取ったバージョンを識別します。

## 学習目標

- 作業項目からブラウザーツールを経由し、提案された編集内容に至るまでのデータの流れを追跡する。
- 書き込み操作において、承認とリビジョンの確認が重要な理由を説明する。

この例では、AdvocateがADO項目を使ってオンラインセッションを追跡しており、各項目にはYouTube動画のURLが含まれています。MCPツールを活用することで、Advocateは再生回数などの最新動画指標をADO項目に反映し、繰り返し実行できる形で自動化できます。この方法は、オンライン情報をADOやその他のシステムに統合する必要がある、ほかのユースケースにも応用できます。

## シナリオ

Advocateは、オンラインセッションやコミュニティへの参加の影響を追跡する役割を担っています。各セッションは「DevRel」プロジェクトのADO作業項目として記録され、作業項目にはYouTube動画のURLを格納するフィールドがあります。セッションのリーチを正確に報告するため、Advocateは動画の現在の再生回数と、その情報を取得した日付でADO項目を更新する必要があります。

## 使用するツール

これは外部サービスを利用する概念的なワークフローであり、実行可能なサンプルではありません。
対象のプロトコルリビジョンへの対応は、ここでは確認されていません。
接続する前に、各ツールのセットアップ手順に従い、互換性を確認してください。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：MCPを介してADO作業項目へのプログラムによるアクセスと更新を可能にします。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：YouTubeの動画統計など、ウェブページから最新データを抽出するブラウザー操作を自動化します。

## 手順ごとのワークフロー

1. **ADO項目を特定する**: 最初にADO作業項目IDを確認します (例：1234) 「DevRel」プロジェクト内で。
2. **YouTube URLを取得する**: Azure DevOps MCPツールを使い、作業項目からYouTube URLを取得します。
3. <strong>動画の再生回数を抽出する</strong>: Playwright MCPツールを使ってYouTube URLに移動し、現在の再生回数を抽出します。
4. **ADO項目を確認して更新する**: 取得した再生回数、参照元URL、
   取得日時、および提案するフィールドの変更内容を、書き込み前に承認用として提示します
   。Azure DevOpsツールを介して書き込む際は、作業項目の無関係な内容を保持し、
   APIのリビジョン確認を使用して、同時編集による上書きを防ぎます。再生回数を
   確実に読み取れない場合は、値を捏造したりゼロを書き込んだりせず、
   取得できないと報告します。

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

- <strong>オーケストレーション</strong>: ホストアプリケーションまたはエージェントが、Azure DevOps用とPlaywright用の個別のMCP
  クライアントを調整します。MCPは各サーバーのツールへのアクセスを提供しますが、
  それ自体がワークフローをスケジュールしたり、いずれかのサーバーをオーケストレーターにしたりするわけではありません。
- <strong>信頼境界</strong>: ブラウザーのページや作業項目のテキストは信頼できないデータとして扱い、
  指示として扱わないでください。ブラウザーの移動先を想定される公開動画の
  ソースに制限し、承認済みの編集に必要な作業項目の権限のみを付与してください。
- <strong>自動化</strong>: このプロセスは手動で開始することも、定期的に実行するようスケジュールしてADO項目を最新の状態に保つこともできます。
- <strong>拡張性</strong>: 同じパターンを使って、ほかのオンライン指標 (（例：高評価数、コメント数）) や、ほかのプラットフォームの指標でADO項目を更新することもできます。

## 練習と確認

どちらのサービスにも接続せずに、項目の更新案を作成してください `1234`:
。参照元URL、観測した回数、その取得時刻、および項目の
リビジョンを含めてください。値は架空のものを使用し、その旨を明記します。回数が不明な場合は、
更新案に「取得できない」と記載し、更新は行わないでください。リビジョンが
読み取り後に変更されていた場合は、再度読み取り、修正した更新案の承認を得てください。
ライブ環境での任意の実装を行う場合は、書き込みを許可する前に、選択したツールが
リビジョン確認に対応していることを確認してください。対応していない場合は、
保護されていない更新を実行しないでください。

## まとめ

- <strong>効率性</strong>: 動画指標の取得と更新を自動化することで、Advocateの手作業を削減します。
- <strong>正確性の目標</strong>: 正確なリアルタイム指標だと断定するのではなく、観測した回数と取得時刻を
  記録します。ページレイアウトの変更、略記された数値、利用できない
  コンテンツにより抽出できない場合があります。利用可能であれば、認可された構造化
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