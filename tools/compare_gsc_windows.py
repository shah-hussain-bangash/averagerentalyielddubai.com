#!/usr/bin/env python3
"""Compare daily Search Console chart exports for the SEO-002 V13 release."""
import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path


BASELINE = (date(2026, 11, 15), date(2026, 12, 14))
FOLLOW_UP = (date(2026, 12, 17), date(2027, 1, 15))


def summarize(path, window):
    expected = {window[0] + timedelta(days=offset)
                for offset in range((window[1] - window[0]).days + 1)}
    seen = set()
    clicks = impressions = 0
    position_sum = Decimal(0)
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        required = {"Date", "Clicks", "Impressions", "Position"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError(f"{path.name}: use the English daily Chart.csv export")
        for row in rows:
            day = date.fromisoformat(row["Date"])
            if day not in expected or day in seen:
                raise ValueError(f"{path.name}: unexpected or duplicate date {day}")
            seen.add(day)
            day_clicks, day_impressions = int(row["Clicks"]), int(row["Impressions"])
            day_position = Decimal(row["Position"])
            if (not day_position.is_finite() or day_position < 0 or
                    not 0 <= day_clicks <= day_impressions or
                    (day_impressions > 0 and day_position == 0)):
                raise ValueError(f"{path.name}: invalid daily metrics for {day}")
            clicks += day_clicks
            impressions += day_impressions
            position_sum += day_position * day_impressions
    missing = expected - seen
    if missing:
        raise ValueError(f"{path.name}: missing {len(missing)} daily rows, starting {min(missing)}")
    return {
        "start": str(window[0]), "end": str(window[1]), "days": len(seen),
        "clicks": clicks, "impressions": impressions,
        "ctr_percent": percent(clicks, impressions),
        "average_position_estimate": rounded(position_sum / impressions) if impressions else None,
    }


def rounded(value):
    return float(round(value, 4))


def percent(numerator, denominator):
    return rounded(Decimal(numerator) * 100 / denominator) if denominator else None


def delta(before, after):
    return rounded(Decimal(str(after)) - Decimal(str(before))) if None not in (before, after) else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("follow_up", type=Path)
    parser.add_argument("--filters", required=True,
                        help="Property, search type, country and device verified to match in both exports")
    args = parser.parse_args()
    try:
        before = summarize(args.baseline, BASELINE)
        after = summarize(args.follow_up, FOLLOW_UP)
    except (OSError, ValueError, InvalidOperation, TypeError) as error:
        parser.error(str(error))
    result = {
        "reported_matching_filters": args.filters,
        "baseline": before, "follow_up": after,
        "change": {
            "clicks": after["clicks"] - before["clicks"],
            "impressions": after["impressions"] - before["impressions"],
            "ctr_percentage_points": delta(before["ctr_percent"], after["ctr_percent"]),
            "average_position_estimate": delta(before["average_position_estimate"],
                                               after["average_position_estimate"]),
        },
        "position_method": "Impression-weighted estimate from exported daily positions. "
                           "Use Search Console's chart headline as the primary position metric.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
