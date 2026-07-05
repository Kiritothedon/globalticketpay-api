#!/usr/bin/env python3
"""
Minimal GlobalTicketPay API lookup example.

Usage:
    GTP_API_KEY=gtp_live_xxx python examples/lookup.py 12345678 TX bexar,shavano
    GTP_API_KEY=gtp_live_xxx python examples/lookup.py 060027360 GA atlanta,fultongastatecourttraffic
    GTP_API_KEY=gtp_live_xxx python examples/lookup.py 12345678 TX all

Args:
    1) driver license  2) state (2 letters, currently TX or GA)  3) comma separated jurisdiction ids, or "all"
"""
import os
import sys
import requests

BASE_URL = os.environ.get("GTP_BASE_URL", "https://www.globalticketpay.com/api/v1")


def main() -> None:
    api_key = os.environ.get("GTP_API_KEY")
    if not api_key:
        sys.exit("Set GTP_API_KEY in your environment.")

    dl = sys.argv[1] if len(sys.argv) > 1 else "12345678"
    state = sys.argv[2] if len(sys.argv) > 2 else "TX"
    juris_arg = sys.argv[3] if len(sys.argv) > 3 else "bexar,shavano"
    jurisdictions = "all" if juris_arg == "all" else [s.strip() for s in juris_arg.split(",")]

    res = requests.post(
        f"{BASE_URL}/lookup",
        headers={"Authorization": f"Bearer {api_key}"},
        json={"jurisdictions": jurisdictions, "driver_license": dl, "state": state},
        timeout=60,
    )
    body = res.json()
    if not body.get("ok"):
        sys.exit(f"Error {res.status_code} {body['error']['code']}: {body['error']['message']}")

    summary = body["data"]["summary"]
    print(f"Found {summary['total_tickets']} ticket(s) across {summary['jurisdictions_searched']} jurisdiction(s).")
    for j in body["data"]["results"]:
        if j["ticket_count"] == 0:
            continue
        print(f"\n{j['jurisdiction_name']} ({j['ticket_count']}):")
        for t in j["tickets"]:
            print(f"  - {t.get('citation_number') or 'n/a'} | {t.get('violation') or 'n/a'} | "
                  f"${t.get('fine_amount') if t.get('fine_amount') is not None else '?'} | due {t.get('due_date') or 'n/a'}")


if __name__ == "__main__":
    main()
