# GA4 API リファレンスガイド

## よく使うメトリクス

### トラフィック系
| メトリクス名 | 説明 |
|---|---|
| `sessions` | セッション数 |
| `totalUsers` | 総ユーザー数 |
| `newUsers` | 新規ユーザー数 |
| `activeUsers` | アクティブユーザー数 |
| `screenPageViews` | ページビュー数 |
| `screenPageViewsPerSession` | セッションあたりのPV数 |

### エンゲージメント系
| メトリクス名 | 説明 |
|---|---|
| `engagedSessions` | エンゲージメントセッション数 |
| `engagementRate` | エンゲージメント率 |
| `averageSessionDuration` | 平均セッション時間（秒） |
| `bounceRate` | 直帰率 |
| `sessionsPerUser` | ユーザーあたりのセッション数 |
| `userEngagementDuration` | ユーザーエンゲージメント時間（秒） |

### コンバージョン系
| メトリクス名 | 説明 |
|---|---|
| `conversions` | コンバージョン数 |
| `eventCount` | イベント数 |
| `eventCountPerUser` | ユーザーあたりのイベント数 |
| `totalRevenue` | 総収益 |
| `purchaseRevenue` | 購入収益 |
| `transactions` | トランザクション数 |

## よく使うディメンション

### 時間系
| ディメンション名 | 説明 | 例 |
|---|---|---|
| `date` | 日付 | 20250101 |
| `dateHour` | 日付+時間 | 2025010112 |
| `dayOfWeek` | 曜日（0=日曜） | 0-6 |
| `month` | 月 | 01-12 |
| `year` | 年 | 2025 |

### ページ系
| ディメンション名 | 説明 | 例 |
|---|---|---|
| `pagePath` | ページパス | /about |
| `pageTitle` | ページタイトル | About Us |
| `landingPage` | ランディングページ | /home |
| `pagePathPlusQueryString` | パス+クエリ | /search?q=test |
| `hostName` | ホスト名 | example.com |

### ユーザー属性系
| ディメンション名 | 説明 | 例 |
|---|---|---|
| `country` | 国 | Japan |
| `city` | 都市 | Tokyo |
| `language` | 言語 | ja |
| `deviceCategory` | デバイスカテゴリ | desktop, mobile, tablet |
| `operatingSystem` | OS | Android, iOS, Windows |
| `browser` | ブラウザ | Chrome, Safari |

### 流入系
| ディメンション名 | 説明 | 例 |
|---|---|---|
| `sessionSource` | セッションソース | google, direct |
| `sessionMedium` | セッションメディア | organic, cpc, referral |
| `sessionCampaignName` | キャンペーン名 | spring_sale |
| `sessionDefaultChannelGroup` | デフォルトチャネル | Organic Search, Direct |
| `firstUserSource` | 初回ソース | google |

## 期間指定パターン

| 指定方法 | 説明 |
|---|---|
| `today` | 今日 |
| `yesterday` | 昨日 |
| `7daysAgo` | 7日前 |
| `30daysAgo` | 30日前 |
| `90daysAgo` | 90日前 |
| `365daysAgo` | 365日前 |
| `2025-01-01` | 特定の日付（YYYY-MM-DD形式） |

## フィルタの使い方

スクリプトの `--filter` オプションで簡易フィルタが使用可能:

```bash
# 日本からのアクセスのみ
--filter "country==Japan"

# モバイルのみ
--filter "deviceCategory==mobile"

# 特定ページのみ
--filter "pagePath==/about"
```

## よく使うレポートパターン

### 日別トラフィック推移
```bash
--metrics sessions,totalUsers,screenPageViews --dimensions date
```

### ページ別 PV ランキング
```bash
--metrics screenPageViews,sessions --dimensions pagePath --order-by screenPageViews --limit 20
```

### デバイス別セッション
```bash
--metrics sessions,totalUsers --dimensions deviceCategory
```

### 流入元別セッション
```bash
--metrics sessions,totalUsers --dimensions sessionSource,sessionMedium --order-by sessions
```

### 国別アクセス
```bash
--metrics sessions,totalUsers --dimensions country --order-by sessions --limit 10
```

### 曜日別パターン
```bash
--metrics sessions,screenPageViews --dimensions dayOfWeek
```

### ランディングページ分析
```bash
--metrics sessions,bounceRate,averageSessionDuration --dimensions landingPage --order-by sessions --limit 20
```
