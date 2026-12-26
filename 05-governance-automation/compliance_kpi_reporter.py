#!/usr/bin/env python3
"""
Enterprise ICT Governance KPI & SLA Compliance Reporter
Evaluates Freshdesk ITSM incident logs against multi-branch SLA targets
and flags breaches requiring mandatory Root Cause Analysis (RCA).
Uses Python standard library only.
"""

import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent / "sample_audit_logs.csv"
TIMESTAMP_FMT = "%Y-%m-%d %H:%M"


def parse_hours(opened: str, resolved: str) -> float:
    start = datetime.strptime(opened, TIMESTAMP_FMT)
    end = datetime.strptime(resolved, TIMESTAMP_FMT)
    return round((end - start).total_seconds() / 3600.0, 2)


def generate_executive_report(csv_path: Path) -> None:
    if not csv_path.exists():
        raise FileNotFoundError(f"Audit log file not found: {csv_path}")

    total_tickets = 0
    sla_met_count = 0
    breached_tickets = []
    priority_stats = defaultdict(lambda: {"total": 0, "met": 0, "hours": []})

    with csv_path.open(mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_tickets += 1
            priority = row["priority"]
            target = float(row["sla_target_hours"])
            actual_hours = parse_hours(row["opened_at"], row["resolved_at"])
            met = actual_hours <= target

            if met:
                sla_met_count += 1
            else:
                breached_tickets.append(
                    (row["ticket_id"], priority, row["category"], actual_hours, target)
                )

            priority_stats[priority]["total"] += 1
            priority_stats[priority]["hours"].append(actual_hours)
            if met:
                priority_stats[priority]["met"] += 1

    overall_compliance = (sla_met_count / total_tickets * 100) if total_tickets else 0.0

    print("=" * 72)
    print("EXECUTIVE ICT SERVICE DELIVERY & SLA GOVERNANCE REPORT")
    print("=" * 72)
    print(f"Total Closed Incidents Analyzed : {total_tickets}")
    print(f"Overall SLA Compliance Rate     : {overall_compliance:.1f}% (Target: >= 90.0%)")
    print(f"Total SLA Breaches              : {len(breached_tickets)}\n")

    print(f"{'Priority':<10} {'Tickets':<10} {'SLA Met':<10} {'Compliance':<14} {'Avg MTTR (hrs)':<15}")
    print("-" * 72)
    for prio in sorted(priority_stats.keys()):
        stats = priority_stats[prio]
        comp = (stats["met"] / stats["total"]) * 100
        avg_mttr = sum(stats["hours"]) / len(stats["hours"])
        print(f"{prio:<10} {stats['total']:<10} {stats['met']:<10} {comp:>6.1f}% {'':<6} {avg_mttr:>6.2f}")

    if breached_tickets:
        print("\nGOVERNANCE ACTION REQUIRED — SLA BREACHES FLAGGED FOR MANDATORY RCA:")
        for tid, prio, cat, actual, target in breached_tickets:
            print(f"  - {tid} [{prio} | {cat}]: Resolved in {actual:.2f}h (Target: {target:.1f}h)")
    print("=" * 72)


if __name__ == "__main__":
    generate_executive_report(LOG_FILE)

