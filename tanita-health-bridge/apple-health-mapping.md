# TANITA FIT → Apple Health マッピング

ショートカットの「ヘルスケアにサンプルを記録」アクションで使う対応表。

## ヘルスケアに直接書き込む項目（標準サポート）

| TANITA FIT 項目 | JSONキー | Health項目（日本語UI） | HealthKit Identifier | 単位 |
|---|---|---|---|---|
| 体重 | `whole_body.weight_kg` | 体重 | `bodyMass` | kg |
| BMI | `whole_body.bmi` | BMI | `bodyMassIndex` | count |
| 体脂肪率 | `whole_body.body_fat_percent` | 体脂肪率 | `bodyFatPercentage` | %（0–1で渡す版もあり、ショートカット側は%入力でOK） |
| 除脂肪量 | `whole_body.fat_free_mass_kg` | 除脂肪体重 | `leanBodyMass` | kg |
| 基礎代謝量 | `whole_body.basal_metabolism_kcal` | 安静時消費エネルギー | `basalEnergyBurned` | kcal/day |

> 「筋肉量(kg)」はApple Healthに直接の項目がないため、近い概念の「除脂肪体重(`leanBodyMass`)」に **除脂肪量(fat_free_mass_kg)** を入れる。筋肉量(`muscle_mass_kg`)は補足用。

## ヘルスケアに直接書けない項目（記録用）

以下はApple Healthに対応する標準フィールドが無いため、JSON保管のみとする。将来的にダイエット用ダッシュボードや独自グラフで利用。

- 内臓脂肪レベル
- 推定骨量
- 体内年齢
- 筋質点数
- アスリート指数
- 脂肪量(kg)
- 筋肉量(kg)
- 体水分量(kg) / 体水分率(%)
- タンパク質量(kg)
- SMI（骨格筋指数）
- 部位別 筋肉量・脂肪量
- 部位別 フェーズアングル
- 脚部筋肉量点数
- 体型判定

## メモ欄に入れる補助情報

ショートカットでは各サンプルにソース名「TANITA FIT」を含める。これによりヘルスケアの「データソースとアクセス」で識別できる。
