# Harder synthetic benchmark — pre-registered design (written before any data or results)

Goal: make the synthetic companies closer to published descriptions of real enterprise data
(large schemas of 1,000+ columns, many look-alike tables, cryptic names, codes written many ways,
business rules), then re-test how much standardization helps Claude agents.

## Data (pivox-esdg engine, new seed 77)
- 4 systems (CRM, ERP_A, ERP_B, SCM); 2,000 customers, 400 products, 120 vendors, 8 orders per customer.
- 600 extra tables around the 20 core tables; 50% of them look like core tables but must not be used.
- Cryptic column names: name_noise_rate 0.35. Codes written another way: code_variant_rate 0.25.
- Amounts in thousands in 50% of ERP_B tables. 30% of code groups have a local code table.
- Recoverable quality problems only (whitespace/case, date formats, duplicate rows, name typos), rate 0.05,
  so every question stays answerable from the raw data in principle.

## Questions
- 30 business questions written by a separate agent that does not know the test conditions.
- It sees the standardized data and the dictionary only to make sure questions are answerable.
- Gold answers computed twice, independently (my SQL and a separate auditor agent). Questions where they
  disagree are dropped before any model run. Questions, gold and databases are hashed before runs.

## Conditions (same prompt and scorer for all)
- A Raw: local tables as delivered + table list.
- B Names mapped: same values, columns renamed to standard terms with meanings (dictionary given).
- D Fully standardized: engine's clean standardized tables + dictionary.

## Runs and scoring
- Claude Haiku, Sonnet, Opus x A/B/D x 2 runs = 18 runs.
- Correct if within 0.5% (or 0.011 absolute) for numbers; exact name match for text.
- Report every run, including ones that look odd. No questions changed after runs start.

## Addendum (written before any budget run): accuracy under a data-token budget
- Same data, questions and gold as above (hashes in data/frozen.sha256). Conditions A (raw) and D (standardized).
- Budget on the tokens of query output the agent reads, estimated as characters / 3, cumulative per run:
  5k, 15k, 45k, 135k (x3 steps, chosen without looking at how much data earlier runs read).
- The agent is told its budget. When it runs out, queries return nothing but a notice; it must submit what it has.
- Haiku, Sonnet, Opus x A/D x 4 budgets x 1 run = 24 runs. Same scorer. Report the full curve.

## Addendum 2 (written 2026-12-08 19:56 KST, before any round-2 run): repeat of the budget runs
- Reason: round 1 had 1 run per point. Repeat all 24 budget runs once, unchanged (same task files, runner, budgets, scorer).
- Run IDs end in _r2 (e.g. hb_A_haiku_5k_r2). Report both runs per point and their mean; no run is dropped.
