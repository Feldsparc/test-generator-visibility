# When Should a Test Generator See the Code? Expected Outputs and Failure Reports in Two Language Models

**Terry Tata** · Independent Researcher · [ORCID 0009-0009-8547-7572](https://orcid.org/0009-0009-8547-7572) · [alphaXiv profile](https://www.alphaxiv.org/@terry-tata)

Research manuscript · [Supplement](supplement/supplement.pdf) · [Replication archive](replication/test-generator-visibility.zip) · [Citation](CITATION.cff)

When should a test-generating language model see the candidate implementation? This replication archive accompanies an empirical study across two local open-weight language models (Qwen3.5-9B and Gemma-3-12B-IT) on human-authored Python benchmark tasks, combining a preserved v1 baseline (28 tasks, 56 faulty and 28 valid implementations, 724 archived calls) with a preregistered multi-model v2 study on 35 EvalPlus MBPP+ tasks (50 fixed fault-exposing inputs, 35 provisional valid implementations, 37 matched-control v1 mechanism cases across 36 task-input pairs, and 1,914 archived calls; 2,638 authenticated single-packet records in total).

## Reproduce offline

Install CPython 3.9 or later with the standard library. From the repository root, run

~~~sh
python3 -IBS reproduce.py
~~~

Use a writable temporary directory. No package installation, network access, inference or credentials are needed.
The command verifies the [SHA-256 manifest](manifest.json) and runs in a fresh extraction.
For integrity alone add `--check`. See [terms and attribution](NOTICE.md) before using or sharing the materials.

## Main empirical findings

**Expected-output accuracy on 50 fixed fault-exposing inputs (35 MBPP+ tasks).** Showing an incorrect implementation degraded expected-output accuracy relative to all three matched controls on both models (exact two-sided task sign-flip permutation tests):

| Prompt condition | Qwen3.5-9B | Gemma-3-12B-IT |
| --- | ---: | ---: |
| Incorrect implementation shown | 38.0% (19/50) | 44.0% (22/50) |
| No implementation shown | 86.0% (43/50), p = 9.06e-6 | 66.0% (33/50), p = 0.00739 |
| Correct implementation shown | 90.0% (45/50), p = 2.50e-6 | 92.0% (46/50), p = 2.56e-5 |
| Unrelated implementation (length-matched) | 92.0% (46/50), p = 2.38e-7 | 72.0% (36/50), p = 0.00500 |

The right-versus-wrong implementation advantage remained below p = 0.025 across all 32,768 one-case-per-task selections, all 6,545 any-three-task deletions, all 64 subsets of six contract-flagged tasks, and exclusion of all eight tasks whose valid-alternative control was alpha-renamed or identical to the reference (+52.5 percentage points on both models, n = 40). By contrast, Gemma's no-code-versus-wrong-code contrast was sensitive to task exclusion: dropping the three tasks with valid-versus-reference disagreements (`Mbpp/129`, `Mbpp/643`, and `Mbpp/725`) raised its p-value from 0.00739 to 0.0386, exceeding the 0.025 family threshold.

**Free-input fault detection and single-report delivery.** Neither model satisfied the preregistered joint free-input purchase rule (`H8-new`: higher equal-weight utility `U1` and lower false-alarm rate over `VV_first`), and Gemma showed low visible trigger yield (`5/50` sound detections for `V1`). In exploratory conditional re-testing of `V1` failure alerts, blind confirmation retained **16 of 18** sound Qwen reports (cutting bad-faulty alerts from 6 to 1 and valid false alarms from 6 to 1), whereas visible confirmation retained **4 of 18** (p = 0.00049); on Gemma, blind confirmation retained **5 of 5** versus **3 of 5** for visible confirmation (p = 0.50). Across all 27 keep/omit/reclassify assignments of the three disputed valid implementations (`Mbpp/129`, `Mbpp/643`, `Mbpp/725`), blind confirmation beat `VV_first` in 15/27 assignments on Qwen (`all-reclassify` difference `1/848`) and 27/27 on Gemma.

## What the command checks

The command verifies [manifest.json](manifest.json), unpacks the archive into a clean temporary directory, runs all eight offline stages of `replay_v2.py`, and finishes with standalone [checks.py](checks.py):

1. Schema and path audit of the 28-claim index (`paper/v2/claims_v2.csv`) and SHA-256 prompt/receipt authentication across all 9 archived collections (2,638 slots total).
2. Exact rational proofs in `theory.py` and `v2/theory_v2.py` (including the 99%-accuracy counterexample `3999596030199/4000000000000` and single-report bookkeeping threshold) plus power-simulation sanity checks.
3. Independent rerun of the v1 single-report delivery and sensitivity audit (`v2/v1_exploratory_audit.py`).
4. Independent rerun of the v2 exploratory audit (`v2/v2_exploratory_audit.py`), covering exact permutation p-values, scope reconciliation, 8,820 rational boundary checks, contract probes and 633 legal Phase 1 checks, expanded stress tests (32,768 / 6,545 / 455 / 64 scenarios), 27 candidate dispositions, and exploratory visible confirmation.
5. Raw re-scoring and summary checks for Experiment A (338 slots across both models), Experiment B (1,420 slots across both models), and the preserved v1 evaluation (616 slots).
6. Programmatic paper asset verification (`paper/v2/build_v2_assets.py --verify`) and independent checks in [checks.py](checks.py) computed directly from the scored slot records without importing the study's analysis modules.

Full replay runs in roughly 4–5 minutes using only CPython 3.9+ and the standard library; pass `--check` to `reproduce.py` for immediate SHA-256 verification alone. Inside an extracted archive, `python3 -B replay_v2.py --quick` verifies claims, all 2,638 receipts, proofs, and programmatic assets in seconds, and `python3 -B replay_v2.py --pdf` optionally rebuilds the TeX sources offline when a local `pdflatex`/`bibtex` or cached `tectonic` installation is available. No model weights, runtime binaries, or network calls are required.

## Scope and limits

The experiments cover two quantized local open-weight models (`Qwen3.5-9B` and `Gemma-3-12B-IT`) on single-function Python benchmarks with JSON-serializable inputs and outputs. Results do not establish how larger proprietary models, multi-file codebases, or iterative debugging agents behave.

**Pending independent human specification adjudication.** Blinded independent human adjudication covering 51 of the 63 evaluation tasks—including the three provisional valid-versus-reference disagreements (`Mbpp/129`, `Mbpp/643`, `Mbpp/725`) and three contract-admitted reference exceptions (`Mbpp/611`, `Mbpp/644`, `Mbpp/736`), plus an optional 14-task HumanEval+ extension—remains **pending** prior to journal submission. Replaying this archive verifies the archived computations and sensitivity bounds; it does not substitute for human specification adjudication.

This companion repository excludes the unpublished manuscript PDF, model weights, runtime binaries, and private internal records. See [supplement/supplement.pdf](supplement/supplement.pdf) for the separately typeset technical supplement accompanying this replication archive.

## Contributions

Terry Tata conceived the study, directed the experimental design and revisions, and reviewed the methods, analyses, and manuscript. Google Gemini assisted with benchmark construction, experimental harness engineering, statistical analysis, and manuscript drafting. Anthropic Claude conducted independent fresh-context audits of the designs, code, proofs, and manuscript revisions. Owner-commissioned AI-assisted technical reviews (v1 through v3) contributed exploratory single-report delivery formulations, contract-probe checks, stress-test specifications, and the exploratory visible-confirmation comparison, all independently reproduced in `v2/v2_exploratory_audit.py`. Qwen3.5-9B and Gemma-3-12B-IT were the experimental subjects.

## Version

[Replication v1.0.0](RELEASE.md) · Research manuscript. No peer-reviewed publication is claimed.
