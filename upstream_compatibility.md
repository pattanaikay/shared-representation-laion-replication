# Upstream compatibility audit

Audited: 2026-09-06  
Pinned upstream commit: `c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5`

The upstream checkout remains unmodified. This is a decision record, not a port: the Phase 1 derivative-only result uses the original notebook and its precomputed tables unchanged.

| Assumption | Upstream evidence | Decision | Replication boundary |
| --- | --- | --- | --- |
| NSD data root | `convergence/nsd.py:45,62-81` reads `NSD_DATASET` or an explicit `base_dir`. | **Configuration; no upstream change.** Set `NSD_DATASET` only for scripts that require raw NSD-style inputs. | Shared replication entry point owns the LAION data root. |
| Derivative notebook paths | `5_notebooks/14_inter_vs_within_rsa.ipynb` reads `derivatives/metadata/hcp.csv` and the joined/separated shift-1 parquet files relative to the checkout. | **Wrapper.** Run from the upstream root with derivative inputs placed under its ignored `derivatives/` tree; do not edit the notebook. | Phase 1D launch command supplies the working directory and data placement. |
| Subject count | `3_alignment/1_rsa_nsd_subject_subject_alignment.py:492` and `2_rsa_nsd_subject_model_alignment.py:452` set `n_subjects = 8`. | **Configuration.** Future LAION calls iterate the frozen LAION participant list, never this upstream constant. | Shared replication manifest owns participant selection. |
| Shared-trial count | `1_rsa_nsd_subject_subject_alignment.py:493` fixes permutation length at 3,000; `2_rsa_nsd_subject_model_alignment.py:420` defaults to 750. | **Configuration.** Derive the count from the frozen manifest and record it with each permutation set. | Shared replication permutation entry point. |
| Repetition rule | `convergence/nsd.py:497-525` and `1_rsa_nsd_subject_subject_alignment.py:176-205` rotate a three-repeat NSD index with `(repetition + shift) % 3`. | **No upstream reuse for LAION.** Keep Phase 1's original shift-1 tables untouched; implement the frozen first-four chronological LAION rule only in shared replication code. | Shared replication trial-manifest builder. |
| Device | `1_rsa_nsd_subject_subject_alignment.py:88`, `2_rsa_nsd_subject_model_alignment.py:64`, and `convergence/feature_extraction/lvm.py:56,86` assume CUDA. | **Wrapper/configuration.** Select and log the device at the replication entry point; no Colab-specific branch in upstream. | Shared replication runner. |
| Machine-specific model path | `2_rsa_nsd_subject_model_alignment.py:120` fixes `/mnt/tecla/Results/convergence/features/nsd/all`. | **Wrapper/configuration.** Pass a LAION feature root through the replication runner; do not copy this script unless later work requires it. | Shared replication runner. |
| Parcel count and atlas | Both alignment scripts use 180 joined or 360 separated ROIs (`1_rsa...:243-252`; `2_rsa...:162-171`). `convergence/nsd.py:161-164` names HCP-MMP masks. | **Wrapper/configuration.** Generate and validate LAION HCP-MMP masks outside upstream: 180 primary, 360 robustness. | Shared replication atlas module. |
| Caption selection | `convergence/feature_extraction/lvm.py:44-49` writes feature names with `caption_idx=None`; it does not choose a caption. | **No change upstream.** The frozen human `caption_idx = 1` is chosen by the shared LAION manifest before text extraction. | Shared replication trial-manifest builder. |
| Attribution/copying | No upstream file is needed for the Phase 1 derivative run beyond the pinned checkout. | **No copied-and-attributed function.** If copying becomes necessary, add the existing MIT notice and source attribution first. | Repository source tree, outside `external/`. |

## Guardrail

Do not add atlas, participant, repetition, or caption logic to `external/shared-representations`. The derivative-only notebook remains an upstream verification target; all LAION-specific choices live in the shared replication code once that code is introduced.
