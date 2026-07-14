# Analysis Code — pMMR LARC Two-Engine Repurposing Study

This directory contains the **data/analysis code** behind
`pMMR_LARC_two_engine_manuscript` — the scripts that build the candidate
tables, apply the safety/deliverability logic, assemble the two shortlists,
and run the permutation null model. **Figure-generation code is intentionally
excluded** — these are the steps that produce the *findings*, not the plots.

Each script was reconstructed from Claude Science artifact lineage: the exact
code cell that produced each output CSV. The docstring at the top of every
script records its output file, its conda environment, and the input
artifacts it consumed (with their lineage version IDs).

## Pipeline (run in order)

| Step | Script | Output | What it does |
|---|---|---|---|
| 01 | `01_master_candidate_table_final.py` | `master_candidate_table_final.csv` | Build the unified 287-drug master candidate table — merge Engine A (pathway-target) and Engine B (kinase-engagement) nominations, apply the 4-way repurposing classification and rectal flag. |
| 02 | `02_master_with_mechanism.py` | `master_with_mechanism.csv` | Annotate each candidate drug with its mechanism/target class. |
| 03 | `03_convergence_annex.py` | `convergence_annex.csv` | Identify cross-engine convergence — drugs nominated by both engines and the shared resistance targets they meet at. |
| 04 | `04_REVISION_master_candidate_table_safety.py` | `REVISION_master_candidate_table_safety.csv` | Attach the FDA-label safety classification (boxed warnings, Grade >=3 organ-system toxicity) to every candidate. |
| 05 | `05_REVISION_master_candidate_table_deliverability.py` | `REVISION_master_candidate_table_deliverability.csv` | Attach the deliverability annotation (route/modality — can the agent reach a rectal tumor). |
| 06 | `06_REVISION_safety_tiers.py` | `REVISION_safety_tiers.csv` | Derive the ordinal safety tiers used to rank candidates within each track. |
| 07 | `07_REVISION_deliverability_annotation.py` | `REVISION_deliverability_annotation.csv` | Deliverability gate — flag agents that cannot reach a rectal tumor (ocular, hepatic-siRNA, etc.). |
| 08 | `08_REVISION_track1_with_safety_tiers.py` | `REVISION_track1_with_safety_tiers.csv` | Assemble Track 1 (neoadjuvant-therapy combination sensitizers), safety-ranked. |
| 09 | `09_REVISION_track2_with_safety_tiers.py` | `REVISION_track2_with_safety_tiers.csv` | Assemble Track 2 (novel monotherapy candidates), safety-ranked. |
| 10 | `10_REVISION_engineB_51kinase_panel_provenance.py` | `REVISION_engineB_51kinase_panel_provenance.csv` | Engine B provenance — the 51 colorectal-relevant kinases and measured-engagement thresholds. |
| 11 | `11_REVISION_nullmodel_dependency_test.py` | `REVISION_nullmodel_dependency_test.csv` | Permutation null model — test whether the resistance anchor is more CRC-selectively essential than 1,000 size-matched random gene sets (DepMap). |
| 12 | `12_REVISION_safety_coverage_probe.py` | `REVISION_safety_coverage_probe.csv` | Grade >=3 organ-system toxicity coverage probe across the shortlist drugs. |

## Data inputs

The scripts read from a `data/` directory (paths were rewritten from absolute
artifact paths to `data/<filename>` for portability). Inputs fall into two
groups:

1. **Public source data** — retrieved from the 11 public resources listed in
   the top-level README (GEO GSE209746, KiRHub, GDSC2, PRISM, DepMap 24Q4,
   LINCS L1000, FAERS, FDA labels, ClinicalTrials.gov, cBioPortal, MSigDB).
2. **Intermediate cache files** (`*.json`, `*_v1.csv`) — API-fetch snapshots
   and prior-step outputs generated during the analysis (e.g.
   `faers_raw_287.json`, `drug_label_sections.json`, `nullmodel_results_v2.json`).
   These are the cached results of live API calls (FAERS, openFDA labels,
   ClinicalTrials.gov) made during the original run.

> **Note on reproducibility.** Because several steps consumed live-API snapshots
> cached mid-analysis, running a script top-to-bottom requires the corresponding
> `data/` files to be present. The docstring in each script lists exactly which
> inputs it needs. The scripts are provided as the faithful, auditable record of
> how each result was computed — not as a turnkey one-command pipeline.

## Environment

All steps ran in Python (pandas, numpy, scipy). See the top-level
`requirements.txt`.
