# iOSショートカット「タニタ取り込み」設計

JSONをペースト → Apple Healthに測定値を一括書き込むショートカット。

## 全体フロー

```
[1] 測定（ジムのTANITA体組成計）
[2] iPhoneのTANITA FITアプリを開いて全タブをスクショ（全身/部位別/体型）
[3] スクショをClaudeチャットに貼り付け
[4] Claudeが schema.json に従ってJSONを返す
[5] 返ってきたJSONテキストを長押しコピー
[6] iPhoneでショートカット「タニタ取り込み」を起動
[7] 自動的にクリップボードからJSONを取得 → ヘルスケアに一括書き込み
```

## ショートカットの構成

新規ショートカットを作成し、以下のアクションを上から順に追加する。

### A. 入力取得とパース

1. **クリップボードを取得**（Get Clipboard）
2. **辞書から値を取得**（Get Dictionary from Input）
   - 入力: 上のクリップボード
   - これでJSONがDictionary化される
3. **辞書から値を取得**（Get Dictionary Value）
   - キー: `date`
   - 結果を「変数を設定」で `date` に保存
4. **日付を取得**（Get Date）
   - 入力: 変数 `date`（ISO 8601をDate型に変換）
   - 結果を `measuredAt` に保存

### B. whole_body セクションの抽出

5. **辞書から値を取得**: キー `whole_body` → 変数 `wb`
6. 以下を `wb` から順に抽出して変数化（「辞書から値を取得」を繰り返す）：
   - `weight_kg` → `weight`
   - `bmi` → `bmi`
   - `body_fat_percent` → `bf`
   - `fat_free_mass_kg` → `lbm`
   - `basal_metabolism_kcal` → `bmr`

### C. ヘルスケアに書き込む（5回）

各値について「ヘルスケアにサンプルを記録」（Log Health Sample）アクションを追加：

| # | 種類 | 値 | 単位 | 開始日 | 終了日 |
|---|---|---|---|---|---|
| 1 | 体重 | `weight` | kg | `measuredAt` | `measuredAt` |
| 2 | BMI | `bmi` | count | `measuredAt` | `measuredAt` |
| 3 | 体脂肪率 | `bf` | % | `measuredAt` | `measuredAt` |
| 4 | 除脂肪体重 | `lbm` | kg | `measuredAt` | `measuredAt` |
| 5 | 安静時消費エネルギー | `bmr` | kcal | `measuredAt` 当日0:00 | `measuredAt` 当日23:59 |

> #5 の基礎代謝は「1日あたり」の値なので、開始/終了をその日の0:00–23:59にすると整合性が良い。「日付を調整」アクションで時間部分を変更する。

### D. 完了通知

7. **通知を表示**（Show Notification）
   - タイトル: `タニタ取込完了`
   - 本文: `\(weight)kg / \(bf)% / 内臓脂肪 \(visceral)`（任意）

## 初回セットアップ時のヘルスケア許可

ショートカットを最初に実行すると、各サンプル種類について書き込み許可を求められる。すべて許可を選択。
- 体重 / BMI / 体脂肪率 / 除脂肪体重 / 安静時消費エネルギー

## 起動方法（任意）

- ホーム画面に追加（ショートカット詳細 → 共有 → ホーム画面に追加）
- Siri:「タニタ取込」
- 自動化: スクショを撮ったとき自動でメニュー表示も可能（必要なら追加）

## 動作確認

1. 本リポジトリの `measurements/2026-04-27.json` の内容をコピー
2. ショートカット「タニタ取り込み」を起動
3. iPhoneの「ヘルスケア」を開いて以下が記録されているか確認
   - 体重 82.6 kg（2026-04-27 19:34）
   - BMI 26.1
   - 体脂肪率 24.3 %
   - 除脂肪体重 62.5 kg
   - 安静時消費エネルギー 1766 kcal（2026-04-27の1日分）

## 補足：Apple Healthに入らない項目をどうするか

`schema.json` のうち、内臓脂肪レベル・体内年齢・部位別データなどはApple Healthに直接対応するフィールドがない。
これらは `measurements/YYYY-MM-DD.json` としてリポジトリに蓄積し、別途グラフ化やダイエット指標の計算に使う方針。

将来的な拡張案（必要に応じて）：
- Pythonスクリプトでmeasurements/配下の全JSONを集計してCSV出力 → Numbers/Excelで可視化
- 簡易Webダッシュボード（Recharts等）で時系列表示
- iOSの「補助項目」やワークアウトのメタデータに格納する案も検討可
