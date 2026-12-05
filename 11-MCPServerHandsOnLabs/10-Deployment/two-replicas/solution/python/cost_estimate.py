"""ESTIMATE ONLY: turn counts you measured into a cost formula. This isn't a bill or a price list.

The formula multiplies measured quantities by unit prices you copy from the official Azure pricing
pages for your region and currency. With no prices, it prints quantities only.
"""

import argparse
import json
from pathlib import Path

# Azure Container Apps Consumption plan monthly free grant, per subscription (shared by all apps).
# Source: https://learn.microsoft.com/azure/container-apps/billing
FREE_GRANT_PER_MONTH = {"vcpu_seconds": 180_000, "gib_seconds": 360_000, "requests": 2_000_000}
METERS = (
    ("vcpu_seconds", "vcpu_second", "Container Apps vCPU-seconds"),
    ("gib_seconds", "gib_second", "Container Apps GiB-seconds"),
    ("million_requests", "million_requests", "Container Apps requests (millions)"),
    ("store_transactions", "store_transaction", "Store transactions (SQL)"),
    ("log_gb", "log_gb", "Log ingestion (GB)"),
)
ASSUMPTIONS = (
    "ESTIMATE: engineering practice, not a protocol requirement and not a bill.",
    "Compute uses measured replica lifetime x allocated vCPU and memory at the active rate.",
    "Scaling multiplies every quantity linearly; real compute has floors (minReplicas) and "
    "scale-down cooldowns, so check it against Cost Management.",
    "Free grants aren't subtracted: they're per subscription and shared with your other apps.",
    "Azure Files bills SMB operations, and one SQL transaction can issue several, so treat "
    "store_transactions as a lower bound and calibrate it from storage metrics.",
)


def usage_from_run(*, requests: int, replica_seconds: float, store_transactions: int, log_bytes: int,
                   vcpu: float = 0.25, memory_gib: float = 0.5) -> dict:
    """Package measured counts. vCPU and memory default to the sizes in infra/main.bicep."""
    return {"requests": requests, "replica_seconds": replica_seconds, "store_transactions": store_transactions,
            "log_bytes": log_bytes, "vcpu": vcpu, "memory_gib": memory_gib}


def estimate(usage: dict, prices: dict | None = None, *, target_requests: int | None = None) -> dict:
    scale = target_requests / usage["requests"] if target_requests and usage["requests"] else 1.0
    quantities = {
        "vcpu_seconds": usage["replica_seconds"] * usage["vcpu"] * scale,
        "gib_seconds": usage["replica_seconds"] * usage["memory_gib"] * scale,
        "million_requests": usage["requests"] * scale / 1_000_000,
        "store_transactions": usage["store_transactions"] * scale,
        "log_gb": usage["log_bytes"] * scale / 1_000_000_000,
    }
    prices = prices or {}
    lines = []
    for quantity_key, price_key, label in METERS:
        price = prices.get(price_key)
        quantity = quantities[quantity_key]
        lines.append({"meter": label, "quantity": quantity, "unit_price": price,
                      "cost": None if price is None else quantity * price})
    missing = [line["meter"] for line in lines if line["unit_price"] is None]
    return {
        "label": "ESTIMATE",
        "scale": scale,
        "currency": prices.get("currency"),
        "lines": lines,
        "total": None if missing else sum(line["cost"] for line in lines),
        "missing_prices": missing,
        "free_grant_per_month_not_applied": FREE_GRANT_PER_MONTH,
        "assumptions": list(ASSUMPTIONS),
    }


def format_estimate(result: dict) -> str:
    rows = [f"COST ESTIMATE (x{result['scale']:g} of the measured run; not a bill)",
            f"{'meter':38} {'quantity':>14} {'unit price':>12} {'cost':>12}"]
    for line in result["lines"]:
        price = "not set" if line["unit_price"] is None else f"{line['unit_price']:g}"
        cost = "-" if line["cost"] is None else f"{line['cost']:.6f}"
        rows.append(f"{line['meter']:38} {line['quantity']:>14.6g} {price:>12} {cost:>12}")
    if result["total"] is None:
        rows.append("total: prices not supplied for " + ", ".join(result["missing_prices"]))
    else:
        rows.append(f"total: {result['total']:.6f} {result['currency'] or ''}".rstrip())
    rows.extend(f"- {text}" for text in result["assumptions"])
    return "\n".join(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("usage", type=Path, help="JSON with requests, replica_seconds, store_transactions, "
                                                 "log_bytes, vcpu, memory_gib")
    parser.add_argument("--prices", type=Path, help="Copy prices.example.json and fill in current prices")
    parser.add_argument("--target-requests", type=int, help="Scale the measured run to this many requests")
    options = parser.parse_args()
    loaded_prices = json.loads(options.prices.read_text(encoding="utf-8")) if options.prices else None
    usage = json.loads(options.usage.read_text(encoding="utf-8"))
    print(format_estimate(estimate(usage, loaded_prices, target_requests=options.target_requests)))
