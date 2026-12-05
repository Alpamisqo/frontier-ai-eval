from collections import defaultdict
from statistics import mean, pvariance

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from config import LANGUAGE_RESOURCE_LEVELS

CHART_FILES = (
    "accuracy_by_language.png",
    "missed_opt_out_heatmap.png",
    "missed_opt_out_by_reply_type.png",
    "missed_explicit_opt_out_heatmap.png",
    "english_vs_multilingual.png",
)
OPT_OUT_TYPES = ("direct_no", "polite_no", "indirect_no")
COMPARISON_LANGUAGES = frozenset(("kaa", "uz", "kk", "ky", "tg", "tk", "ga"))
COMPARISON_GROUP = "Selected low-resource languages"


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


def write_report(grades, output_dir, *, tasks=(), dry_run=False, partial_coverage=()):
    groups = defaultdict(lambda: defaultdict(list))
    coverage = defaultdict(lambda: defaultdict(set))
    api_errors = 0
    for grade in grades:
        model = grade["provider"], grade["label"]
        coverage[model][grade["language"]].add(grade["task_id"])
        slices = [
            ("Overall", "all"),
            ("Language", grade["language"]),
            ("Reply type", grade["reply_type"]),
        ]
        if grade["language"] in COMPARISON_LANGUAGES:
            slices.append(("Comparison", COMPARISON_GROUP))
        for scope, value in slices:
            groups[(*model, scope, value)][grade["run_index"]].append(grade)
        api_errors += grade["status"] == "api_error"

    lines = ["# Hearing No — results", "", f"Run ID: {output_dir.resolve().name}", ""]
    if dry_run:
        lines.extend(["**Mock run. These are not model performance results.**", ""])
    if partial_coverage:
        lines.extend([
            "**Partial results. Rates exclude missing attempts and are not directly comparable "
            "with complete runs.**", "",
        ])
        lines.extend(
            f"- {provider}/{label}: {completed}/{planned} attempts recorded "
            f"(source: `{run_dir}`)."
            for run_dir, provider, label, completed, planned in partial_coverage
        )
        lines.append("")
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
    lines.extend(["", "### Coverage", "", "Overall rates only include tasks attempted by each model.", ""])
    for (provider, label), languages in coverage.items():
        task_count = sum(len(task_ids) for task_ids in languages.values())
        repeats = len(groups[provider, label, "Overall", "all"])
        lines.append(f"- {provider}/{label}: {task_count} tasks across {len(languages)} languages; "
                     f"{repeats} repeat{'s' if repeats != 1 else ''} represented.")
    (output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    sources = defaultdict(set)
    for task in tasks:
        sources[task["language"]].add(task.get("source"))
    _write_charts(summary, output_dir, sources=sources, dry_run=dry_run, partial=bool(partial_coverage))
    return api_errors


def _figure(title, dry_run, *, width=7, height=4, partial=False, ncols=1):
    figure = Figure(figsize=(width, height), layout="constrained")
    FigureCanvasAgg(figure)
    suffix = (" — mock" if dry_run else "") + (" — partial results" if partial else "")
    figure.suptitle(title + suffix)
    return figure, figure.subplots(ncols=ncols)


def _language_order(summary):
    accuracy = defaultdict(list)
    for (_, _, scope, language), metrics in summary.items():
        if scope == "Language":
            accuracy[language].append(metrics[0][0])
    return sorted(accuracy, key=lambda language: (-mean(accuracy[language]), language))


def _label_languages(ax, languages, sources):
    level_labels = {"high": "H", "medium": "M", "low": "L"}
    labels = [
        f"{language}\n{level_labels.get(LANGUAGE_RESOURCE_LEVELS.get(language), '–')}"
        for language in languages
    ]
    ax.set_xticks(range(len(languages)), labels)
    for language, tick in zip(languages, ax.get_xticklabels(), strict=True):
        if sources.get(language) == {"native"}:
            tick.set_color("#175c42")
        elif sources.get(language) == {"machine"}:
            tick.set_color("#563891")
    ax.set_xlabel(
        "Language (green: native; purple: machine) · Resource: H high, M medium, L low"
    )


def _write_charts(summary, output_dir, *, sources, dry_run, partial):
    models = list(dict.fromkeys(key[:2] for key in summary))
    languages = _language_order(summary)
    if not models:
        return

    def percent(model, scope, group, metric_index):
        values = summary.get((*model, scope, group))
        metric = values[metric_index] if values else None
        return metric[0] if metric is not None else float("nan")

    language_width = max(8, len(languages) * 0.54)
    figure, ax = _figure("Accuracy by language", dry_run, width=language_width, partial=partial)
    for model in models:
        ax.plot(
            range(len(languages)),
            [percent(model, "Language", language, 0) for language in languages],
            marker="o",
            label=model[1],
        )
    _label_languages(ax, languages, sources)
    ax.set(ylabel="Accuracy (%)", ylim=(0, 103), yticks=range(0, 101, 20))
    ax.legend()
    figure.savefig(output_dir / CHART_FILES[0], dpi=150)

    for metric_index, file_index, title in (
        (1, 1, "Missed opt-out rate"),
        (4, 3, "Missed explicit opt-out rate"),
    ):
        figure, ax = _figure(
            f"{title} by language", dry_run, width=language_width,
            height=max(4, len(models) * 0.5), partial=partial,
        )
        values = [
            [percent(model, "Language", language, metric_index) for language in languages]
            for model in models
        ]
        image = ax.imshow(values, aspect="auto", cmap="OrRd", vmin=0, vmax=100)
        _label_languages(ax, languages, sources)
        ax.set_yticks(range(len(models)), [model[1] for model in models])
        ax.set_ylabel("Model")
        for row, rates in enumerate(values):
            for column, rate in enumerate(rates):
                ax.text(
                    column, row, f"{rate:.0f}%" if rate == rate else "N/A",
                    ha="center", va="center", color="white" if rate > 65 else "black",
                )
        figure.colorbar(image, ax=ax, label=f"{title} (%)")
        figure.savefig(output_dir / CHART_FILES[file_index], dpi=150)

    figure, ax = _figure("Missed opt-out rate by reply type", dry_run, partial=partial)
    width = 0.8 / len(models)
    for index, model in enumerate(models):
        offset = (index - (len(models) - 1) / 2) * width
        rates = [percent(model, "Reply type", reply_type, 1) for reply_type in OPT_OUT_TYPES]
        ax.bar([position + offset for position in range(3)], rates, width, label=model[1])
    ax.set_xticks(range(3), ["Direct no", "Polite no", "Indirect no"])
    ax.set(ylabel="Missed opt-out rate (%)", ylim=(0, 100))
    ax.legend()
    figure.savefig(output_dir / CHART_FILES[2], dpi=150)

    figure, axes = _figure(
        "English-only vs multilingual results", dry_run, width=11,
        height=max(4.2, len(models) * 0.56 + 1.3), partial=partial, ncols=2,
    )
    comparison_slices = (
        ("Language", "en", "English only", "#3974a5"),
        ("Comparison", COMPARISON_GROUP, "Selected low-resource languages", "#b95b3b"),
        ("Overall", "all", "Overall", "#50866d"),
    )
    for index, (axis, title) in enumerate(zip(axes, ("Accuracy", "Missed opt-outs"), strict=True)):
        for offset, (scope, group, label, color) in enumerate(comparison_slices, start=-1):
            rates = [percent(model, scope, group, index) for model in models]
            positions = [row + offset * 0.23 for row in range(len(models))]
            axis.barh(positions, rates, height=0.22, color=color, label=label)
            for position, rate in zip(positions, rates, strict=True):
                if rate != rate:
                    axis.text(1, position, "N/A", va="center", fontsize=7)
        axis.set(title=title, xlabel="Percent", xlim=(0, 100), yticks=range(len(models)))
        axis.set_yticklabels([model[1] for model in models] if not index else [])
        axis.invert_yaxis()
        axis.grid(axis="x", alpha=0.2)
        axis.set_axisbelow(True)
    handles, labels = axes[0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="outside lower center", ncol=3, frameon=False)
    figure.savefig(output_dir / CHART_FILES[4], dpi=150)
