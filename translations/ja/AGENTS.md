# AGENTS.md

## プロジェクト概要

**MCP for Beginners** は、Model Context Protocolを学ぶためのオープンソース教育カリキュラムです (MCP) — AIモデルとクライアントアプリケーション間のやり取りのための標準化されたフレームワークです。このリポジトリでは、複数のプログラミング言語による実践的なコード例を含む包括的な学習教材を提供しています。

### 主要な技術

- <strong>プログラミング言語</strong>: C#, Java、JavaScript、TypeScript、Python、Rust
- **フレームワークとSDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`（旧称FastMCP）) （Python用）
  - LangChain4j (Java)
- <strong>データベース</strong>: pgvector拡張機能を備えたPostgreSQL
- <strong>クラウドプラットフォーム</strong>: Azure (Container Apps、OpenAI、Content Safety、Application Insights)
- <strong>ビルドツール</strong>: npm、Maven、pip、Cargo
- <strong>ドキュメント</strong>: 自動多言語翻訳に対応したMarkdown (48以上の言語)

### アーキテクチャ

- **カリキュラムの13モジュール (00-12)**: 基礎から応用トピックまで順を追って学習
- <strong>実践ラボ</strong>: 複数の言語による完全なソリューションコード付きの実践演習
- <strong>サンプルプロジェクト</strong>: 動作するMCPサーバーとクライアントの実装
- <strong>翻訳システム</strong>: 多言語対応のための自動GitHub Actionsワークフロー
- <strong>画像アセット</strong>: 翻訳版を含む一元管理された画像ディレクトリ

## 現在のMCPバージョン

確認日 **2026-12-04 (UTC)** 以下の公式ソースを確認しました。以下は
移行先の目標であり、すべてのサンプルがすでに移行済みであることを示すものではありません。
仕様のランディングページと公開済みリリース履歴全体では
いずれも **2026-07-28** 最新の安定版として特定されています。対象にするのは
ドラフト版やリリース候補版ではありません。

| コンポーネント | 目標バージョン | プロトコルのサポートまたはランタイムポリシー | 公式ソース |
|---|---|---|---|
| MCP仕様 | `2026-07-28` | 現在の安定版リビジョン | [仕様](https://modelcontextprotocol.io/specification/2026-07-28), [リリース](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | 現在の `MCPServer` APIを使用し、対象プロトコルを検証してください | [リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | モジュラー型のクライアント、サーバー、コアパッケージを使用してください。新しいサンプルではレガシーアダプターを使用しないでください | [リリース](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Nodeアダプター | `2.1.2` | アダプターには独自のバージョン系列があります | [SDKパッケージのバージョン](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | パッケージのバージョンだけでなく、新しいディスカバリーとリクエストごとのネゴシエーションを検証してください。2.4.1では (2026-12-04) 注釈付きコンテンツのシリアライズ、ユーザー定義プロパティへのnull書き込み、サンプリング時の二重base64を修正しています。Tasks拡張機能は別の `ModelContextProtocol.Extensions.Tasks` 2.4.1パッケージ (の厳密なバージョン依存関係です) | [リリース](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | を使用してください `io.modelcontextprotocol.modern`。レガシーAPIは移行先ではありません | [リリース](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | を明示的に選択してください `MODERN` 。レガシーのデフォルトでは準拠が確認できません | [リリース](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | APIの移行後に、対象プロトコルの動作を検証してください | [リリース](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK（置き換えにGoが必要な場合） | `1.9.0` | 対象リビジョンをサポートしています。レッスン固有の理由なしに別の言語を追加しないでください | [リリース](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | 古いパッケージミラーのデフォルトではなく、この安定版を使用してください | [リリース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| 上流の適合性テストスイート | `0.2.0-alpha.12` (コミット `c37eec888e1c6ff140af79987a40008548b7cc5f`) | で固定されています。想定される失敗は [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)でベースライン化されています。プレリリース版への固定です。npmの [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)タグは `latest` より前のものであり、 (`0.1.16`) に対する要件セットはありません。対象をカバーする安定版が出たら、再度固定してください `2026-07-28` 。 `2026-07-28` | [適合性リポジトリ](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | 確認時点での最新LTSリリース。サンプルの説明とCIで同じ対象を使用してください | [リリースインデックス](https://nodejs.org/dist/index.json) |
| .NET SDK / ランタイム | `10.0.404` / `10.0.15` | 現在アクティブなLTSチャネル。対象は `net10.0` | [リリースメタデータ](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | 最新のLTS Javaファミリーは25です | [LTSファミリー](https://api.adoptium.net/v3/info/available_releases), [リリース](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | 再現可能なサンプル検証用に選定した、サポート対象のCPythonリリースです。3.13が最新のマイナーリリースだという意味ではありません | [Windowsリリース](https://www.python.org/downloads/windows/), [リリース](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | 確認時点での現在の安定版コンパイラー | [安定版チャネルのマニフェスト](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

現在の各レッスンとサンプルREADMEには、次を明記してください。

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

を使用してください [リビジョンの変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
を移行チェックリストとして使用してください。SDKのアップグレードだけでは不十分です。
`server/discover`、リクエストメタデータ、 `resultType`、バージョンエラー、およびサンプルが公開する各
機能を実際に確認してください。サンプルをアップグレードまたは置き換え、
レガシーなプロトコル動作を現行のものとして提示しないでください。避けられない阻害要因は明示し、
未実行のチェックには <strong>未検証</strong> とその理由を記載してください。

MCP Inspectorでの呼び出し成功、パッケージの復元成功、
上流の適合性シナリオの合格は、異なる3つの問いに答えるものです。「この
ピアはこの呼び出しに応答するか」「これらのパッケージは解決されるか」「この
実装はこのシナリオのチェックを満たすか」です。ある結果を別の結果の
根拠として提示しないでください。

**監査履歴:** 以前の日付の監査とギャップ分析は、追跡可能性のため履歴に
残しています。新しい監査またはこの表が古いものと異なる場合は、新しい日付のソースが古いものに優先します。古い監査を参照している
ページを更新する際は、以前の記録を削除するのではなく、その旨を明記してください。
。

## セットアップコマンド

このリポジトリはドキュメントを中心としています。セットアップの大半は、個々のサンプルプロジェクトやラボ内で行います。

### リポジトリのセットアップ

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### サンプルプロジェクトの操作

サンプルプロジェクトは次の場所にあります。
- `03-GettingStarted/samples/` 言語別の例
- `03-GettingStarted/01-first-server/solution/` 最初のサーバー実装
- `03-GettingStarted/02-client/solution/` クライアント実装
- `11-MCPServerHandsOnLabs/` 包括的なデータベース統合ラボ

各サンプルプロジェクトには、独自のセットアップ手順があります。

#### TypeScript/JavaScriptプロジェクト
```bash
cd <project-directory>
npm install
npm start
```

#### Pythonプロジェクト
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Javaプロジェクト
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## 開発ワークフロー

### MCP 7-28対応状況

#### リポジトリ対応状況チェックリスト

- [x] <strong>新規コントリビューターへのわかりやすさ</strong>: このファイルでは、リポジトリの目的、
  構成、貢献ルール、サンプルのセットアップ方法を定義しています。
- [x] **ビルド/テスト/正確なフラグを指定したlintコマンド**:
  - リポジトリのドキュメントlint:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - リポジトリのドキュメントリンクパターン監査:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScriptサンプルの検証:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Pythonサンプルの検証:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Javaサンプルの検証:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **MCPツールにできる、現実的なワークフローを1つ**:
  `validate_curriculum_change`
- [x] **入力と/出力が明確である** (（以下の仕様を参照）).
- [x] <strong>権限と障害時の動作が文書化されている</strong> (（以下の仕様を参照）).
- [x] **CIでのテスト可能性が明確である** (決定的なコマンド、明示的な
  終了コード、機械可読な出力).

#### MCPツールのワークフロー候補: `validate_curriculum_change`

##### 目的

カリキュラムのドキュメント変更と代表的なサンプルコードの
健全性を検証してからマージする。

##### 入力

- `changed_paths: string[]` (必須) - PRで変更された相対パス。
- `run_docs_lint: boolean` (デフォルト `true`)
- `run_links_audit: boolean` (デフォルト `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (すべてがデフォルト `false`)

