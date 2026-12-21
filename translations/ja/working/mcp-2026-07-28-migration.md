# MCP 2026-07-28 移行インベントリ

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**インベントリ日:** 2026-12-04.
**ベースライン:** `752147d06c4577ba597d187625e29159ffa7b783`.
**状態:** レイヤー1の移行、レイヤー2の削除、レイヤー3のサンプル結果を含むインベントリであり、
リポジトリ全体の完了証明ではありません。
レイヤー1 (移行) の結果は
[レイヤー1の結果](#layer-1-outcomes-migration-pr)に記録されています。実際の削除は
の [削除台帳](#removal-ledger) と
[レイヤー2の結果](#layer-2-outcomes-removal-pr)に記録されています。新しい実行可能な例と
残っている課題は [レイヤー3の結果](#layer-3-outcomes-feature-pr).

## 範囲と方法

リポジトリ内のファイルを編集する前に、追跡対象の13,887パスすべてを列挙しました。
すべての追跡対象の翻訳を含むテキストファイルを、指定された
バージョン、ライフサイクル、Roots、Sampling、Logging、トランスポート、Tasks、および進捗の
パターンについて検索しました。依存関係マニフェストは、キーワードのヒットとは独立して一覧化しました。
インベントリでは、77個のマニフェスト、160件の英語レッスン/サンプルREADMEまたはモジュール
のMarkdown項目、旧または新しいプロトコル用語に一致する英語ファイル156件、
55言語ディレクトリにある一致する翻訳ファイル2,896件が見つかりました。
これらはファイル数であり、壊れたサンプルの数ではありません。

検索対象には `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、セッションストア、
スティッキールーティング、 `roots/list`, `list_roots`, `listRoots`、Rootsコールバックの/変更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、リソースサブスクリプション、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`、およびクライアントからサーバーへの進捗が含まれます。
拡張セットにはノートブック、スクリプト、マニフェスト、ロックファイルも含まれていました。

ほとんどのサンプルは、以前の変更ですでに移植されています。一致する単語があっても、
従来のワイヤー動作を示す証拠にはなりません。たとえば、削除された
ヘッダーが存在しないことを負のテストで検証しています。Appsレッスンには通常のツールとして `ping`があり、Javaは
を `initialize` キー生成器に使用します。いずれもプロトコルのキープアライブではありません。

## 正式な情報源とリクエストとの差異

サンプルを分類する前に確認してください:

- [最終変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [非推奨機能レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [リリース候補版ブログ](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDKの非推奨化](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [既存の移行レッスン](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終バージョニング規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終MRTR規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks拡張](https://modelcontextprotocol.io/extensions/tasks)

| 要求された機能グループ | 確認済みの状態と実装上の帰結 |
| --- | --- |
| ハンドシェイク、プロトコルセッションヘッダー、プロトコルキープアライブ | 現行コアから削除済み。負のテストと意図的な互換性ドキュメントは維持し、現在推奨される使用法としては扱わないでください。 |
| Roots、Sampling、Loggingのケイパビリティ | 非推奨であり、削除可能となる最も早い時期は2027-07-28以降の改訂です。新しい例には導入しないでください。 |
| Samplingの代替 | 規範的なレジストリではプロバイダーAPIを直接使うことを推奨しています。MRTRは、依然として非推奨であるSamplingペイロードの配信方法を変更しますが、Samplingを現行の非非推奨機能にするものではありません。既存のプロバイダー直接利用の例を優先してください。 |
| Elicitation | MRTRを使用してください。最終版の `inputRequests` 値には `method` と `params`が含まれます。RCブログの旧式の `type`/`schema` 形式をコピーしないでください。 |
| Rootsの代替 | 明示的なツール引数、リソースURI、またはサーバー構成を使用してください。埋め込みRootsリクエストは互換性のためのサポートであり、新しい設計で推奨されるものではありません。 |
| リクエストメタデータ | プロトコルバージョンとクライアントケイパビリティは必須です。クライアントIDはSHOULDでありMUSTではありません。この例ではIDを送信します。これは認証ではありません。 |
| ディスカバリーとHTTPルーティング | ディスカバリーを実装し、メソッドとプロトコルバージョンをHTTPヘッダーにも設定してください。 `Mcp-Name` は名前付き操作に適用され、すべてのRPCに一律に適用されるわけではありません。 |
| 結果とキャッシュヒント | 通常のコア結果では `complete`を使用し、MRTRでは `input_required`を使用します。キャッシュ可能な完了済みディスカバリー/list/readの結果には `ttlMs` と `cacheScope`が必要です。すべての結果がキャッシュ可能とは限りません。 |
| Tasks | この拡張では `resultType: "task"`が導入されます。すべての応答を `complete`に無理に置き換えず、これを維持してください。get/update/cancelを使用してください。削除されたlist/result操作は代替ではありません。 |
| 通知とストリーミング | 変更にはオプトイン方式のPOST応答サブスクリプションを使用してください。進捗はサーバーからクライアントへのリクエストスコープの情報です。単独のGETやイベント再生の/再開機能はありません。 |
| ログ | 言語標準のロギングをstderrへ出力し、OpenTelemetryを使用してください。リクエスト単位のプロトコルロギングは、非推奨の互換動作であり、新しい可観測性の例としては扱いません。 |
| 認可とスキーマ | コード引き換え前に発行者が存在する場合は検証し、資格情報を発行者に紐付けてください。DCRよりもCIMD/事前登録を優先してください。ローカル参照や境界付き検証を含む、実際のJSON Schema 2020-12サポートを使用してください。 |
| 完全なゼロ件一致の監査 | 残存する翻訳、必須の過去の移行レポート/での注記、負のテスト、有効な埋め込み互換ペイロードとは両立しません。生の一致数を報告し、例外をそれぞれ分類してください。有用なテストを削除したり、ゼロを捏造するために過去の記録を書き換えたりしないでください。 |

非推奨レジストリにある、機能は削除されていないという記述は *の下での
ライフサイクルポリシー* に関するものであり、変更履歴に記載された破壊的な削除を否定するものではありません。
適用されるのは最終仕様であり、過去のリリース候補版ブログではありません。

## SDKサポート

プロトコルサポートをメジャー
バージョンから推測せず、リリースノートを確認しました。サポート下限とリポジトリのテスト済み/固定ターゲットは別のものです。
現在のターゲットは [AGENTS.md](../AGENTS.md)で要求されているため維持し、
移行済みサンプルを最初の対応リリースへダウングレードしないでください。
ローカルコンパイラーやパッケージミラーがないというだけで、サンプルをLEGACYと判定することはありません。

| SDK | リリース情報により確認された最初の安定版サポート | 既存のリポジトリターゲット | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 次を使用してください: `MCPServer` および最新の `Client`。実際のディスカバリートラフィックを確認してください。 |
| TypeScript/JavaScriptモジュラーSDK | [コア2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) および対応するモジュラーパッケージ | 2.4.0、Nodeアダプター2.1.2 | 旧モノリシック/レガシーアダプターはターゲットではありません。パッケージごとにアダプターのバージョンが異なります。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0、net10.0 | ディスカバリーを確認してください。/パッケージ参照だけでなく、リクエストごとのネゴシエーションを確認してください。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 次を使用してください: `io.modelcontextprotocol.modern`。リリースノートには、最新のクライアント拡張機能はまだサポートされていないと明記されています。 |
| Spring AI | [対応が確認されたリリース2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明示的な `MODERN` はサーバー構成に含まれています。最初の対応リリースは独立して確認されていません。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` だけでは従来のライフサイクルが選択されます。明示的なディスカバリーライフサイクルを使用してください。 |
| Inspector | [現行の安定版2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | このリリースにはセキュリティ修正が含まれています。ミラーの古い既定値で代用しないでください。 |

## サンプルのインベントリと判断

波括弧を含むパスは兄弟フォルダーを列挙しており、未調査のプロジェクトを追加で示すものではありません。
`ok` は静的インベントリで禁止された使用が特定されなかったことを意味します。実行による
確認は、以下に記録するまで <strong>未検証</strong> のままです。対応SDKバージョンがあることは、すべてのオプション拡張が実装されているという
主張ではありません。共有テストマニフェストは、所有元サンプルのSDKを継承します。クラウドSDKのみの例はMCPサーバーSDKではありません。
共有テストマニフェストは、所有元サンプルのSDKを継承します。クラウドSDKのみの例はMCPサーバーSDKではありません。

| ファイル/フォルダー | レッスン | 言語/SDK | 使用機能 | 状態 (削除済み/非推奨/問題なし) | SDKは2026-07-28をサポートしていますか？ (はい/いいえ + バージョン) | 判断 (移行 / 削除 / レガシー / 維持) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | セキュリティ | TypeScriptモジュラーSDK | 最新のHTTP、CIMD、発行者チェック、明示的DCR互換性 | 問題なし | はい、2.4.0 | 維持 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 最初のサーバー | C#、Spring AI、Python、Rust、TypeScript | ディスカバリー、ツール、stdio/HTTP、メタデータ | 問題なし | はい、2.4.0 / Java 2.2.0で2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | 維持 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | クライアント | C#、Java、Python、Rust、TypeScript | 最新のディスカバリーと電卓呼び出し | 問題なし | はい、2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 維持 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | クライアント一覧 | C#、Java、Python、TypeScript | 最新のクライアント例はテストスイートで網羅 | 問題なし | はい、所有元のテストスイートで固定 | 維持 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立したクライアント一覧 | Rust | レガシー `serve()` および存在しない兄弟電卓パス | 削除済み | はい、rmcp 3.12.1が代替をサポート | 削除: レイヤー2で完了。実行可能なRustソリューションと重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | モデルクライアント | C#、Java、Python、Rust、TypeScript | プロバイダーとの直接統合とツールのディスパッチ | 問題なし | はい、所有元マニフェストは現行ターゲットを使用 | 維持 |
| `03-GettingStarted/04-vscode/solution` | VS Code | ホスト構成 | ローカル電卓を起動 | 問題なし | はい、最新サーバーを参照。ホストのサポートは別途 | 維持 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 最新のローカルトランスポート | 問題なし | はい、2.4.0 / 2.3.0 | 維持 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 最新のモジュラーサーバーだが、パッケージの説明は旧式 | 問題なし | はい、2.4.0 | 移行: 仕様ラベルを修正し、実行可能ファイルを確認してください。 **レイヤー1で完了:** `package.json` 説明は2026-07-28に更新済み。ビルド、raw stdioワイヤー、Inspector 2.17.0を検証済み (結果を参照) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | リクエストスコープの進捗とステートレス呼び出し | 問題なし | はい、2.4.0 / 2.3.0 | 維持 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 最新のクライアント、MODERNサーバー、進捗 | 問題なし | はい、2.2.0 / Spring AI 2.1.0 | 維持 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明示的ディスカバリー、ステートレスHTTP | 問題なし | はい、3.12.1 | 維持 |
| `03-GettingStarted/07-aitk/solution` | ツールキットの割り当て | Python一覧 | 電卓の平方根ツール | 問題なし | はい、参照先のPython 2.3.0ソリューション | 維持 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 高度なサーバー | Python/TypeScript | スキーマと低レベルのツールハンドラー | 問題なし | はい、2.3.0 / 2.4.0 | 維持 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | ローカルBearer認証 | Python/TypeScript | 保護された最新のエンドポイント | 問題なし | はい、2.3.0 / 2.4.0 | 維持 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWTラボ | JWTライブラリ、MCP SDKなし | トークン検証の演習 | 問題なし | はい、付属する最新の認証サンプル経由。単独のMCP依存関係なし | 維持 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | スコープ付き認証 | Python/TypeScript | JWTアクセストークンと最新のツール | 問題なし | はい、2.3.0 / 2.4.0 | 維持 |
| `03-GettingStarted/14-sampling/code/python` | クライアント所有のモデルリクエスト | Python | 非推奨のSamplingを埋め込むMRTR、プロバイダーコールバック、LLM直接利用との比較 | 非推奨 | はい、2.3.0。SDK非対応の例外ではない | 削除: レイヤー2で完了。プロバイダー直接利用とElicitationの代替例をリンク |
| `03-GettingStarted/14-sampling/solution/python` | 製品説明の割り当て | Python | MRTR経由の同じ非推奨Samplingペイロード | 非推奨 | Y、2.3.0 | 削除：レイヤー2で対応済み。学習上有用なポイントは置き換えノートに保持 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript、ext-apps | UIリソース、サンドボックス化されたホスト、アプリツール呼び出し | 問題なし | Y、core 2.4.0、ext-apps 2.0.4 | 保持：アプリケーションのツール名と削除済みのcore RPCを区別する |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Appsランチャー | npmラッパー | 子プロジェクトを起動 | 問題なし | 子マニフェスト経由でY | 保持 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/プロバイダーSDK | 外部サービスに対するToolboxの検出 | 問題なし | Y、MCP 2.3.0。稼働中サービスは未検証 | 保持 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算機 | 主要6言語すべて | ツール、検出、最新のトランスポート | 問題なし | Y、現在の対象バージョン指定 | 保持 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共通チェック | C#、Node、Python | 最新の動作の肯定的検証と削除済みメソッドの否定的検証 | 問題なし | Y、各サンプルで指定されたバージョン | 変更されたものと結び付いたテストのみ移行/削除済みサンプル。否定的検証は保持 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 実践的なデプロイ | C#/Aspire | 最新のHTTPとサービスの既定値 | 問題なし | Y、MCP 2.4.0。インフラプロジェクトにはMCP依存関係なし | 保持 |
| `04-PracticalImplementation/samples/java/containerapp` | コンテンツの安全性 | Java/LangChain4j | 最新のツール呼び出しと外部安全性プロバイダー | 問題なし | Y、最新のクライアントを構成済み。プロバイダーには認証情報が必要 | 保持 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 実践的なサーバー | JavaScript、TypeScript、Python | 最新のツール/リソース/プロンプト | 問題なし | Y、2.4.0 / 2.3.0 | 保持 |
| `04-PracticalImplementation/pagination` | ページネーション | Python | 上限付き一覧表示とカーソル | 問題なし | Y、共通Python 2.3.0テストスイート | 保持 |
| `05-AdvancedTopics/samples` およびルートのrequirements | 共通の高度なテストスイート | Python | 明示的なハンドル、MRTRのelicitation、進捗、直接プロバイダー、キュートランスポート | 問題なし | Y、2.3.0 | 保持。言語対応は別途拡張 |
| `05-AdvancedTopics/mcp-root-contexts` | 明示的なコンテキスト | Python共通テストスイート | 明示的な引数/リソースと認可済みハンドル。Roots機能ではない | 問題なし | Y、2.3.0 | 保持：すでに有用な置き換え |
| `05-AdvancedTopics/mcp-sampling` | プロバイダーによる直接生成 | Python共通テストスイート | プロトコルのSamplingではなく、プロバイダーのResponses API | 問題なし | Y、2.3.0 | 保持：レジストリ推奨の置き換え |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 最新の保護されたサーバー | 問題なし | Y、2.2.0 / 2.1.0 | 保持 |
| `05-AdvancedTopics/web-search-mcp` | ウェブ検索 | Python共通テストスイート | 検索ツールとプロバイダーの直接呼び出し | 問題なし | Y、2.3.0 | 保持 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | エージェント統合 | Python/ノートブック | ローカルMCPブリッジとクラウド境界 | 問題なし | Y、共通の2.3.0指定。稼働中サービスは未検証 | 保持 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | ホスト型エージェント | プロバイダー/エージェントSDK | 外部Toolboxの承認とツール検索 | 問題なし | MCPサーバーSDKを直接使用していない。外部プロトコルは未検証 | 保持。サービスのバージョンに関する注意事項を明示的に残す |
| `06-CommunityContributions/samples/python` | CSVへの貢献 | Python | 最新のツールと上限付きCSV入力 | 問題なし | Y、2.3.0 | 保持 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期導入シナリオ | Python | 最新のツールとプロバイダーを分離したテスト | 問題なし | Y、2.3.0 | 保持 |
| `08-BestPractices/samples/python` | ベストプラクティス | Python | ツール検証、動作の上限設定、最新のメタデータ | 問題なし | Y、2.3.0 | 保持 |
| `08-BestPractices/reliability-sidecars/python` | 信頼性サイドカー | Python、MCP依存関係なし | アプリケーションレベルの再試行と冪等性 | 問題なし | ワイヤーSDKなし。最新のサーバーと併用可能 | 保持 |
| `09-CaseStudy/docs-mcp/solution/python` | ドキュメント検索 | Python | 最新のドキュメントツールと学習計画 | 問題なし | Y、2.3.0 | 保持 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | エディターのドキュメント | ホスト構成 | VS Code内の外部サーバー | 問題なし | 外部ホスト/サーバーの動作は未検証 | 保持 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` およびルートのpyproject | ワークフロー演習 | Python | ブラウザー/天気/GitHubツール、検出、明示的な承認 | 問題なし | Y、2.3.0 | 保持 |
| `11-MCPServerHandsOnLabs/solution` およびrequirements-test | データベース/RAG演習 | Python | 最新のツール、MRTR、非推奨プロトコルのログ記録呼び出し | 非推奨 | Y、2.3.0 | ログ出力をstderrに移行し、依存するチェックを更新/ドキュメント。 **レイヤー1で対応済み:** `sales_summary` ログをstderrに出力。使用箇所： `logging`。ワイヤーテスト、5つの演習README、 `VALIDATION.md` 更新済み (結果を参照) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英語のレッスン本文 | カリキュラム | ドキュメントとインラインスニペット | 現在の説明と過去の/非推奨に関する記載 | 問題なし | スニペットには該当SDKの表を適用 | 残りの推奨事項を移行/ナビゲーションのみ。正確な警告は保持 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 変更点 | 過去との比較 | 意図的な変更前後の/ワイヤー例 | 問題なし | 実行可能なレガシーサンプルではない | 保持。決して削除しない |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 過去の証拠 | ドキュメント | 以前の改訂内容と記録済みの制限事項 | 問題なし | 実行可能なサンプルではない | 履歴を保持し、現在の結果を追記 |
| `translations/**`, `translated_images/**` | 生成されたカリキュラム | 生成された複製 | すでに削除された英語レッスンを含む、古いプロトコルへの言及 | 非推奨/削除済みの記載 | 翻訳文からSDKの対応状況を推測しない | 変更せず保持。影響を受けた英語ソースから再生成 |

この初期インベントリには、未対応SDKを使うことが確認されたLEGACYサンプルはありません。
実行に失敗したからといって、最新機能に対応するSDKに誤ったレガシーバナーを追加しないこと
このマシン上での失敗。機能不足はギャップ表に記載する。

## 削除記録

レイヤー2では、レイヤー1のベースから以下のファイルを削除します。以下のパスは
過去の記録であり、現存しないファイルへのリンクではありません。保護対象の
変更点レッスンと生成された翻訳は変更されません。

| 実際に削除または保持する領域 | 理由 | 置き換え内容 |
| --- | --- | --- |
| 削除 `03-GettingStarted/02-client/client_example_rust.rs` | レガシーのライフサイクル。実行可能な最新のRustクライアントと重複し、独立したマニフェストがない/テストのエントリーポイントがなく、存在しない隣接サーバーを参照している | [最新のRustソリューション](../03-GettingStarted/02-client/solution/rust/README.md)。クライアントレッスンではこのリンクを保持し、置き換えノートを追加 |
| 削除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTRトランスポートは最新だがSamplingは引き続き非推奨。直接プロバイダーとの比較は既存の生成方法の解説と重複 | [プロバイダーAPIを直接使うモデルクライアント](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)、および [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 削除 `03-GettingStarted/14-sampling/solution/README.md` および `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 製品の割り当ては同じ非推奨機能を繰り返し、削除対象のプロバイダーヘルパーに依存している | [レッスンの置き換えノート](../03-GettingStarted/14-sampling/README.md)。重複する課題や、将来サンプルへのリンク切れは発生しない |
| チュートリアルのセクションとスニペットを削除 `03-GettingStarted/14-sampling/README.md` | 以前の説明では、MRTRによってSamplingが最新機能になるかのように誤って提示していた | 既存の経路には短い置き換えノートを掲載し、プロバイダーを直接使う方法と/現在のelicitation、規範的な非推奨化に関する/変更履歴へのリンクを示す |
| 削除 `03-GettingStarted/tests/python/test_sampling.py`。機能に依存しない保護チェックのみ置き換える | サンプル固有のカタログ/プロバイダーのチェックには対応するサンプルがなくなった。無関係な継続保護を削除するとカバレッジが後退する | [テスト専用のelicitationフィクスチャ](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTRのリグレッション](../../../03-GettingStarted/tests/python/test_mrtr.py)、および既存の [プロバイダー直接利用のテスト](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 認証済みサブジェクトとの結び付きを維持 |
| 単独のRoots/モジュール05のSamplingレッスンフォルダー名 | 削除対象ではない：すでに明示的なコンテキストを解説している内容/直接API | 現在の置き換えを維持し、非推奨に関する注記を明確にする |
| Appsのアプリケーションツール名 `ping` | 削除されたcore RPCではない。通常の `tools/call` 名前はアプリケーション側で定義される | Apps機能を保持し、混同を避ける必要がある場合に限り明確化または名称変更する |

合計15ファイルを削除：Rustの一覧、レッスン14のコード/ドキュメントファイル13件
とSamplingのテストファイル。レッスンの経路は短いノートとして残る。
SDKのバージョン変更なし。古いマニフェスト2件の削除はバージョン更新ではない。

受信側のナビゲーション修正は、ルート、 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`クライアントと高度なサーバーのレッスン、Apps
ナビゲーション、共通Pythonテストのドキュメント、現在の `changelog.md`
エントリーを対象とする。過去の変更履歴の/監査経路への言及は履歴として残し、現在有効な
リンクや手順にはしない。 `.github/samples.json` はどちらの削除済みサンプルも登録しなくなり、ドキュメントスニペットのチェックは置き換えノート内のPythonコードフェンスを期待しなくなる
。CIの選択に関するリグレッションテストでは、廃止されたルートを拒否する。
継続性の整合性、有効期限、リクエスト

呼び出し元との結び付き、同一リクエストの再生/は、実際のSDK elicitationを通じて引き続きカバーされる。テスト専用フィクスチャは
新たなギャップサンプルでも、本番用承認システムでも、レイヤー3の代替でもない。
カリキュラムマップ

## 言語とは、翻訳ではなく、実行可能なソースまたは実演されるスニペットを指します。

通常、モジュール03はPython、TypeScript、C
、Java、Rustに対応します。JavaScriptの#計算機も主要な例の一つです。モジュール05は主にPythonに加えて、Javaの
OAuthとPythonの
ホスト型エージェントで構成されます。以下の言語の欠落はSDKの不具合ではありません。/モジュール# レッスン

| 概念/言語または形式 | 00 はじめに、用語集 | ホスト、クライアント、サーバー、用語 |
| --- | --- | --- |
| 概念 | 01 基本概念、変更点 | ツール |
| リソース | プロンプト、メタデータ、検出、過去との差分/Python、JavaScript、C/、Javaのスニペット、移行図 | 02 セキュリティ、セキュリティ管理策、ベストプラクティス、クイックリファレンスのページ#認可の境界、プロンプトインジェクション、信頼、スコープ |
| 概念、TypeScriptのCIMDサンプル | 02 Azure Content Safetyと実装ガイド | プロバイダーの安全性境界 |
| 実践的なサンプルに関連付けられた概念 | 03.01 最初のサーバー | ツールとトランスポート |
| Python、TypeScript、C | 、Java、Rust | 03.02 クライアント#検出、ツール一覧表示 |
| 呼び出し | Python、TypeScript、C/、Java、Rust | 03.03 LLMクライアント#クライアント側で管理するプロバイダーの直接統合 |
| Python、TypeScript、C | 、Java、Rust | 03.04 VS Code#ホスト構成 |
| JSONと実行可能なサーバーへのリンク | 03.05 Stdio | ローカルプロセストランスポート、stderrの適切な扱い |
| Python、TypeScript、C | 03.06 HTTPストリーミング | ステートレスHTTP、リクエスト単位の進捗# |
| Python、C | 、Java、Rust | 03.07 ツールキット#ホスト |
| モデル実験 | Pythonの課題とホストに関するガイダンス/03.08 テスト | ワイヤーのアサーションとプロバイダーのモック |
| Python、Node、Cの共通 | 、Java、Rustのテストスイート | 03.09 デプロイ#ステートレスなデプロイと認可 |
| 概念 | 03.10 高度な内容 | 低レベルのツールと検証 |
| Python、TypeScript | 03.11 簡易認証 | Bearer |
| JWTアクセストークン、スコープ | Python、TypeScript/03.12 ホスト | ホスト固有の構成 |
| JSONとガイダンス | 03.13 Inspector | ツールの検出、実行、デバッグ |
| Inspectorコマンド | 03.14 Samplingの置き換えノート | プロバイダー直接利用とelicitationの案内。非推奨チュートリアルはレイヤー2で削除 |
| リファレンスのみ。実行可能なSamplingのデモなし | 03.15 Apps | UIリソース、ツール、サンドボックス化されたホスト |
| TypeScriptのみ | 03.16 Foundry Toolbox | 外部Toolboxのツール |
| Python。クラウドが必要 | 03.17 ステートレスなコア | 検出、メタデータ、明示的なハンドル、ラウンドロビンのリスナー、プライベートキャッシュのヒント |
| Python、TypeScript、C | 03.18 複数ラウンドトリップの入力 | Elicitation、ユーザーの判断、保護された状態、再試行ID、再生回数の上限# |
| Python、TypeScript、C | 03 計算機 | ツールの実装、エラー、最新のワイヤーチェック# |
| Python、TypeScript、JavaScript、C | 、Java、Rust | 04 実践的な実装、ページネーション#ツール |
| リソース | プロンプト、コンテンツの安全性、デプロイ、ページング/Python、TypeScript、JavaScript、C/、Java。ページングはPython | 05.01 統合#プロバイダーの境界 |
| 共通Python | 05.02 マルチモーダル | 型付きの画像 |
| 音声 | テキストコンテンツ/共通Python/05.03 OAuth | OAuthで保護された最新のMCP |
| Java | Spring AI | 05.04 明示的なコンテキスト/許可リスト方式の引数、リソースURI、有効期限付きハンドル |
| 共通Python | 05.05 ルーティング | アプリケーションのルーティング、ヘッダーに関するガイダンス |
| 共通Python。実行可能なヘッダーゲートウェイなし | 05.06 直接生成 | プロバイダーAPIの直接利用、予算、障害処理 |
| 共通Python | 共通Python | 共通Python |
| 05.07 スケーリング | レプリカとアプリケーション状態 | 概念説明。実行可能なラウンドロビンの例はなし |
| 05.08 セキュリティ | 操作ごとの認可 | Python のリンクとガイダンス |
| 05.09 Web 検索 | プロバイダー提供ツール | Python |
| 05.10 リアルタイムストリーミング | 上限付きの進捗/キャンセル | Python 共通。実行可能なサブスクリプション例はなし |
| 05.11 リアルタイム検索 | コンテキストを考慮したクエリ | Python 共通 |
| 05.12 Entra | ID と認可 | ガイダンス。クラウド境界 |
| 05.13 Foundry エージェント統合 | MCP ブリッジとプロバイダー分離 | Python/ノートブック |
| 05.14 コンテキストエンジニアリング | コンテキスト予算と検索 | Python 共通 |
| 05.15 カスタムトランスポート | 実際の MCP メッセージを運ぶインプロセスキュー | Python |
| 05.16 プロトコル機能 | ディスカバリー、MRTR elicitation、進捗、キャッシュヒント | Python 共通 |
| 05.17 敵対的エージェント | 共有ツールと対立する推論ロール | Python 共通 |
| 05.18 ホスト型エージェント | ツールボックスのディスカバリー、承認、ツール検索 | Python、C#。クラウド必須 |
| 06 コミュニティ | 貢献設計と範囲を限定した CSV ツール | Python |
| 07 早期導入、Microsoft サーバー | シナリオのトレードオフとホスト/サービス境界 | Python のシナリオと概念的ガイダンス |
| 08 ベストプラクティス、信頼性サイドカー | 検証、再試行、冪等性、キャンセル | Python |
| 09 ケーススタディ索引 | 本番環境のパターンと注意点 | 概念説明 |
| 09 Azure DevOps/YouTube | 外部自動化と書き込み承認 | 概念説明/外部 |
| 09 API Management | API からツールへのゲートウェイ | 外部/クラウドのガイダンス |
| 09 Docs MCP、シナリオ 1～3 | 検索、学習計画、エディター統合 | Python とホスト構成 |
| 09 Publora | リモート公開と認可 | 外部サービスのガイダンス |
| 09 旅行エージェント | エージェントのオーケストレーション | 外部サンプルのガイダンス |
| 10 ラボ 1 | モデルとホスト | ツールキットの構成 |
| 10 ラボ 2 | ブラウザツールとモデルクライアント | Python |
| 10 ラボ 3 | 天気サーバーと Inspector | Python |
| 10 ラボ 4 | 認可済み GitHub/VS Code の自動化 | Python |
| 11.00 はじめに | データベース統合 | Python 共通の小売ソリューション |
| 11.01 アーキテクチャ | リポジトリ/プロバイダー境界 | Python 共通の小売ソリューション |
| 11.02 セキュリティ | 店舗認可とテナント分離 | Python 共通の小売ソリューション |
| 11.03 セットアップ | 依存関係とローカルサービス | Python、SQL、コンテナー |
| 11.04 データベース | スキーマ、行セキュリティ、ベクトル | SQL |
| 11.05 MCP サーバー | 最新のライフサイクルと MRTR | Python |
| 11.06 ツール | 範囲を限定した小売クエリ | Python |
| 11.07 セマンティック検索 | 埋め込みの境界と検索 | Python、PostgreSQL/pgvector |
| 11.08 テスト | プロトコルとデータベースの統合 | Python |
| 11.09 VS Code | ローカルホスト構成 | JSON |
| 11.10 デプロイ | 保護されたリモート境界 | ガイダンス。ローカルサンプルは stdio |
| 11.11 モニタリング | アプリケーションログとメトリクス | Python。プロトコルロギングには移行が必要 |
| 11.12 ベストプラクティス | 認可、障害対応、運用 | Python 共通ソリューション |
| 12 ツール、12.01 Copilot アプリ | ホストのセットアップとツールの承認 | 構成とガイダンス |

## ギャップ分析

P1 は中核サーバー、/クライアントの正確性、および削除された教材の置き換え。
P2 は任意の拡張機能、運用面の深掘り、追加言語の同等性。
P3 は補足的な教育内容。提案されたパスは、存在するまではリンクではありません。
リポジトリ全体のソース検索では、実行可能な `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`または JSON Schema の明示的な `2020-12` 演習は見つかりませんでした。
SDK が暗黙的にサポートしていることと、その機能を扱うレッスンがあることは同じではありません。

| 概念 | 現在カバーされているか (場所) | ギャップ | 提案サンプル | 対象モジュール | 言語 | 優先度 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| ステートレスリクエストと明示的ハンドル | [03.17](../03-GettingStarted/17-stateless-core/README.md)。レイヤー 3 で追加 | 3 言語で解消。分散永続化は対象外 | 共有アプリケーションストア、明示的な basket ハンドル、2 つのリスナー、アフィニティなし | 03 | Python、TypeScript、C# | P1 |
| ディスカバリーとバージョン選択 | [03.17](../03-GettingStarted/17-stateless-core/README.md)。レイヤー 3 で追加 | 3 言語で解消。Python の正確なピン留めを CI で検証済み | 実際の STDIO ディスカバリー、未対応の開始バージョンエラー、HTTP リカバリー、最新 SDK クライアントのみ | 03 | Python、TypeScript、C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)。レイヤー 3 で追加 | 3 言語で解消。Python の正確なピン留めを CI で検証済み | 機微情報でないユーザー入力、accept、/decline、/cancel、保護された状態、正確なエコー、新しい ID | 03 | Python、TypeScript、C# | P1 |
| Roots の置き換え | [03.17](../03-GettingStarted/17-stateless-core/README.md)。レイヤー 3 で追加 | 3 言語で解消 | 通常の引数として許可リスト化されたドキュメントキーを使用。任意のパスや Roots capability はなし | 03 | Python、TypeScript、C# | P1 |
| Sampling の置き換え | 03.03 の直接プロバイダークライアント、05.06 の生成、 [置き換えに関する注記](../03-GettingStarted/14-sampling/README.md) | 再利用と新たなクロス言語のユーザー入力/コンテキストリンクで解消 | 重複する Sampling ペイロードのサンプルなし。MRTR によって Sampling が非推奨でなくなるわけではない | 03 と 05 | 既存の Python、TypeScript、C、#Java、Rust クライアント | P1 |
| 変更サブスクリプション | プロトコルの/ストリーミングレッスン内の説明 | 実行可能なオプトインストリーム、確認応答、通知タグ付け、切断時クリーンアップがない | `mcp-subscriptions` | 05 | Python、TypeScript、C# ソース検証後 | P2 |
| Tasks 拡張機能 | コア概念と移行レッスンの説明 | 実行可能な永続タスクの/get、/update、/cancel のライフサイクルがない | `mcp-tasks` 明示的な拡張機能ネゴシエーションと終端エラーを含む | 05 | Python、TypeScript、C# ソース検証後。Java 2.2 の最新クライアント拡張機能の不足を確認済み | P2 |
| MCP Apps | 実行可能な TypeScript サーバー、/03.15 のホスト | Python、/C の# 同等性とホストのマトリックス | 別の TypeScript コピーではなく、既存レッスンを拡張 | 03.15 | Python、C# 拡張 SDK API を検証できた場合のみ | P2 |
| キャッシュのスコープとルーティングヘッダー | [03.17](../03-GettingStarted/17-stateless-core/README.md) ゲートウェイとワイヤーチェック | ヘッダーの一貫性/private のゼロ TTL ヒントは対応済み。キャッシュヒットの分離は引き続き保留 | キャッシュ実装も、キャッシュ再利用をテスト済みとする主張もなし | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry と stderr | stderr ロガーとモニタリングに関する説明 | トレースコンテキスト伝播の演習なし。小売サンプルは引き続き非推奨のプロトコルログを出力 | `mcp-observability`。明示的な `_meta` コンテキストと stderr のキャプチャ | 05 | Python、TypeScript、C# ソース検証後 | P2 |
| 認可の強化 | TypeScript CIMD サンプルと発行者テスト | 追加言語の同等性。外部認証サービスのテスト済みとは仮定できない | 重複ではなく既存の認証レッスンを拡張 | 02 | Python、C# 認証 SDK のサポートを検証後 | P2 |
| 完全な JSON Schema 2020-12 | 通常の生成スキーマ | 焦点を絞った `$defs`/`$ref`/合成と非オブジェクト出力のデモがない | `mcp-json-schema` ローカル限定の参照解決と検証上限を使用 | 05 | Python、TypeScript、C# ソース検証後 | P2 |
| 移行/後 | 保護された 01「変更点」レッスン | 実行可能な新旧比較の移行差分がない | 置き換え例の検証後、既存レッスンに注釈付き差分を追加 | 01 | まず Python。レガシーな推奨事項を復活させない | P3 |

## 検証計画と証拠

**インベントリ完了:** 追跡対象ファイル全体のスキャン、SDK マニフェスト、英語トピックマップ、
公式仕様との比較、リリースノートによるサポート確認。
**レイヤー 1 の実行証拠:** に記録済み
[レイヤー 1 の結果](#layer-1-outcomes-migration-pr)。レイヤー 1 で
変更されなかったサンプルは再実行しておらず、以前のリポジトリテストに関する主張は新たな
証拠ではありません。

初期環境の調査で確認できたのは Windows Store の Python ランチャーのみで、PATH 上に
Node、/npm、/Java、/Maven、/Rust コマンドはなく、.NET ランチャーではインストール済み
SDK がないと報告された。Python のインベントリ試行では Python プロセスが起動せず、
中止した。完了したインベントリでは PowerShell の/.NET を使用した。
具体的なツール不足が発生した場合は、共有マシンの設定を変更せずに、分離されたツールのプロビジョニングを試みる。
利用できないランタイムをサンドボックスのせいにしたり、サンプルを誤って LEGACY と分類したりしない。
。

変更した/新規サンプルごとに、正確な SDK、/ランタイム、ビルド、/テストコマンド、
終了コード、プロトコル/バージョンエラー、リクエストメタデータ、 `resultType`、キャッシュヒント、
公開された機能、Inspector 2.17.0 の結果を記録する。非推奨の警告があれば失敗とする。
生の HTTP では必須ヘッダーとプロトコルセッション状態がないことを検証する。
テストではプロバイダー境界のみをモックし、実プロバイダーのチェックは別途報告する。
検証のために起動したプロセスはすべて終了する。

英語版と翻訳版を対象に、ローカルのリンク先とフラグメントの検証を実行し、既存の翻訳エラーとリグレッションを区別する。
翻訳ファイルを手作業で修正してはならない。
外部リンクの可用性は別個のネットワークチェックであり、
構文だけを確認する Markdown grep はリンクチェッカーではない。
未チェックまたは失敗しているカテゴリがある限り、リンク切れゼロと主張しない。

## レイヤー 1 の結果 (移行 PR)

日付: 2026-12-04。ブランチ `leestott-migrate-samples-mcp-2026-07-28`.

### 変更内容

| パス | 変更 | 理由 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` ログを `sales_summary row_count=<n>` Python 経由ではなく `logging` (stderr に) 出力 `ctx.session.send_log_message` | プロトコル Logging capability は 2026-07-28 に非推奨となった。SDK ヘルパーはベースライン実行で `MCPDeprecationWarning` (4 件の警告を発生させた) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | テストサーバーのエントリーポイントにある呼び出し `logging.basicConfig(level=logging.INFO)` stderr の行をワイヤーテストで確認可能にする | フィクスチャが stderr をキャプチャし、 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` ないことをアサートし、 `test_wire_mrtr_and_stderr_logging` がないことを `notifications/message` がある場合でも、 `io.modelcontextprotocol/logLevel: info`stderr の行をアサートし、再試行でログ通知が送信されないことをアサートする | プロトコルログ通知が届くことをアサートする処理を置き換える |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | レッスンのテキストを更新し、運用ログは stderr に出力し、プロトコルログ通知は送信されないと説明。 `08-Testing` また、 `-W error` pytest コマンドを提示 | 英語のレッスンをコードと一致させる |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 更新された行と「2026-12-04 再検証」サブセクション | 差異と証拠を記録 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2026-07-28 と記載 (実際は 2025-11-25) | 古いラベル。コードはすでに `serveStdio` を使用していた `legacy: "reject"` |
| `changelog.md` | 新しい「2026年12月4日」の項目 | 重要な変更に関するリポジトリの慣例 |

### SDK バージョンの更新

なし。すべてのマニフェストは AGENTS.md の目標ピン留めとすでに一致 (Python `mcp`
2.3.0、Node アダプター 2.1.2 を含む TypeScript 2.4.0、C# net10.0 上の 2.4.0、Java SDK
Spring AI 2.1.0 とともに 2.2.0、 `rmcp` 3.12.1、Inspector 2.17.0)。上記 SDK 表のサポート下限は別途報告しており、ダウングレードは行っていない。
上記 SDK 表のサポート下限は別途報告しており、ダウングレードは行っていない。

### 検証済みエントリーポイント (静的レビューの結果、変更不要)

| 領域 | 証拠 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScript クライアントは | `versionNegotiation` 2026-07-28 にピン留め | 最新。変更なし |
| TypeScript/JavaScript stdio サーバー | `serveStdio(..., { legacy: "reject" })` | 最新。変更なし |
| TypeScript/JavaScript HTTP サーバー | `createMcpHandler` リクエストごとのトランスポート | 最新。変更なし |
| C# | すべてのクライアントが設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`。HTTP サーバーは `WithHttpTransport(o => o.Stateless = true)` | 最新。変更なし |
| Java | すべての import は `io.modelcontextprotocol.modern.*`。Spring AI サーバーは次を選択 `MODERN` | 最新。変更なし |
| Rust stdio サーバー (`01-first-server/solution/rust`, `samples/rust`) | 呼び出すのは `.serve(stdio())` だが、 `supported_protocol_versions()` に上書きする。 `[V_2026_07_28]` のみ。rmcp 3.12.1 では `serve_server_with_ct_inner` 応答し、 `server/discover`完全なインライン `_meta`を含む最初のリクエストを受け入れ、 `initialize` を拒否する。これは、 `negotiate_protocol_version` がハンドシェイクのバージョンを見つけられないため。インベントリの注意事項は `serve()` クライアント側に該当する。 | ソースの読み取り上は最新。 <strong>実行による検証は未実施</strong> (Rust ツールチェーンはプロビジョニングされておらず、Rust ファイルの変更もなし) |
| Python `docs_client.py` | デフォルトは `PROTOCOL_VERSION` 実際の `send_discover`; `--legacy-server` 明示的な外部エンドポイントを指定した場合のみ有効で、stderrに通知を出力し、同梱デモでは拒否される | 意図的な互換性オプション。変更なし |
| Python `ClientSession(*streams)` で `05-AdvancedTopics/samples/queue_transport.py` | を使用して実行 `python -W error`：検出結果には2026-07-28が表示され、 `tools/list` および `tools/call` 成功し、終了コード0 | モダン。変更なし |
| 孤立した `client_example_rust.rs`、lesson-14 Sampling folders | 未変更 | 削除レイヤーに含まれる |

### 検証結果

ホストランタイムは隔離されたセッションフォルダーに用意し、共有
環境には変更を加えていない。Python 3.13.17 (公式NuGetパッケージ)、Node 26.14.0
(公式のものと照合してSHA-256を検証 `SHASUMS256.txt`) 、npm 11.21.3。

| 確認項目 | コマンド (指定されたディレクトリでの) | 結果 |
| --- | --- | --- |
| 修正前のLabsベースライン | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` で `11-MCPServerHandsOnLabs/solution` | 39件成功、1件スキップ、4件 `MCPDeprecationWarning` から `server.py:99` |
| フィルターで旧コードを検出 | 旧コードに戻した状態で同じコマンドを実行 `server.py` 復元 | 4件失敗 |
| 修正後のLabs | 同じコマンド | 39件成功、1件スキップ、警告なし (最終実行：2026-12-04 16:42 UTC) |
| Labsのインストールとコンパイル (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 要件の破損なし。終了コード0 |
| TypeScript stdioビルド | `npm ci` 続いて `npm run build` で `03-GettingStarted/05-stdio-server/solution/typescript` | 終了コード0 |
| TypeScript stdioワイヤー | stdio上の生のJSON-RPC | `server/discover` 返される `resultType: "complete"` で `supportedVersions: ["2026-07-28"]`; `tools/list` および `tools/call` 成功する。 `ping` および `initialize` -32601を返す。stdoutは純粋なJSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI、 `--protocol-era modern`, `tools/list` および `tools/call` | 成功 |
| キュートランスポートのサンプル | `python -W error queue_transport.py` で `05-AdvancedTopics/samples` | 終了コード0 |
| Markdown lint | `markdownlint-cli2` 変更した7つのMarkdownファイルを対象に、ベースと比較 | 変更前後とも351件。新たな指摘なし (すべて既存の指摘で、主にMD013/MD022/旧 `changelog.md` 項目のMD032) |
| ローカルリンクとフラグメント | 変更した7つのMarkdownファイルを対象としたスクリプト | ローカルリンク80件を確認。欠落0件、不正なフラグメント0件 |

### 未検証項目と阻害要因

- **Labsデータベーステスト.** 次の理由で1件のテストがスキップされる： `TEST_DATABASE_URL` が設定されていない。実際のPostgreSQLも/pgvectorも利用できなかった。
- **ローカル `httpx2` 固定.** `requirements-test.txt` は2.17.0に固定されている。到達可能な唯一のインデックスは (古いMicrosoftパッケージプロキシで、) 上限は2.16.2であり、 `files.pythonhosted.org` このホストからのTLSハンドシェイクに失敗する。ローカルのLabsスイートは2.16.2で実行した。TLS回避フラグやグローバルインストールは使用していない。 **コーディネーターが報告した上流CIの更新:** [layer 1 Linux labsジョブ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 正確なバージョンをインストールし、 `mcp==2.3.0` および `httpx2==2.17.0`; `python -m pytest -q` を返した `39 passed, 1 skipped in 3.00s` で `2026-12-04T16:51:34.6614726Z`。これによりCIでの正確なバージョン固定によるオフラインLabs実行は解決したが、ローカルミラーの制約は解消されていない。
- **Labsサーバー用Inspector.** 今回の変更では再実行していない。以前に記録された実行結果は `VALIDATION.md`にある。stdioワイヤーテストでは同じ動作を検証する。
- **InspectorのWebモード.** Inspector 2.17.0は従来のプロトコル世代をデフォルトにするため、モダンのみ対応のサーバーに対するアドホックなCLI実行は、 `--protocol-era modern` を指定しない限り拒否される。既存の `npm run inspector` スクリプトとREADMEは変更していない。ユーザーはUIでモダンな世代を選択する。観察事項としてのみ記録した。
- **TypeScript stdioのバージョン固定.** `serveStdio` は接続を最初のリクエストのバージョンに固定する。不正な `protocolVersion` が最初のリクエストの場合は-32022を返すが、有効な最初のリクエストの後に異なるバージョンが指定されても拒否されない。これはTypeScript SDK 2.4.0の移行ノートと一致しており、サンプルの不具合ではない。
- **layer 1では未実行:** Java、C# およびRustのサンプル (JDK、/Maven、.NET SDK、Rustツールチェーンはいずれも用意されておらず、それらのコードにも変更はない)。さらに、layer 1で扱っていないサンプルスイートも含む。これらをサポート上の不足やLEGACYステータスと解釈しないこと。
- **リポジトリリンクのベースライン (コーディネーターの報告).** 追跡対象のMarkdownファイル8,375件とローカルリンク候補36,470件を調査し、インラインコードによる誤検出56件を除外した。ローカルリンク先の欠落：英語0件、生成翻訳2,413件 (たとえば `translations/ar/01-CoreConcepts/README.md:71` から `./mcp-2026-07-28-release-candidate.md`、および `translations/ar/02-Security/README.md:492` から `./mcp-security-best-practices-2025.md`)。これらは今回の作業以前から存在し、手作業では編集できない。外部HTTPリンク (54,630件) およびフラグメントを含むリンク973件は検証していないため、リポジトリ全体で「リンク切れゼロ」とは主張しない。

### 分類済みのgrep例外

検索結果が文字どおりゼロになるgrepは意図的に実行していない。保護対象の移行レッスン以外に残るヒットは次のとおり：
保護対象の移行レッスン以外に残るもの：

- が存在しないことを確認する否定アサーション： `Mcp-Session-Id` が存在しないことを確認する否定アサーション： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`、およびJavaとRustのテスト。
- `05-AdvancedTopics/tests/test_advanced.py:195`をアサートし、 `ping` および `logging/setLevel` が拒否されることを確認する。
- 歴史的または説明目的の `2025-11-25` 内のテキスト： `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 内のテキスト： `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` および `03-GettingStarted/tests/python/test_sampling.py` はlayer 1時点で存在していたが、どちらもlayer 2で削除された。
- すべての `translations/` コンテンツ。編集ではなく再生成される。

### 翻訳の再生成が必要な英語ファイル

翻訳するのはMarkdownのみ。 `translations/` は変更していない。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown以外の変更 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) およびこの作業報告書は再生成不要。

## Layer 2の結果 (削除PR)

日付：2026-12-04。ブランチ `leestott-mcp-invalid-sample-removals`.
ベース： `leestott-migrate-samples-mcp-2026-07-28` の
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

「 [削除台帳](#removal-ledger) には、実際に削除した各項目とその
置換内容を記録。SDKのバージョンアップ、新しいカリキュラムサンプル、手作業による翻訳編集はなし。

### 削除の検証結果

ローカルランタイム：隔離されたCPython 3.13.17、MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, およびhttpx2 **2.16.2**.
プロバイダーのバージョンは診断用の代替であり、リポジトリで指定された
OpenAI 3.61.0ではない。下記の制約を参照。マニフェストのダウングレードはしていない。
Node 26.14.0でキャッシュ済みInspector 2.17.0ランチャーを直接実行し、
`MCP_CATALOG_PATH` をユーザーのホームではなくセッション成果物のみに適用。
特に記載がない限り、以下のコマンドはリポジトリのルートから実行。

| 確認項目 | コマンドまたは証拠 | 結果 |
| --- | --- | --- |
| 対象を絞った継続/認証の回帰テスト | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4.20秒で11件成功。警告なし |
| 残存するModule 03 Pythonスイート | 同じ警告フラグを使用し、 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39.72秒で47件成功。実際のSDK stdio/HTTP、直接プロバイダー境界はモック化、警告なし |
| 収集、依存関係、構文 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47件を収集。要件の破損なし。終了コード0 |
| スイート選択とレジストリ | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51件成功。実行可能なスイートルートを30件選択。廃止サンプルのルートなし |
| 既存の現行MRTR置換サンプル | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 終了コード0。 `Protocol: 2026-07-28 complete`、7つのツール、リソース/プロンプトの結果、 `beginner brief about weather`、3つの観察事項 |
| Inspector、テスト専用フィクスチャ | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`。次を使って再実行： `--method tools/call --tool-name list_records` | 一覧を表示 `record` および `list_records`。空の一覧を返し、 `isError: false`終了コード0 |
| Inspector、残存するMRTRサーバー | 同じ `tools/list` コマンドを使い、 `05-AdvancedTopics/samples/advanced_server.py` | 現行ツールが7つ。終了コード0。対話型のelicitationは、このCLI呼び出しではなくSDKクライアント/テストで検証した |
| 英語のローカルリンクとアンカーすべて | 読み取り専用 `md_link_audit.py --english` layer 1セッションから実行し、このセッションにJSONレポートを保存 | 英語のMarkdownファイル177件、ローカルリンク1,696件、リンク先欠落0件、不正なフラグメント0件。外部リンク1,061件は取得していない |
| リポジトリ全体のローカルリンク先 | コーディネーターによるインライン/ステージング後の参照用PowerShell監査 | Markdownファイル8,372件、ローカルリンク先候補36,370件、英語の欠落0件、生成翻訳の欠落2,468件 |
| 保護対象ファイルと削除項目 | `git diff --cached --exit-code` 翻訳、翻訳済み画像、What's Changedレッスン、両方のModule 05置換レッスンについて、ファイルシステム上の存在確認と、削除した全パスの確認 | 保護対象コンテンツに変更なし。削除対象のリンク先は不在 |

維持されたカバレッジ：中間 `input_required` および完了済みの結果、検出、
キャッシュヒント、未サポートバージョンのエラー、elicitation機能の欠如、
改ざんされた/期限切れの状態、変更された引数、誤ったツールでの再利用、認証済み
サブジェクトのバインディング、受け入れられた/拒否された/キャンセル入力、および同一内容の再送。
認証の生リトライでは、新しいJSON-RPC IDを使用するようになった。既存の否定的な
削除されたヘッダーに関する/ワイヤーアサーションは維持されている。

### 削除に関する残る制約

- **Markdown lintはクリーンではない.** デフォルト設定では `markdownlint-cli2` 変更した10個の
  Markdownファイルに757件の指摘があり、layer 1
  のベースラインより10件増加。追加行に現れるのはMD013 (80文字の行長制限) のみで、主な要因は
  必須の一覧を示す/証拠テーブル。行長以外のルールに新たな違反はない。
  リポジトリが求めるのは適切な行長であり、厳格な上限ではない。既存の
  書式はこの削除レイヤーの一環として書き直していない。
- **ローカル依存関係の正確なセット：未検証.** 設定済みのパッケージプロキシでは
  OpenAIは3.60.0までしか利用できないため、変更していない
  `openai==3.61.0` 要件のインストールは失敗する。PyPIへの直接接続は
  `files.pythonhosted.org`へのTLSハンドシェイクに失敗する。47件のテスト実行では診断用のOpenAI 3.60.0を使用した。
  正確なプロバイダーのバージョン固定を検証したことにはならない。安全でないTLS回避策、
  共有マシンの設定変更、リポジトリのバージョン固定変更はいずれも行っていない。
- **生成翻訳の再生成が必要.** 欠落しているローカルリンク先2,468件の内訳は、
  ベースラインのリンク先2,413件に加え、 **古いリンク55件**:
  `translations/<language>/03-GettingStarted/02-client/README.md` が引き続きリンクしている
  。英語クライアントのソースは、実行可能な解決策を指すようになった。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  55件すべての翻訳版を再生成すること。手作業で編集したり、誤ったコードの代替を残したりしないこと。
  リンク範囲
- **リポジトリ全体の正規表現監査では、54,491件の.** 外部リンク候補を取得しておらず、フラグメントを含む981件の候補も検証していない。
  英語のみを対象とした別個の監査では、ローカルMarkdownのフラグメントを検証するが、翻訳されたアンカーすべてやサイト全体のレンダリングは検証しない。候補数が
  初回の監査と異なるのは、インラインコードによる誤検出をより早い段階で除外しているため。
  これは英語のローカル参照切れがゼロという意味であり、リポジトリ全体でゼロという意味ではない。
  変更していないサンプルのランタイム
  Rust、Java、C
- **はローカルで実行していない。.** 対応するSDKがインストールされておらず、ソースにも変更は加えていない。# 実際のプロバイダー呼び出しとクラウド認証は、認証情報がなければ
  未検証
  のまま。新しいフィクスチャはテスト専用であり、デプロイ可能な新しいレッスンではない。 <strong>未検証</strong> 認証情報が
  ない場合
- **文字列検索で該当ゼロとは意図的に主張しない.** 削除した機能を示す語句は
  否定テスト、過去の記録、非推奨の説明、
  保護対象のWhat's Changedレッスン、変更不可の翻訳、およびApps
  ツール名に残っている。有効なlesson-14 Samplingの実装は削除済み。名前を
  検索結果ゼロに見せかけるために隠したわけではない。

### レイヤー2再生成用の英語ソース

以下に示す生成言語で、変更された英語ソースを再生成すること。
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

削除したソースに対応する古い生成ファイルを、翻訳ワークフローで
照合または削除すること。

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

この作業報告書とMarkdown以外のフィクスチャ/設定/テストファイルは
翻訳の再生成は不要。既存の生成リンクは、そのワークフローが実行されるまで古い状態のままでよい。
このPRで修正済みであるかのように装ってはいない。

### 翻訳クリーンアップの依頼：ブロック中

古い翻訳の削除を求める後続依頼があった。追跡対象パスを確認したところ、
見つかったのは **実際に孤立している翻訳ファイルが165件**: 削除した英語版の3つの
READMEパスそれぞれに、55の生成言語すべてで対応するファイルがある。
翻訳済みlesson-14のルートREADME 55件には、現在も英語のソースが (あり、
置き換え用の注記が含まれている。)古いRust
リンクを含むクライアントレッスン55件も同様である。これら110ファイルはファイル全体の削除ではなく、再生成が必要。

文書化されているCo-op Translatorのワークフローは、このブランチには存在しない。
`.github/workflows/` 含まれているのは `samples-ci.yml`のみ。リポジトリの現在の
ワークフロー一覧にも翻訳/クリーンアップ用ワークフローはない。そのため、
自動クリーンアップは実行できなかった。生成ファイルを手動で編集したり、
削除スクリプトで代用したりはしていない。リポジトリのメンテナーは、
承認済みの翻訳プロセスを復元し、孤立ファイル165件を照合して、影響を受けるソースを
再生成する必要がある。このPRでは、それが実行済みとは主張しない。

## レイヤー3の成果 (機能PR)

日付：2026-12-04。新しいサンプルでは、初回サポート時の最低バージョンへのダウングレードではなく、既存のリポジトリ指定バージョンを使用する。
生成翻訳は編集していない。

### ステートレスなコアサンプル

追加： [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript、Cの# サーバーとSDKクライアント。独立した2つのHTTPリスナーが、上限付きのインプロセスストアを共有し、3つ目のリスナーがラウンドロビンで転送する。
これで証明されるのはリスナー間でのハンドル共有であり、別プロセス間での永続ストレージではない。
すべてのリスナーはループバックのみで待ち受ける。公開用の教材向け認証情報は実際の
認証ではなく、
がオーナーを設定することも `clientInfo` ない。

| 実装 | 新しい固定バージョン | ビルド/実行結果 | Inspector 2.17.0、モダンSTDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0、uvicorn 0.54.0、httpx2 2.17.0 | Python 3.13.17で5件のテストに合格。 `-W error`ローカルのhttpx2は2.16.2のため、固定バージョンどおりのHTTP検証は <strong>未検証</strong> | `tools/list` 。また、同じ診断環境で `tools/call create_basket` 合格 |
| TypeScript | モジュラークライアント/サーバー/core 2.4.0、node adapter 2.1.2、zod 4.6.7、TypeScript 6.0.3 | `npm run build`Node 26.14.0で5件のテストに合格 | `tools/list` 。さらに `tools/call create_basket` 合格 |
| C# | ModelContextProtocol / AspNetCore 2.4.0、net10.0 | SDK 10.0.404のビルド：警告ゼロ、/エラーなし。テスト5件に合格 | `tools/list` 。さらに `tools/call create_basket` 合格 |

各言語のREADMEにコマンドを記載。共通の標準ライブラリ製テストドライバーは、実際のSDK実装を実行し、実際のSDKクライアントのHTTP
トラフィックを記録する。ディスカバリー、すべてのリクエストに付くメタデータ、一致するルーティング
ヘッダー、
、プライベートな `complete`、TTLがゼロのツール一覧ヒント、安定したツール順序、/非対応バージョン
、メタデータ欠落 (`-32022`)、名前付きヘッダー (`-32602`)不一致
、レプリカ間の継続、オーナー違いの拒否、許可されていない (`-32020`)ドキュメントキー、冪等な追加、およびローカルHTTP境界での拒否を検証する。
新しいSTDIOプロセスを使い、開始時のバージョン拒否を個別に確認する。
レビューにより、テストレコーダーのヘッダー正規化で隠れていたTypeScriptゲートウェイのバグを特定した。

直接チャンク化リクエストを送信すると、修正前にHTTP 500が再現した。ゲートウェイは転送前に、受信した
ヘッダーを
とともに削除し、バッファーされた本文を転送するようになった。 `Transfer-Encoding` 共有のレプリカ間テストでは、レコーダーを介さず3つすべてのゲートウェイに実際のチャンク化された作成リクエストと継続リクエストを直接送信する。
Pythonの固定バージョンでの復元は、設定済みプロキシがhttpx2 2.16.2までしか扱えず失敗した。PyPIへの安全な再試行で2.17.0が見つかったものの、files.pythonhosted.orgへのTLS `Content-Length` ハンドシェイクに失敗した。固定バージョンは引き下げず、TLS検証も無効にしていない。正確な固定バージョンでのCIは後に合格し、以下に記録されている。InspectorのC `fetch`.
シャットダウンログには、自動サブスクリプションのキャンセルが含まれる。コマンドは終了コード0で終了する。
これは非推奨警告ではなく、サブスクリプションレッスンのテストでもない。

複数回の往復があるサンプル
同じ3つの
言語で追加し、同じSDK
ランタイム固定バージョンを使用。読み取り専用の# ツールは
機微情報ではないスタイルの選択を要求する。Pythonと
TypeScriptは明示的に再試行する。

### C

はSDKの入力ハンドラーを使う。すべてのクライアントは決定を待つ。 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 実装
状態保護と機能の扱い/ビルド `preview_note` 実行結果
Inspector 2.17.0/Python
SDK# 、ランダムキー、呼び出し元への

| リクエストの紐付け、10分間のTTL、明示的なフォーム機能ゲート | httpx2 2.16.2のため、厳密な2.17.0での検証は | 未検証/モダンSTDIOのディスカバリーに合格し、 | 合格 |
| --- | --- | --- | --- |
| TypeScript | SDK署名付きコーデック、ランダムキー、呼び出し元への `RequestStateSecurity`メソッドの紐付け、検証済みのツール/トピック、TTL。SDKは新しい入力リクエストごとにゲートする | ビルド成功。テスト5件に合格 `-W error`モダンSTDIOのディスカバリーに合格し、 <strong>合格</strong> | C `tools/list` 一時的な時間制限付きデータ保護、呼び出し元への |
| メソッド、 | ツール、/トピックの紐付け。明示的な機能例外/ビルド：警告ゼロ、 | エラーなし。テスト5件に合格 | モダンSTDIOのディスカバリーに合格し、 `tools/list` 合格 |
| 対象範囲には、生の# | および/結果、/URLのみの/フォーム機能、再プロンプト時の機能チェック、承諾、 | 辞退、/キャンセル、不正な | スタイル、回答欠落、状態の改変、期限切れ、異なる呼び出し元、 `tools/list` トピック、および |

読み取り専用プレビューの安全な再生が含まれる。実際のSDKクライアントをSTDIOとHTTP経由で実行し、辞退、 `input_required` キャンセル、 `complete` 認識されない入力も確認する。記録されたHTTP/トラフィックでは、新しい再試行ID、状態の正確なエコー、変更されていない引数、
、フォーム機能、メタデータ、ルーティングヘッダーを確認できる。/Inspectorの実行で確認できるのはディスカバリーのみであり、/対話の完了では
ない。/PythonとCは、すべてのツール呼び出しでフォーム機能がない場合に
拒否する。TypeScriptは新しい入力リクエストをゲートするが、既存の回答後に完全な結果を返す場合は、入力機能を再チェックする
必要はない。どの言語も状態の完全性を一度限りの利用制限として扱わない。TypeScriptのトークンは署名されており、暗号化されていない。すべてのキーは/プロセス内に限られる。本番用ID、永続的なnonceストア、分散キーサービス、外部プロバイダーをテストしたとは主張しない。/残るギャップと検証の境界
P1の実装と主要言語間の同等性は確保されている。Pythonの厳密な
`inputResponses`依存関係の実行はSDKの不足ではなくローカル環境のブロッカーであり、
その後、2つの新しいPythonサンプルは固定バージョンどおりのLinux CIに合格した。 **レイヤー2のLinux CIでは別途mcp 2.3.0をインストールし、共通テスト47件に合格した。** run 47383895934

ただし、これは新しいサンプルやhttpx2 2.17.0の証拠ではない。# P2のサブスクリプション、Tasks、OpenTelemetryの伝播、高度なJSON Schemaの
演習、キャッシュヒット時の分離、追加のApps
認証言語間の同等性
は先送り。既存のTypeScript Apps
CIMDの例は重複作成していない。
Java 2.2のモダンクライアント拡張の制限は、既に確認された別個のリリースノート上の課題として残る。非対応SDKに関する新たな主張を推測して追加してはいない。

### 両方のサンプル群は既存のサンプルCI機構に登録されている。共通ドライバーの変更で6つすべてのサンプルが選択され、レッスン固有のテストでは対応する3言語のバリアントが選択される。セレクターテストは53件に合格。

- 追加した8つのREADMEすべてで、MD013を無効にしてmarkdownlint-cli2 0.24.2に合格した。
  このリポジトリでは行長の上限を設けていないためである。依存関係の
  ドキュメントは対象外。
  英語のローカルターゲットと見出しフラグメントを、外部URLおよび生成翻訳とは分けて検査した。ステージング済みソースの監査では英語ファイル185件とローカルリンク1,748件を確認し、ターゲット欠落も不正なフラグメントもゼロだった。
  ([外部リンク1,087件は取得していない。外部HTTPの可用性と](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  生成翻訳の修復は、ここでは
- 未検証
  。レイヤー2のクリーンアップに関する/ブロッカーは引き続き該当する。リポジトリ全体で壊れたリンクがゼロだとは主張しない。
  追跡対象ファイルのパターンを再度監査したところ、過去の説明、否定テスト、既存の互換性関連コンテンツ、生成翻訳が引き続き見つかった。/新しいサーバーは削除済みの操作を実装していない。共通ドライバーの不在確認は意図的なもの。
  文字どおり該当ゼロという結果を作るために、過去の記録を消してはいない。
  セキュリティのフォローアップ
- 未解決課題のトリアージでは、セキュリティ上の欠陥を報告する一般的な未解決課題は見つからなかった。
  Dependabotアラート1599と
  1601は、Pythonの
- model-clientとscoped-authのソリューションに影響すると特定している。別コミットで両方を1.2.2に固定した。これは
  GHSA-mf9w-mj56-hr94
  `node_modules` CVE-2026-28684に対する最初の修正版。
- model-clientの重点テスト6件は、警告をエラーとして扱う設定で合格した。
  これらのサンプルはdotenvファイルを読み込む。勧告で影響対象とされた書き換えAPIの使用は見つからなかったため、サンプルが悪用可能だとは断定していない。
  GitHubのライブチェックでは、修正がデフォルトブランチに反映され再スキャンされるまで、1599と
  1601は未解決のままと表示される。アラート1602と
  1603は、lesson-14の削除がmainに反映された後に修正済みとなった。1310はすでに修正済み。アラートを手動で却下したものはない。 **最後のnpm復元で、2つの新しいTypeScriptロックファイルに推移的依存関係の** 勧告が2件あることも判明した。重大度はcriticalの
  GHSA-ghv9-86vm-4v8m
- と、highの
  GHSA-m6qr-m48x-3xhh。
  どちらも解決された7.0.6に影響し、7.1.0で修正されている。サンプルクライアントは任意のコマンドを受け付けず、修正済みの実行ファイルを起動する。
  この依存関係の問題は、サンプルが実際に悪用可能であることを示すものではない。
  設定済みのnpmミラーには7.1.0がなく、npmレジストリへの直接接続もTLSに失敗した。

### 既存のlesson-3.05の慣例に従い、新しい2つのマニフェストで、両方とも変更不可能なコミットの上流7.1.0リリースアーカイブを

上書き指定するようにした。
注釈付きリリースタグは/GitHub経由で確認したが、GPG検証はしていない。npmがロックエントリとSHA-512整合性値を生成し、 `python-dotenv==1.2.1` がアーカイブを
検証した。
各サンプルで7.1.0のみが報告される。ビルドとTypeScriptテスト10件すべてに再度合格。MCP SDKの固定バージョンに変更はない。
[その後の / 実行は、設定済み監査プロキシでHTTP 429により](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
失敗した。レート制限後、2つ目のサンプルの重複監査は試行していない。したがって、新たに実施する完全なnpm auditの結果は/未検証
であり、脆弱性がゼロだとは
主張しない。該当する2つの勧告のバージョン範囲と、上流の修正版はGitHubを使って独立に確認した。

機能PRを開いた後のCI結果/実行47389520063
は、cross-spawnの別個のフォローアップより前のリビジョンで/正常終了した。追加したサンプルのジョブ6件すべてに合格。
Pythonのステートレスジョブは

をインストールし、テスト5件に合格した。 `cross-spawn` 所要時間は5.978秒。MRTRジョブは
同じ固定バージョンをインストールし、
[テスト5件に9.536秒で合格した。これにより、変更されていないPythonソースについて、固定バージョンどおりの実行が確認された。ローカルミラーの制約を覆い隠すものではない。](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
共通のPythonジョブは [dotenv 1.2.2をインストールし、テスト47件に合格した。](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
その後の依存関係のみのTypeScript変更は、ローカルで再ビルドと再テストを実施した。以前のこのCI実行は、最終版のロックファイルの証拠ではない。
レイヤー3再生成用の英語ソース】【。}implicitly
レイヤー3再生成用の英語ソース

「この作業報告書とMarkdown以外のフィクスチャ」は翻訳不要。
上記に記載した
`cross-spawn` という代替表記
`515dc55a97592a3d96745b8ed47d084baff00f1f`現在の
機能レッスンPR
Pythonクライアントと `npm ci` TypeScriptクライアントの `npm ls cross-spawn`
TypeScriptロックファイル
GitHubの

安全な `npm audit --json` npmレジストリ接続
影響を受けるファイル
npm監査 <strong>未検証</strong>, 安全性
であるという
主張

### CI

[実行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
において `271314b463f09e460101b68ab10130c1373491f5`,
の
が `145239511138` パッケージ `httpx2==2.17.0` dotenv 1.2.2
の `145239511018` は
した。
試験
テストドライバー `145239515462` を
後続の
変更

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

作業レポートとコード/設定/テストファイルは翻訳不要です。
削除レイヤーはすでにPR 1353でマージ済みです。機能PRはmainを対象とし
リベースしたり、これらの削除を再度含めたりしないでください。

## PRの分離と翻訳の再生成

1. `chore(samples): migrate to MCP spec 2026-07-28`：この一覧、残存する
   移行、依存するテスト/ドキュメント、実際の検証証拠。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：承認済み範囲の
   削除、置き換えに関する注記、リンク、テストスイートへの登録。理由を列挙してください。
3. `feat(samples): add MCP 2026-07-28 samples`：まずP1のサンプルから始め、
   新しいサンプルごとに1つのコミットとし、実行可能な言語間の同等性を確認してから、サポートされ検証済みの場合に限りP2に進んでください。

各PRには、関連する表、実際のバージョン変更 (（
ピン留めされたバージョンがすでに一致している場合は「なし」)）、実行証拠、未解決の課題、および
翻訳の再生成が必要な英語ファイルの正確な一覧を含めてください。
後続のPRは前のレイヤーに依存します。削除レイヤーがレビューされる前に
新しいコンテンツを取り込まないでください。どのPRも自動的にマージしないでください。

レイヤー1の実際の英語ソース一覧は、
[レイヤー1の結果](#english-files-needing-translation-regeneration)にあります。レイヤー2の
一覧は、 [レイヤー2の結果](#english-sources-for-layer-2-regeneration).
レイヤー3では独自の `git diff --name-only` 一覧を追加する必要があります。対応する生成対象
言語は次のとおりです：ar、bg、bn、cs、da、de、el、en、es、et、fa、fi、fr、he、hi、hr、
hu、id、it、ja、km、kn、ko、lt、ml、mr、ms、my、ne、nl、no、pa、pcm、pl、pt-BR、
pt-PT、ro、ru、sk、sl、sr、sv、sw、ta、te、th、tl、tr、uk、ur、vi、zh-CN、
zh-HK、zh-MO、zh-TW。

このスナップショットより前の英語のマイグレーションについても、再生成が必要になる場合があります：
対応する翻訳2,896件には、現在もプロトコル用語が含まれています。この数は
一覧上の注意事項であり、これらの翻訳がすべて誤っていることを示すものではありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->