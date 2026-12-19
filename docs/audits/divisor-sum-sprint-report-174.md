# Divisor Sum Sprint 構築レポート（チケット174）

- slug: u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3
- リポジトリ: shin9898/divisor-sum-sprint（clone: ~/claude-queue/artifacts/divisor-sum-sprint）
- ブランチ: maint/divisor-sum-sprint-build-174
- 状態: **作業中**

## 段階の要約

| 段階 | 結果 |
|---|---|
| 0. setup173 完了確認 | OK（`results/173.result.md`: status done・verdict PASS・pushed yes。clone 済み） |
| 1. レポート雛形コミット | OK: `bed028e` |
| 2. 資格情報の存在確認 / gh / python | OK |
| 3. requirements / kit 照合 | OK: open・entry_fee null・締切一致・bundle_sha256 3 者一致 |
| 4. 提出物の実装・検証 | 作業中 |

## 0. 前提確認

- `~/claude-queue/results/173.result.md`: `status: done`、`verdict_line: PASS`、`pushed: yes`。clone 済み（この worktree はその clone `~/claude-queue/artifacts/divisor-sum-sprint` から作成）。

## 1-2. 資格情報・gh・python

- `~/claude-queue/.makefun/credentials`: `ls -la` で存在と mode のみ確認（`-rw-------`）。中身は開いていない。
- `/usr/local/bin/gh auth status`: `✓ Logged in to github.com account shin9898 (keyring)`、Active account: true
- `python3 --version`: `Python 3.13.2`（`/usr/local/bin/python3`。kit 指定の python3.13 と同系）

## 3. requirements と kit

- `GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status`: `open`、`harness`: `program/v1`
  - `deadlines.entries_close`: `2026-12-20T00:00:00.000Z`（= 2026-12-20 09:00 JST、指示書と一致）
  - `entry_fee`: `null`（変更なし）
  - escrow `total_base_units`: `2010000`（USDC 6 桁 = $2.01、指示書と一致）
- `GET https://make.fun/c/<slug>/kit` → HTTP 200、`application/gzip`、9,056,277 bytes、tarball sha256 `ba5dbb2a21085229e44a4119153f37cf571b6e3be2d36fa31faa725137af9250`
- 展開先: `~/claude-queue/artifacts/divisor-sum-sprint-174/kit/`（取得物はリポジトリ外に置いた）

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json`） | `128d4b337b51ca37a72d1f1bf0b04086100f8c8ae650ab334c8d1765eae0de94` |
| サイト側（`/api/competitions/<slug>/kit`、HTTP 200） | `128d4b337b51ca37a72d1f1bf0b04086100f8c8ae650ab334c8d1765eae0de94` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `128d4b337b51ca37a72d1f1bf0b04086100f8c8ae650ab334c8d1765eae0de94` |

**一致**。

### Deliverables（requirements より）

- form/file（submit 時）: `repo_url`・`commit_sha`・`bundle`（必須）、`transcripts`（任意）ほか
- repo_file: `LICENSE`（必須、OSI）、`main.py`（必須、リポジトリ直下。`python3 -P -s main.py` で実行）、`.makefun/owner.json`（任意。GitHub owner がアカウントの GitHub login と違う場合だけ必要）
- kit にスターターは無い（kit の中身は RULES.txt・cli・harness・examples・program/scorer・competition.yaml・kit.json）。
- README: `how_to_submit.readme_template` の 3 バッジ（`repo_readme` チェック）。

### 入出力形式（指示書と kit の差）

指示書の公開ブリーフは stdin→stdout だが、kit の competition.yaml の rules は次のとおり:

> Your program reads its numbers from the file /input/<id>.in and writes its answers to the file /output/<id>.out, in place of the standard input and output the brief names.

kit を正とし、`/input` にある唯一の `.in` を読み `/output/<id>.out` に書く。`/input` が無いときだけ stdin→stdout で動く（ローカル検証用）。他に kit が定める条件: 1 ケース 1.4 秒（wall、起動込み）、1 CPU・1024 MB、2 回実行して同一バイト（決定的であること）、リポジトリ 1 MiB 以内、標準ライブラリのみ。
