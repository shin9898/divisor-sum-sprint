# Divisor Sum Sprint 構築レポート（チケット174）

- slug: u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3
- リポジトリ: shin9898/divisor-sum-sprint（clone: ~/claude-queue/artifacts/divisor-sum-sprint）
- ブランチ: maint/divisor-sum-sprint-build-174
- 状態: **構築完了**（bundle・kit check・submit は未実施。後続の提出チケットの担当）

## 段階の要約

| 段階 | 結果 |
|---|---|
| 0. setup173 完了確認 | OK（`results/173.result.md`: status done・verdict PASS・pushed yes。clone 済み） |
| 1. レポート雛形コミット | OK: `bed028e` |
| 2. 資格情報の存在確認 / gh / python | OK |
| 3. requirements / kit 照合 | OK: open・entry_fee null・締切一致・bundle_sha256 3 者一致 |
| 4. 提出物の実装・検証 | OK: `3d5add8`、kit 例 4/4 一致、素朴実装との全数一致、最悪ケース計測済み |
| 5. bundle / kit check / submit | 実施していない（範囲外。後続の提出チケットの担当） |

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

## 4. 提出物

### 構成

- `main.py`（190 行、標準ライブラリのみ: `os`・`sys`・`math.gcd`・`math.isqrt`）
  1. 2 の因子は末尾ゼロビット数で一度に除く。
  2. 1024 未満の素数は、その総積との `gcd` 1 回で「どれかが割るか」を判定し、割る場合だけ素数表を走査して除く。
  3. 残りは Miller-Rabin（Sinclair の 7 基底 `2, 325, 9375, 28178, 450775, 9780504, 1795265022`。2^64 未満で決定的）で素数判定。残りが 1024^2 未満なら素数確定。
  4. 合成数は、完全平方なら `isqrt` で割り、それ以外は Pollard's rho（Brent 版、差の積を 128 ステップごとに gcd、行き過ぎたら 1 ステップずつ再計算、それでも n なら c を 1 増やす）。初期値と c の列は固定なので出力は決定的（kit の「2 回実行で同一バイト」に対応）。
  5. sigma = Π (p^(e+1) − 1)/(p − 1) を Python の多倍長整数で計算（2^64 超の答えも正確）。同じ X は dict でキャッシュ。
  - 入出力: `/input` があればその中の `.in` を読んで `/output/<id>.out` に書く。無ければ stdin→stdout。
- `LICENSE`: MIT、1 行目 `SPDX-License-Identifier: MIT`
- `README.md`: `readme_template` の 3 バッジ（`{owner}/{repo}` は `shin9898/divisor-sum-sprint` に置換）、説明、実行例

設計上のトレードオフ:
- 試し割りの上限 1024: 上限を上げると gcd 用の積が大きくなり、ヒット時の走査も長くなる。1024 以上の因子は rho が数百ステップで見つけるため、低い上限で足りる。
- SQUFOF などの別アルゴリズムは採らなかった。指示書の指定（Miller-Rabin + Pollard's rho）どおりで、kit が想定する難数の数（1 テスト約 7 個）なら 1.4 秒の上限に十分な余裕がある（下の計測）。
- kit の注意「Brent 版 x^2+1・初期値 2 で因子が見つからない数」は、c を 1 ずつ増やして再試行することで扱う。

### エントリポイントの書き方（thinking_reproduces 対策）

main.py は新規ファイルで、内容を cat・読み返し・コマンド出力に一度も表示せずに、次の 4 ステップで書いた。

1. Write: docstring、import、1024 未満の素数表（篩）と総積・境界定数
2. Edit: Miller-Rabin（`MR_BASES` と `is_prime`）
3. Edit: Brent 版 Pollard's rho（`rho`）と再帰的な分解（`add_factors`。完全平方の分岐を含む）
4. Edit: `sigma`、入力の解析とキャッシュ（`solve`）、`/input`→`/output` と stdin→stdout の切り替え（`main`）

