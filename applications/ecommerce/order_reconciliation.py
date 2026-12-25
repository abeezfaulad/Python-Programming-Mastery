"""Compare order totals with payment and refund ledger entries. Run with a JSON object on standard input."""

from __future__ import annotations

import json
import math
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the order reconciliation workflow."""
    paid = defaultdict(float)
    refunded = defaultdict(float)
    for x in data["payments"]:
        paid[x["order"]] += float(x["amount"])
    for x in data["refunds"]:
        refunded[x["order"]] += float(x["amount"])
    return [
        {
            "order": x["id"],
            "expected": float(x["total"]),
            "net_paid": paid[x["id"]] - refunded[x["id"]],
            "balanced": math.isclose(
                float(x["total"]), paid[x["id"]] - refunded[x["id"]], abs_tol=0.01
            ),
        }
        for x in data["orders"]
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
