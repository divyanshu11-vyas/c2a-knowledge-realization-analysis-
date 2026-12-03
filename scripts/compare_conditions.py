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
    / "findings"
    / "failure_cases.md"
)

TICKETS = [
    "case-10",
    "esc-01",
    "sla-01",
]


def load_results(stage):
    path = C2A_PATH / f"stage-{stage}" / "results.json"

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    return {row["id"]: row for row in data}


def short(value, limit=5000):
    """Pretty-print a field without allowing enormous dumps."""
    if value is None:
        return "None"

    if isinstance(value, str):
        text = value
    else:
        text = json.dumps(
            value,
            indent=2,
            ensure_ascii=False
        )

    if len(text) > limit:
        return text[:limit] + "\n...[truncated]"

    return text


def main():

    complete = load_results(0)
    incomplete = load_results(2)

    lines = []

    lines.append("# Complete → Incomplete Failure Cases\n")
    lines.append(
        "Selected tickets that PASS under `Rcomplete` and FAIL "
        "under `Rincomplete`, despite full required-fact recall "
        "under the incomplete condition.\n"
    )

    for ticket_id in TICKETS:

        c = complete[ticket_id]
        i = incomplete[ticket_id]

        lines.append("\n---\n")
        lines.append(f"# {ticket_id}\n")

        lines.append("## Summary\n")
        lines.append(
            f"- Rcomplete: **{'PASS' if c['passed'] else 'FAIL'}**\n"
        )
        lines.append(
            f"- Rincomplete: **{'PASS' if i['passed'] else 'FAIL'}**\n"
        )
        lines.append(
            f"- Category: `{i.get('category')}`\n"
        )
        lines.append(
            f"- Rincomplete replay verdict: "
            f"`{i.get('replayVerdict')}`\n"
        )

        # Compare the most useful benchmark fields.
        for field in [
            "factCheck",
            "failures",
            "blames",
            "verdict",
            "grading",
            "messages",
            "runs",
        ]:

            lines.append(
                f"\n## {field}\n"
            )

            lines.append("\n### Rcomplete\n\n```json\n")
            lines.append(short(c.get(field)))
            lines.append("\n```\n")

            lines.append("\n### Rincomplete\n\n```json\n")
            lines.append(short(i.get(field)))
            lines.append("\n```\n")

    OUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUT.write_text(
        "".join(lines),
        encoding="utf-8"
    )

    print("Wrote:", OUT)

    print("\nSelected cases:")
    for ticket_id in TICKETS:
        c = complete[ticket_id]
        i = incomplete[ticket_id]

        print(
            f"{ticket_id:10} "
            f"complete={'PASS' if c['passed'] else 'FAIL':4} "
            f"incomplete={'PASS' if i['passed'] else 'FAIL':4} "
            f"replay={i.get('replayVerdict')}"
        )


if __name__ == "__main__":
    main()