書いた後の確認はファイル表示ではなく実行結果（下記）で行った。

### 検証記録

検証スクリプトはリポジトリ外（`$TMPDIR`）に置いた。

**素朴実装との全数比較**: 2〜200,000 の全整数で、`main.sigma(x)` と √x までの約数列挙による総和を比較 → 不一致 0。

**大きな既知ケース**（期待値は既知の素因数分解から計算）:

| ケース | X | 期待値 | 実出力 | 判定 |
|---|---|---|---|---|
| 6 | 6 | 12 | 12 | OK |
| 28 | 28 | 56 | 56 | OK |
| 素数 | 999999937 | 999999938 | 999999938 | OK |
| 2^61−1（素数） | 2305843009213693951 | 2305843009213693952 | 2305843009213693952 | OK |
| 2^62−57（範囲内最大の素数） | 4611686018427387847 | 4611686018427387848 | 4611686018427387848 | OK |
| 2^61 | 2305843009213693952 | 4611686018427387903 | 4611686018427387903 | OK |
| 半素数 2147483647×2147483629 | 4611685975477714963 | 4611685979772682240 | 4611685979772682240 | OK |
| 半素数 1000000007×1000000009 | 1000000016000000063 | 1000000018000000080 | 1000000018000000080 | OK |
| 平方 2147483647^2 | 4611686014132420609 | 4611686016279904257 | 4611686016279904257 | OK |
| 立方 1048573^3 | 1152911609030508517 | 1152912708536893420 | 1152912708536893420 | OK |
| 累乗 7^22 | 3909821048582988049 | 4561457890013486057 | 4561457890013486057 | OK |
| 滑らか 2^10·3^7·5^4·7^3·11·13·17 | 1167099373440000 | 6342850838016000 | 6342850838016000 | OK |
| 3 素数積 4099·65537·1048573 | 281684627345399 | 281757915529200 | 281757915529200 | OK |
| 10007·64037·65809·109331 | 4610664162426840761 | 4611309160038871680 | 4611309160038871680 | OK |
| Carmichael 561 / 1105 / 1729 | 561 / 1105 / 1729 | 864 / 1512 / 2240 | 864 / 1512 / 2240 | OK |
| 強擬素数 2047 | 2047 | 2160 | 2160 | OK |
| 強擬素数 3215031751 | 3215031751 | 3240747008 | 3240747008 | OK |
| 強擬素数 2152302898747 | 2152302898747 | 2152895594816 | 2152895594816 | OK |
| 強擬素数 3474749660383 | 3474749660383 | 3477643900928 | 3477643900928 | OK |
| 強擬素数 341550071728321 = 10670053·32010157 | 341550071728321 | 341550114408532 | 341550114408532 | OK |
| 強擬素数 3825123056546413051 | 3825123056546413051 | 3825153873523481408 | 3825153873523481408 | OK |

補足: 初回の検証で 2 件が NG と出たが、原因は検証側の期待値だった（460743895515823 を素数と仮定していたが 64037·65809·109331 だった。341550071728321 は検証側の試し割り上限 3,000,000 が因子 10670053 に届いていなかった）。上限なしの独立な試し割りで期待値を作り直し、main.py の出力と一致することを確認した（上表はその値）。

**ランダム検証**: 試し割りで素数と確かめた 31 ビット以下の素数を指数 1〜3 で掛けた 2^62 未満の数 2,817 件 → 不一致 0。

**kit の公開例**（`python3 -P -s main.py` に stdin で渡し、`examples/reference` と行単位で比較）:

| ケース | N | 一致 | wall |
|---|---|---|---|
| ex1-example | 7 | True | 0.089 s |
| ex2-edges | 23 | True | 0.123 s |
| p1-practice | 49 | True | 0.121 s |
| p2-full | 128 | True | 0.179 s |

### 性能計測（ローカル Mac、Python 3.13.2、子プロセスの user+sys CPU、2 回実行の小さい方）