##### 出力

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### 権限

- ワークスペースのファイルを読み取り、ツールが生成した成果物を書き込む (（例: lint
  レポート、テストログ) のみ。 `translations/` または
  `translated_images/`.
- ローカルのシェルコマンドを実行する。
- パッケージの復元時に限り、任意でネットワークアクセスを許可する (`npm ci`,
  `python -m pip install`, `mvn` 依存関係の解決).
- へのプッシュ、マージ、変更の権限は付与しない `translations/` または
  `translated_images/`.

##### 障害時の動作

- `E_NO_INPUT_PATHS`: `changed_paths` 空。
- `E_INVALID_PATH`: 入力パスがリポジトリのルート外を指している。
- `E_LINT_FAILED`: Markdown lintがゼロ以外の終了コードを返す。
- `E_LINK_AUDIT_FAILED`: リンク監査コマンドがゼロ以外の終了コードを返す。
- `E_SAMPLE_TEST_FAILED`: サンプルのテスト/またはビルドがゼロ以外の終了コードを返す。
- `E_TIMEOUT`: コマンドが設定済みのタイムアウトを超過した。

##### 推奨するCI契約

検証を自動化するには、次の処理を行うCIジョブを設定してください。

- 、サンプルコード、またはこのファイルに変更があるプルリクエストで実行する。 `*.md`に変更があるプルリクエストで実行する。
- 上記に記載された正確なコマンドを実行する。
- ログをアーティファクトとして保存する。
- ゼロ以外の終了コードがあればジョブを失敗させる。

