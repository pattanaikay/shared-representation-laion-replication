# Upstream inventory

This is the Phase 1A routing record for the clean checkout at the commit in [`upstream.lock`](upstream.lock). The `derivatives/` directory is not populated locally; its contents are available from the upstream Figshare archive. No upstream source file is copied or modified.

| Reusable unchanged | Needs wrapper | NSD-specific | Not needed for the Phase 1A smoke test |
| --- | --- | --- | --- |
| `convergence/metrics/metrics_rsa.py`, `metrics.py`, `metrics_cca.py`, `metrics_cka.py` for RDM/RSA/CCA/CKA; `convergence/alignment.py`, `operations.py`, `permutations.py`, and `power_law.py` for alignment and resampling; `convergence/network.py` for connectivity; `convergence/plotting.py`, `figures.py`, and `figures_utils.py` for figures; `derivatives/README.md` as the derivative manifest; `5_notebooks/14_inter_vs_within_rsa.ipynb` once the derivative archive is present. | `5_notebooks/*` uses relative `../derivatives` and `../figures` paths; run from its expected directory or wrap its data/output roots. `2_model_extraction/1_extract_vision_features.py` and `3_extract_language_features.py` need a portable feature/data root and pinned model revisions. `3_alignment/*` needs the same data-root and output wrapper before use in the replication pipeline. | `convergence/nsd.py`; `1_dataset_preparation/1_nsd_check_dataset.py`, `2_nsd_create_indexes.py`, `4_nsd_organize_betas.py`; `3_alignment/1`-`6` NSD alignment scripts; `2_model_extraction/* --dataset nsd`; `derivatives/nsd/*`; raw NSD paths, betas, and trial indexes. | `15b_miniature_shifted_strategy.ipynb` is synthetic/toy only. BOLD5000 and THINGS preprocessing/alignment (`1_dataset_preparation/5`-`6`, `3_alignment/7`-`8`, `5_notebooks/10`-`11`), legacy controls under `4_other_alignments/legacy`, revision-only `6_revision`/`7_revision`, and full model extraction are outside the first derivative-only check. |

## Selected notebook

Use [`5_notebooks/14_inter_vs_within_rsa.ipynb`](external/shared-representations/5_notebooks/14_inter_vs_within_rsa.ipynb) as the first smoke test. It needs only:

- `derivatives/metadata/hcp.csv`
- `derivatives/nsd/rsa_subject_subject_alignment_shift_1_joined.parquet`
- `derivatives/nsd/rsa_subject_subject_alignment_shift_1_separated.parquet`

It aggregates diagonal within-subject and cross-subject RSA, fits the notebook's power-law relationship, and creates the corresponding cortical figures. It does not load raw NSD images, BOLD, or GLMsingle time-series data.
