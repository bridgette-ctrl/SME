#!/usr/bin/env python3
"""
Query Amplitude for the number of paying members who visited the site
over the last 7 days.

Usage:
    export AMPLITUDE_API_KEY="your-api-key"
    export AMPLITUDE_SECRET_KEY="your-secret-key"
    python3 amplitude_paying_members.py

Alternatively, pass credentials as arguments:
    python3 amplitude_paying_members.py --api-key YOUR_KEY --secret-key YOUR_SECRET

Requirements:
    pip install requests
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta

import requests


def get_paying_members_count(api_key: str, secret_key: str, days: int = 7) -> dict:
    """
    Query Amplitude for unique paying members who triggered any event
    in the last `days` days.

    Uses the Amplitude Dashboard REST API (Event Segmentation endpoint)
    to count unique users where the user property 'paying' (or similar)
    indicates a paying member.

    Adjust the `user_property_name` and `user_property_value` below to
    match your Amplitude taxonomy.
    """
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)

    # ── Configure these to match your Amplitude taxonomy ──────────────
    # Common property names for paying status:
    #   "is_paying", "plan_type", "subscription_status", "membership_type"
    user_property_name = "is_paying"
    user_property_value = "true"
    # ──────────────────────────────────────────────────────────────────

    url = "https://amplitude.com/api/2/events/segmentation"

    params = {
        "e": json.dumps({"event_type": "_active"}),
        "s": json.dumps([
            {
                "prop": "gp:" + user_property_name,
                "op": "is",
                "values": [user_property_value],
            }
        ]),
        "m": "uniques",
        "start": start_date.strftime("%Y%m%d"),
        "end": end_date.strftime("%Y%m%d"),
    }

    response = requests.get(url, params=params, auth=(api_key, secret_key), timeout=30)
    response.raise_for_status()
    return response.json()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Query Amplitude for paying members who visited in the last 7 days."
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("AMPLITUDE_API_KEY"),
        help="Amplitude API key (or set AMPLITUDE_API_KEY env var)",
    )
    parser.add_argument(
        "--secret-key",
        default=os.environ.get("AMPLITUDE_SECRET_KEY"),
        help="Amplitude Secret key (or set AMPLITUDE_SECRET_KEY env var)",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=7,
        help="Number of days to look back (default: 7)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not args.api_key or not args.secret_key:
        print(
            "Error: Amplitude API key and secret key are required.\n"
            "Set AMPLITUDE_API_KEY and AMPLITUDE_SECRET_KEY environment variables,\n"
            "or pass --api-key and --secret-key arguments.",
            file=sys.stderr,
        )
        sys.exit(1)

    print(f"Querying Amplitude for paying members over the last {args.days} days...")

    try:
        result = get_paying_members_count(args.api_key, args.secret_key, args.days)
    except requests.HTTPError as e:
        print(f"Amplitude API error: {e}", file=sys.stderr)
        print(f"Response: {e.response.text}", file=sys.stderr)
        sys.exit(1)
    except requests.RequestException as e:
        print(f"Request failed: {e}", file=sys.stderr)
        sys.exit(1)

    # Extract totals from the segmentation response
    data = result.get("data", {})
    series = data.get("series", [[]])
    xvalues = data.get("xValues", [])

    if not series or not series[0]:
        print("No data returned from Amplitude.")
        sys.exit(0)

    daily_counts = series[0]
    total_unique = sum(daily_counts)

    print(f"\n{'Date':<14} {'Unique Paying Members':>22}")
    print("-" * 38)
    for date_str, count in zip(xvalues, daily_counts):
        print(f"{date_str:<14} {int(count):>22,}")
    print("-" * 38)
    print(f"{'Total':<14} {int(total_unique):>22,}")
    print(
        f"\nNote: Total is sum of daily uniques. For de-duplicated uniques across\n"
        f"the full period, check the Amplitude dashboard directly or use the\n"
        f"User Composition API."
    )


if __name__ == "__main__":
    main()
