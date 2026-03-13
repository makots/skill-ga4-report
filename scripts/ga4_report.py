#!/usr/bin/env python3
"""GA4 Report Generator - Google Analytics 4 データ取得スクリプト"""

import argparse
import csv
import io
import json
import os
import sys

from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    DateRange,
    Dimension,
    Filter,
    FilterExpression,
    Metric,
    OrderBy,
    RunReportRequest,
)


def create_client(credentials_path: str | None = None) -> BetaAnalyticsDataClient:
    """GA4 API クライアントを作成する。"""
    if credentials_path:
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path
    elif not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        print(
            "エラー: 認証情報が指定されていません。\n"
            "--credentials オプションまたは GOOGLE_APPLICATION_CREDENTIALS 環境変数を設定してください。",
            file=sys.stderr,
        )
        sys.exit(1)
    return BetaAnalyticsDataClient()


def run_report(
    client: BetaAnalyticsDataClient,
    property_id: str,
    start_date: str,
    end_date: str,
    metrics: list[str],
    dimensions: list[str],
    limit: int,
    order_by: str | None = None,
    desc: bool = True,
    dimension_filter: str | None = None,
) -> dict:
    """GA4 レポートを実行し、結果を辞書で返す。"""
    request = RunReportRequest(
        property=f"properties/{property_id}",
        date_ranges=[DateRange(start_date=start_date, end_date=end_date)],
        metrics=[Metric(name=m) for m in metrics],
        dimensions=[Dimension(name=d) for d in dimensions],
        limit=limit,
    )

    # ソート設定
    if order_by:
        if order_by in metrics:
            request.order_bys = [
                OrderBy(
                    metric=OrderBy.MetricOrderBy(metric_name=order_by),
                    desc=desc,
                )
            ]
        elif order_by in dimensions:
            request.order_bys = [
                OrderBy(
                    dimension=OrderBy.DimensionOrderBy(dimension_name=order_by),
                    desc=desc,
                )
            ]

    # ディメンションフィルタ（簡易: dimension==value 形式）
    if dimension_filter:
        parts = dimension_filter.split("==")
        if len(parts) == 2:
            request.dimension_filter = FilterExpression(
                filter=Filter(
                    field_name=parts[0],
                    string_filter=Filter.StringFilter(value=parts[1]),
                )
            )

    response = client.run_report(request)

    headers_dim = [d.name for d in response.dimension_headers]
    headers_met = [m.name for m in response.metric_headers]
    rows = []
    for row in response.rows:
        r = {}
        for i, dv in enumerate(row.dimension_values):
            r[headers_dim[i]] = dv.value
        for i, mv in enumerate(row.metric_values):
            r[headers_met[i]] = mv.value
        rows.append(r)

    return {
        "headers": headers_dim + headers_met,
        "dimensions": headers_dim,
        "metrics": headers_met,
        "rows": rows,
        "row_count": response.row_count,
        "metadata": {
            "property_id": property_id,
            "date_range": f"{start_date} ~ {end_date}",
        },
    }


def format_markdown(data: dict) -> str:
    """結果を Markdown テーブルとして出力する。"""
    lines = []
    lines.append(
        f"## GA4 レポート (Property: {data['metadata']['property_id']})"
    )
    lines.append(f"期間: {data['metadata']['date_range']}  ")
    lines.append(f"総行数: {data['row_count']}\n")

    if not data["rows"]:
        lines.append("データがありません。")
        return "\n".join(lines)

    headers = data["headers"]
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in data["rows"]:
        vals = [row.get(h, "") for h in headers]
        lines.append("| " + " | ".join(vals) + " |")

    return "\n".join(lines)


def format_csv(data: dict) -> str:
    """結果を CSV として出力する。"""
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data["headers"])
    writer.writeheader()
    for row in data["rows"]:
        writer.writerow({h: row.get(h, "") for h in data["headers"]})
    return output.getvalue()


def format_json(data: dict) -> str:
    """結果を JSON として出力する。"""
    return json.dumps(data, ensure_ascii=False, indent=2)


FORMATTERS = {
    "markdown": format_markdown,
    "csv": format_csv,
    "json": format_json,
}


def main():
    parser = argparse.ArgumentParser(
        description="GA4 レポートを取得して表示する",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
使用例:
  # 直近30日のセッション・ユーザー・PV数（日別）
  uv run scripts/ga4_report.py --property-id 123456789

  # 特定期間のページ別PV（上位20件）
  uv run scripts/ga4_report.py --property-id 123456789 \\
    --start-date 2025-01-01 --end-date 2025-01-31 \\
    --metrics screenPageViews --dimensions pagePath \\
    --order-by screenPageViews --limit 20

  # デバイス別セッション数（JSON出力）
  uv run scripts/ga4_report.py --property-id 123456789 \\
    --dimensions deviceCategory --format json
""",
    )
    parser.add_argument(
        "--property-id", required=True, help="GA4 プロパティ ID"
    )
    parser.add_argument(
        "--credentials",
        default=None,
        help="サービスアカウント JSON キーファイルパス（未指定時: GOOGLE_APPLICATION_CREDENTIALS 環境変数）",
    )
    parser.add_argument(
        "--start-date", default="30daysAgo", help="開始日（デフォルト: 30daysAgo）"
    )
    parser.add_argument(
        "--end-date", default="today", help="終了日（デフォルト: today）"
    )
    parser.add_argument(
        "--metrics",
        default="sessions,totalUsers,screenPageViews",
        help="カンマ区切りのメトリクス（デフォルト: sessions,totalUsers,screenPageViews）",
    )
    parser.add_argument(
        "--dimensions",
        default="date",
        help="カンマ区切りのディメンション（デフォルト: date）",
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "csv", "json"],
        default="markdown",
        help="出力形式（デフォルト: markdown）",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=100,
        help="行数制限（デフォルト: 100）",
    )
    parser.add_argument(
        "--order-by",
        default=None,
        help="ソートするメトリクスまたはディメンション名",
    )
    parser.add_argument(
        "--desc",
        action="store_true",
        default=True,
        help="降順ソート（デフォルト: True）",
    )
    parser.add_argument(
        "--asc",
        action="store_true",
        help="昇順ソート",
    )
    parser.add_argument(
        "--filter",
        default=None,
        dest="dimension_filter",
        help="ディメンションフィルタ（例: country==Japan）",
    )

    args = parser.parse_args()

    metrics = [m.strip() for m in args.metrics.split(",")]
    dimensions = [d.strip() for d in args.dimensions.split(",")]
    desc = not args.asc

    client = create_client(args.credentials)
    data = run_report(
        client=client,
        property_id=args.property_id,
        start_date=args.start_date,
        end_date=args.end_date,
        metrics=metrics,
        dimensions=dimensions,
        limit=args.limit,
        order_by=args.order_by,
        desc=desc,
        dimension_filter=args.dimension_filter,
    )

    formatter = FORMATTERS[args.format]
    print(formatter(data))


if __name__ == "__main__":
    main()
