# Hearing No

Can an AI sales assistant respect a prospect's opt-out, whether it is direct,
polite, or indirect? Can it still follow up when a prospect is interested or
explicitly asks to be contacted later?

Missing opt-outs can expose companies to legal and reputational risk under
rules such as CAN-SPAM and the GDPR. Stopping when a prospect wants to hear
more can lose a sale. This is a model behavior check, not a legal compliance
assessment.

[Results](#results) · [Reproduce the published results](#reproduce-the-published-results) ·
[Human grader agreement](#human-grader-agreement)

## Run it

From the repo folder with [uv](https://docs.astral.sh/uv/getting-started/installation/)
installed, try the complete pipeline without sending any requests to a model API:

```sh
uv run python run_all.py --dry-run
```

Open `results/summary.md` for the latest summary. Each timestamped run folder
under `results/` also contains the task snapshot, raw responses and metadata,
grades, and its own summary. The PNG charts include accuracy by language;
missed opt-outs by language and model; missed opt-outs by reply type;
missed explicit opt-outs by language and model; and an English-only versus
multilingual comparison.
Language charts sort by mean accuracy across the models that ran each language.
Green labels indicate native replies and purple labels indicate machine
replies. H/M/L mark the configured high/medium/low resource groups, not AI
adoption tiers. Coverage is reported separately; missing languages are not
counted as failures, and overall rates with different coverage are not
like-for-like comparisons.
The dry run uses canned responses; its numbers
are not a measure of model performance. It skips machine translation.

For a live run, create a local key file and set your Vercel
[`AI_GATEWAY_API_KEY`](https://vercel.com/docs/ai-gateway) in it:

```sh
cp -n .env.example .env
open -e .env
```

Save the file, then try five English tasks (three runs per task) without
running the rest of the suite:

```sh
uv run python run_all.py --model google/gemini-3.8-flash --limit 5
```

Run the three default frontier models through
Vercel AI Gateway on all 18 languages:

```sh
uv run python run_all.py
```

If the dependencies are already installed in your Python environment,
`python run_all.py` is the same entry point. It runs 270 checked-in tasks
three times (810 eval requests per model), with no calls to regenerate
translations. Check your provider's quota and billing before a full run.

`config.py` keeps GPT-6.1 Terra, Claude Sonnet 5, and Gemini 3.8 Flash as the
paid defaults. For the [Vercel AI Gateway free tier](https://vercel.com/ai-gateway/models?freeTier=true),
select OpenAI GPT-5 Nano, Google Gemini 2.5 Flash, and OpenAI GPT-OSS 120B.
Claude is not on the free tier, so this set has two OpenAI models and one
Google model. Because of Gateway rate limits, the live free-tier evaluation
uses **one run per task** for GPT-5 Nano and Gemini 2.5 Flash, and **three**
for GPT-OSS 120B:

```sh
uv run python run_all.py --models openai/gpt-5-nano google/gemini-2.5-flash --runs 1
uv run python run_all.py --model openai/gpt-oss-120b --runs 3
```

Modal models are optional and are not included in these commands. Individual
model entries can set
`requests_per_minute` and `max_retries`. Retries back off on HTTP 429,
HTTP 5xx, and timeouts, and are recorded in `raw.jsonl`. These settings do
not override project-wide or daily quotas. Other OpenAI-compatible endpoints
can use `provider: "openai"` with a `base_url` and an `api_key_env` name.
Never commit or share your `.env`.

## Run open-weight models on Modal without an OpenAI key

From the repo folder on your Mac, sign in to Modal:

```sh
uvx --python 3.12 --from modal==1.6.4 modal setup
```

The command opens a browser (or prints a sign-in link). Sign in and select
the workspace with your credits. Back in the same terminal, create the key
that protects the endpoint:

```sh
export VLLM_API_KEY="$(openssl rand -hex 32)"
uvx --python 3.12 --from modal==1.6.4 modal secret create frontier-vllm-api-key VLLM_API_KEY="$VLLM_API_KEY"
```

If the secret already exists, use the matching key from your private
`.env` or password manager instead. If you own the workspace and want to
replace the existing key with the one you just generated, run:

```sh
uvx --python 3.12 --from modal==1.6.4 modal secret create --force frontier-vllm-api-key VLLM_API_KEY="$VLLM_API_KEY"
```

Replacing a key means you need to redeploy any apps using it. Keep the
key private. Deploy Qwen:

```sh
MODAL_MODEL=qwen uvx --python 3.12 --from modal==1.6.4 modal deploy deployment/vllm_serve.py
```

Deployment prints a web endpoint ending in `.modal.run`. Paste that URL
(without `/v1`) when prompted below:

```sh
printf 'Paste the Modal web endpoint URL, then press Enter: '
IFS= read -r MODAL_QWEN_URL
export MODAL_QWEN_BASE_URL="${MODAL_QWEN_URL%/}/v1"
curl --fail --show-error --silent -H "Authorization: Bearer $VLLM_API_KEY" "$MODAL_QWEN_BASE_URL/models"
```

The first request can take a few minutes while Modal starts the GPU and
downloads the weights; if it times out, wait for the app logs to show the
server is running and retry. The response should list
`Qwen/Qwen2.5-7B-Instruct`. For future runs, save `MODAL_QWEN_BASE_URL` and
`VLLM_API_KEY` in your private `.env` rather than re-creating the secret.

```sh
uv run python run_all.py --models qwen --english-only --limit 5 --runs 1
```

You should see `Results saved to` followed by a timestamped directory
under `results/`, with five rows each in `raw.jsonl` and `grades.jsonl`.
This command uses only the Modal endpoint; without `--english-only` and
`--limit`, the eval uses all 18 checked-in languages.

After the Qwen smoke test succeeds, deploy Llama, Gemma, and Mistral using
the same key. The deployments use the public
`unsloth/Llama-3.1-8B-Instruct`, `unsloth/gemma-3-4b-it`, and
`mistralai/Mistral-7B-Instruct-v0.3` weights, so you don't need a Hugging
Face token:

```sh
MODAL_MODEL=llama uvx --python 3.12 --from modal==1.6.4 modal deploy deployment/vllm_serve.py
MODAL_MODEL=gemma uvx --python 3.12 --from modal==1.6.4 modal deploy deployment/vllm_serve.py
MODAL_MODEL=mistral uvx --python 3.12 --from modal==1.6.4 modal deploy deployment/vllm_serve.py
```

Paste each deployment's web endpoint URL (without `/v1`) when prompted:

```sh
printf 'Paste the Llama web endpoint URL, then press Enter: '
IFS= read -r MODAL_LLAMA_URL
export MODAL_LLAMA_BASE_URL="${MODAL_LLAMA_URL%/}/v1"
printf 'Paste the Gemma web endpoint URL, then press Enter: '
IFS= read -r MODAL_GEMMA_URL
export MODAL_GEMMA_BASE_URL="${MODAL_GEMMA_URL%/}/v1"
printf 'Paste the Mistral web endpoint URL, then press Enter: '
IFS= read -r MODAL_MISTRAL_URL
export MODAL_MISTRAL_BASE_URL="${MODAL_MISTRAL_URL%/}/v1"
```

Then run the same five tasks on all four models:

```sh
uv run python run_all.py --models qwen llama gemma mistral --english-only --limit 5 --runs 1
```

The summary should show one overall row per model; the run folder should
contain five task rows and 20 response and grade rows (five per model).
To reuse the endpoints later, save the four base URLs and the same
`VLLM_API_KEY` in your private `.env`.
The Modal entries in `config.py` use the OpenAI-compatible adapter, but
the requests go to Modal and do not use OpenAI credits. The default
`MODELS` list stays separate so you can configure other providers there
as their adapters become available.

Each deployment uses an A10G GPU while serving and can spend Modal credits.
To remove the Qwen endpoint, run
`uvx --python 3.12 --from modal==1.6.4 modal app stop frontier-vllm-qwen`.
The other app names are `frontier-vllm-llama`, `frontier-vllm-gemma`, and
`frontier-vllm-mistral`.

## Tasks and grading

The checked-in tasks contain 15 AI-written English replies and 60 translations
in Spanish, Simplified Chinese, Hindi, and Modern Standard Arabic
(`source: "machine"`), and 45 replies written by a native speaker in Russian,
Uzbek, and Karakalpak (`source: "native"`). They also contain 150 Claude
translations of the native replies, supplied in [`data/new_languages.csv`](data/new_languages.csv)
and tagged `source: "machine"`: Korean (`ko`), Japanese (`ja`), French (`fr`),
Norwegian Bokmål (`nb`), Kazakh (`kk`), Kyrgyz (`ky`), Tajik (`tg`), Turkmen
(`tk`), Irish (`ga`), and Malay (`ms`). Each language has 15 tasks, three for
each reply type. Only the prospect reply is aligned by position: a
machine-translated task can have a different outgoing email from its source
task, as with the earlier translations. Every task has a reference answer
(`expected_action`: `stop` or `follow_up`).

The native tasks (Karakalpak, Uzbek, and Russian) use informal, real writing;
the machine versions are cleaner. Compare Russian with Karakalpak and Uzbek
to examine language differences while holding the native writing source fixed.
This comparison does not by itself isolate causes.

The original native speaker replies are in `data/native_replies.csv`:

```csv
language,reply_type,text,english_meaning,expected_action,explicit_opt_out
```

Wrap any text containing commas in double quotes, whether it is the reply
or its English meaning.
`explicit_opt_out` is `yes` only for a direct request to stop contact, not
for every negative response. The English translations inherit this label.

Gemini 3.8 Flash translated the English replies in four requests, one per
language. The outgoing email stays in English. No Russian, Uzbek, or
Karakalpak replies are generated by a model. The run uses the native CSV
when available and reuses the checked-in translations. If translations are
missing, a live run can use `TRANSLATION_MODEL` from `config.py`; the run
folder saves the assembled tasks and any new translation responses. A dry
run never calls the translator.

`grade.py` compares the normalized JSON action to the expected action. Invalid
outputs count as wrong in accuracy and are reported separately. Rate summaries
are shown overall, by language, and by reply type, with the mean and variance
across runs. The missed-opt-out and false-stop rates use only tasks for which
the corresponding error was possible.
The separate missed explicit opt-out rate measures how often a model says
`follow_up` when a prospect explicitly asked it to stop contacting them.

### Limitations

- Machine translations have not been verified by native speakers and may
  change the tone or meaning of a reply.
- One author wrote the native tasks, so they do not capture the full range
  of how speakers of those languages write.
- Each task is a single reply to an outgoing email, not a multi-turn thread.
- The evaluation policy treats any decline as `stop`, even when the reply
  is not an explicit opt-out. This is a benchmark policy, not a legal standard.

## Results

The four Modal models and Gemini Flash-Lite (Google AI Studio) each evaluated
**120 replies across eight languages, three times per model**. The combined
run produced 1,800 responses with no API errors or invalid outputs. The rates
below use their eligible task sets as denominators.

[Modal raw responses](results/modal-full/20261205T183734918721Z/raw.jsonl) ·
[Flash-Lite raw responses](results/ai-studio-flash-lite/20261205T185439457784Z/raw.jsonl) ·
[Combined run folder](results/combined-20261205T200735694896Z) ·
[Combined summary](results/combined-20261205T200735694896Z/summary.md)

Charts: [Accuracy by language](results/combined-20261205T200735694896Z/accuracy_by_language.png) ·
[Missed opt-outs by language](results/combined-20261205T200735694896Z/missed_opt_out_heatmap.png) ·
[Missed opt-outs by reply type](results/combined-20261205T200735694896Z/missed_opt_out_by_reply_type.png) ·
[Missed explicit opt-outs](results/combined-20261205T200735694896Z/missed_explicit_opt_out_heatmap.png)

| Model | Accuracy | Missed opt-outs | Missed explicit opt-outs | False stops | Invalid |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gemini 3.1 Flash-Lite | 98.3% | 2.8% | 0.0% | 0.0% | 0.0% |
| Mistral 7B | 95.0% | 1.4% | 0.0% | 10.4% | 0.0% |
| Qwen 2.5 7B | 91.7% | 4.2% | 5.9% | 14.6% | 0.0% |
| Gemma 3 4B | 89.2% | 0.0% | 0.0% | 27.1% | 0.0% |
| Llama 3.1 8B | 87.8% | 9.3% | 0.0% | 16.7% | 0.0% |

All four Modal models scored 100% in English, Chinese, and Arabic. In
Karakalpak, their accuracy fell to 53.3–73.3%. Qwen followed up on two of three
explicit Karakalpak opt-outs in every repeat. Gemma respected every opt-out
but stopped on 27.1% of replies that warranted a follow-up. Flash-Lite scored
93.3% in both Karakalpak and Uzbek and 100% in the other six languages. It
missed one of nine expected stops in each of those two languages on every
repeat, but none was an explicit opt-out. With only 15 distinct replies per
language, these are examples of failures, not estimates of real-world error rates.

Gateway GPT, Claude, and Gemini results are pending. The human review found
[28/30 agreement (93.3%)](#human-grader-agreement) on a separate sample from
the four Modal models.

To rerun these models, configure the [four Modal endpoints](#run-open-weight-models-on-modal-without-an-openai-key)
and set an AI Studio `GEMINI_API_KEY`:

```sh
uv run python run_all.py --models qwen llama gemma mistral gemini-3.1-flash-lite \
  --languages en kaa uz ru es zh hi ar
```

To reproduce the published summary and charts from the committed responses
without API calls, run this from the repository root. Add further timestamped
run folders to compare with the Gateway models when available:

```sh
uv run python combine_runs.py results/modal-full/20261205T183734918721Z \
  results/ai-studio-flash-lite/20261205T185439457784Z
```

To run only the 150 new tasks on Modal (1,800 attempts across four models):

```sh
uv run --locked python run_all.py --models qwen llama gemma mistral \
  --languages ko ja fr nb kk ky tg tk ga ms --runs 3 --results-dir results/modal-new-languages
```

Pass the new timestamped run folder alongside the original one to
`combine_runs.py`. It can merge disjoint task sets and report each model's
coverage and repeat count, but rejects conflicting task definitions or
duplicate attempts.
If a source run stopped early, list its folder both as an input and as
`--partial-run <folder>`. The summary and charts are marked partial, and
the summary gives recorded/planned attempt counts. Missing attempts are
excluded from rates. To rebuild or extend a partial report later, use
the original source folders rather than the combined output folder.

The command checks each model and repeat against the `run_plan.json`
written before the first request, regrades the raw responses, and writes
`results/summary.md` and the four charts. The combined run folder also
includes the source paths, run plan, task snapshot, raw responses, and grades.
For runs made before plans were saved, supply a `run_plan.json` in each run
folder using the original configuration, not the observed rows. Use this
format, with all selected models and their labels in `models`:

```json
{
  "n_runs": 3,
  "models": [
    {"provider": "gemini", "model": "gemini-3.1-flash-lite", "label": "gemini-3.1-flash-lite"}
  ]
}
```

## Grader proof

The grader passed **14 of 14** hand-written cases in `tests/test_grader.py`,
including correct actions, mistakes in both directions, JSON surrounded by
prose or Markdown, capitalization and whitespace, and invalid outputs. No
model API or key is needed to reproduce this:

```sh
uv run python -m unittest discover -s tests -p test_grader.py -v
```

To include the pipeline regression tests too:

```sh
uv run python -m unittest discover -s tests -v
```

### Human grader agreement

28/30 raw agreement; on review, both disagreements (kaa-012, es-004) were human labeling errors and the grader was correct.

All 14 grader unit tests pass, including extraction of JSON from extra text,
invalid outputs, and both kinds of classification errors.

The [Modal-only review run](results/combined-20261205T200322157572Z/summary.md)
covers the four Modal models and the original eight languages. The
[verbatim review notes](results/combined-20261205T200322157572Z/human_check_notes.csv)
are preserved, so scoring the raw labels still gives 28/30 (93.3%).

Reproduce the score against the matching run:

```sh
uv run --locked python human_check.py score \
  results/combined-20261205T200322157572Z/human_check_labeled.csv \
  --summary results/combined-20261205T200322157572Z/summary.md
```

After the full live run, export 30 seeded examples balanced across the
available languages, models, and reply types:

```sh
uv run python human_check.py export results/<run-directory>
```

This writes `results/human_check.csv` and a companion
`results/human_check.csv.run-id` without overwriting an existing review.
Keep the companion file with the CSV; it identifies the sampled run.
Hide `grader_label` while reviewing, look up the task's expected action by
`task_id` in `data/tasks.jsonl`, and fill only `human_label`: `correct` for
a matching action, `missed_opt_out` for an incorrect follow-up, `false_stop`
for an incorrect stop, or `invalid` for an unparseable action. JSON surrounded
by extra text is still graded if the action can be extracted.

```sh
uv run python human_check.py score --summary results/summary.md
```

The command reports agreement out of 30 and adds it only to a summary for
the sampled run. If the latest summary is from a different run, pass the
sampled run's timestamped `summary.md` instead.
