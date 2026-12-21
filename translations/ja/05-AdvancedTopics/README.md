# MCPの高度なトピック

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonの例では **3.13.17** および公式の `mcp` SDK **2.3.0**.
OAuthサンプルではJava **25.0.5.1+2**, Spring AI **2.1.0**, およびMCP Java
SDK **2.2.0**. すべてのプロバイダーのバージョン指定を含む [実行可能なサンプル](./samples/README.md) を参照してください
また、 [OAuthのセットアップ](./mcp-oauth2-demo/README.md) については、MavenとSpring Bootのバージョンを確認してください。

[![高度なMCP：安全でスケーラブルなマルチモーダルAIエージェント](../../../translated_images/ja/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

画像を選択してレッスン動画を視聴してください。

マルチモーダル統合、スケーラビリティ、セキュリティ、エンタープライズ統合を探る
Model Context Protocolの (MCP) アプリケーションにおける。

## このモジュールの位置付け

モジュール番号は、すべてのレッスンを読む順番を示すものではありません。ガイド付き学習の途中で、次の2つのタイミングに
このインデックスに戻ってください。

1. **ステージ3：認可.** 次を完了してください： [モジュール02のセキュリティ](../02-Security/README.md)
   と [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md).
   次に、順番に [OAuth](./mcp-oauth2-demo/README.md) と
   [Microsoft Entra ID](./mcp-security-entra/README.md)に取り組みます。その後、
   テスト [と](../03-GettingStarted/08-testing/README.md) デプロイに進んでください。
2. **ステージ5：高度なトピック.** 「 [モジュール09](../09-CaseStudy/README.md),
   を終えたらここに戻り、目的に合った他のレッスンを選びます。まずは
   [統合](./mcp-integration/README.md)から始めるか、表からトピックを選んでください。

OAuthとEntraのレッスンは中級者向けで、その他のレッスンは上級者向けです。
各レッスンの所要時間は **60～120分**, 程度です。セットアップ、ダウンロード、
クラウドのプロビジョニングにかかる時間は含みません。このインデックスはナビゲーション用であり、時間制限付きのレッスンではありません。

## 概要

ローカルの例を使ってプロトコルの動作を学び、その後、デプロイ前にID、
サービスの可用性、容量をそれぞれ個別に評価してください。

実行可能なレッスンでは、初期化ハンドシェイクやプロトコルセッションを使わずに、最新のディスカバリーとリクエストごとのメタデータを使用します。
非推奨となったRootsとSamplingの例は、明示的なコンテキストとプロバイダーへの直接呼び出しに置き換えられています。
Tasksは任意の拡張機能であり、実験的なコア機能ではありません。
複数回のラウンドトリップを伴うリクエスト
（ (MRTR) ）では、サーバーが追加の入力を要求し、
クライアントがその応答を使って操作を再試行できます。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- MCPフレームワークにマルチモーダル機能を実装する
- 高負荷のシナリオに対応するスケーラブルなMCPアーキテクチャを設計する
- MCPのセキュリティ原則に沿ったベストプラクティスを適用する
- MCPをエンタープライズAIシステムやフレームワークと統合する
- 本番環境でパフォーマンスと信頼性を最適化する

## レッスンとサンプルプロジェクト

| リンク | タイトル | 説明 |
| ------ | ------- | ------------- |
| [5.1 Azureとの統合](./mcp-integration/README.md) | Azureと統合する | Azure上のMCPサーバーを統合する方法を学びます |
| [5.2 マルチモーダルサンプル](./mcp-multi-modality/README.md) | MCPマルチモーダルサンプル | 音声、画像、マルチモーダル応答のサンプル |
| [5.3 MCP OAuth2サンプル](./mcp-oauth2-demo/README.md) | OAuth2デモ | ローカルリソースにバインドされた認可と実際のMCPツールを使用します。Azureへのデプロイには別途構成と検証が必要です。 |
| [5.4 明示的なコンテキスト](./mcp-root-contexts/README.md) | 明示的なコンテキスト | 引数、リソースURI、認可済みのサーバー発行ハンドルを通じてコンテキストを渡す |
| [5.5 ルーティング](./mcp-routing/README.md) | ルーティング | さまざまな種類のルーティングについて学びます |
| [5.6 モデルを直接呼び出す](./mcp-sampling/README.md) | モデルを直接呼び出す | 非推奨のSamplingを、範囲を限定して明示的に構成したプロバイダー呼び出しに置き換える |
| [5.7 スケーリング](./mcp-scaling/README.md) | スケーリング | スケーリングについて学びます |
| [5.8 セキュリティ](./mcp-security/README.md) | セキュリティ | MCPサーバーを保護する |
| [5.9 Web検索サンプル](./web-search-mcp/README.md) | Web検索MCP | SerpAPIと統合し、リアルタイムのWeb、ニュース、製品検索、質疑応答を行うPython製MCPサーバーとクライアント。複数ツールのオーケストレーション、外部API統合、堅牢なエラー処理を実演します。 |
| [5.10 リアルタイムストリーミング](./mcp-realtimestreaming/README.md) | ストリーミング | 企業やアプリケーションが適時に意思決定するため即時の情報アクセスを必要とする今日のデータ駆動型社会では、リアルタイムのデータストリーミングが不可欠になっています。 |
| [5.11 リアルタイムWeb検索](./mcp-realtimesearch/README.md) | Web検索 | MCPがAIモデル、検索エンジン、アプリケーション間のコンテキスト管理を標準化することで、リアルタイムWeb検索をどのように変えるかを学びます。 |
| [5.12 Model Context Protocolサーバー向けEntra ID認証](./mcp-security-entra/README.md) | Entra ID認証 | Microsoft Entra IDは堅牢なクラウドベースのIDおよびアクセス管理ソリューションを提供し、認可されたユーザーとアプリケーションだけがMCPサーバーとやり取りできるようにします。 |
| [5.13 Microsoft Foundryエージェント統合](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry統合 | Model Context ProtocolサーバーをMicrosoft Foundryエージェントと統合する方法を学び、標準化された外部データソース接続を通じて強力なツールオーケストレーションとエンタープライズAI機能を実現します。 |
| [5.14 コンテキストエンジニアリング](./mcp-contextengineering/README.md) | コンテキストエンジニアリング | コンテキストの最適化、動的なコンテキスト管理、MCPフレームワーク内で効果的なプロンプトエンジニアリングを行う方法など、MCPサーバーにおけるコンテキストエンジニアリング技法の今後の可能性を学びます。 |
| [5.15 MCPカスタムトランスポート](./mcp-transport/README.md) | カスタムトランスポート | 特殊なMCP通信シナリオ向けにカスタムトランスポート機構を実装する方法を学びます。 |
| [5.16 プロトコル機能の詳細](./mcp-protocol-features/README.md) | プロトコル機能 | 進捗通知、リクエストのキャンセル、リソーステンプレート、エラー処理パターンなど、高度なプロトコル機能を習得します。 |
| [5.17 敵対的マルチエージェント推論](./mcp-adversarial-agents/README.md) | 敵対するエージェント | 対立する立場を持ち、同じMCPツールセットを共有する2つのエージェントを使い、構造化された議論を通じて幻覚を検出し、エッジケースを明らかにし、より適切に確度を調整した出力を生成します。 |
| [5.18 Foundry Toolboxを使うホスト型エージェント](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **任意（クラウドが必要）.** Microsoft Foundry toolboxからツールを取得し、承認が必要なツールを使う前にユーザーに確認し、toolboxのバージョンを固定してツール検索を使用する、Pythonまたは.NETのホスト型エージェントを構築します。Azureの (有料リソースが必要です). |
| [5.19 ベータ拡張機能](./mcp-beta-extensions/README.md) | 拡張機能 | **選択科目.** ライフサイクル段階と日付を基準にSkills、Server Cards、Eventsを比較し、ローカルのポーリングモードEventsフィクスチャを実行します。いずれも必須のコア機能ではありません。 |
| [5.20 Tasks拡張機能：約束ではなくタスクを返す](./mcp-tasks/README.md) | 拡張機能 | Beta Tasks拡張機能をネゴシエートし、時間のかかるツール呼び出しに対して永続的なタスクハンドルを返します。その後、ポーリングし、次を使って入力を渡し、 `tasks/update`キャンセルし、再起動後に再開します。オプトインしない限りTasksは使用されません。 |
| [5.21 ゲートウェイポリシー：ゲートウェイが実際に転送するリクエストを認可する](./mcp-gateway-policy/README.md) | ゲートウェイ | リクエストのルーティングと `Mcp-Param-*` ヘッダーを本文と照合し、トークンに基づいて認可し、必要に応じてスコープを追加し、W3Cトレースコンテキストを伝播し、失われた書き込みを安全に再試行します。PythonとTypeScriptに加え、任意のAPIMポリシーを使用します。 |
| [5.22 エンタープライズ認証：このトークンの発行者と対象者は誰か？](./mcp-enterprise-auth/README.md) | エンタープライズ認可 (選択科目) | ローカルの発行者のみを使い、発行者と対象者に基づいて、ユーザー委任、クライアント資格情報、Enterprise-Managed Authorization ID-JAG交換を比較します。Python、TypeScript。 |
## 実行と検証

ローカルのPythonの例を実行するには、PowerShellで `05-AdvancedTopics` を開き、
仮想環境を作成して有効化します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

クライアントは選択したプロトコル、ツール、リソース、範囲を限定した
観測結果を出力します。テストコマンドは成功・/失敗の概要を報告します。
PowerShellのポリシーによって有効化が妨げられる場合は、各コマンドの `.\.venv\Scripts\python.exe`
代わりに `python` を使用してください。依存関係をインストールできない場合は、
Pythonのバージョンとパッケージエラーを確認してから再実行してください。

Python 3.13.14を使ったWindows環境では、stdioクライアントとオフラインノートブックはディスカバリー中にタイムアウトしました。
を指定せずに `PYTHONUNBUFFERED=1`、示されたとおりに設定すると両方とも実行できました。
根本原因は不明で、この回避策は
Python 3.13.17では異なる動作をする可能性があります。それでもディスカバリーがタイムアウトする場合は、
インプロセスキューの演習を使い、成功した実行として扱わずに失敗を報告してください。
。

この [サンプルインデックス](./samples/README.md) では、各レッスンと実行可能なソースを対応付けています。
テストでは、クラウド/プロバイダーとの境界をモックした、実際の公式MCPクライアントを使用します。
この [オフラインノートブック](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
にはクラウド資格情報は不要です。エージェント統合には、Pythonブリッジと
オフラインのプロトコル演習を使用してください。

**未検証:** ライブのAzure、/Foundry、外部IDプロバイダー、SerpAPI、
ブローカーのデプロイは、必要なリソースと資格情報を利用できなかったため、ここではテストしていません。
負荷特性も測定していません。
ご自身のデプロイ環境で測定してください。
合成ローカルデータには明示的にラベルを付けており、
本番環境の代替として使うことはありません。ローカルの算術HTTPの例はセキュリティ保護されたデプロイではありません。保護されたトランスポートにはOAuthサンプルを使用し、現在の
認可
[要件を確認してください。](./mcp-security/README.md) 。

## その他の参考資料

MCPの高度なトピックに関する最新情報については、次を参照してください。

- [MCPドキュメント](https://modelcontextprotocol.io/)
- [MCP仕様 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHubリポジトリ](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (（) ）のリスク][owasp] -
  セキュリティリスクと緩和策
- [Sherpaセキュリティワークショップ](https://azure-samples.github.io/sherpa/) -
  実践的なセキュリティトレーニング

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 重要なポイント

- マルチモーダルMCPの実装により、AIの機能はテキスト処理の枠を超えて拡張されます
- 測定に基づく水平・垂直スケーリングでエンタープライズ環境へのデプロイを拡張します
- 包括的なセキュリティ対策により、データを保護し、適切なアクセス制御を実現します
- 明示的な境界を通じてAzure OpenAIとMicrosoft Foundryを統合します
- アーキテクチャを最適化し、リソースを慎重に管理します

## 演習

特定のユースケースについて、エンタープライズグレードのMCP実装を設計してください。

1. ユースケースに必要なマルチモーダル要件を特定する
2. 機密データを保護するために必要なセキュリティ制御の概要をまとめる
3. 変動する負荷に対応できるスケーラブルなアーキテクチャを設計する
4. エンタープライズAIシステムとの統合ポイントを計画する
5. パフォーマンスのボトルネック候補と緩和策を文書化する

## その他のリソース

- [Azure OpenAIドキュメント](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundryドキュメント](https://learn.microsoft.com/azure/foundry/)

---

## 次のステップ

ステージ3では、まず [OAuth](./mcp-oauth2-demo/README.md)に取り組みます。ステージ5では、
まず [統合](./mcp-integration/README.md) に取り組むか、レッスン表から選んでください。
選択したトピックを終えたら、次に進んで
[コミュニティへの貢献を行ってください。](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->