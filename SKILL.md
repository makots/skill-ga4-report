---
name: ga4-report
description: >
  GA4（Google Analytics 4）のデータを取得してレポートを生成する。
  「GA4レポート」「アナリティクスデータ」「PV数」「セッション数」「アクセス解析」
  「ページビュー」「トラフィック」「流入元」「ユーザー数」などのキーワードで起動。
---

# GA4 Report スキル

GA4 のデータを API 経由で取得し、レポートとして表示するスキルです。

## 前提条件

このスキルを使用するには、以下のセットアップが完了している必要があります:

1. **uv** がインストールされていること
2. **GCP サービスアカウント** の JSON キーファイルが用意されていること
3. **GA4 プロパティ** にサービスアカウントが閲覧者として追加されていること
4. 環境変数 `GOOGLE_APPLICATION_CREDENTIALS` にキーファイルのパスが設定されていること
5. 環境変数 `GA4_PROPERTY_ID` にプロパティ ID が設定されていること（推奨）

セットアップ手順の詳細は `references/setup-guide.md` を参照してください。

## スクリプトの実行方法

**重要**: スクリプトの実行には必ず `uv run` を使用してください。このスキルのルートディレクトリに `cd` してから実行します。

```bash
cd <このスキルのディレクトリパス> && uv run scripts/ga4_report.py --property-id <PROPERTY_ID> [オプション]
```

### 基本オプション

| オプション | 説明 | デフォルト |
|---|---|---|
| `--property-id` | GA4 プロパティ ID（必須） | - |
| `--credentials` | サービスアカウント JSON パス | 環境変数から取得 |
| `--start-date` | 開始日 | `30daysAgo` |
| `--end-date` | 終了日 | `today` |
| `--metrics` | カンマ区切りのメトリクス | `sessions,totalUsers,screenPageViews` |
| `--dimensions` | カンマ区切りのディメンション | `date` |
| `--format` | 出力形式（markdown/csv/json） | `markdown` |
| `--limit` | 行数制限 | `100` |
| `--order-by` | ソート対象のメトリクスまたはディメンション | なし |
| `--desc` / `--asc` | ソート順 | 降順 |
| `--filter` | ディメンションフィルタ（例: `country==Japan`） | なし |

### 期間指定

- 相対指定: `today`, `yesterday`, `7daysAgo`, `30daysAgo`, `90daysAgo`
- 絶対指定: `YYYY-MM-DD` 形式（例: `2026-01-01`）

## ユーザーのリクエストに応じた実行例

### 「直近のアクセス状況を見せて」
```bash
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID
```

### 「人気ページトップ20」
```bash
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID \
  --metrics screenPageViews,sessions \
  --dimensions pagePath \
  --order-by screenPageViews --limit 20
```

### 「流入元の分析」
```bash
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID \
  --metrics sessions,totalUsers \
  --dimensions sessionSource,sessionMedium \
  --order-by sessions
```

### 「デバイス別のセッション数」
```bash
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID \
  --metrics sessions,totalUsers,bounceRate \
  --dimensions deviceCategory
```

### 「先月のデータをCSVで」
```bash
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID \
  --start-date 2026-02-01 --end-date 2026-02-28 \
  --format csv
```

## レスポンスの方針

- レポート結果を取得したら、データの要約・傾向・注目ポイントを簡潔に説明する
- ユーザーが追加の分析を求めた場合は、適切なメトリクス・ディメンションの組み合わせで再実行する
- 環境変数 `GA4_PROPERTY_ID` が未設定の場合はユーザーにプロパティ ID を確認する
- エラーが発生した場合は `references/setup-guide.md` のトラブルシューティングを参照して案内する

## リファレンス

- メトリクス・ディメンション一覧: `references/ga4-api-guide.md`
- セットアップ手順: `references/setup-guide.md`
- 利用例: `examples/example-usage.md`