#### このリポジトリからMCPサーバーを提供する場合

- [ ] MCPの最新の `2026-07-28` 変更履歴を確認してください。
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] 選択したSDKリリースがMCPに対応していることを確認する `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] セッションやハンドシェイクに関する前提を取り除き、各リクエストを
  自己完結型として扱う:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] 生のHTTPリクエストには `Mcp-Method` および `Mcp-Name` ヘッダーを送信する:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] リソースがない場合はInvalid Paramsを返す (`-32602`) 。
- [ ] 非推奨のRoots、Sampling、Logging、Dynamic Client Registrationを移行する:
  。
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] 以前の実験的なコアAPIではなく、Tasks拡張機能を使用する:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] OAuthとOpenID Connectの強化に対応した認可を見直す:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### ドキュメントの構成

- **モジュール00〜12**: 順序に沿って学習するカリキュラムの中核コンテンツ (モジュール12は `12-tooling`)
- **翻訳/**: 言語別バージョン (自動生成されます。直接編集しないでください)
- **translated_images/**: ローカライズされた画像バージョン (自動生成)
- **画像/**: ソース画像と図

### ドキュメントの変更

1. ルートのモジュールディレクトリにある英語版Markdownファイルのみを編集する (00-12)
2. 必要に応じて `images/` ディレクトリ内の画像を更新する
3. co-op-translator GitHub Actionが自動的に翻訳を生成します
4. mainブランチへのプッシュ時に翻訳が再生成されます

### 翻訳の操作

- <strong>自動翻訳</strong>: GitHub Actionsワークフローがすべての翻訳を処理します
- <strong>手動で編集しないでください</strong> ディレクトリ内の `translations/` ファイル
- 翻訳メタデータは各翻訳ファイルに埋め込まれています
- 対応言語: アラビア語、中国語、フランス語、ドイツ語、ヒンディー語、日本語、韓国語、ポルトガル語、ロシア語、スペイン語など48以上の言語

## テスト手順

### ドキュメントの検証

主にドキュメントを扱うリポジトリであるため、テストでは次の項目を中心に確認します。

1. <strong>リンクパターン監査</strong>: レビュー用にMarkdownリンクを一覧表示する

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. <strong>コードサンプルの検証</strong>: コード例がコンパイルされることをテストする/実行する

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown lint**: 書式の一貫性を確認する

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### サンプルプロジェクトのテスト

言語別の各サンプルには、それぞれ独自のテスト方法が含まれています。

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## コードスタイルガイドライン

### ドキュメントのスタイル

- 明確で初心者にもわかりやすい言葉を使う
- 該当する場合は、複数の言語でコード例を含める
- Markdownのベストプラクティスに従う：
  - ATX形式の見出しを使う (`#` 構文)
  - 言語識別子を指定したフェンス付きコードブロックを使う
  - 画像には内容を説明する代替テキストを含める
  - 行の長さを適切に保つ (厳密な上限はないが、常識の範囲内にする)

### コードサンプルのスタイル

#### TypeScript/JavaScript
- ESモジュールを使う (`import`/`export`)
- TypeScriptのstrictモードの規約に従う
- 型注釈を含める
- ES2022を対象にする

#### Python
- PEP 8のスタイルガイドラインに従う
- 適切な場合は型ヒントを使う
- 関数とクラスにdocstringを含める
- 最新のPython機能を使う (3.10以降。SDKがサポートする最小バージョン `mcp` SDK)

#### Java
- Spring Bootの規約に従う
- Java 21の機能を使う
- 標準的なMavenプロジェクト構成に従う
- Javadocコメントを含める

### ファイル構成

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## ビルドとデプロイ

### ドキュメントのデプロイ

このリポジトリでは、ドキュメントのホスティングにGitHub Pagesなどを使用しています (該当する場合)。メインブランチへの変更によって、次の処理が開始されます：

1. 翻訳ワークフロー (`.github/workflows/co-op-translator.yml`)
2. すべての英語のMarkdownファイルを自動翻訳
3. 必要に応じて画像をローカライズ

### ビルドプロセスは不要

このリポジトリには主にMarkdown形式のドキュメントが含まれています。カリキュラムの主要コンテンツには、コンパイルやビルドの手順は必要ありません。

### サンプルプロジェクトのデプロイ

