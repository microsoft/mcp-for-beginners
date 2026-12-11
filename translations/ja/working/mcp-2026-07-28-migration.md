# MCP 2026-07-28 移行インベントリ

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**インベントリ日付:** 2026-12-04.
**ベースライン:** `752147d06c4577ba597d187625e29159ffa7b783`.
**状態:** レイヤー1の移行、レイヤー2の削除、レイヤー3のサンプル結果を含むインベントリ。
リポジトリ全体の完了証明書ではありません。
レイヤー1 (移行) の結果は
[レイヤー1の結果](#layer-1-outcomes-migration-pr)に記録されています。実際の削除は
の [削除台帳](#removal-ledger) および
[レイヤー2の結果](#layer-2-outcomes-removal-pr)に記録されています。新たに実行可能になった例と
残る課題は [レイヤー3の結果](#layer-3-outcomes-feature-pr).

## 範囲と方法

リポジトリ内のファイルを編集する前に、追跡対象の全13,887パスを列挙しました。
すべての追跡対象翻訳を含むテキストファイルを、指定された
バージョン、ライフサイクル、Roots、Sampling、Logging、トランスポート、Tasks、および進捗の
パターンについて検索しました。依存関係マニフェストはキーワード検索とは別に調査しました。
インベントリでは、77個のマニフェスト、英語のレッスン/サンプルREADMEまたはモジュールの
Markdownエントリ、旧または新しいプロトコル用語に一致する英語ファイル156件、
および55言語ディレクトリ内の一致する翻訳ファイル2,896件が見つかりました。
これらはファイル数であり、壊れたサンプルの数ではありません。

検索対象には `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、セッションストア、
スティッキールーティング、 `roots/list`, `list_roots`, `listRoots`、Rootsコールバックの/変更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、リソースサブスクリプション、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`、およびクライアントからサーバーへの進捗が含まれます。
拡張対象には、ノートブック、スクリプト、マニフェスト、ロックファイルも含まれます。

ほとんどのサンプルは以前の変更ですでに移植されています。一致する単語があるからといって、
レガシーなワイヤ動作の証拠にはなりません。たとえば、負のテストでは削除された
ヘッダーが存在しないことを検証しています。Appsレッスンには通常のツールとして `ping`があり、Java
ではキー生成器に `initialize` を使用しています。いずれもプロトコルのキープアライブではありません。

## 権威ある情報源とリクエストとの相違点

サンプルを分類する前に確認してください：

- [最終変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [非推奨機能レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [リリース候補版ブログ](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDKの非推奨項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [既存の移行レッスン](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終バージョン規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終MRTR規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks拡張](https://modelcontextprotocol.io/extensions/tasks)

| 要求された機能グループ | 確認済みの状態と実装上の帰結 |
| --- | --- |
| ハンドシェイク、プロトコルセッションヘッダー、プロトコルキープアライブ | 現行コアから削除済みです。負のテストと意図的な互換性ドキュメントは維持し、推奨される現行の使用方法としては扱いません。 |
| Roots、Sampling、Loggingの機能 | 非推奨ですが削除はされていません。削除が可能になる最も早い時期は2027-07-28以降のリビジョンです。新しい例には導入しないでください。 |
| Samplingの代替 | 規範的なレジストリでは、プロバイダーAPIを直接使用することが推奨されています。MRTRは、依然として非推奨であるSamplingペイロードの配信方法を変更しますが、Samplingを有効な非推奨ではない機能にするものではありません。既存のプロバイダー直接利用の例を優先してください。 |
| Elicitation | MRTRを使用してください。最終版の `inputRequests` 値には `method` および `params`が含まれます。RCブログの古い `type`/`schema` 形式をコピーしないでください。 |
| Rootsの代替 | 明示的なツール引数、リソースURI、またはサーバー設定を使用してください。Rootsを埋め込んだリクエストは互換性のためのサポートであり、新しい設計として推奨されるものではありません。 |
| リクエストメタデータ | プロトコルバージョンとクライアント機能は必須です。クライアントIDはSHOULDでありMUSTではありません。これらの例ではIDを送信してください。認証ではありません。 |
| ディスカバリーとHTTPルーティング | ディスカバリーを実装し、HTTPヘッダーのメソッドとプロトコルバージョンを一致させてください。 `Mcp-Name` すべてのRPCに無差別に適用されるのではなく、名前付き操作に適用されます。 |
| 結果とキャッシュヒント | 通常のコア結果では `complete`を使用します。MRTRでは `input_required`を使用します。キャッシュ可能な完了済みディスカバリー/list/readの結果には `ttlMs` および `cacheScope`が必要です。すべての結果がキャッシュ可能なわけではありません。 |
| Tasks | この拡張では `resultType: "task"`が導入されます。すべての応答を `complete`に強制せず、これを維持してください。get/update/cancelを使用してください。削除されたlist/結果操作は代替手段ではありません。 |
| 通知とストリーミング | 変更には、オプトイン方式のPOST応答サブスクリプションを使用してください。進捗はサーバーからクライアントへのもので、リクエスト単位です。単独のGETもイベント再生も/再開もありません。 |
| ログ | 言語標準のログ機能をstderrとOpenTelemetryに出力する方法を優先してください。リクエスト単位のプロトコルログは、引き続き非推奨の互換性動作であり、新しい可観測性の例としては扱いません。 |
| 認可とスキーマ | コード引き換えの前に、発行者が存在する場合は検証し、認証情報を発行者に結び付け、DCRよりもCIMDの/事前登録を優先してください。ローカル参照と制約付き検証を含む、実際のJSON Schema 2020-12サポートを使用してください。 |
| 一致数を文字どおりゼロにする監査 | 保持された翻訳、必須の過去の移行レポート、/注記、負のテスト、有効な埋め込み互換性ペイロードとは両立しません。生の一致結果を報告し、例外をそれぞれ分類してください。役立つテストを削除したり、ゼロに見せるために履歴を書き換えたりしないでください。 |

非推奨レジストリにある、機能は削除されていないという記述は、 *の
ライフサイクルポリシーにある* 変更を伴う削除を否定するものではありません。
適用されるのは、過去のリリース候補版ブログではなく最終仕様です。

## SDKサポート

プロトコルサポートをメジャー
バージョンから推測するのではなく、リリースノートを確認しました。サポートの下限とリポジトリでテスト済みの/固定された対象バージョンは別々です。
で要求されている現行の対象バージョンを維持し、 [AGENTS.md](../AGENTS.md)に従ってください。
すでに移行済みのサンプルを、最初にサポートされたリリースにダウングレードしないでください。
ローカルのコンパイラーやパッケージミラーが利用できないというだけで、サンプルをLEGACYに分類することはありません。

| SDK | リリースの証拠により確認された最初の安定サポート版 | 既存のリポジトリ対象バージョン | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | を使用し、 `MCPServer` および最新の `Client`を利用してください。実際のディスカバリートラフィックを確認してください。 |
| TypeScript/JavaScriptモジュラーSDK | [2.0.0コア](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) および対応するモジュラーパッケージ | 2.4.0。Nodeアダプターは2.1.2 | 古いモノリシック/レガシーアダプターは対象ではありません。パッケージごとにアダプターのバージョンは異なります。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0、net10.0 | ディスカバリー、/パッケージ参照だけでなく、リクエストごとのネゴシエーションを確認してください。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | を使用してください。 `io.modelcontextprotocol.modern`リリースノートには、最新のクライアント拡張はまだサポートされていないと明記されています。 |
| Spring AI | [サポートを確認済みのリリース2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明示的な `MODERN` がサーバー設定に含まれています。サポートが開始された最初のリリースは独立して確認されていません。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` だけではレガシーライフサイクルが選択されるため、ディスカバリーライフサイクルを明示的に使用してください。 |
| Inspector | [現在の安定版2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | このリリースにはセキュリティ修正が含まれます。古いミラーの既定値で代用しないでください。 |

## サンプルのインベントリと判断

中括弧を含むパスは、未調査のプロジェクトが追加であることを示すのではなく、兄弟フォルダーを列挙しています。
`ok` は、静的インベントリで禁止された使用が現行のものとして特定されなかったことを意味します。実行による
確認は <strong>未検証</strong> であり、以下に記録されるまでその状態です。SDKの対応バージョンは、任意の拡張がすべて実装済みであるという
主張ではありません。共有テストマニフェストは、所有するサンプルのSDKを継承します。
クラウドSDKのみを使う例はMCPサーバーSDKではありません。

| ファイル/フォルダー | レッスン | 言語/SDK | 使用機能 | 状態 (削除済み/非推奨/問題なし) | SDKは2026-07-28をサポートしているか？ (はい/いいえ＋バージョン) | 判断 (移行 / 削除 / レガシー / 維持) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | セキュリティ | TypeScriptモジュラーSDK | 最新のHTTP、CIMD、発行者チェック、明示的なDCR互換性 | 問題なし | はい、2.4.0 | 維持 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 最初のサーバー | C#、Spring AI、Python、Rust、TypeScript | ディスカバリー、ツール、stdio/HTTP、メタデータ | 問題なし | はい、2.4.0 / Java 2.2.0の場合は2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | 維持 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | クライアント | C#、Java、Python、Rust、TypeScript | 最新のディスカバリーと計算機呼び出し | 問題なし | はい、2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 維持 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | クライアントの一覧表示 | C#、Java、Python、TypeScript | 最新のクライアント例はテストスイートでカバー済み | 問題なし | はい、所有するテストスイートで固定 | 維持 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立したクライアント一覧 | Rust | レガシーな `serve()` と、存在しない兄弟計算機パス | 削除済み | はい、rmcp 3.12.1は代替機能をサポート | 削除：レイヤー2で完了。実行可能なRustソリューションと重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | モデルクライアント | C#、Java、Python、Rust、TypeScript | プロバイダーとの直接連携とツールのディスパッチ | 問題なし | はい、所有するマニフェストは現行の対象を使用 | 維持 |
| `03-GettingStarted/04-vscode/solution` | VS Code | ホスト設定 | ローカル計算機を起動 | 問題なし | はい、参照される最新サーバー。ホストのサポートは別扱い | 維持 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 最新のローカルトランスポート | 問題なし | はい、2.4.0 / 2.3.0 | 維持 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 現行モジュラーサーバーだが、パッケージの説明は旧式 | 問題なし | はい、2.4.0 | 移行：仕様のラベルを修正し、実行ファイルを確認する。 **レイヤー1で完了:** `package.json` 説明を2026-07-28に更新。ビルド、生のstdioワイヤ通信、Inspector 2.17.0を確認済み (結果を参照) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | リクエスト単位の進捗とステートレス呼び出し | 問題なし | はい、2.4.0 / 2.3.0 | 維持 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 最新のクライアント、MODERNサーバー、進捗 | 問題なし | はい、2.2.0 / Spring AI 2.1.0 | 維持 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明示的なディスカバリー、ステートレスHTTP | 問題なし | はい、3.12.1 | 維持 |
| `03-GettingStarted/07-aitk/solution` | ツールキットの課題 | Pythonの一覧表示 | 計算機の平方根ツール | 問題なし | はい、参照先のPython 2.3.0ソリューション | 維持 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 高度なサーバー | Python/TypeScript | スキーマと低レベルのツールハンドラー | 問題なし | はい、2.3.0 / 2.4.0 | 維持 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | ローカルBearer認証 | Python/TypeScript | 保護された最新のエンドポイント | 問題なし | はい、2.3.0 / 2.4.0 | 維持 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWTラボ | JWTライブラリ、MCP SDKなし | トークン検証の演習 | 問題なし | はい、付随する最新の認証サンプル経由。単独のMCP依存関係はなし | 維持 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | スコープ付き認証 | Python/TypeScript | JWTアクセストークンと最新のツール | 問題なし | はい、2.3.0 / 2.4.0 | 維持 |
| `03-GettingStarted/14-sampling/code/python` | クライアント所有のモデルリクエスト | Python | 非推奨のSamplingを埋め込むMRTR、プロバイダーコールバック、LLM直接利用との比較 | 非推奨 | はい、2.3.0。SDK非対応の例外ではありません | 削除：レイヤー2で完了。プロバイダー直接利用とElicitationによる代替へのリンクあり |
| `03-GettingStarted/14-sampling/solution/python` | 製品説明の課題 | Python | MRTR経由の同じ非推奨Samplingペイロード | 非推奨 | Y、2.3.0 | 削除：レイヤー2で実施。学習上有用なポイントは置き換え後の注記に保持 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript、ext-apps | UIリソース、サンドボックス化されたホスト、アプリのツール呼び出し | 対応 | Y、core 2.4.0、ext-apps 2.0.4 | 保持：アプリケーションのツール名と削除されたcore RPCを区別 |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Appsランチャー | npmラッパー | 子プロジェクトの起動 | 対応 | 子のマニフェスト経由でY | 保持 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 外部サービスに対するToolboxの検出 | 対応 | Y、MCP 2.3.0。稼働中サービスは未検証 | 保持 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算機 | 6つの主要言語すべて | ツール、検出、最新のトランスポート | 対応 | Y、現在のターゲットのバージョン指定 | 保持 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共通チェック | C#、Node、Python | 現在の正常動作と削除済みメソッドに対する否定的アサーション | 対応 | Y、サンプルが使用するバージョン指定 | 変更に依存するテストのみを移行/削除されたサンプル。否定的アサーションは保持 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 実践的なデプロイ | C#/Aspire | 最新のHTTPとサービスの既定値 | 対応 | Y、MCP 2.4.0。インフラストラクチャプロジェクトにはMCP依存関係なし | 保持 |
| `04-PracticalImplementation/samples/java/containerapp` | コンテンツの安全性 | Java/LangChain4j | 最新のツール呼び出しと外部の安全性プロバイダー | 対応 | Y、最新のクライアントを設定済み。プロバイダーには認証情報が必要 | 保持 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 実用的なサーバー | JavaScript、TypeScript、Python | 最新のツール/リソース/プロンプト | 対応 | Y、2.4.0 / 2.3.0 | 保持 |
| `04-PracticalImplementation/pagination` | ページネーション | Python | 上限付きリスト取得とカーソル | 対応 | Y、共通Python 2.3.0スイート | 保持 |
| `05-AdvancedTopics/samples` およびルートのrequirements | 共通の高度な機能スイート | Python | 明示的ハンドル、MRTR elicitation、進捗、直接プロバイダー、キュートランスポート | 対応 | Y、2.3.0 | 保持。言語の対応範囲は別途拡張 |
| `05-AdvancedTopics/mcp-root-contexts` | 明示的コンテキスト | Python共通スイート | 明示的な引数/リソースと認可済みハンドル。Roots capabilityではない | 対応 | Y、2.3.0 | 保持：すでに有用な置き換え |
| `05-AdvancedTopics/mcp-sampling` | プロバイダーによる直接生成 | Python共通スイート | プロトコルSamplingではなく、Provider Responses API | 対応 | Y、2.3.0 | 保持：レジストリ推奨の置き換え |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 最新の保護されたサーバー | 対応 | Y、2.2.0 / 2.1.0 | 保持 |
| `05-AdvancedTopics/web-search-mcp` | ウェブ検索 | Python共通スイート | 検索ツールとプロバイダーの直接呼び出し | 対応 | Y、2.3.0 | 保持 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | エージェント統合 | Python/ノートブック | ローカルMCPブリッジとクラウド境界 | 対応 | Y、共通の2.3.0固定。稼働中サービスは未検証 | 保持 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | ホスト型エージェント | プロバイダー/エージェントSDK | 外部Toolboxの承認とツール検索 | 対応 | 直接利用できるMCPサーバーSDKなし。外部プロトコルは未検証 | 保持。サービスバージョンに関する注意事項を明示的に残す |
| `06-CommunityContributions/samples/python` | CSVへの貢献 | Python | 最新のツールと上限付きCSV入力 | 対応 | Y、2.3.0 | 保持 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期導入のシナリオ | Python | 最新のツールとプロバイダーを分離したテスト | 対応 | Y、2.3.0 | 保持 |
| `08-BestPractices/samples/python` | ベストプラクティス | Python | ツールの検証、動作の上限設定、最新のメタデータ | 対応 | Y、2.3.0 | 保持 |
| `08-BestPractices/reliability-sidecars/python` | 信頼性サイドカー | Python、MCP依存関係なし | アプリケーションレベルの再試行と冪等性 | 対応 | ワイヤープロトコルSDKなし。最新のサーバーと併用可能 | 保持 |
| `09-CaseStudy/docs-mcp/solution/python` | ドキュメント検索 | Python | 最新のドキュメントツールと学習計画 | 対応 | Y、2.3.0 | 保持 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | エディターのドキュメント | ホスト設定 | VS Code内の外部サーバー | 対応 | 外部ホスト/サーバーの動作は未検証 | 保持 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` およびルートのpyproject | ワークフロー演習 | Python | ブラウザー/天気/GitHubツール、検出、明示的な承認 | 対応 | Y、2.3.0 | 保持 |
| `11-MCPServerHandsOnLabs/solution` およびrequirements-test | データベース/RAG演習 | Python | 最新のツール、MRTR、非推奨のプロトコルログ記録呼び出し | 非推奨 | Y、2.3.0 | ログ出力をstderrに移し、依存するチェックを更新/ドキュメント。 **レイヤー1で対応済み:** `sales_summary` 経由でstderrにログ出力 `logging`、ワイヤーテスト、5つの演習README、および `VALIDATION.md` 更新済み (結果を参照) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英語のレッスン本文 | カリキュラム | ドキュメントとインラインスニペット | 現在の説明と過去の/非推奨に関する言及 | 対応 | スニペットには、該当するSDKの表を適用 | 残存する推奨事項を移行/ナビゲーションのみ。正確な警告は維持 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 変更点 | 過去との比較 | 意図的に保持された過去の/ワイヤーの例 | 対応 | 実行可能な旧サンプルではない | 保持。決して削除しない |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 過去の証拠 | ドキュメント | 以前の改訂内容と記録された制限事項 | 対応 | 実行可能なサンプルではない | 履歴を保持し、現在の結果を追記 |
| `translations/**`, `translated_images/**` | 生成されたカリキュラム | 生成された複製 | すでに削除された英語のレッスンを含む、以前のプロトコルへの言及 | 非推奨/削除済みの言及 | 翻訳された文章からSDKの対応状況を推測しない | 変更せず保持。影響を受ける英語ソースから再生成 |

この初期インベントリには、SDK非対応が確認されたLEGACYサンプルはありません。
実行に失敗したからといって、最新機能に対応したSDKに誤ったレガシーバナーを追加しないでください
このマシン上での実行失敗は、ギャップ表に記載すべき機能対応の不足です。

## 削除台帳

レイヤー2では、レイヤー1のベースから次のファイルを削除します。以下のパスは
過去の記録であり、現存しないファイルへのリンクではありません。保護対象の
変更点レッスンと生成済みの翻訳は変更されません。

| 実際に削除または保持する領域 | 理由 | 置き換え内容 |
| --- | --- | --- |
| 削除 `03-GettingStarted/02-client/client_example_rust.rs` | 旧式のライフサイクル。実行可能な最新のRustクライアントと重複し、独立したマニフェストもない/テストのエントリーがなく、存在しない同階層のサーバーを参照 | [最新のRustソリューション](../03-GettingStarted/02-client/solution/rust/README.md)。クライアントのレッスンにはこのリンクを残し、置き換えに関する注記を追加 |
| 削除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTRトランスポートは最新だが、Samplingは非推奨のまま。プロバイダーによる直接生成との比較は、既存の生成の説明と重複する | [プロバイダーを直接利用するモデルクライアント](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)、および [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 削除 `03-GettingStarted/14-sampling/solution/README.md` および `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 製品課題は同じ非推奨機能を繰り返し扱い、削除対象のプロバイダーヘルパーに依存する | [レッスンの置き換えに関する注記](../03-GettingStarted/14-sampling/README.md)。重複する課題や、将来リンク切れとなるサンプルは作らない |
| からチュートリアルの節とスニペットを削除 `03-GettingStarted/14-sampling/README.md` | 以前の文章では、MRTRによってSamplingが最新機能になると誤って説明していた | 既存のURLには簡潔な置き換え注記を置き、プロバイダーによる直接生成、/最新のelicitation、および規範的な非推奨化に関する/変更履歴へのリンクを示す |
| 削除 `03-GettingStarted/tests/python/test_sampling.py`。機能に依存しない保護チェックのみ置き換える | サンプル固有のカタログ/プロバイダーチェックには、もはや対応するサンプルがない。一方、無関係な継続保護チェックを削除すると、カバレッジが低下する | [テスト専用のelicitationフィクスチャ](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTRの回帰テスト](../../../03-GettingStarted/tests/python/test_mrtr.py)と、既存の [プロバイダー直接利用のテスト](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` では、認証済みサブジェクトとの紐付けを維持 |
| 単独のRoots/Module 05のSamplingレッスンフォルダー名 | 削除対象ではない：すでに明示的なコンテキストを教えている内容/直接API | 現在の置き換えを維持し、非推奨に関する注記を明確化 |
| Appsのアプリケーションツール名は `ping` | 削除されたcore RPCではない。通常の `tools/call` 名前はアプリケーション側で定義される | Appsの機能は維持。混同を避ける必要がある場合のみ明確化または名称変更 |

合計15ファイルを削除：Rustの一覧、Lesson 14のコードと/ドキュメントの13ファイル、
およびSamplingのテストファイル。レッスンのURLは簡潔な注記として残す。
SDKのバージョン変更なし。廃止されたマニフェストを2つ削除してもバージョンアップには当たらない。

関連するナビゲーションの修正箇所は、ルート、 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`クライアントと高度なサーバーのレッスン、Appsの
ナビゲーション、共通Pythonテストのドキュメント、および現在の `changelog.md`
エントリー。過去の変更履歴の/監査パスへの言及は履歴として残し、現在有効な
リンクや手順としては扱わない。 `.github/samples.json` どちらも登録しなくなった
削除されたサンプルを対象外とし、ドキュメントスニペットのチェックでは置き換え注記内のPythonコードブロックを要求しない
ようになり、CIの選択範囲に関する回帰テストでは廃止されたルートを拒否する。

継続性の整合性、有効期限、リクエスト/呼び出し元との紐付け、同一リクエストの再実行
は、実際のSDK elicitationを通じて引き続きテストする。テスト専用フィクスチャは、
新たなギャップサンプルでも、本番用の承認システムでも、レイヤー3の代替でもない。

## カリキュラムマップ

言語は翻訳ではなく、実行可能なソースコードまたは実演されるスニペットを示します。
Module 03では通常、Python、TypeScript、C#、Java、Rustに対応し、JavaScriptの
計算機も主要な例として扱います。Module 05は主にPythonに加え、Javaの
OAuthとPythonの/C# ホスト型エージェントで構成されます。以下に示す言語の欠落は、SDKの不具合ではありません。

| Module/レッスン | 概念 | 言語または形式 |
| --- | --- | --- |
| 00 はじめに、用語集 | ホスト、クライアント、サーバー、用語 | 概念説明 |
| 01 コア概念、変更点 | ツール/リソース/プロンプト、メタデータ、検出、過去との差分 | Python、JavaScript、C#、Javaのスニペット。移行図 |
| 02 セキュリティ、セキュリティ制御、ベストプラクティスとクイックリファレンスのページ | 認可の境界、プロンプトインジェクション、信頼、スコープ | 概念説明、TypeScript CIMDサンプル |
| 02 Azure Content Safetyと実装ガイド | プロバイダーの安全性境界 | 実用的なサンプルへのリンクを含む概念説明 |
| 03.01 最初のサーバー | ツールとトランスポート | Python、TypeScript、C#、Java、Rust |
| 03.02 クライアント | 検出、ツール一覧/呼び出し | Python、TypeScript、C#、Java、Rust |
| 03.03 LLMクライアント | クライアント側で管理するプロバイダーの直接統合 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | ホスト設定 | JSONと実行可能なサーバーへのリンク |
| 03.05 Stdio | ローカルプロセストランスポート、stderrの適切な扱い | Python、TypeScript、C# |
| 03.06 HTTPストリーミング | ステートレスHTTP、リクエストスコープの進捗 | Python、C#、Java、Rust |
| 03.07 Toolkit | ホスト/モデル実験 | Pythonの課題とホスト向けガイダンス |
| 03.08 テスト | ワイヤーアサーションとプロバイダーのモック | 共通のPython、Node、C#、Java、Rustのスイート |
| 03.09 デプロイ | ステートレスなデプロイと認可 | 概念説明 |
| 03.10 高度な機能 | 低レベルのツールと検証 | Python、TypeScript |
| 03.11 簡易認証 | Bearer/JWTアクセストークン、スコープ | Python、TypeScript |
| 03.12 ホスト | ホスト固有の設定 | JSONとガイダンス |
| 03.13 Inspector | ツールの検出、実行、デバッグ | Inspectorコマンド |
| 03.14 Samplingの置き換えに関する注記 | プロバイダーによる直接生成とelicitationへの案内。非推奨チュートリアルはレイヤー2で削除 | 参照のみ。実行可能なSamplingデモなし |
| 03.15 Apps | UIリソース、ツール、サンドボックス化されたホスト | TypeScriptのみ |
| 03.16 Foundry Toolbox | 外部Toolboxのツール | Python。クラウドが必要 |
| 03.17 ステートレスコア | 検出、メタデータ、明示的ハンドル、ラウンドロビン方式のリスナー、プライベートキャッシュヒント | Python、TypeScript、C# |
| 03.18 複数ラウンドトリップの入力 | Elicitation、ユーザーの判断、保護された状態、再試行ID、再実行の上限 | Python、TypeScript、C# |
| 03 計算機 | ツール実装、エラー、最新のワイヤーチェック | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 実践的な実装、ページネーション | ツール/リソース/プロンプト、コンテンツの安全性、デプロイ、ページ分割 | Python、TypeScript、JavaScript、C#、Java。ページ分割はPython |
| 05.01 統合 | プロバイダー境界 | 共通Python |
| 05.02 マルチモーダル | 型付き画像/音声/テキストコンテンツ | 共通Python |
| 05.03 OAuth | OAuthで保護された最新のMCP | Java/Spring AI |
| 05.04 明示的コンテキスト | 許可リストに登録された引数、リソースURI、有効期限付きハンドル | 共通Python |
| 05.05 ルーティング | アプリケーションのルーティング、ヘッダーに関するガイダンス | 共通Python。実行可能なヘッダーゲートウェイなし |
| 05.06 直接生成 | プロバイダーAPIの直接利用、予算、障害処理 | 共通Python |
| 05.07 スケーリング | レプリカとアプリケーション状態 | 概念説明。実行可能なラウンドロビンの例はなし |
| 05.08 セキュリティ | 操作ごとの認可 | Pythonのリンクとガイダンス |
| 05.09 Web検索 | プロバイダー提供ツール | Python |
| 05.10 リアルタイムストリーミング | 制限付きの進行状況/キャンセル | 共有Python。実行可能なサブスクリプション例はなし |
| 05.11 リアルタイム検索 | コンテキストを考慮したクエリ | 共有Python |
| 05.12 Entra | IDと認可 | ガイダンス。クラウド境界 |
| 05.13 Foundryエージェント統合 | MCPブリッジとプロバイダー分離 | Python/ノートブック |
| 05.14 コンテキストエンジニアリング | コンテキスト予算と検索拡張 | 共有Python |
| 05.15 カスタムトランスポート | 実際のMCPメッセージを運ぶプロセス内キュー | Python |
| 05.16 プロトコル機能 | ディスカバリー、MRTRのエリシテーション、進行状況、キャッシュヒント | 共有Python |
| 05.17 敵対的エージェント | 共有ツールと対立する推論役割 | 共有Python |
| 05.18 ホスト型エージェント | ツールボックスのディスカバリー、承認、ツール検索 | Python、C#。クラウドが必要 |
| 06 コミュニティ | 貢献設計と制限付きCSVツール | Python |
| 07 早期導入、Microsoftサーバー | シナリオのトレードオフとホスト/サービス境界 | Pythonのシナリオと概念的なガイダンス |
| 08 ベストプラクティス、信頼性サイドカー | 検証、再試行、冪等性、キャンセル | Python |
| 09 事例インデックス | 本番環境のパターンと注意事項 | 概念説明 |
| 09 Azure DevOps/YouTube | 外部自動化と書き込み承認 | 概念説明/外部 |
| 09 API Management | APIからツールへのゲートウェイ | 外部/クラウドのガイダンス |
| 09 Docs MCP、シナリオ1～3 | 検索拡張、学習計画、エディター統合 | Pythonとホスト構成 |
| 09 Publora | リモート公開と認可 | 外部サービスのガイダンス |
| 09 旅行エージェント | エージェントのオーケストレーション | 外部サンプルのガイダンス |
| 10 ラボ1 | モデルとホスト | ツールキットの構成 |
| 10 ラボ2 | ブラウザツールとモデルクライアント | Python |
| 10 ラボ3 | 天気サーバーとInspector | Python |
| 10 ラボ4 | 認可されたGitHub/VS Codeの自動化 | Python |
| 11.00 はじめに | データベース統合 | Python共有小売ソリューション |
| 11.01 アーキテクチャ | リポジトリ/プロバイダー境界 | Python共有小売ソリューション |
| 11.02 セキュリティ | 店舗の認可とテナント分離 | Python共有小売ソリューション |
| 11.03 セットアップ | 依存関係とローカルサービス | Python、SQL、コンテナー |
| 11.04 データベース | スキーマ、行セキュリティ、ベクトル | SQL |
| 11.05 MCPサーバー | 最新のライフサイクルとMRTR | Python |
| 11.06 ツール | 制限付きの小売クエリ | Python |
| 11.07 セマンティック検索 | 埋め込みの境界と検索拡張 | Python、PostgreSQL/pgvector |
| 11.08 テスト | プロトコルとデータベースの統合 | Python |
| 11.09 VS Code | ローカルホスト構成 | JSON |
| 11.10 デプロイ | 保護されたリモート境界 | ガイダンス。ローカルサンプルはstdio |
| 11.11 モニタリング | アプリケーションログとメトリクス | Python。プロトコルロギングには移行が必要 |
| 11.12 ベストプラクティス | 認可、障害処理、運用 | Python共有ソリューション |
| 12 ツール、12.01 Copilotアプリ | ホストのセットアップとツール承認 | 構成とガイダンス |

## ギャップ分析

P1はコアサーバー/クライアントの正確性と、削除された教材の置き換え。
P2は任意の拡張機能、運用面の深化、追加言語への対応。
P3は補足的な教材。提案されたパスは、実在するまではリンクではありません。
リポジトリ全体のソース検索では、実行可能な `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`、またはJSON Schemaの `2020-12` 演習は見つかりませんでした。
SDKが暗黙的にサポートしていることと、その機能を演習するレッスンがあることは同じではありません。

| 概念 | 現在カバーされているか？ (場所) | ギャップ | 提案サンプル | 対象モジュール | 言語 | 優先度 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| ステートレスなリクエストと明示的なハンドル | [03.17](../03-GettingStarted/17-stateless-core/README.md)。レイヤー3で追加 | 3言語で対応済み。分散永続化は対象外 | 共有アプリケーションストア、明示的なバスケットハンドル、2つのリスナー、アフィニティなし | 03 | Python、TypeScript、C# | P1 |
| ディスカバリーとバージョン選択 | [03.17](../03-GettingStarted/17-stateless-core/README.md)。レイヤー3で追加 | 3言語で対応済み。Pythonの正確なピン留めをCIで検証済み | 実際のSTDIOディスカバリー、未サポートの初回バージョンに対するエラー、HTTPリカバリー、最新SDKクライアントのみ | 03 | Python、TypeScript、C# | P1 |
| MRTRエリシテーション | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)。レイヤー3で追加 | 3言語で対応済み。Pythonの正確なピン留めをCIで検証済み | 機密でないユーザー入力、承認/拒否/キャンセル、保護された状態、正確なエコー、新しいID | 03 | Python、TypeScript、C# | P1 |
| Rootsの置き換え | [03.17](../03-GettingStarted/17-stateless-core/README.md)。レイヤー3で追加 | 3言語で対応済み | 通常の引数としての許可リスト指定ドキュメントキー。任意のパスやRoots機能はなし | 03 | Python、TypeScript、C# | P1 |
| Samplingの置き換え | 03.03の直接プロバイダークライアント、05.06の生成、 [置き換えに関する注記](../03-GettingStarted/14-sampling/README.md) | 再利用と新たな言語横断ユーザー入力によって対応済み/コンテキストリンク | 重複するSamplingペイロードのサンプルはなし。MRTRによってSamplingが非推奨でなくなるわけではない | 03と05 | 既存のPython、TypeScript、C#、Java、Rustクライアント | P1 |
| 変更サブスクリプション | プロトコルのストリーミングレッスンに関する説明文/ストリーミングレッスン | 実行可能なオプトインストリーム、確認応答、通知タグ付け、切断時のクリーンアップはなし | `mcp-subscriptions` | 05 | Python、TypeScript、C# ソース検証後 | P2 |
| Tasks拡張機能 | コア概念と移行レッスンの説明文 | 実行可能な永続タスクの/取得/更新/キャンセルのライフサイクルはなし | `mcp-tasks` 明示的な拡張機能ネゴシエーションと終端エラーを伴う | 05 | Python、TypeScript、C# ソース検証後。Java 2.2の最新クライアントにおける拡張機能の不足を確認済み | P2 |
| MCP Apps | 実行可能なTypeScriptサーバー/03.15のホスト | Python/C# との対応とホストマトリックス | 別のTypeScriptコピーを作るのではなく、既存のレッスンを拡張 | 03.15 | Python、C# 拡張SDK APIが検証済みの場合のみ | P2 |
| キャッシュスコープとルーティングヘッダー | [03.17](../03-GettingStarted/17-stateless-core/README.md) ゲートウェイとワイヤーチェック | ヘッダーの一貫性/プライベートなゼロTTLヒントには対応済み。キャッシュヒットの分離は引き続き保留 | キャッシュ実装も、キャッシュ再利用をテスト済みとする主張もなし | 03/05 | Python、TypeScript、C# | ソース検証後 |
| OpenTelemetryとstderr | stderrロガーとモニタリングの説明文 | トレースコンテキスト伝播の演習はなし。小売サンプルは引き続き非推奨プロトコルログを出力 | `mcp-observability`、明示的 `_meta` コンテキストとstderrのキャプチャ | 05 | Python、TypeScript、C# ソース検証後 | P2 |
| 認可の強化 | TypeScript CIMDサンプルと発行者テスト | 追加言語への対応。外部認証サービスのテスト済みとは想定できない | 重複させず、既存の認証レッスンを拡張 | 02 | Python、C# 認証SDKのサポートを検証後 | P2 |
| 完全なJSON Schema 2020-12 | 通常の生成スキーマ | 焦点を絞った `$defs`/`$ref`/合成と非オブジェクト出力のデモンストレーションはなし | `mcp-json-schema` ローカルのみの参照解決と検証範囲制限を伴う | 05 | Python、TypeScript、C# ソース検証後 | P2 |
| 移行前/移行後 | 保護された01の変更点レッスン | 実行可能な並列移行差分はなし | 置き換え例を検証した後、既存レッスンに注釈付き差分を追加 | 01 | まずPython。旧式の推奨事項を復活させない | P3 |

## 検証計画と証拠

**インベントリ完了:** 追跡対象ファイルの全面スキャン、SDKマニフェスト、英語トピックマップ、
公式仕様との比較、リリースノートに基づくサポート確認。
**レイヤー1の実行証拠:** 記録先：
[レイヤー1の結果](#layer-1-outcomes-migration-pr)。レイヤー1で
変更しなかったサンプルは再実行しておらず、以前のリポジトリテストに関する主張は新たな
証拠ではありません。

初期環境の調査で見つかったのは、Windows StoreのPythonランチャーのみでした。PATH上に
Node/npm/Java/Maven/Rustコマンドはなく、.NETランチャーではインストール済み
SDKがないと報告されました。Pythonインベントリの試行ではPythonプロセスが起動せず、
中止しました。インベントリの完了にはPowerShellを使用し、/.NETを使いました。
共有マシン設定を変更せず、具体的なツール不足が判明した場合に、分離されたツールのプロビジョニングを試してください。
利用できないランタイムをサンドボックスのせいにしたり、サンプルにLEGACYと誤ったラベルを付けたりしないでください。
各

変更済みまたは/新規サンプルについて、正確なSDK/ランタイム、ビルド/テストコマンド、
終了コード、プロトコル/バージョンエラー、リクエストメタデータ、 `resultType`、キャッシュヒント、
公開されている機能、およびInspector 2.17.0での結果を記録してください。非推奨警告があれば失敗とします。
生のHTTPについて、必須ヘッダーとプロトコルセッション状態が存在しないことを検証してください。
テストではプロバイダー境界のみをモックし、実プロバイダーの確認は別に報告してください。
検証のために起動したすべてのプロセスを終了してください。

英語版と翻訳版について、ローカルのリンク先とフラグメントを検証し、
既存の翻訳の失敗と回帰を区別してください。翻訳ファイルを手作業で
修正してはなりません。外部リンクの有効性は別個のネットワーク
チェックです。構文だけを確認するMarkdown grepはリンクチェッカーではありません。
未確認または失敗のカテゴリが残っている間は、リンク切れがゼロだと主張しないでください。

## レイヤー1の結果 (移行PR)

日付：2026-12-04。ブランチ `leestott-migrate-samples-mcp-2026-07-28`.

### 変更内容

| パス | 変更点 | 理由 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` ログを `sales_summary row_count=<n>` Python経由で `logging` (stderrに出力) するように変更 `ctx.session.send_log_message` | プロトコルのLogging機能は2026-07-28に非推奨となりました。SDKヘルパーはベースライン実行で `MCPDeprecationWarning` (4件の警告を発生させました) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 呼び出しを `logging.basicConfig(level=logging.INFO)` テストサーバーのエントリーポイントに追加 | stderrの行がワイヤーテストで観測できるようにする |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` フィクスチャがstderrをキャプチャし、 `test_wire_mrtr_and_stderr_logging` 存在しないことをアサート `notifications/message` それでも `io.modelcontextprotocol/logLevel: info`、stderrの行をアサートし、再試行でログ通知が送られないことをアサート | プロトコルログ通知が届くというアサーションを置き換え |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | レッスンのテキストを更新し、運用ログはstderrに出力し、プロトコルログ通知は送信されないと説明。さらに `08-Testing` を示す `-W error` pytestコマンド | 英語のレッスンとコードの整合性を保つ |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 更新された行と「2026-12-04 再検証」の小節 | 逸脱と証拠を記録 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2026-07-28と記載 (実際は2025-11-25) | 古いラベル。コードではすでに `serveStdio` を使用 `legacy: "reject"` |
| `changelog.md` | 新しい「2026年12月4日」の項目 | 重要な変更に関するリポジトリの慣例 |

### SDKバージョンの更新

なし。すべてのマニフェストはすでにAGENTS.mdの目標ピンに一致 (Python `mcp`
2.3.0、Nodeアダプター2.1.2を含むTypeScript 2.4.0、C# net10.0上の2.4.0、Java SDK
Spring AI 2.1.0を含む2.2.0、 `rmcp` 3.12.1、Inspector 2.17.0)。SDK表のサポート下限は別途報告しており、ダウングレードはしていません。
上記のSDK表に記載されたサポート下限は別途報告しており、ダウングレードはしていません。

### 確認済みのエントリーポイント (静的レビューの結果、変更不要)

| 領域 | 証拠 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScriptクライアント | `versionNegotiation` 2026-07-28に固定 | 最新。変更なし |
| TypeScript/JavaScript stdioサーバー | `serveStdio(..., { legacy: "reject" })` | 最新。変更なし |
| TypeScript/JavaScript HTTPサーバー | `createMcpHandler` リクエストごとのトランスポート | 最新。変更なし |
| C# | すべてのクライアントが設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`。HTTPサーバーは使用 `WithHttpTransport(o => o.Stateless = true)` | 最新。変更なし |
| Java | すべてのインポートは `io.modelcontextprotocol.modern.*`。Spring AIサーバーは選択 `MODERN` | 最新。変更なし |
| Rust stdioサーバー (`01-first-server/solution/rust`, `samples/rust`) | 呼び出すのは `.serve(stdio())` ただし、上書きしているのは `supported_protocol_versions()` のみ。rmcp 3.12.1では、 `[V_2026_07_28]` のみ。 `serve_server_with_ct_inner` は応答し、 `server/discover`をインラインで完全に含む最初のリクエストを受け付け、 `_meta`を拒否します。 `initialize` ハンドシェイクを伴うバージョンが見つからないためです。インベントリでの注意事項は `negotiate_protocol_version` に該当します `serve()` クライアント側に適用されます。 | ソースの確認では最新。 <strong>実行による検証は未実施</strong> (Rustツールチェーンはプロビジョニングしていません。Rustファイルは変更していません) |
| Python `docs_client.py` | デフォルトは `PROTOCOL_VERSION` 実際の `send_discover`; `--legacy-server` 明示的な外部エンドポイントを指定した場合のみオプトインとなり、stderrに通知を出力し、同梱デモでは拒否される | 意図的な互換性オプション。変更なし |
| Python `ClientSession(*streams)` で `05-AdvancedTopics/samples/queue_transport.py` | 次の条件で実行 `python -W error`：検出結果に2026-07-28を列挙し、 `tools/list` および `tools/call` 成功、終了コード0 | 最新。変更なし |
| 孤立した `client_example_rust.rs`、lesson-14 Samplingフォルダー | 変更なし | 削除レイヤーに属する |

### 検証の証拠

ホストランタイムは分離されたセッションフォルダーに用意し、共有
環境は変更していない。Python 3.13.17 (公式NuGetパッケージ)、Node 26.14.0
(公式のものと照合してSHA-256を検証 `SHASUMS256.txt`) およびnpm 11.21.3。

| 確認項目 | コマンド (指定されたディレクトリから) | 結果 |
| --- | --- | --- |
| 修正前のLabsベースライン | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` で `11-MCPServerHandsOnLabs/solution` | 39件成功、1件スキップ、4件 `MCPDeprecationWarning` から `server.py:99` |
| フィルターが旧コードを検出 | 旧コードを `server.py` 復元した | 4件失敗 |
| 修正後のLabs | 同じコマンド | 39件成功、1件スキップ、警告なし (最終実行 2026-12-04 16:42 UTC) |
| Labsのインストールとコンパイル (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 壊れた要件なし。終了コード0 |
| TypeScript stdioビルド | `npm ci` 続いて `npm run build` で `03-GettingStarted/05-stdio-server/solution/typescript` | 終了コード0 |
| TypeScript stdioワイヤー | stdio経由の生のJSON-RPC | `server/discover` を返し `resultType: "complete"` を含み `supportedVersions: ["2026-07-28"]`; `tools/list` および `tools/call` 成功する。 `ping` および `initialize` -32601を返す。stdoutは純粋なJSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI、 `--protocol-era modern`, `tools/list` および `tools/call` | 成功 |
| キュートランスポートのサンプル | `python -W error queue_transport.py` で `05-AdvancedTopics/samples` | 終了コード0 |
| Markdown lint | `markdownlint-cli2` ベースと比較した、変更された7つのMarkdownファイルに対する | 変更前後とも351件。新たな指摘なし (すべて既存の指摘。主にMD013/MD022/旧来の `changelog.md` 項目にあるMD032) |
| ローカルリンクとフラグメント | 変更された7つのMarkdownファイルに対するスクリプト | ローカルリンク80件を確認。欠落0件、不正なフラグメント0件 |

### 未検証項目とブロッカー

- **Labsデータベーステスト.** 次の理由で1件のテストをスキップ。 `TEST_DATABASE_URL` が未設定。稼働中のPostgreSQLも/pgvectorも利用できなかった。
- **ローカルの `httpx2` 固定.** `requirements-test.txt` は2.17.0に固定されているが、到達可能なインデックスは1つだけで、 (古いMicrosoftパッケージプロキシ) の上限は2.16.2であり、 `files.pythonhosted.org` このホストからのTLSハンドシェイクに失敗する。ローカルのLabsスイートは2.16.2で実行した。TLSバイパスフラグもグローバルインストールも使用していない。 **コーディネーターから報告された上流CIの更新:** [レイヤー1 Linux Labsジョブ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 正確なバージョンの `mcp==2.3.0` をインストールし、 `httpx2==2.17.0`; `python -m pytest -q` 結果を返した `39 passed, 1 skipped in 3.00s` で `2026-12-04T16:51:34.6614726Z`。これにより、CIでの正確なバージョン固定によるオフラインLabs実行は解決したが、ローカルミラーの制限は解消していない。
- **Labsサーバー用Inspector.** 今回の変更では再実行していない。以前に記録した実行結果は `VALIDATION.md`にある。stdioワイヤーテストで同じ動作を検証する。
- **InspectorのWebモード.** Inspector 2.17.0は旧プロトコル世代をデフォルトとするため、モダン専用サーバーに対するアドホックなCLI実行は、 `--protocol-era modern` を指定しない限り拒否される。既存の `npm run inspector` スクリプトとREADMEは変更していない。ユーザーはUIでモダン世代を選択する。これは観察事項としてのみ記録した。
- **TypeScript stdioのバージョン固定.** `serveStdio` 最初のリクエストのバージョンに接続を固定する。不正な `protocolVersion` を最初のリクエストとして送ると-32022を返すが、有効な最初のリクエストの後に異なるバージョンを送っても拒否されない。これはTypeScript SDK 2.4.0の移行メモに沿った動作であり、サンプルの不具合ではない。
- **レイヤー1では未実行:** Java、C# およびRustのサンプル (JDK、/Maven、.NET SDK、Rustツールチェーンは用意されておらず、これらのコードも変更されていない)。さらに、レイヤー1で扱わなかったサンプルスイートも含む。これらをサポート不足やLEGACYステータスと解釈しないこと。
- **リポジトリリンクのベースライン (コーディネーターの報告による).** 追跡対象のMarkdownファイル8,375件とローカルリンク候補36,470件を調査し、インラインコードによる誤検出56件を除外した。ローカルリンク先の欠落：英語版0件、生成された翻訳2,413件 (たとえば `translations/ar/01-CoreConcepts/README.md:71` から `./mcp-2026-07-28-release-candidate.md`、および `translations/ar/02-Security/README.md:492` から `./mcp-security-best-practices-2025.md`)。これらは今回の作業より前から存在し、手作業では編集できない。外部HTTPリンク (54,630箇所) とフラグメント付きリンク973件は確認していないため、リポジトリ全体で「リンク切れゼロ」とは主張しない。

### 分類済みgrep例外

一致数が文字どおりゼロのgrep結果は意図的に作成していない。保護対象の移行レッスン以外に残るヒットは次のとおり。
保護対象の移行レッスン以外に残る項目は次のとおり。

- 次が存在しないことを検証する否定アサーション： `Mcp-Session-Id` が存在しないことを確認： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`、およびJavaとRustのテスト。
- `05-AdvancedTopics/tests/test_advanced.py:195`次を拒否することを検証する `ping` および `logging/setLevel` 。
- 履歴上の記述または説明用の `2025-11-25` 内のテキスト `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` および `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14の `sampling_callback` と `03-GettingStarted/tests/python/test_sampling.py` はレイヤー1時点で存在していた。どちらもレイヤー2で削除した。
- すべての `translations/` コンテンツは編集せず再生成する。

### 翻訳の再生成が必要な英語ファイル

翻訳対象はMarkdownのみ。 `translations/` は変更していない。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown以外の変更 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) およびこの作業レポートは再生成不要。

## レイヤー2の結果 (削除PR)

日付：2026-12-04。ブランチ `leestott-mcp-invalid-sample-removals`.
ベース： `leestott-migrate-samples-mcp-2026-07-28` の
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

の [削除台帳](#removal-ledger) には実際に削除した各項目とその
置き換えを記録する。SDKの更新、新しいカリキュラムサンプル、手作業による翻訳編集はない。

### 削除の検証証拠

ローカルランタイム：分離環境のCPython 3.13.17。MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, およびhttpx2 **2.16.2**.
プロバイダーバージョンは診断用の代替であり、リポジトリの
OpenAI 3.61.0の固定バージョンではない。下記の制限を参照。マニフェストのダウングレードはしていない。
Node 26.14.0ではキャッシュ済みのInspector 2.17.0ランチャーを直接実行し、
`MCP_CATALOG_PATH` をユーザーのホームではなくセッションの生成物に限定した。
特に記載がない限り、以下のコマンドはリポジトリのルートから実行する。

| 確認項目 | コマンドまたは証拠 | 結果 |
| --- | --- | --- |
| 対象を絞った継続テスト/認証回帰テスト | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11件成功、4.20秒。警告なし |
| 残存するModule 03 Pythonスイート | 同じ警告フラグを使用し、 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47件成功、39.72秒。実際のSDK stdio/HTTP、プロバイダー直接接続の境界をモック化。警告なし |
| 収集、依存関係、構文 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47件を収集。壊れた要件なし。終了コード0 |
| スイート選択とレジストリ | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51件成功。実行可能なスイートルートを30件選択。廃止済みサンプルのルートなし |
| 既存の現行MRTR置換版 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 終了コード0。 `Protocol: 2026-07-28 complete`、ツール7件、リソース/プロンプトの結果、 `beginner brief about weather`、観察事項3件 |
| Inspector、テスト専用フィクスチャ | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`。次を使って再実行 `--method tools/call --tool-name list_records` | 一覧表示 `record` および `list_records`。空のリストを返し、 `isError: false`。終了コード0 |
| Inspector、残存するMRTRサーバー | 同じ `tools/list` コマンドを使い `05-AdvancedTopics/samples/advanced_server.py` | 現行ツール7件。終了コード0。対話型のelicitationはSDKクライアント/テストで実施しており、このCLI呼び出しでは実施していない |
| 英語版のローカルリンクとアンカーすべて | レイヤー1セッションから読み取り専用で実行し、このセッションにJSONレポートを保存 `md_link_audit.py --english` このセッションのJSONレポート | 英語版Markdownファイル177件、ローカルリンク1,696件、リンク先欠落0件、不正なフラグメント0件。外部リンク1,061件は取得していない |
| リポジトリ全体のローカルリンク先 | コーディネーターによるインライン/削除をステージングした後の参照用PowerShell監査 | Markdownファイル8,372件、ローカルリンク先候補36,370件。英語版の欠落0件、生成された翻訳の欠落2,468件 |
| 保護対象ファイルと削除 | `git diff --cached --exit-code` 翻訳、翻訳済み画像、変更履歴レッスン、Module 05の置換レッスン2件について、削除されたすべてのパスのファイルシステム上の存在確認 | 保護対象コンテンツに変更なし。削除対象のリンク先は存在しない |

維持されたカバレッジ：中間 `input_required` および完了済みの結果、検出、
キャッシュのヒント、未対応バージョンのエラー、elicitation機能の欠落、
改ざんされた/期限切れ状態、変更された引数、誤ったツールでの再利用、認証済みの
サブジェクトのバインド、受け入れられた/拒否された/キャンセル入力、および同一リプレイ。
生の認証再試行では、新しいJSON-RPC IDを使用するようになった。既存の否定的な
削除済みヘッダーに対するワイヤーアサーションと/メソッドはそのまま維持。

### 削除に関する残る制限

- **Markdown lintはクリーンではない.** デフォルトの `markdownlint-cli2` は、変更された10個の
  Markdownファイルで、レイヤー1の
  ベースの747件に対し757件の指摘を報告する。追加行に現れるのはMD013 (（80桁の行長）) のみで、主に
  必須の一覧/証拠表に該当する。行長以外の新たなルール違反はない。
  リポジトリが求めているのは適切な長さであり、厳格な上限ではない。既存の
  書式はこの削除レイヤーの作業として書き換えていない。
- **ローカルの依存関係一式の正確性：未検証.** 設定済みのパッケージプロキシ
  で取得できるOpenAIのバージョンは3.60.0までのため、変更していない
  `openai==3.61.0` 要件のインストールは失敗する。PyPIへの直接接続も
  `files.pythonhosted.org`へのTLSハンドシェイクに失敗する。47件のテスト実行では、診断用のOpenAI 3.60.0を使用した。
  正確なプロバイダーの固定バージョンを確認したことにはならない。安全でないTLSオーバーライド、
  共有マシンの設定変更、リポジトリのバージョン固定変更はいずれも行っていない。
- **生成された翻訳は再生成が必要.** ローカルリンク先の欠落2,468件は、
  ベースラインの2,413件に **新たに古くなったリンク55件**:
  `translations/<language>/03-GettingStarted/02-client/README.md` がなおリンクしているもの
  へのリンクを含む。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  英語版クライアントのソースは、実行可能な解決策を指すようになった。
  55件すべての対応する翻訳を再生成し、手作業で編集したり、誤ったコードの代替物を残したりしないこと。
- **リンクの範囲.** リポジトリ全体の正規表現監査では、外部リンク候補54,491件を取得せず、
  フラグメント付き候補981件も検証していない。
  別途実施した英語版の監査で検証しているのはローカルMarkdownフラグメントであり、すべての
  翻訳済みアンカーやレンダリング済みサイト全体ではない。候補数が
  初回監査と異なるのは、インラインコードによる誤検出をより早い段階で除外しているため。
  これは英語版のローカル参照切れがゼロという意味であり、リポジトリ全体でゼロという意味ではない。
- **変更していないサンプルのランタイム.** Rust、Java、C# はローカルで実行していない。
  対応するSDKがインストールされておらず、ソースも変更していない。
  実際のプロバイダー呼び出しとクラウド認証は、 <strong>認証情報がないため</strong> 未検証
  。新しいフィクスチャはテスト専用であり、デプロイ可能な新しいレッスンではない。
- **文字列検索で文字がゼロ件になるとは意図的に主張していない.** 削除された機能を示す語は
  否定テスト、過去の記録、非推奨化の説明、
  保護対象の変更履歴レッスン、変更不可の翻訳、Appsの
  ツール名に残っている。アクティブなレッスン14のSampling実装は削除済みで、名前を
  隠して検索結果をゼロ件に見せかけてはいない。

### レイヤー2再生成用の英語ソース

以下に示す生成言語で、変更されたこれらの英語ソースを再生成すること。
翻訳ファイルを手作業で編集しないこと。

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

削除されたこれらのソースに対応する古い生成ファイルを、翻訳ワークフローを通じて
照合または削除すること。

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

この作業レポートとMarkdown以外のフィクスチャ/設定/テストファイルは
翻訳の再生成が不要。既存の生成リンクはそのワークフローが実行されるまで古いままでよい。
このPRでは修正済みのように見せかけていない。

### 翻訳のクリーンアップ依頼：対応不能

古い翻訳の削除を求める追加依頼があった。追跡対象パスを確認したところ、
確認されたのは **実際に孤立している翻訳ファイル165件**: 削除された英語版の
上記READMEパス3件それぞれに、55の生成言語すべてで対応ファイルがある。
翻訳済みのレッスン14のルートREADME 55件には、英語ソースがあるが、 (現在は
置き換え用の注記がある)。Rustへの古いリンクを含むクライアントレッスン55件も同様。これら110件のファイルは、ファイル全体を削除するのではなく再生成が必要。
110件のファイルは、ファイル全体を削除するのではなく再生成が必要。

文書化されているCo-op Translatorワークフローは、このブランチには存在しない。
`.github/workflows/` 含まれているのは `samples-ci.yml`のみ。リポジトリの現在の
ワークフロー一覧にも翻訳/クリーンアップのワークフローはない。そのため、
自動クリーンアップは実行できなかった。生成ファイルの手動編集も、
削除スクリプトによる回避策も使用していない。リポジトリのメンテナーが承認済みの翻訳プロセスを復元し、
孤立した165件のファイルを照合して影響を受けるソースを再生成する必要がある。このPRでは、それが行われたとは主張しない。
このPRでは、それが行われたとは主張しない。

## レイヤー3の成果 (機能追加PR)

日付：2026-12-04。新しいサンプルでは、最初にサポートされた最低バージョンまでダウングレードせず、
既存リポジトリのバージョン固定を使用。生成翻訳は編集していない。

### ステートレスなコアサンプル

追加 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript、Cの# サーバーとSDKクライアントを追加。独立した2つのHTTPリスナーが、サイズ上限付きのインプロセスストアを共有し、3つ目のリスナーがラウンドロビンで転送する。
これは別プロセス間の永続ストレージではなく、リスナー間でハンドルを共有できることを示す。
すべてのリスナーはループバック限定。公開されている学習用認証情報は実際の認証情報ではなく、
認証でもない。また、
所有者を提供することは `clientInfo` ない。

| 実装 | 新しいバージョン固定 | ビルド・/実行の検証結果 | Inspector 2.17.0、最新のSTDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0、uvicorn 0.54.0、httpx2 2.17.0 | Python 3.13.17で5件のテストが成功。 `-W error`ローカルのhttpx2は2.16.2だったため、正確なバージョン固定でのHTTP検証は <strong>未検証</strong> | `tools/list` であり、 `tools/call create_basket` 同じ診断環境で成功 |
| TypeScript | モジュラークライアント/サーバー/core 2.4.0、node adapter 2.1.2、zod 4.6.7、TypeScript 6.0.3 | `npm run build`Node 26.14.0で5件のテストが成功 | `tools/list` および `tools/call create_basket` 成功 |
| C# | ModelContextProtocol / AspNetCore 2.4.0、net10.0 | SDK 10.0.404のビルド：警告ゼロ、/エラーなし。5件のテストが成功 | `tools/list` および `tools/call create_basket` 成功 |

コマンドは各言語のREADMEに記載。共通の標準ライブラリテストドライバーは、
実際のSDK実装を実行し、SDKクライアントの実際のHTTP
トラフィックを記録する。探索、すべてのリクエストに付くメタデータ、一致するルーティング
ヘッダー、 `complete`プライベートな/TTLがゼロのツール一覧ヒント、安定したツール順序、
未対応バージョン (`-32022`)、メタデータの欠落 (`-32602`)、名前付きヘッダーの
不一致 (`-32020`)、レプリカ間の継続、所有者の不一致時の拒否、許可されていない
ドキュメントキー、冪等な追加、ローカルHTTP境界での拒否を検証する。
新しいSTDIOプロセスで、起動時バージョンの拒否を個別に確認する。

レビューで、テストレコーダーのヘッダー正規化によって見逃されていたTypeScriptゲートウェイのバグが見つかった。
直接チャンク化リクエストを送ると、修正前にHTTP 500が再現した。
ゲートウェイは転送前に受信した `Transfer-Encoding` ヘッダーを、
とともに `Content-Length` 削除するようになった。バッファーされた本文は `fetch`.
共通のレプリカ間テストでは、チャンク化された作成リクエストと継続リクエストを、レコーダーを介さずに3つすべてのゲートウェイへ直接送信する。
レコーダーを介さずに、3つすべてのゲートウェイへ直接送信する。

Pythonの正確なバージョン固定での復元は、設定済みプロキシが
httpx2 2.16.2で停止するため失敗した。PyPIへの安全な再試行で2.17.0は見つかったが、files.pythonhosted.orgへのTLS
ハンドシェイクに失敗した。バージョン固定を引き下げず、TLS検証も無効にしていない。以下に記録したとおり、その後の正確なバージョン固定でのCIは成功した。InspectorのC
停止時ログには、# 自動サブスクリプションのキャンセルが含まれるが、コマンドは終了コード0で終了する。
これは非推奨警告でも、サブスクリプションをテストするレッスンでもない。
これは非推奨警告でも、サブスクリプションをテストするレッスンでもない。

### 複数ラウンドトリップのサンプル

追加 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 同じ3つの
言語で、同じSDKと/ランタイムのバージョン固定を使用。読み取り専用の `preview_note` ツールは
機微情報ではないスタイルの選択を求める。Pythonと/TypeScriptは明示的な再試行を示し、
Cは# SDKの入力ハンドラーを使用する。すべてのクライアントが判断を待つ。

| 実装 | 状態保護と機能の処理 | ビルド・/実行の検証結果 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK、 `RequestStateSecurity`ランダムキー、呼び出し元への/リクエストの紐付け、10分のTTL、明示的なフォーム機能ゲート | で5件のテストが成功。 `-W error`ローカルのhttpx2は2.16.2のため、正確な2.17.0での検証は <strong>未検証</strong> | 最新のSTDIO探索と `tools/list` 成功 |
| TypeScript | SDK署名付きコーデック、ランダムキー、呼び出し元への/メソッドの紐付け、検証済みツール/トピック、TTL。SDKは新しい入力リクエストごとにゲートを設ける | ビルド成功、5件のテストが成功 | 最新のSTDIO探索と `tools/list` 成功 |
| C# | 一時的かつ有効期限付きのデータ保護、呼び出し元への/メソッド、/ツール、/トピックの紐付け、明示的な機能例外 | ビルド：警告ゼロ、/エラーなし。5件のテストが成功 | 最新のSTDIO探索と `tools/list` 成功 |

カバレッジには、生の `input_required` 結果と `complete` 結果、欠落した/URLのみの
フォーム機能、再プロンプト時の機能チェック、承認、/拒否、/キャンセル、無効な
スタイル、回答の欠落、状態の改ざん、有効期限切れ、異なる呼び出し元、/トピック、および
読み取り専用プレビューの安全な再生を含む。実際のSDKクライアントを、
STDIOとHTTP経由で動作させ、拒否と/キャンセル、/認識されない入力も含めて確認する。記録されたHTTP
トラフィックにより、新しい再試行ID、正確な状態のエコー、変更されていない引数、
`inputResponses`フォーム機能、メタデータ、ルーティングヘッダーが実証される。
Inspectorの実行で確認できるのは探索のみであり、 <strong>対話の</strong> 完了ではない。

PythonとCは、# すべてのツール呼び出しでフォーム機能がない場合に拒否する。TypeScriptは
新しい入力リクエストにゲートを設ける。既存の回答後に完全な結果が返る場合、
入力機能を再確認する必要はない。どの言語でも状態の整合性を
使い捨ての強制として扱わない。TypeScriptのトークンは署名付きであり、暗号化されていない。すべてのキーは
プロセス内に限定され、本番用のID、永続的なnonceストア、分散
キーサービス、外部プロバイダーがテスト済みだとは主張していない。

### 残る課題と検証範囲

- P1の実装と主要言語間の同等性は確保済み。Pythonの正確な
  依存関係を実行できないのはローカル環境の問題であり、SDKの不足ではない。
  その後、新しいPythonサンプル2件の正確なバージョン固定でのLinux CIは成功した。
  レイヤー2のLinux CIでは別途mcp 2.3.0をインストールし、共通テスト47件を実行して成功した。
  ([実行ID 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  ただし、これは今回の新しいサンプルやhttpx2 2.17.0の証拠ではない。
- P2のサブスクリプション、Tasks、OpenTelemetryの伝播、高度なJSON Schemaの
  演習、キャッシュヒットの分離、追加のApps/認証の各言語間の同等性
  は後回し。既存のTypeScript Appsと/CIMDの例は重複して追加しない。
  Java 2.2の最新クライアント拡張の制限は、別途確認済みの
  リリースノート上の課題として残る。未対応SDKについて新たな主張は推測していない。
- 両方のサンプル群は既存のサンプルCI機構に登録済み。共通
  ドライバーの変更ですべてのサンプル6件が選択され、レッスン別テストでは
  対応する3言語版が選択される。セレクターテストは53件すべて成功。
- 新しいREADME 8件すべてが、行長制限を無効にしたmarkdownlint-cli2 0.24.2に合格。
  このリポジトリでは厳密な行長制限を設けていないためである。依存関係の
  `node_modules` ドキュメントは対象外。
- 英語のローカルターゲットと見出しフラグメントは、外部URLおよび生成翻訳とは別に確認した。
  ステージ済みソースの監査では英語ファイル185件とローカルリンク1,748件を確認し、
  ターゲット欠落ゼロ、無効なフラグメントゼロ。外部リンク1,087件は取得していない。
  外部HTTPの利用可能性と生成翻訳の修復は、
  ここでは <strong>未検証</strong> 。レイヤー2のクリーンアップに関する
  障害は依然として当てはまる。リポジトリ全体でリンク切れがないとは主張しない。
- 繰り返し実行した追跡ファイルのパターン監査では、過去の説明、
  否定テスト、既存の互換性に関する内容、生成翻訳が引き続き検出される。
  新しいサーバーは削除済みの操作を実装していない。共通ドライバーの不在アサーションは意図したもの。
  履歴上の一覧を消して、
  検索結果が文字どおりゼロ件になるように見せかけることはしていない。

### セキュリティのフォローアップ

未解決課題のトリアージでは、セキュリティ上の欠陥を報告する一般的な未解決課題は見つからなかった。
Dependabotのアラート1599、/1601は、 `python-dotenv==1.2.1` Pythonの
model-clientおよびscoped-authソリューション内の問題を示している。別のコミットで両方を、
最初の修正済みリリースである1.2.2に固定した。対象は
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
model-clientに関する重点テスト6件と/認証テストは、警告をエラーとして扱う設定で成功した。
これらのサンプルはdotenvファイルを読み込む。勧告対象の影響を受ける書き換えAPIの
使用は見つからなかったため、サンプルが悪用可能だとは主張しない。

GitHubのライブチェックでは、アラート1599、/1601はこの修正がデフォルト
ブランチに反映されて再スキャンされるまで未解決と報告される。アラート1602、/1603は、レッスン14の削除がmainに反映されたため
修正済み。1310はすでに修正済み。アラートを手動で却下してはいない。

最後のnpm復元で、新たに推移的なアドバイザリが2件見つかった。 `cross-spawn` 新しいTypeScriptロックファイル
両方に重大度criticalの
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
と、重大度highの [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
が含まれる。どちらも解決されたバージョン7.0.6に影響し、7.1.0で修正されている。サンプルクライアントは
任意のコマンドを受け取るのではなく、修正済みの実行ファイルを起動する。したがって、
依存関係の問題がサンプルで実証された悪用につながるとは主張しない。

設定済みnpmミラーには7.1.0がなく、npmレジストリへの直接接続もTLSに失敗した。
既存のレッスン3.05の慣例に従い、両方の新しいマニフェストは、
`cross-spawn` 不変のコミットにあるupstreamの7.1.0リリースアーカイブでオーバーライドする。
`515dc55a97592a3d96745b8ed47d084baff00f1f`注釈付きリリースタグはGitHubで確認したが、タグのGPG検証は行っていない。
ロックファイルのエントリーとSHA-512整合性値はnpmが生成し、
アーカイブは `npm ci` 検証した。 `npm ls cross-spawn`
各サンプルで報告されるのは7.1.0のみ。ビルド2件とTypeScriptテスト10件すべてが再度成功した。
MCP SDKのバージョン固定に変更はない。

その後の `npm audit --json` 監査は、設定済み監査プロキシでHTTP 429となり失敗した。
レート制限の後、もう一方のサンプルの重複監査は試みなかった。そのため、
npm監査全体を新たに実行した結果は <strong>未検証</strong>, であり、脆弱性ゼロとの
主張ではない。該当する2つのアドバイザリ範囲と修正済みのupstreamバージョンは、
GitHubで個別に確認した。

### 機能追加PRを開いた後のCI検証結果

[実行ID 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
クロススポーンの別途のフォローアップより前のリビジョンで `271314b463f09e460101b68ab10130c1373491f5`,
正常に完了。新しいサンプルのジョブ6件すべてが成功した。
Pythonのステートレスジョブは `145239511138` インストールし、 `httpx2==2.17.0` 成功した。
5件のテストを5.978秒で実行。MRTRジョブは `145239511018` 同じ正確なバージョンをインストールし、
5件のテストを9.536秒で成功した。これにより、変更されていないPythonソースについて、ローカルミラーの制約を隠すことなく、
正確なバージョン固定での実行が確認できた。
共通Pythonジョブは `145239515462` dotenv 1.2.2をインストールし、47件のテストに成功した。
その後の依存関係のみのTypeScript変更は、ローカルで再ビルドと再テストを行った。
この先行CI実行は、最終版ロックファイルの証拠ではない。

### レイヤー3再生成用の英語ソース

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

作業報告書とコード/設定/テストファイルは翻訳不要です。
削除レイヤーはすでにPR 1353でマージ済みです。機能PRはmainを対象とし、
リベースしたり、これらの削除を再度含めたりしないでください。

## PRの分離と翻訳の再生成

1. `chore(samples): migrate to MCP spec 2026-07-28`: この一覧、残存する
   移行、依存するテスト/ドキュメント、および実際の検証証拠。
2. `chore(content): remove samples invalid under MCP 2026-07-28`: 承認済み範囲の
   削除、置換に関する注記、リンク、スイート登録。理由を列挙してください。
3. `feat(samples): add MCP 2026-07-28 samples`: P1サンプルを最初に、サンプルごとに1つの
   新しいサンプル、実行可能な言語間の同等性、その後、サポートされ検証済みの場合に限りP2。

各PRには、関連する表、実際のバージョン変更 (（
ピン留めバージョンがすでに一致している場合は「なし」)）、実行証拠、未解決のギャップ、および
翻訳の再生成が必要な正確な英語ファイルを含めてください。
後続のPRは先行レイヤーに依存します。
削除レイヤーのレビュー前に新しいコンテンツを取り込まないでください。PRを自動的にマージしないでください。

レイヤー1の実際の英語ソース一覧は
[レイヤー1の成果](#english-files-needing-translation-regeneration)にあります。レイヤー2の
一覧は [レイヤー2の成果](#english-sources-for-layer-2-regeneration).
レイヤー3では独自の `git diff --name-only` 一覧を追加してください。対応する生成対象
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW。

このスナップショットより前の英語の移行についても、再生成が必要になる場合があります。
対応する翻訳のうち2,896件には、依然としてプロトコル用語が含まれています。この数は
一覧上の警告であり、それらすべての翻訳が誤っていることを示すものではありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->