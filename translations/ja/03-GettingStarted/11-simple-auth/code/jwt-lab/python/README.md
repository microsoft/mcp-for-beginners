# 署名付きJWTクレームを学ぶ

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCPサーバーを起動せずに、ローカルの学習用トークンに署名して検証します。

## 学習内容

一般的なJWTクレームを特定し、署名で何が検証されるかを説明します。

## 前提条件

CPythonを使用します **3.13.17** と **PyJWT[crypto]==2.15.1**.
周辺のMCPサンプルでは **mcp==2.3.0**; を使用しますが、この前提条件のラボでは
MCPエンドポイントを提供しません。

## セットアップと実行

このディレクトリから実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
プログラムは一時的なRSA鍵を生成し、5分間有効なRS256 JWTに署名して、
クレームを表示する前に署名、発行者、対象者、有効期限を検証します。
鍵とトークンはディスクに保存されません。

出力は、次の項目を含むPython辞書です。 `iss` (発行者), `aud` (意図された
対象者), `sub` (サブジェクト), `client_id`, `scope`, `iat` (発行時刻)、および
`exp` (有効期限)時刻は実行するたびに変わります。

## 学べること

JSON Web Token (JWTは) クレームを含みます。クレームとは、トークンを発行したのが誰か、また
誰を対象としているかなどの記述です。RS256は、秘密鍵で署名し、公開鍵で検証する署名アルゴリズムです。
JWKSは、署名の検証に
検証者が使用できる公開鍵のセットを公開したものです。

JWTへの署名で証明できるのは完全性であり、OAuthログインや認可サーバーの実装ではありません。
サンプルで生成される鍵は学習専用です。このラボを使って、
保護されたサーバー向けのトークンを発行しないでください。
一方、 [基本的なMCPサーバー](../../basic/python/README.md) は外部発行者の
JWKSを信頼し、リソースに紐づけられたアクセストークンを要求します。

実行してください： [共通のPythonテスト](../../../../tests/python/README.md) をリポジトリのルートディレクトリから
実行すると、このラボと実際のHTTP検証器の失敗ケースを確認できます。
このラボでは、対話型ログインとPKCEは実装されていません。

参考： [PyJWTの使用方法](https://pyjwt.readthedocs.io/en/stable/usage.html).

## トラブルシューティング

Pythonでインポートできない場合は `jwt` または `cryptography`、仮想環境を有効化し、
このディレクトリから `python -m pip install -r requirements.txt` 再実行してください。

## 理解度を確認

JWTへの署名はOAuthログインを実装しますか？いいえ。署名で証明できるのは完全性であり、
ログインと認可には追加の仕組みが必要です。

## まとめ

JWTの署名は、クレームが検知されずに改変されることを防ぎますが、
ログインを実装するものではありません。

## 次のステップ

次に進み、 [基本的なMCPサーバー](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->