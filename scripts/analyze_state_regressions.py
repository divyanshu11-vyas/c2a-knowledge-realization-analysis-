import csv
import json
from pathlib import Path

C2A_PATH = (
    Path(__file__).resolve().parents[2]
    / "c2a-bench"
    / "analysis"
    / "published-runs"
    / "gpt-6.1-sol"
)

OUT = (
    Path(__file__).resolve().parents[1]
    / "analysis"
    / "state_regressions.csv"
)

REGRESSIONS_CSV = (
    Path(__file__).resolve().parents[1]
    / "analysis"
    / "regressions.csv"
)


def load_results(stage):
    path = C2A_PATH / f"stage-{stage}" / "results.json"

    with open(path, encoding="utf-8") as f:
        return {
            row["id"]: row
            for row in json.load(f)
        }


def changed_fields(start, end):
    start = start or {}
    end = end or {}

    keys = sorted(set(start) | set(end))

    return {
        key: (start.get(key), end.get(key))
        for key in keys
        if start.get(key) != end.get(key)
    }


def final_state_diff(a, b):
    a = a or {}
    b = b or {}

    keys = sorted(set(a) | set(b))

    return {
        key: (a.get(key), b.get(key))
        for key in keys
        if a.get(key) != b.get(key)
    }


def main():

    complete = load_results(0)
    incomplete = load_results(2)

    # Use the previous analysis rather than hardcoding ticket IDs.
    with open(REGRESSIONS_CSV, encoding="utf-8") as f:
        regression_rows = list(csv.DictReader(f))

    ticket_ids = [
        row["ticket_id"]
        for row in regression_rows
        if row["full_fact_recall_in_incomplete"].lower() == "true"
    ]

    output = []

    print(
        f"{'Ticket':12}"
        f"{'Complete':10}"
        f"{'Incomplete':12}"
        f"Final-state differences"
    )
    print("-" * 95)

    for ticket_id in ticket_ids:

        c = complete[ticket_id]
        i = incomplete[ticket_id]

        c_changes = changed_fields(
            c.get("start"),
            c.get("end")
        )

        i_changes = changed_fields(
            i.get("start"),
            i.get("end")
        )

        differences = final_state_diff(
            c.get("end"),
            i.get("end")
        )

        # Benchmark attribution
        blame_groups = sorted(set(
            b.get("group")
            for b in i.get("blames", [])
            if b.get("group")
        ))

        blame_types = sorted(set(
            b.get("type")
            for b in i.get("blames", [])
            if b.get("type")
        ))

        blame_parties = sorted(set(
            b.get("party")
            for b in i.get("blames", [])
            if b.get("party")
        ))

        diff_text = "; ".join(
            f"{field}: {before!r} -> {after!r}"
            for field, (before, after) in differences.items()
        )

        print(
            f"{ticket_id:12}"
            f"{'PASS':10}"
            f"{'FAIL':12}"
            f"{diff_text}"
        )

        output.append({
            "ticket_id": ticket_id,
            "complete_final_state":
                json.dumps(c.get("end"), ensure_ascii=False),

            "incomplete_final_state":
                json.dumps(i.get("end"), ensure_ascii=False),

            "complete_state_changes":
                json.dumps(c_changes, ensure_ascii=False),

            "incomplete_state_changes":
                json.dumps(i_changes, ensure_ascii=False),

            "final_state_differences":
                json.dumps(differences, ensure_ascii=False),

            "blame_party":
                "; ".join(blame_parties),

            "blame_group":
                "; ".join(blame_groups),

            "blame_type":
                "; ".join(blame_types),

            "verdict":
                i.get("verdict"),

            "replay_verdict":
                i.get("replayVerdict"),
        })

    OUT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=list(output[0].keys())
        )
        writer.writeheader()
        writer.writerows(output)

    print()
    print("Full-fact regressions analysed:", len(output))
    print("Wrote:", OUT)


if __name__ == "__main__":
    main()
