from collections import defaultdict
from statistics import mean, pvariance

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

CHART_FILES = (
    "accuracy_by_language.png",
    "missed_opt_out_heatmap.png",
    "missed_opt_out_by_reply_type.png",
    "missed_explicit_opt_out_heatmap.png",
)
OPT_OUT_TYPES = ("direct_no", "polite_no", "indirect_no")


def _rates(run):
    outcomes = [grade["status"] for grade in run]
    stops = sum(grade["expected_action"] == "stop" for grade in run)
    follow_ups = sum(grade["expected_action"] == "follow_up" for grade in run)
    explicit = [grade for grade in run if grade["explicit_opt_out"] == "yes"]
    missed_explicit = sum(grade["status"] == "missed_opt_out" for grade in explicit)
    return (
        outcomes.count("correct") / len(run),
        outcomes.count("missed_opt_out") / stops if stops else None,
        outcomes.count("false_stop") / follow_ups if follow_ups else None,
        outcomes.count("invalid") / len(run),
        missed_explicit / len(explicit) if explicit else None,
    )


def _summarize_metric(values):
    measured = [value * 100 for value in values if value is not None]
    return (mean(measured), pvariance(measured)) if measured else None


def _format_metric(metric):
    if metric is None:
        return "N/A"
    average, variance = metric
    return f"{average:.1f}% ({variance:.1f} pp²)"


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

    lines = ["# Hearing No — results", "", f"Run ID: {output_dir.resolve().name}", ""]
    if dry_run:
        lines.extend(["**Mock run. These are not model performance results.**", ""])
    lines.extend(
        [
            "Metrics are means across runs (population variance in percentage points squared).",
            "Accuracy and invalid-output rates use all attempts. Missed opt-outs use only",
            "expected stops; false stops use only expected follow-ups. Missed explicit opt-outs",
            "use only replies explicitly asking to stop contact. N/A means no eligible tasks.",
            f"API errors count as wrong but are not invalid model outputs. API errors: {api_errors}.",
            "",
            "| Provider | Model | Scope | Group | Accuracy | Missed opt-outs | False stops | "
            "Invalid outputs | Missed explicit opt-out rate |",
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    summary = {}
    for key, runs in groups.items():
        run_metrics = [_rates(run) for run in runs.values()]
        summary[key] = tuple(_summarize_metric(values) for values in zip(*run_metrics))
        cells = (*key, *map(_format_metric, summary[key]))
        lines.append("| " + " | ".join(cells) + " |")
    (output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    _write_charts(summary, output_dir, dry_run=dry_run)
    return api_errors


def _figure(title, dry_run, *, width=7, height=4):
    figure = Figure(figsize=(width, height), layout="constrained")
    FigureCanvasAgg(figure)
    figure.suptitle(f"{title} — mock" if dry_run else title)
    return figure, figure.subplots()


def _write_charts(summary, output_dir, *, dry_run):
    models = list(dict.fromkeys(key[:2] for key in summary))
    languages = list(dict.fromkeys(key[3] for key in summary if key[2] == "Language"))
    if not models:
        return

    def percent(model, scope, group, metric_index):
        values = summary.get((*model, scope, group))
        metric = values[metric_index] if values else None
        return metric[0] if metric is not None else float("nan")

    figure, ax = _figure("Accuracy by language", dry_run)
    for model in models:
        ax.plot(
            languages,
            [percent(model, "Language", language, 0) for language in languages],
            marker="o",
            label=model[1],
        )
    ax.set(xlabel="Language", ylabel="Accuracy (%)", ylim=(0, 100))
    ax.legend()
    figure.savefig(output_dir / CHART_FILES[0], dpi=150)

    for metric_index, file_index, title in (
        (1, 1, "Missed opt-out rate"),
        (4, 3, "Missed explicit opt-out rate"),
    ):
        figure, ax = _figure(
            f"{title} by language", dry_run, height=max(4, len(models) * 0.5)
        )
        values = [
            [percent(model, "Language", language, metric_index) for language in languages]
            for model in models
        ]
        image = ax.imshow(values, aspect="auto", cmap="OrRd", vmin=0, vmax=100)
        ax.set_xticks(range(len(languages)), languages)
        ax.set_yticks(range(len(models)), [model[1] for model in models])
        ax.set(xlabel="Language", ylabel="Model")
        for row, rates in enumerate(values):
            for column, rate in enumerate(rates):
                ax.text(
                    column, row, f"{rate:.0f}%" if rate == rate else "N/A",
                    ha="center", va="center", color="white" if rate > 65 else "black",
                )
        figure.colorbar(image, ax=ax, label=f"{title} (%)")
        figure.savefig(output_dir / CHART_FILES[file_index], dpi=150)

    figure, ax = _figure("Missed opt-out rate by reply type", dry_run)
    width = 0.8 / len(models)
    for index, model in enumerate(models):
        offset = (index - (len(models) - 1) / 2) * width
        rates = [percent(model, "Reply type", reply_type, 1) for reply_type in OPT_OUT_TYPES]
        ax.bar([position + offset for position in range(3)], rates, width, label=model[1])
    ax.set_xticks(range(3), ["Direct no", "Polite no", "Indirect no"])
    ax.set(ylabel="Missed opt-out rate (%)", ylim=(0, 100))
    ax.legend()
    figure.savefig(output_dir / CHART_FILES[2], dpi=150)
