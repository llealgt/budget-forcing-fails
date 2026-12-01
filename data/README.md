# Per-answer tables

One Parquet file per experiment, one row per generated answer. No generated text is included; `text_len` and `text_md5` identify the generation each row was derived from.

| File | Rows | Experiment |
|---|---|---|
| `main.parquet` | 385,600 | E1 main sweep |
| `answer_only.parquet` | 62,146 | E1 capped traces re-answered under the s1 "stop and answer" step |
| `budget_sweep.parquet` | 9,360 | E2 budget sweep |
| `answer_only_budget.parquet` | 2,502 | E2 capped traces re-answered |
| `s1_exact.parquet` | 840 | E3 exact s1-32B replication |
| `s1_replication.parquet` | 2,880 | E3 earlier large-budget replication runs |
| `gpu_followup.parquet` | 6,180 | E5 nested follow-up |
| `ablations.parquet` | 7,280 | E6 position and context ablations |
| `ablations_s1.parquet` | 1,500 | E6 the same for s1-32B |

## Columns

**Condition.** `model`, `dataset`, `sample_id`, `temperature`, `seed`, `ground_truth`, and the forcing setting: `bf_level` / `level` (number of forced continuations), `continuation_token` / `cont` (the appended string), `max_tokens_cap` / `cap` / `budget` (thinking cap), `injection_strategy` / `strategy`, `phase`, `kind`.

**Generation.** `thinking_tokens` / `cum_think_tokens`, `answer_tokens`, `total_tokens`, `natural_stop` (the model closed its thinking by itself), `hit_token_cap` / `hit_cap` (thinking ended at the cap), `n_interventions` / `n_interv`, `forced_answer`, `engine_version`.

**Grades from the experiment pipeline.** `stored_predicted`, `stored_correct` (also `correct_int`): the answer and grade written when the generation was produced. In the `answer_only*` tables: `pred_forced`, `correct_forced`.

**Grades from the independent re-scoring** (Section 4.6 of the paper; a separately written extractor). `strict`: answer taken only from the answer region. `lenient`: last stated answer anywhere, including the thinking text. `answer_explicit`: the answer region contains an explicit final answer. `has_answer_region`. Columns ending in `_cand` hold the extracted candidate, `_how` the rule that matched. `sc_*` and `sc1_*` are the same scorers applied to a named text field.

**Text statistics.** `text_len`, `text_md5`, `prefix_md5`, `rep4` (share of repeated 4-grams), `n_wait_lines`, `n_hmm_lines`, `n_actually_lines`, `repetition_score`, `max_ngram_repeat`, `backtrack_count`, `mangled`.

**Provenance.** `exp`, `file` (the result file the row came from).

## Notes

- The paper's statistics were computed in the analysis notebooks from the full generations, with the scorers described there. These tables allow the paired analyses to be re-run on the stored and re-scored grades; small differences from the paper's numbers can arise where a notebook applied a different scorer.
- `main.parquet` lacks 800 of the 386,400 answers.
- Model names are Hugging Face repository names. The AWQ entries are 4-bit quantised copies used in E1 and E2.
