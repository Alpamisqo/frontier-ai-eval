import csv
from collections import defaultdict
from statistics import mean, stdev

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure


def write_report(grades, output_dir):
    by_model = defaultdict(lambda: defaultdict(list))
    for grade in grades:
        key = grade["provider"], grade["model"], grade["label"]
        by_model[key][grade["run_index"]].append(grade["status"])

    summary = []
    for (provider, model, label), runs in by_model.items():
        accuracies = [
            statuses.count("correct") / len(statuses) for statuses in runs.values()
        ]
        outcomes = [status for statuses in runs.values() for status in statuses]
        summary.append(
            {
                "provider": provider,
                "model": model,
                "label": label,
                "runs": len(runs),
                "attempts": len(outcomes),
                "mean_accuracy": mean(accuracies),
                "accuracy_std": stdev(accuracies) if len(runs) > 1 else 0,
                "parse_failure_rate": outcomes.count("parse_failure") / len(outcomes),
                "api_errors": outcomes.count("api_error"),
            }
        )

    with (output_dir / "summary.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)

    lines = [
        "| Provider | Model label | Runs | Attempts | Accuracy (mean ± SD) | Parse failures | API errors |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in summary:
        lines.append(
            f"| {row['provider']} | {row['label']} | {row['runs']} | {row['attempts']} | "
            f"{row['mean_accuracy']:.1%} ± {row['accuracy_std'] * 100:.1f} pp | "
            f"{row['parse_failure_rate']:.1%} | {row['api_errors']} |"
        )
    (output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    _plot_rates(summary, output_dir / "rates.png")
    return sum(row["api_errors"] for row in summary)


def _plot_rates(summary, path):
    figure = Figure(figsize=(max(6, len(summary) * 1.6), 4), layout="constrained")
    FigureCanvasAgg(figure)
    ax = figure.subplots()
    positions = range(len(summary))
    for offset, field, label in [
        (-0.18, "mean_accuracy", "Mean accuracy"),
        (0.18, "parse_failure_rate", "Parse failures"),
    ]:
        ax.bar(
            [pos + offset for pos in positions],
            [100 * row[field] for row in summary],
            width=0.36,
            label=label,
        )
    ax.set_xticks(positions, [f"{row['label']}\n({row['provider']})" for row in summary])
    ax.set(ylabel="Percent of attempts", ylim=(0, 100))
    ax.legend()
    figure.savefig(path, dpi=150)
