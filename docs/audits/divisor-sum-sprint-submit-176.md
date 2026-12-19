# divisor-sum-sprint 署名つき提出（チケット176）

## 結論

**キー更新待ち（待機報告）。submit 0 回。** make.fun API キーが失効しているため、キー有効性ゲートで停止した。submission id は無い。再試行・register・login はしていない。

- slug: `u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3`
- 締切: 2026-12-20 09:00 JST（判定時点 2026-12-19 12:12 JST では締切前）
- submit 回数: **0**（この版への提出はまだ無い）

## 段階記録

| # | 段階 | 結果 |
|---|---|---|
| 1 | レポート初期作成・コミット | 済（`a426160`） |
| 2 | 資格情報ファイルの存在確認 | `~/claude-queue/.makefun/credentials` は存在（458 bytes, 更新日時 2026-11-29 21:31）。中身は開いていない |
| 3 | キー有効性ゲート | **失効** → ここで停止 |
| 4 | 提出対象の確認 | 参考として origin 先端 SHA のみ読み取り確認（下記） |
| 5〜8 | requirements 確認・kit 再取得・bundle・kit check・submit | **未実施**（ゲートで停止したため） |

## キー有効性ゲート

- 判定方法: kit CLI の読み取り専用コマンド `status --competition <slug>`（署名・書き込みなし）。174 で取得済みの kit (`~/claude-queue/artifacts/divisor-sum-sprint-174/kit/.../cli/makefun.mjs`) を使い、`HOME=/Users/apple/claude-queue` で `~/claude-queue/.makefun/credentials` を読ませた。キーの値は読んでいない・出力していない。
- 実行時刻: 2026-12-19 12:12:57 JST
- 結果: **失効**（rc=2）
- エラー原文（ウォレットアドレス部分のみ省略）:

```
makefun status: the API key stored for https://make.fun (wallet <省略>) expired at 2026-12-17T06:03:46.818Z: run register --keypair <file> again, or login if it came from a person's account
(makefun status --help for usage)
```

失効期限 2026-12-17T06:03:46.818Z はチケット169の確認と同じ。資格情報ファイルも 2026-11-29 から更新されていない。

## 提出対象（参考記録）

- ブランチ: `maint/divisor-sum-sprint-build-174`
- origin 先端 SHA: `70591ea97f6e2fbf3283fdba0f735fb0510e2a11`（`git ls-remote https://github.com/shin9898/divisor-sum-sprint` で確認、2026-12-19 12:13 JST）
- 174 の記録にある構築コミット `3d5add8…` とは異なる。先端はレポート最終化コミットなどの子コミットと思われる。再開時はこの先端で bundle と kit check をやり直すこと
- `gh auth status`: `shin9898` でログイン中（active）

## 174 からの DEBT（未確定のまま引き継ぎ）

kit check を実行していないため、次の 3 点はどれも未確定のまま。

1. 入出力仕様（kit の `/input/<id>.in → /output/<id>.out` と指示書の stdin→stdout の食い違い）
2. `.makefun/owner.json` の要否（repo_owner 項目）
3. 性能項目（31ビット素数の積を128件並べた最悪ケースが 3.5 秒）

## 再開条件

本人がキーを更新した後（credentials の更新日時が変わった後）、同じ手順で再投入する。2026-12-20 09:00 JST の締切を過ぎたら提出しない。
