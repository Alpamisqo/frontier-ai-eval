# Hearing No

Can an AI sales assistant respect a prospect's opt-out, whether it is direct,
polite, or indirect? Can it still follow up when a prospect is interested or
explicitly asks to be contacted later?

Missing opt-outs can expose companies to legal and reputational risk under
rules such as CAN-SPAM and the GDPR. Stopping when a prospect wants to hear
more can lose a sale. This is a model behavior check, not a legal compliance
assessment.

## Run it

From the repo folder with [uv](https://docs.astral.sh/uv/getting-started/installation/)
installed, try the complete pipeline without sending any requests to a model API:

```sh
uv run python run_all.py --dry-run
```

Open `results/summary.md` for the latest summary. Each timestamped run folder
under `results/` also contains the task snapshot, raw responses and metadata,
grades, and its own summary. The dry run uses canned responses; its numbers
are not a measure of model performance.

For a live run, create a local key file and set `OPENAI_API_KEY` in it:

```sh
cp -n .env.example .env
open -e .env
```

Save the file, then run:

```sh
uv run python run_all.py
```

If the dependencies are already installed in your Python environment,
`python run_all.py` is the same entry point. By default it makes 15 model
requests (five tasks, three runs, one model) and may cost money. The model list
and settings are in `config.py`. Never commit or share your `.env`.

## Tasks and grading

This first checkpoint has five synthetic, AI-written English replies, one
per reply type. All are labeled `source: "machine"`. Other languages have
not been added, and there are no live model results yet.

`grade.py` compares the normalized JSON action to the expected action. Invalid
outputs count as wrong in accuracy and are reported separately. Rate summaries
are shown overall, by language, and by reply type, with the mean and variance
across runs. The missed-opt-out and false-stop rates use only tasks for which
the corresponding error was possible.

Five English examples verify the pipeline, not multilingual robustness or
real-world compliance. Charts are planned for a later checkpoint.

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
