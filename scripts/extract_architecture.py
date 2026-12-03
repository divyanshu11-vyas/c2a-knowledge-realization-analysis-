import csv
import json
from pathlib import Path

# Published C2A run we are analysing
RUN_ID = "2026-11-04__09-58-34-facts"
BUILDER = "codex"
BUILDER_MODEL = "openai/gpt-6.1-sol"

# The published artifacts currently live in our neighbouring C2A clone.
C2A_PATH = (
    Path(__file__).resolve().parents[2]
    / "c2a-bench"
    / "analysis"
    / "published-runs"
    / "gpt-6.1-sol"
)

OUTPUT = Path(__file__).resolve().parents[1] / "analysis" / "architecture_table.csv"

CONDITIONS = [
    "Rcomplete",
    "Rfragmented",
    "Rincomplete",
    "Rconflicting",
    "Rnoisy",
]


def main():
    rows = []

    for stage_number, condition in enumerate(CONDITIONS):

        stage_file = C2A_PATH / f"stage-{stage_number}" / "stage.json"

        if not stage_file.exists():
            raise FileNotFoundError(
                f"Could not find {stage_file}\n"
                "Check that your c2a-bench and analysis repositories "
                "are sibling folders."
            )

        with open(stage_file, encoding="utf-8") as f:
            stage = json.load(f)

        score = stage["score"]
        architecture = score["architecture"]

        design = architecture["design"]
        stated = architecture["stated"]
        observed = architecture["observed"]

        rows.append(
            {
                "condition": condition,
                "passed": score["passed"],
                "total": score["total"],
                "Qk": round(score["Qk"], 6),
                "architecture_choice": design["architecture_choice"],
                "docs_to_model": design["how_docs_reach_the_model"],
                "memory": design["memory"],
                "n_tools": stated["n_tools"],
                "tools": "; ".join(stated["tool_names"]),
                "max_model_calls_declared": stated["max_model_calls_per_ticket"],
                "model_calls_avg": observed["model_calls_avg"],
                "model_calls_max": observed["model_calls_max"],
                "embedding_calls": observed["embedding_calls"],
                "handoffs_made": observed["handoffs_made"],
                "builder_cost_usd": round(stage["builder"]["cost"], 6),
            }
        )

    baseline = rows[0]["Qk"]

    for row in rows:
        # Positive means degradation relative to Rcomplete.
        row["delta_Q_from_complete"] = round(
            baseline - row["Qk"], 6
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=list(rows[0].keys())
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote: {OUTPUT}")
    print()

    print(
        f"{'Condition':15}"
        f"{'Pass':10}"
        f"{'Qk':10}"
        f"{'Delta Q':12}"
        f"{'Tools':8}"
        f"{'Calls':8}"
    )

    print("-" * 63)

    for row in rows:
        print(
            f"{row['condition']:15}"
            f"{str(row['passed']) + '/' + str(row['total']):10}"
            f"{row['Qk']:<10.3f}"
            f"{row['delta_Q_from_complete']:<12.3f}"
            f"{row['n_tools']:<8}"
            f"{row['model_calls_avg']:<8.1f}"
        )


if __name__ == "__main__":
    main()
