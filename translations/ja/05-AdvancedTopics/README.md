# MCPの高度なトピック

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonの例では **3.13.17** および公式 `mcp` SDK **2.3.0**.
OAuthサンプルではJava **25.0.5.1+2**, Spring AI **2.1.0**, およびMCP Java
SDK **2.2.0**. 参照 [実行可能なサンプル](./samples/README.md) すべてのプロバイダーのバージョン固定について
および [OAuthのセットアップ](./mcp-oauth2-demo/README.md) MavenとSpring Bootのバージョンについて。

[![高度なMCP：安全でスケーラブルなマルチモーダルAIエージェント](../../../translated_images/ja/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

画像を選択すると、レッスンの動画を視聴できます。

マルチモーダル統合、スケーラビリティ、セキュリティ、エンタープライズ
Model Context Protocolにおける統合 (MCP) アプリケーションを探求します。

## このモジュールの位置付け

モジュール番号は、すべてのレッスンを読む順番を示すものではありません。ガイド付き学習の途中で、次の2つのタイミングに
このインデックスに戻ってください。

1. **ステージ3：認可.** 完了する [モジュール02のセキュリティ](../02-Security/README.md)
   と [シンプル認証](../03-GettingStarted/11-simple-auth/README.md).
   次に取り組むのは [OAuth](./mcp-oauth2-demo/README.md) と
   [Microsoft Entra ID](./mcp-security-entra/README.md)の順です。その後、
   に戻り [テスト](../03-GettingStarted/08-testing/README.md) とデプロイを行います。
2. **ステージ5：高度なトピック.** 後に [モジュール09](../09-CaseStudy/README.md),
   ここに戻り、目標に応じて他のレッスンを選択します。まずは
   [統合](./mcp-integration/README.md)から始めるか、表からトピックを選んでください。

OAuthとEntraのレッスンは中級者向けで、その他のレッスンは上級者向けです。
所要時間の目安は **1レッスンあたり60～120分**, セットアップ、ダウンロード、
クラウドのプロビジョニングを除きます。このインデックスはナビゲーション用であり、時間を計るレッスンではありません。

## 概要

ローカルの例でプロトコルの動作を学び、デプロイ前にID、
サービスの可用性、容量をそれぞれ評価してください。

実行可能なレッスンでは、初期化ハンドシェイクやプロトコルセッションなしで、最新のディスカバリーとリクエストごとのメタデータを使用します。
非推奨のRootsとSamplingの例は、明示的なコンテキストとプロバイダーへの直接呼び出しに置き換えられています。
Tasksは任意の拡張機能であり、実験的なコア機能ではありません。
複数回のラウンドトリップを伴うリクエスト
（ (MRTR) ）では、サーバーが追加の入力を求め、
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
| [5.1 Azureとの統合](./mcp-integration/README.md) | Azureとの統合 | MCPサーバーをAzureに統合する方法を学びます |
| [5.2 マルチモーダルサンプル](./mcp-multi-modality/README.md) | MCPマルチモーダルサンプル | 音声、画像、マルチモーダル応答のサンプル |
| [5.3 MCP OAuth2サンプル](./mcp-oauth2-demo/README.md) | OAuth2デモ | ローカルのリソースにバインドされた認可と実際のMCPツール。Azureへのデプロイには別途設定と検証が必要です。 |
| [5.4 明示的なコンテキスト](./mcp-root-contexts/README.md) | 明示的なコンテキスト | 引数、リソースURI、認可済みのサーバー発行ハンドルを通じてコンテキストを渡す |
| [5.5 ルーティング](./mcp-routing/README.md) | ルーティング | さまざまな種類のルーティングについて学びます |
| [5.6 モデルを直接呼び出す](./mcp-sampling/README.md) | モデルを直接呼び出す | 非推奨のSamplingを、制限付きで明示的に設定されたプロバイダー呼び出しに置き換える |
| [5.7 スケーリング](./mcp-scaling/README.md) | スケーリング | スケーリングについて学びます |
| [5.8 セキュリティ](./mcp-security/README.md) | セキュリティ | MCPサーバーを保護する |
| [5.9 Web検索サンプル](./web-search-mcp/README.md) | Web検索MCP | SerpAPIと連携し、リアルタイムのウェブ、ニュース、製品検索、質疑応答を実現するPython MCPサーバーとクライアント。複数ツールのオーケストレーション、外部API統合、堅牢なエラー処理を紹介します。 |
| [5.10 リアルタイムストリーミング](./mcp-realtimestreaming/README.md) | ストリーミング | 企業やアプリケーションが適時に意思決定するため、情報への即時アクセスを必要とする今日のデータ駆動型の世界では、リアルタイムデータストリーミングが不可欠になっています。 |
| [5.11 リアルタイムWeb検索](./mcp-realtimesearch/README.md) | Web検索 | MCPが、AIモデル、検索エンジン、アプリケーション間でコンテキストを管理する標準化された方法を提供することで、リアルタイムWeb検索をどのように変革するかを紹介します。 |
| [5.12 Model Context ProtocolサーバーのEntra ID認証](./mcp-security-entra/README.md) | Entra ID認証 | Microsoft Entra IDは堅牢なクラウドベースのIDおよびアクセス管理ソリューションを提供し、認可されたユーザーとアプリケーションだけがMCPサーバーとやり取りできるようにします。 |
| [5.13 Microsoft Foundryエージェントとの統合](./mcp-foundry-agent-integration/README.md) | Microsoft Foundryとの統合 | Model Context ProtocolサーバーをMicrosoft Foundryエージェントと統合する方法を学びます。標準化された外部データソース接続により、強力なツールオーケストレーションとエンタープライズAI機能を実現します。 |
| [5.14 コンテキストエンジニアリング](./mcp-contextengineering/README.md) | コンテキストエンジニアリング | コンテキストの最適化、動的なコンテキスト管理、MCPフレームワーク内で効果的なプロンプトエンジニアリングを行う戦略など、MCPサーバーにおけるコンテキストエンジニアリング技法の将来性を紹介します。 |
| [5.15 MCPカスタムトランスポート](./mcp-transport/README.md) | カスタムトランスポート | 特殊なMCP通信シナリオ向けに、カスタムトランスポートの仕組みを実装する方法を学びます。 |
| [5.16 プロトコル機能の詳細](./mcp-protocol-features/README.md) | プロトコル機能 | 進行状況通知、リクエストのキャンセル、リソーステンプレート、エラー処理パターンなど、高度なプロトコル機能を習得します。 |
| [5.17 敵対的マルチエージェント推論](./mcp-adversarial-agents/README.md) | 敵対的エージェント | 対立する立場の2つのエージェントが1つのMCPツールセットを共有し、構造化された議論を通じて、幻覚を検出し、エッジケースを明らかにし、より適切に調整された出力を生成します。 |
| [5.18 Foundry Toolboxを使用するホスト型エージェント](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **任意・クラウドが必要.** Microsoft Foundry toolboxからツールを取得するPythonまたは.NETのホスト型エージェントを構築します。承認が必要なツールを使う前にユーザーに確認し、toolboxのバージョンを固定して、ツール検索を使用します。Azureの (有料リソースが必要). |
| [5.19 ベータ版拡張機能](./mcp-beta-extensions/README.md) | 拡張機能 | **選択制.** Skills、Server Cards、Eventsをライフサイクル段階と日付で比較し、ローカルのポーリングモードEventsフィクスチャを実行します。いずれも必須のコア機能ではありません。 |
| [5.20 Tasks拡張機能：約束ではなくタスクを返す](./mcp-tasks/README.md) | 拡張機能 | ベータ版Tasks拡張機能をネゴシエートし、時間のかかるツール呼び出しに対して永続的なタスクハンドルを返した後、ポーリングし、 `tasks/update`を使って入力を渡し、キャンセルし、再起動後に再開します。オプトインしない限りTasksは使用されません。 |
| [5.21 ゲートウェイポリシー：ゲートウェイが実際に転送するリクエストを認可する](./mcp-gateway-policy/README.md) | ゲートウェイ | ルーティングと `Mcp-Param-*` ヘッダーを本文と照合し、トークンに基づいて認可し、スコープを段階的に追加し、W3Cトレースコンテキストを伝播して、失われた書き込みを安全に再試行します。PythonとTypeScriptに加え、任意のAPIMポリシーを使用します。 |
| [5.22 エンタープライズ認証：このトークンの発行者と対象者は誰か？](./mcp-enterprise-auth/README.md) | エンタープライズ認可 (選択制) | ローカルの発行者のみを使用して、ユーザー委任、クライアント資格情報、Enterprise-Managed Authorization ID-JAG交換を、発行者と対象者によって比較します。Python、TypeScript。 |
## 実行と検証

ローカルのPythonの例では、PowerShellを開き、 `05-AdvancedTopics` で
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

クライアントは、選択されたプロトコル、ツール、リソース、および制限付きの
観測結果を出力します。テストコマンドは合格/不合格の概要を報告します。
PowerShellのポリシーによって有効化できない場合は、 `.\.venv\Scripts\python.exe`
の代わりに `python` を各コマンドで使用してください。依存関係をインストールできない場合は、
再実行する前にPythonのバージョンとパッケージのエラーを確認してください。

WindowsのPython 3.13.14では、stdioクライアントとオフラインノートブックがディスカバリー中にタイムアウトしました。
を設定していなかったためです。 `PYTHONUNBUFFERED=1`示すように設定すると、
両方とも実行できました。根本原因は不明であり、この回避策はPython 3.13.17では異なる挙動を示す可能性があります。ディスカバリーが引き続きタイムアウトする場合は、
インプロセスキューの演習を使用し、成功した実行として扱うのではなく、失敗を報告してください。
成功した実行として扱うのではなく、
失敗を報告してください。

この [サンプルインデックス](./samples/README.md) では、各レッスンと実行可能なソースを対応付けています。
テストでは、クラウド/プロバイダーの境界をモックしたうえで、公式MCPクライアントを実際に使用します。
この [オフラインノートブック](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
にはクラウドの認証情報は不要です。エージェント統合には、Pythonブリッジと
オフラインのプロトコル演習を使用してください。

**未検証:** Azureのライブ環境、/Foundry、外部IDプロバイダー、SerpAPI、
ブローカーのデプロイは、必要なリソースと認証情報を利用できなかったため、ここではテストしていません。負荷特性も測定していません。
ご自身のデプロイ環境で測定してください。
合成ローカルデータには明示的にラベルを付け、
本番環境の代替として使うことは決してありません。ローカルの算術演算を使ったHTTPの例は、セキュリティが確保されたデプロイではありません。
保護されたトランスポートにはOAuthサンプルを使用し、現在の
認可
[要件を確認してください。](./mcp-security/README.md) 。

## その他の参考資料

MCPの高度なトピックに関する最新情報は、次を参照してください。

- [MCPドキュメント](https://modelcontextprotocol.io/)
- [MCP仕様 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHubリポジトリ](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (（) ）のリスク][owasp] -
  セキュリティリスクと緩和策
- [Sherpaセキュリティワークショップ](https://azure-samples.github.io/sherpa/) -
  実践的なセキュリティトレーニング

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 重要なポイント

- マルチモーダルMCPの実装により、AI機能をテキスト処理以外にも拡張できます
- 測定に基づく水平・垂直スケーリングで、エンタープライズ環境へのデプロイを拡張します
- 包括的なセキュリティ対策により、データを保護し、適切なアクセス制御を確保します
- 明示的な境界を設けてAzure OpenAIとMicrosoft Foundryを統合します
- アーキテクチャを最適化し、リソースを計画的に管理します

## 演習

特定のユースケースについて、エンタープライズグレードのMCP実装を設計してください。

1. ユースケースに必要なマルチモーダル要件を特定する
2. 機密データを保護するために必要なセキュリティ制御の概要をまとめる
3. 変動する負荷に対応できるスケーラブルなアーキテクチャを設計する
4. エンタープライズAIシステムとの統合ポイントを計画する
5. パフォーマンス上の潜在的なボトルネックと緩和策を文書化する

## その他のリソース

- [Azure OpenAIドキュメント](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundryドキュメント](https://learn.microsoft.com/azure/foundry/)

---

## 次のステップ

ステージ3では、まず [OAuth](./mcp-oauth2-demo/README.md)に取り組みます。ステージ5では、
まず [統合](./mcp-integration/README.md) に取り組むか、レッスンの表から選択してください。
選択したトピックを終えたら、次に進んで
[コミュニティへの貢献](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->