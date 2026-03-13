# GA4 Report セットアップガイド

## 前提条件

- Google Analytics 4 プロパティへの管理者アクセス
- Google Cloud Platform (GCP) アカウント
- `uv` コマンドがインストール済み（[インストール方法](https://docs.astral.sh/uv/getting-started/installation/)）

## 手順

### 1. GCP プロジェクトの準備

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. 新しいプロジェクトを作成（または既存のプロジェクトを選択）
3. **APIs & Services** → **Enable APIs and Services** をクリック
4. 「Google Analytics Data API」を検索して **有効化** する

### 2. サービスアカウントの作成

1. **APIs & Services** → **Credentials** に移動
2. **Create Credentials** → **Service account** を選択
3. サービスアカウント名を入力（例: `ga4-report`）
4. 作成後、サービスアカウントの詳細ページを開く
5. **Keys** タブ → **Add Key** → **Create new key** → **JSON** を選択
6. JSON キーファイルがダウンロードされる → 安全な場所に保存

### 3. GA4 プロパティへのアクセス権付与

1. [Google Analytics](https://analytics.google.com/) にアクセス
2. 対象プロパティの **管理** → **プロパティのアクセス管理** を開く
3. **+** → **ユーザーを追加** をクリック
4. サービスアカウントのメールアドレスを入力（`xxx@project-id.iam.gserviceaccount.com`）
5. 権限: **閲覧者** を選択して追加

### 4. GA4 プロパティ ID の確認

1. Google Analytics → 対象プロパティの **管理** → **プロパティの設定**
2. 「プロパティ ID」に表示されている数値（例: `123456789`）をメモする

### 5. 環境変数の設定（推奨）

```bash
# ~/.zshrc や ~/.bashrc に追加
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account-key.json"
export GA4_PROPERTY_ID="123456789"
```

設定後、シェルを再起動するか `source ~/.zshrc` を実行する。

### 6. 動作確認

```bash
cd /path/to/skill-ga4-report
uv run scripts/ga4_report.py --property-id $GA4_PROPERTY_ID
```

直近30日の日別セッション数・ユーザー数・PV数が表示されれば成功。

## トラブルシューティング

### `PERMISSION_DENIED` エラー
- サービスアカウントが GA4 プロパティに追加されているか確認
- GA4 Data API が GCP プロジェクトで有効化されているか確認
- 追加後、反映に数分かかる場合がある

### `NOT_FOUND` エラー
- プロパティ ID が正しいか確認（UA のトラッキング ID ではなく GA4 のプロパティ ID）
- `properties/` プレフィックスは不要（数値のみ指定）

### 認証エラー
- JSON キーファイルのパスが正しいか確認
- `GOOGLE_APPLICATION_CREDENTIALS` 環境変数が設定されているか確認
- JSON ファイルが破損していないか確認
