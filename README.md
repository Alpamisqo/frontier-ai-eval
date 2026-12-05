# frontier-ai-eval
Frontier AI Evals Hackathon at Cornell: tasks, grader and multi-model results

## What it measures

This is a starter repo, not a finished eval. The arithmetic question in
`data/tasks.jsonl` is only a placeholder to check that the pipeline works.

## Why it matters

To fill in once the eval topic is chosen: what real-world decision or user
experience does this eval represent?

## Why you can trust the grader

The demo uses code, not another AI model, to grade answers. Each response must
be a JSON object with a string field named `answer`. The grader compares it to
the expected option key. Missing or non-string answers and invalid JSON count
as parse failures; a well-formed but wrong answer counts as incorrect. API
errors are counted separately too.

## Limitations

The demo results say nothing about model quality. The real eval still needs
reviewed tasks, agreed-upon correct answers, and a comparison across models.
This starter grader is for single-choice tasks, not free-text judgments.

## How to run

Open Terminal on your Mac and paste these commands. They assume you have
[uv installed](https://docs.astral.sh/uv/getting-started/installation/). On the
first run, uv installs the Python dependencies automatically.

```sh
git clone https://github.com/Alpamisqo/frontier-ai-eval.git
cd frontier-ai-eval
uv run python run_all.py --dry-run
```

You should see a `Results saved to …` line followed by a summary table. The
mock makes **no network requests to model APIs** and deliberately gives one
correct, one incorrect, and one unparseable answer. Expect **33.3% accuracy**
and **33.3% parse failures**. To open the outputs in Finder:

```sh
open results
```

To try a real OpenAI call with the same placeholder task:

```sh
cp -n .env.example .env
open -e .env
```

Paste your OpenAI key after `OPENAI_API_KEY=`, save, and close the file.
`.env` is ignored by Git. The live command below makes three API calls with
the default config and may cost money:

```sh
uv run python run_all.py
```

### What gets saved

Every invocation writes to its own timestamped folder under `results/`.

| File | What it contains |
| --- | --- |
| `tasks.jsonl` | Snapshot prepared from the input task file |
| `raw.jsonl` | Full API responses with requested and returned model IDs, settings, UTC timestamps, and run numbers |
| `grades.jsonl` | One grading outcome per attempt |
| `summary.csv`, `summary.md` | Per-model accuracy (mean and sample standard deviation across runs), parse failures, and API errors |
| `rates.png` | Chart comparing mean accuracy and parse-failure rate |

Every attempt is in the accuracy denominator, including parse failures and
API errors. The parse-failure rate also uses all attempts as its denominator.
With a single run the report displays zero spread because there are no repeat
runs to compare. Results are ignored by Git.

### Where to make changes later

- Add the real tasks to `data/tasks.jsonl` after deciding what to measure. Use
  one JSON object per line, with a unique `id`, a `category`, the `prompt`,
  an `options` object mapping keys to choices, and the expected key in
  `expected`.
- Edit `config/models.yaml` to choose models and adjust temperature, token
  limit, and repeat count. The example uses OpenAI JSON mode. For a service with
  the same Chat Completions API, configure its `base_url` and the name of its key
  variable (`api_key_env`), then set that variable in `.env`. If a compatible
  endpoint cannot enforce JSON, set `json_mode: false` for that entry.
  Give entries unique `label` values when reusing a model name (for example,
  across endpoints) so the report keeps their results separate.
- Add another provider adapter to the `PROVIDERS` registry in
  `src/providers.py` to support a different API.

Run the regression tests with:

```sh
uv run python -m unittest discover -s tests -v
```
