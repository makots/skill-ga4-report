# GA4 Report - Claude Code Skill

Google Analytics 4 のデータを取得してレポートを生成する Claude Code スキルです。

## 必要なもの

- [uv](https://docs.astral.sh/uv/getting-started/installation/) (Python パッケージマネージャ)
- GCP サービスアカウントの JSON キーファイル
- GA4 プロパティへの閲覧者アクセス

## セットアップ

### 1. uv のインストール

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Homebrew
brew install uv
```

### 2. GCP & GA4 の設定

`references/setup-guide.md` に従って以下を実施:

1. GCP で Google Analytics Data API を有効化
2. サービスアカウントを作成し JSON キーをダウンロード
3. GA4 プロパティにサービスアカウントを閲覧者として追加

### 3. 環境変数の設定

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account-key.json"
export GA4_PROPERTY_ID="123456789"
```

### 4. 動作確認

```bash
cd /path/to/skill-ga4-report
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID
```

## Claude Code スキルとして登録

### ユーザースキルとして登録（全プロジェクトで使用可能）

```bash
ln -s /path/to/skill-ga4-report ~/.claude/skills/ga4-report
```

### プロジェクトスキルとして登録（特定プロジェクトのみ）

```bash
ln -s /path/to/skill-ga4-report /your/project/.claude/skills/ga4-report
```

## 直接コマンドラインで使う

```bash
cd /path/to/skill-ga4-report

# 直近30日のトラフィック（日別）
uv run scripts/ga4_report.py --property-id 123456789

# ページ別PV（上位20件、JSON出力）
uv run scripts/ga4_report.py --property-id 123456789 \
  --metrics screenPageViews --dimensions pagePath \
  --order-by screenPageViews --limit 20 --format json

# 特定期間 + フィルタ
uv run scripts/ga4_report.py --property-id 123456789 \
  --start-date 2026-01-01 --end-date 2026-01-31 \
  --filter "country==Japan"
```

## ファイル構成

```
├── SKILL.md                    # スキル定義
├── pyproject.toml              # Python 依存定義
├── scripts/
│   └── ga4_report.py           # メインスクリプト
├── references/
│   ├── ga4-api-guide.md        # メトリクス・ディメンション一覧
│   └── setup-guide.md          # セットアップ手順
└── examples/
    └── example-usage.md        # 利用例
```