| 入力 | N | CPU | wall | 2 回の出力一致 |
|---|---|---|---|---|
| 起動だけ（N=1, X=2） | 1 | 0.034 s | 0.044 s | True |
| **最悪寄り**: 31 ビット素数 2 個の積 ×128 | 128 | 2.990 s | 3.526 s | True |
| 29 ビット素数 2 個の積 ×128 | 128 | 1.182 s | 1.451 s | True |
| 隠しテスト相当の混合（一様乱数 100・大素数 2・31 ビット半素数 7・25 ビット半素数 11・擬素数等） | 128 | 0.171 s | 0.176 s | True |
| 31 ビット素数の平方 ×128 | 128 | 0.045 s | 0.063 s | True |
| 20 ビット素数の立方 ×128 | 128 | 0.102 s | 0.142 s | True |
| 2^12〜2^20 の素数 3〜4 個の積 ×128 | 128 | 0.055 s | 0.067 s | True |

- 31 ビット半素数 1 個あたり約 23 ms（kit の「Brent 版で約 40 ms」より速い）。
- 31 ビット半素数を 128 個並べると 1.4 秒の上限を超える。ただし kit は「1 テストにつき 2^28 超の素因数 2 つの積は約 7 個まで、2^24 超は約 11 個まで」と定めており、それに合わせた混合ケースは 0.17 秒で、上限に約 8 倍の余裕がある。
- 改善の余地（今回は未実施）: 2^28 超の半素数の rho を速くする（例: Montgomery 乗算の代わりになる Python 向けの定数削減、SQUFOF との併用）。

## 5. 範囲外の扱い

- bundle 作成・kit check・署名つき submit は**行っていない**（後続の提出チケットの担当。submit は make.fun APIキーの本人更新が前提）。
- git push はしていない（watcher の担当）。sandbox 設定・settings.json は変更していない。

## 構築コミット

- ブランチ: `maint/divisor-sum-sprint-build-174`
- 構築コミット（提出物を含むコミット）: `3d5add8fd54a179e859cd100e43cd1b3eb5437d1`
- 本レポートの最終化コミットはその子になる（自分の SHA はレポートに書けない）。提出物（main.py・LICENSE・README.md）は最終化コミットでも変わらないため、後続チケットはブランチ先端を `git ls-remote origin maint/divisor-sum-sprint-build-174` で確かめ、その SHA で bundle と kit check を行う。

### コミットの差分（`a12d555..3d5add8` ＋本レポート）

```
 LICENSE                                      |  23 ++++  (MIT、1 行目 SPDX-License-Identifier: MIT)
 README.md                                    |  32 ++++-  (readme_template の 3 バッジ、owner/repo 置換済み)
 docs/audits/divisor-sum-sprint-report-174.md |
 main.py                                      | 190 +++++
```

ファイル一覧: `LICENSE`・`README.md`・`docs/audits/divisor-sum-sprint-report-174.md`・`main.py`（合計 20 KB 未満、1 MiB の上限内）

## 矛盾・気づき（後続チケット向け）

- **指示書と kit の入出力の差**: 指示書は stdin→stdout だが、kit は `/input/<id>.in`→`/output/<id>.out`。kit を正とし、stdin→stdout はフォールバックとして残した。
- **README の referral リンク**: readme_template フッターの `?ref={referral_code}` はコードが分からないため外した（172 と同じ対応。「プレースホルダを残さない」規則への対応）。
- **`.makefun/owner.json`**: 未追加。repo owner `shin9898` が make.fun アカウントに紐づく GitHub login なら不要。提出チケットの `repo_owner` チェック前に確認が要る。
- **GitHub About**: `repo_about` チェック用。173 で設定済みと記録されている（homepage と topic `makefun`）。requirements の `repo_about.gh` は description に summary を含む形を示しているので、提出チケットで再確認するとよい。
- **締切**: 2026-12-20 09:00 JST（`entries_close` 2026-12-20T00:00:00Z）。
