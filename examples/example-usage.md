# GA4 Report スキル 利用例

## Claude Code での使い方

### 基本的な使い方

Claude Code に以下のように話しかけると、このスキルが起動します:

- 「GA4のレポートを見せて」
- 「先月のPV数を教えて」
- 「アナリティクスのデータを確認したい」
- 「サイトのアクセス状況を分析して」

### 具体的な会話例

#### 例1: 直近のトラフィック概要

**ユーザー**: 「GA4で直近30日のトラフィックを確認して」

Claude が実行するコマンド:
```bash
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --start-date 30daysAgo --end-date today \
  --metrics sessions,totalUsers,screenPageViews \
  --dimensions date
```

#### 例2: 人気ページランキング

**ユーザー**: 「今月のページ別PV数トップ20を見せて」

Claude が実行するコマンド:
```bash
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --start-date 2026-03-01 --end-date today \
  --metrics screenPageViews,sessions \
  --dimensions pagePath \
  --order-by screenPageViews --limit 20
```

#### 例3: デバイス別分析

**ユーザー**: 「デバイスごとのセッション数を確認して」

Claude が実行するコマンド:
```bash
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --metrics sessions,totalUsers,bounceRate \
  --dimensions deviceCategory
```

#### 例4: 流入元分析

**ユーザー**: 「どこからアクセスが来ているか教えて」

Claude が実行するコマンド:
```bash
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --metrics sessions,totalUsers \
  --dimensions sessionSource,sessionMedium \
  --order-by sessions --limit 15
```

#### 例5: 特定期間の比較用データ（CSV出力）

**ユーザー**: 「1月と2月のデータをCSVで出して」

Claude が実行するコマンド:
```bash
# 1月
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --start-date 2026-01-01 --end-date 2026-01-31 \
  --metrics sessions,totalUsers,screenPageViews \
  --dimensions date --format csv

# 2月
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --start-date 2026-02-01 --end-date 2026-02-28 \
  --metrics sessions,totalUsers,screenPageViews \
  --dimensions date --format csv
```

#### 例6: 国別フィルタ付き分析

**ユーザー**: 「日本からのアクセスだけで、ページ別のPVを見せて」

Claude が実行するコマンド:
```bash
cd /path/to/skill-ga4-report && uv run scripts/ga4_report.py \
  --property-id $GA4_PROPERTY_ID \
  --metrics screenPageViews,sessions \
  --dimensions pagePath \
  --filter "country==Japan" \
  --order-by screenPageViews --limit 20
```

## コマンドラインでの直接使用

スキル経由でなくても、直接コマンドラインから使用できます:

```bash
cd /path/to/skill-ga4-report

# ヘルプ表示
uv run scripts/ga4_report.py --help

# 基本的なレポート
uv run scripts/ga4_report.py --property-id 123456789

# JSON形式で出力
uv run scripts/ga4_report.py --property-id 123456789 --format json

# CSV形式で出力してファイルに保存
uv run scripts/ga4_report.py --property-id 123456789 --format csv > report.csv
```
