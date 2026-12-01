# When Budget Forcing Fails

Code, notebooks and per-answer data for the paper
**"When Budget Forcing Fails: Forced 'Wait' Extensions Add Little Beyond the Token Cap and Run-to-Run Noise"** (Luis Leal, 2026).

Budget forcing (introduced with s1) caps a reasoning model's thinking at a token budget and extends it by suppressing the end-of-thinking delimiter and appending "Wait". The paper measures how large the extension effect is and how much of what single runs show is run-to-run noise.

## Contents

| Path | What it is |
|---|---|
| `paper/` | LaTeX source, bibliography, figures and PDF. `make_figures.py` redraws every figure; each plotted number carries a comment naming the notebook cell it was copied from. |
| `notebooks/` | The Colab notebooks that ran and analysed each experiment, with their saved outputs. |
| `data/` | One table per experiment with one row per generated answer: condition, token counts and grades. See `data/README.md`. |
| `requirements/` | Environment pins for the local quantisation notebook. |

## Experiments and where they live

| Paper | Experiment | Run notebook | Data table |
|---|---|---|---|
| E1 | Main sweep: 6 reasoning + 3 control models, 5 benchmarks, 0–6 forced continuations, cap 8,192 | `notebooks/01_main_experiment/main_experiment.ipynb` | `main.parquet`, `answer_only.parquet` |
| E2 | Budget sweep | `notebooks/04_budget_sweeps/budget_sweep.ipynb` | `budget_sweep.parquet`, `answer_only_budget.parquet` |
| E3 | Exact s1-32B replication (unquantised, repeated sampled runs) | `notebooks/03_s1_replication/s1_exact_replication.ipynb` | `s1_exact.parquet`, `s1_replication.parquet` |
| E4 | Re-analysis of the s1 authors' released outputs | `notebooks/03_s1_replication/s1_reference_compare.ipynb`, `s1_reference_part2.ipynb` | public: <https://huggingface.co/datasets/simplescaling/results> |
| E5 | Nested follow-up: s1-32B, 150 competition problems, 4 runs | `notebooks/05_ablations/gpu_followup.ipynb` | `gpu_followup.parquet` |
| E6 | Ablations: injection position, context cuts | `notebooks/05_ablations/ablations.ipynb`, `ablations_s1.ipynb` | `ablations.parquet`, `ablations_s1.parquet` |

All statistics in the paper are computed in `notebooks/06_final_analysis/final_analysis.ipynb` and `flip_accounting.ipynb`. The integrity checks (extraction audit, placebo check, truncation check) are in `notebooks/02_integrity_checks/`.

## Reproducing

- **Figures:** `cd paper && python3 make_figures.py` (numpy and matplotlib only).
- **PDF:** `cd paper && pdflatex main && bibtex main && pdflatex main && pdflatex main`.
- **Experiments:** the notebooks expect Google Colab with Drive mounted at `/content/drive` and write to `MyDrive/bf_*` folders. Set `HF_TOKEN` yourself (for example as a Colab secret); tokens were removed from the notebooks and appear as `REDACTED_TOKEN`. The 32B models need a GPU with at least 80 GB of memory in bfloat16.

## What is and is not included

- The tables in `data/` hold grades and metadata, not the generated text. The full generations are several gigabytes and are not in this repository.
- The analysis notebooks read the full generations, so re-running them end to end needs those files. Their saved outputs show every number the paper reports.
- The main-sweep table has 385,600 of the 386,400 answers; 800 rows were not recovered when the table was built.

## Licence

Code and notebooks: MIT (`LICENSE`). Data tables, paper text and figures: CC BY 4.0 (`LICENSE-DATA`). The benchmarks (GSM8K, MATH, AIME, HMMT, ARC, MMLU-Pro) and the models keep their own licences.

## Citation

```
@misc{leal2026budgetforcing,
  author = {Luis Leal},
  title  = {When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise},
  year   = {2026},
  note   = {arXiv preprint}
}
```
