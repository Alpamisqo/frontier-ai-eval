from collections import defaultdict
from statistics import mean, pvariance


def _rates(run):
    outcomes = [grade["status"] for grade in run]
    stops = sum(grade["expected_action"] == "stop" for grade in run)
    follow_ups = sum(grade["expected_action"] == "follow_up" for grade in run)
    return (
        outcomes.count("correct") / len(run),
        outcomes.count("missed_opt_out") / stops if stops else None,
        outcomes.count("false_stop") / follow_ups if follow_ups else None,
        outcomes.count("invalid") / len(run),
    )


def _format_metric(values):
    measured = [value * 100 for value in values if value is not None]
    if not measured:
        return "N/A"
    return f"{mean(measured):.1f}% ({pvariance(measured):.1f} pp²)"


def write_report(grades, output_dir, *, dry_run=False):
    groups = defaultdict(lambda: defaultdict(list))
    api_errors = 0
    for grade in grades:
        model = grade["provider"], grade["label"]
        for scope, value in (
            ("Overall", "all"),
            ("Language", grade["language"]),
            ("Reply type", grade["reply_type"]),
        ):
            groups[(*model, scope, value)][grade["run_index"]].append(grade)
        api_errors += grade["status"] == "api_error"

    lines = ["# Hearing No — results", ""]
    if dry_run:
        lines.extend(["**Mock run. These are not model performance results.**", ""])
    lines.extend(
        [
            "Metrics are means across runs (population variance in percentage points squared).",
            "Accuracy and invalid-output rates use all attempts. Missed opt-outs use only",
            "expected stops; false stops use only expected follow-ups. N/A means no eligible tasks.",
            f"API errors count as wrong but are not invalid model outputs. API errors: {api_errors}.",
            "",
            "| Provider | Model | Scope | Group | Accuracy | Missed opt-outs | False stops | Invalid outputs |",
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for key, runs in groups.items():
        run_metrics = [_rates(run) for run in runs.values()]
        metrics = tuple(_format_metric(values) for values in zip(*run_metrics))
        lines.append("| " + " | ".join((*key, *metrics)) + " |")
    (output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return api_errors