個々のサンプルプロジェクトには、デプロイ手順が記載されている場合があります：
- 参照 `03-GettingStarted/09-deployment/` MCPサーバーのデプロイ方法について
- Azure Container Appsへのデプロイ例は、以下を参照してください `11-MCPServerHandsOnLabs/`

## コントリビューションガイドライン

### プルリクエストの手順

1. <strong>フォークとクローン</strong>: リポジトリをフォークし、フォークしたリポジトリをローカルにクローンする
2. <strong>ブランチを作成</strong>: 内容がわかるブランチ名を使う (例： `fix/typo-module-3`, `add/python-example`)
3. <strong>変更を加える</strong>: 英語のMarkdownファイルのみを編集する (翻訳ファイルは編集しない)
4. <strong>ローカルでテスト</strong>: Markdownが正しく表示されることを確認する
5. <strong>プルリクエストを送信</strong>: 明確なタイトルと説明を付ける
6. **CLA**: 求められた場合は、Microsoft Contributor License Agreementに署名する

### プルリクエストのタイトル形式

明確で内容がわかるタイトルを付けてください：
- `[Module XX] Brief description` モジュール固有の変更の場合
- `[Samples] Description` サンプルコードの変更の場合
- `[Docs] Description` 一般的なドキュメントの更新の場合

### コントリビューションできる内容

- ドキュメントやコードサンプルのバグ修正
- 追加言語による新しいコード例
- 既存のコンテンツの明確化と改善
- 新しいケーススタディや実践例
- 内容が不明確または誤っている場合の問題報告

### してはいけないこと

- 以下のファイルを直接編集しない `translations/` ディレクトリ
- 以下を編集しない `translated_images/` ディレクトリ
- 相談せずに大きなバイナリファイルを追加しない
- 調整せずに翻訳ワークフローのファイルを変更しない

## 補足事項

### リポジトリのメンテナンス

- <strong>変更履歴</strong>: 重要な変更はすべて、以下に記録されています `changelog.md`
- <strong>学習ガイド</strong>: カリキュラムのナビゲーション概要には以下を使用してください `study_guide.md` カリキュラムのナビゲーション概要
- **Issueテンプレート**: バグ報告や機能リクエストには、GitHubのIssueテンプレートを使用してください
- <strong>行動規範</strong>: すべてのコントリビューターは、Microsoft Open Source Code of Conductに従う必要があります

### 学習パス

最適な学習のため、モジュールを順番に進めてください (00-12) 最適な学習のため：
1. **00-02**: 基礎 (導入、主要な概念、セキュリティ)
2. **03**: 実践的な実装を通じた入門
3. **04-05**: 実践的な実装と応用トピック
4. **06-10**: コミュニティ、ベストプラクティス、実際の活用例
5. **11**: データベース統合の総合的なラボ (全13回の連続したラボ)
6. **12**: MCP開発のためのツール

### サポートリソース

- <strong>ドキュメント</strong>: https://modelcontextprotocol.io/
- <strong>仕様</strong>: https://modelcontextprotocol.io/specification/2026-07-28/
- <strong>コミュニティとディスカッション</strong>: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- <strong>関連コース</strong>: その他のMicrosoftの学習パスについてはREADME.mdを参照してください

### よくあるトラブルシューティング

**Q：プルリクエストの翻訳チェックに失敗します**
A：翻訳版ではなく、ルートモジュールディレクトリにある英語のMarkdownファイルのみを編集したことを確認してください。

**Q：新しい言語を追加するにはどうすればよいですか?**
A：言語サポートはco-op-translatorワークフローを通じて管理されています。新しい言語の追加について相談するには、Issueを作成してください。

**Q：コードサンプルが動作しません**
A：該当するサンプルのREADMEにあるセットアップ手順に従ったことを確認してください。依存関係が正しいバージョンでインストールされているか確認してください。

**Q：画像が表示されません**
A：画像パスが相対パスで、スラッシュが使われていることを確認してください。画像は以下のディレクトリに配置してください `images/` ディレクトリ、または `translated_images/` ローカライズ版の場合

### パフォーマンスに関する考慮事項

- 翻訳ワークフローの完了には数分かかる場合があります
- 大きな画像はコミット前に最適化してください
- 個々のMarkdownファイルは、内容を絞り、適切なサイズに保ってください
- 移植性を高めるため、相対リンクを使用してください

### プロジェクトガバナンス

このプロジェクトは、Microsoftのオープンソースの慣行に従っています：
- コードとドキュメントにはMITライセンスを適用
- Microsoft Open Source Code of Conduct
- コントリビューションにはCLAが必要
- セキュリティ上の問題：SECURITY.mdのガイドラインに従ってください
- サポート：ヘルプ情報についてはSUPPORT.mdを参照してください

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->