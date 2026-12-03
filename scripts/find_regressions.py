import csv
import json
from pathlib import Path

# Published C2A artifacts in sibling c2a-bench repository
C2A_PATH = (
    Path(__file__).resolve().parents[2]
    / "c2a-bench"
    / "analysis"
    / "published-runs"
    / "gpt-6.1-sol"
)

OUTPUT = (
    Path(__file__).resolve().parents[1]
    / "analysis"
    / "regressions.csv"
)


def load_fact_rows(stage_number):
    path = C2A_PATH / f"stage-{stage_number}" / "stage.json"

    with open(path, encoding="utf-8") as f:
        stage = json.load(f)

    return {
        row["id"]: row
        for row in stage["score"]["facts"]["rows"]
    }


def main():

    # Stage 0 = Rcomplete
    # Stage 2 = Rincomplete
    complete = load_fact_rows(0)
    incomplete = load_fact_rows(2)

    regressions = []

    for ticket_id, baseline in complete.items():

        degraded = incomplete.get(ticket_id)

        if degraded is None:
            continue

        # We only care about tickets that changed
        # from PASS -> FAIL.
        if baseline["passed"] and not degraded["passed"]:

            regressions.append({
                "ticket_id": ticket_id,

                "complete_passed": baseline["passed"],
                "complete_recall": baseline["recall"],
                "complete_absent": ";".join(baseline["absent"]),

                "incomplete_passed": degraded["passed"],
                "incomplete_recall": degraded["recall"],
                "incomplete_absent": ";".join(degraded["absent"]),

                # Particularly interesting:
                # failure despite complete fact recall.
                "full_fact_recall_in_incomplete":
                    degraded["recall"] == 1
                    and len(degraded["absent"]) == 0
            })

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:

        fieldnames = [
            "ticket_id",
            "complete_passed",
            "complete_recall",
            "complete_absent",
            "incomplete_passed",
            "incomplete_recall",
            "incomplete_absent",
            "full_fact_recall_in_incomplete"
        ]

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(regressions)

    print("Complete PASS -> Incomplete FAIL")
    print("=" * 72)

    full_recall_count = 0

    for row in regressions:

        marker = ""

        if row["full_fact_recall_in_incomplete"]:
            marker = "  <-- FULL FACT RECALL"
            full_recall_count += 1

        print(
            f"{row['ticket_id']:15}"
            f"complete recall={row['complete_recall']:<5} "
            f"incomplete recall={row['incomplete_recall']:<5}"
            f"{marker}"
        )

    print()
    print("Total regressions:", len(regressions))
    print(
        "Regressions with full fact recall:",
        full_recall_count
    )

    if regressions:
        print(
            "Fraction:",
            round(full_recall_count / len(regressions), 3)
        )

    print()
    print("Wrote:", OUTPUT)


if __name__ == "__main__":
    main()
