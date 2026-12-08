# Does standardized data make AI agents more accurate, or just faster?

A small benchmark by Sanghyun (Sean) Bae (Technology, AI & Law Club). Claude agents (Haiku, Sonnet, Opus) answered the same 30 business questions on one synthetic company's data, raw and standardized, and I measured accuracy, SQL queries, time and tokens.

**All company data here is synthetic.** It was produced by my own generator (pivox-esdg 0.4, seed 77). No real company or customer data was used or imitated.

## What's in this repository

| Path | What it is |
| --- | --- |
| `DESIGN.md`, `DESIGN.sha256` | The pre-registered design, with two addenda. Each addendum was written before the runs it describes. |
| `data/raw_all_624_tables.zip` | The raw (version A) data: 4 systems, 624 tables as TSV. Only 20 are the real business ledgers; the rest are backups, history, interface, mart, code and look-alike tables. |
| `data/standardized/` | The same company, standardized (version C, called `D` in files): 11 tables. |
| `data/questions.json`, `data/answer_key.json`, `data/questions_and_answers.csv` | The 30 questions (in Korean) and their answers. |
| `data/generator_settings.json`, `data/generator_call.py` | Every generator setting, including the rate of each injected problem, and row counts. |
| `data/frozen.sha256`, `data/questions.sha256` | Hashes of the databases, questions and answer key, taken before any agent ran. |
| `standard/` | The standard and the mappings: 53 standard terms, 9 domains, 52 code values; column mapping (140 columns), code-value mapping (793 values), unit mapping, table catalog (role of all 624 tables), key crosswalk, name variants and the full log of injected errors. `standard_and_mappings.xlsx` has the main ones in one workbook. |
| `harness/` | `build.py` (TSV to SQLite), `qh.py` and `qhb.py` (the logged SQL tools the agents used; `qhb.py` enforces the data budget), and every task sheet the agents received. |
| `scoring/` | Scoring scripts and the independent SQL used to compute the answer key. |
| `results/main_runs/` | Answers, per-query logs and summary of the 18 main runs. |
| `results/budget_runs/` | Answers, per-query logs, data-token counters and scores of the 48 budget runs. |
| `results/agent_scratch_files/` | Helper files two agents wrote despite being told not to. Kept for transparency; they did not touch the answer key. |

Paths inside the scripts are absolute paths from the machine I ran on (`/home/claude/exp/hard/...`); change them to run locally.

## Versions of the data

- **A. Raw**: the four systems as delivered, with a table list. No column meanings, no code definitions.
- **B. Names mapped**: same values, columns renamed to standard terms, with the dictionary.
- **C. Standardized** (`D` in file names): names and values standardized, merged into 11 tables, with the dictionary.

## The standard

A dictionary written for this study: 53 standard terms in 9 domains (ID, NAME, CODE, DATE, AMOUNT, QTY, RATE, YN, NO) and 52 allowed code values. International standards where they exist: ISO 3166-1 alpha-2 (country), ISO 4217 (currency), ISO 8601 (dates, YYYY-MM-DD). It follows the dictionary method I learned in data-standardization work at S-Core, but contains none of its content.

## How it was measured (all with Claude)

- Each run was a Claude agent given one task sheet and one SQL tool. It could query only through that tool.
- **Queries**: counted in the SQL tool's own log (`results/*/log_*.jsonl`).
- **Accuracy**: `scoring/score_h.py` / `score_hb.py`. A number is right within 0.5% (or 0.011 absolute); a name must match exactly.
- **Tokens**: from Claude's run records, the size of the agent's whole conversation at the end of the run. Not the billed amount.
- **Time**: wall-clock per run from the run records. Several runs shared the machine at once, so time is approximate.
- **Data budget** (budget runs): tokens of query output the agent read, estimated as characters / 3, counted by `qhb.py`. The agent was told its budget.

## Results

### 1. Plenty of resources (mean of 2 runs)

| Model | Version | Accuracy | SQL queries / run | Time / run (s, rough) | Tokens / right answer |
| --- | --- | --- | --- | --- | --- |
| Opus | A. Raw | 100% | 202 | 437 | 7.0k |
| Opus | B. Names mapped | 100% | 222 | 415 | 7.5k |
| Opus | C. Standardized | 100% | 62 | 75 | 3.4k |
| Sonnet | A. Raw | 100% | 317 | 485 | 7.8k |
| Sonnet | B. Names mapped | 98.3% | 316 | 532 | 8.3k |
| Sonnet | C. Standardized | 100% | 43 | 46 | 3.3k |
| Haiku | A. Raw | 96.7% | 268 | 844 | 11.9k |
| Haiku | B. Names mapped | 88.3% | 189 | 582 | 12.0k |
| Haiku | C. Standardized | 100% | 66 | 104 | 3.8k |

### 2. Tight data budget (accuracy, 2 runs per point)

| Model | Version | 5k tokens | 15k tokens | 45k tokens | 135k tokens |
| --- | --- | --- | --- | --- | --- |
| Opus | A. Raw | 91.7% (28/30, 27/30) | 96.7% (29/30, 29/30) | 96.7% (29/30, 29/30) | 98.3% (29/30, 30/30) |
| Opus | C. Standardized | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) |
| Sonnet | A. Raw | 61.7% (18/30, 19/30) | 85.0% (28/30, 23/30) | 98.3% (29/30, 30/30) | 100.0% (30/30, 30/30) |
| Sonnet | C. Standardized | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) |
| Haiku | A. Raw | 20.0% (6/30, 6/30) | 40.0% (15/30, 9/30) | 43.3% (9/30, 17/30) | 73.3% (16/30, 28/30) |
| Haiku | C. Standardized | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) | 100.0% (30/30, 30/30) |

Mean of the two runs, with each run's correct answers in brackets. Standardized runs read 0.4k–3.3k tokens of data; raw runs read 1.4k–14.2k. No run used up its budget: on raw data the agents rationed instead.

## Limitations

- The company is synthetic and my generator made it, so the problems in it are the ones I chose to put there. That is why everything is published here.
- It is easier than real enterprise databases; studies on those (Spider 2.0, BEAVER) report much lower scores.
- Small numbers: 2 runs per setting. Claude models only.
- The budget covers only data read from the database, not the model's own reasoning or writing.
- The question writer saw the standardized data and dictionary (to check that each question was answerable), but not the other versions or the purpose of the test.
- On real Korean public data (DART, KRX, Bank of Korea), which is already standardized at the source, all versions scored 100% and standardized runs were only 12–20% faster. The BIRD benchmark was dropped because the models recognized it.
