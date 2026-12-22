# Confirmatory Analysis Specification: Two-Route Scene Perception Replication (LAION-fMRI)

- **Target Study:** Marcos-Manchón, P., & Fuentemilla, L. (2026). *Shared representations in brains and models reveal a two-route cortical organization during scene perception*. Communications Biology, 9:950. DOI: `10.1038/s42003-026-10169-0`
- **Source Code Baseline:** `memory-formation/shared-representations` (Git HEAD `c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5`; Zenodo `10.5281/zenodo.19581037`; Figshare `10.6084/m9.figshare.30753239`)
- **Pre-registration Status:** Frozen on 21 Dec 2026 — **zero LAION-fMRI confirmatory results inspected prior to commit**
- **Deadlines:** Replication report: 15 Feb 2027 (AoE) | Board review: 31 Mar 2027 | Final revised report: 30 Apr 2027

---

## 0. Precedence & Provenance Rules
1. Accepted re:vision proposal + Board-notified pre-registration amendments (`decision_log.md`).
2. Published 2026 *Communications Biology* paper (supersedes arXiv v2 prose).
3. Archived authors' code at commit `c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5`.
4. Official re:vision and LAION-fMRI dataset documentation.
5. Any test added or modified after viewing LAION-fMRI results bearing on it is permanently tagged **POST HOC** in `decision_log.md`.

---

## 1. Frozen Dataset, Stimuli & Trial Manifest (`trial_manifest.parquet`)

### 1.1 Cohort & Stimulus Pools
- **Participants:** All 5 released subjects (`sub-01`, `sub-03`, `sub-05`, `sub-06`, `sub-07`), 30 main sessions each. Supplemental sessions are excluded from all primary analyses.
- **Primary Shared Pool (Findings 1, 3, 4):** 1,121 shared non-OOD images (641 `LAION-natural`, 240 `THINGSplus`, 240 `NSD/MS-COCO`). The 371 OOD images are strictly excluded from primary replication.
- **Primary Subject-Specific Pool (Finding 2):** All 5,833 regular non-OOD images per subject (1,121 shared + 4,712 subject-specific), analyzed session-wise across 30 sessions.

### 1.2 Repetition Rule & Controls (A6, C4, C5)
- Sort trials chronologically by `(participant, image_id, session, run, beta_idx)`.
- **Primary selection:** First 4 chronological repetitions for 12-repeat images; all 4 repetitions for 4-repeat images.
- **Cross-subject pairing:** Cyclic shift `r -> (r + 1) mod 4`.
- **Incomplete-repeat assertion (C5):** Exclude only images lacking 4 valid repetitions in any participant; assert at most 1 shared non-OOD image drops (`sub-03`'s single 4-repeat image with 3 showings, unless OOD).
- **Predeclared sensitivity (C5):** Exclude all images with any incomplete repeats across the full design.
- **Predeclared timing control (C4):** Plot session-number distributions by stimulus source for retained trials; run a `same-session` binary RDM control and a session-matched repetition subset sensitivity check.

### 1.3 Atlas & ROI Space (A3)
- **Primary Atlas:** HCP-MMP1.0 `fsaverage` annotations -> `mri_surf2surf` -> participant `fsnative` -> native T1w beta grid (`mri_surf2vol` / `mri_label2vol`). Retain `mni_to_functional.sh` strictly for 180/360 parcel label numbering.
- **Bilateral Pooling:** Unite homologous left- and right-hemisphere voxels into **180 bilateral ROIs** prior to RDM computation (not post-hoc averaging of 360 unilateral statistics). Intersect with finite valid-beta masks and record the minimum valid-voxel threshold before inspecting results.
- **Anatomical QC Gate:** Visual overlays on native anatomy + quantitative Dice/overlap QC table against LAION's released functional localizers (`Ventral <-> PPA`, `LOTC <-> EBA/pSTS-faces/MT+`, `EVC <-> laion-EVC`).
- **Frozen Parcel Definitions (verified from paper Fig. 2 & Fig. 4A, `04_rsa_connectivity.ipynb` cell 11):**
  - **EVC (4):** `V1, V2, V3, V4`
  - **Ventral Hub (6):** `VMV1, VMV2, VMV3, PHA1, PHA2, PHA3`
  - **LOTC Hub (6):** `V4t, FST, MST, MT, TPOJ2, TPOJ3`
  - **Candidate Lateral Bridge (6, for F3):** `LO1, LO2, LO3, PIT, PH, FFC`
  - **Fixed NSD Top-30 Subgraph:** `V1, V2, V3, V4, V8, V3A, V3B, V3CD, VVC, VMV3, VMV2, VMV1, PHA1, PHA2, PHA3, IP0, PGp, DVT, LO3, LO2, PIT, LO1, FFC, PH, TPOJ3, V4t, FST, MST, MT, TPOJ2`

### 1.4 Preprocessing, Scaling & Model Panel (A2, A4, C3)
- **Primary Beta Preprocessing:** Exact authors' `GLMsingle TYPED` handling with **no within-session z-scoring**; quantile clipping at `q = 0.003` for RSA (`compute_flat_rdm` / `create_rdm`, followed by L2 row normalization `F.normalize(betas, dim=1)`) and `q = 0.03` for KMCCA (`prepare_betas`). Dissimilarity: `1 - Pearson r`; RSA: Pearson `r` between upper triangles (`create_flat_normalize_rdm`: mean-centered and L2-normalized).
- **Predeclared Top-Tier Sensitivities (C3 + re:vision FAQ):**
  1. Within-session per-voxel z-scoring prior to RDM computation.
  2. Image-averaged betas (1 pattern per image) alongside shifted single-trial RDMs.
- **Model Panel (A2):** Exact **31 models** from `derivatives/metadata/models-info.csv` and Table 1 (17 vision: ViT AugReg [4], CLIP [3], CLIP-ft-12k [3], DINOv2 [4], MAE [3]; 14 language: BLOOMZ [5], Gemma-2 [2], OpenLLaMA [3], HuggyLLaMA [2], Llama-3/3.1 [2] — excluding `Llama-2-7b` and `Llama-2-13b`).
- **Language Input:** LAION human caption `caption_idx = 1` (mapping cleanly to the single canonical human caption; note authors' script default `caption_idx=0` is zero-indexed for MS-COCO).
- **Precision Gate:** Verify `fp16` model activations match `fp32` RSA within `< 1e-4` max absolute delta in the pilot before full-panel extraction.

---

## 2. Positive Control & Cross-Dataset Bridge

### 2.1 C1 — NSD Positive Control & Power Calibration (Run First)
1. Reproduce the published NSD headline numbers from Figshare derivatives (`10.6084/m9.figshare.30753239`).
2. Run Tests 3A and 3B on `roi_rsa_connectivity_NSD_mmp-joined_correlation-correlation_shift1_asymmetric.parquet` to verify and lock the exact Fork-vs-Chain operationalization (direct vs. intermediate lateral bridge) across all 8 NSD participants.
3. Downsample NSD to 5 subjects and LAION-matched trial/image counts across repeated draws to calibrate empirical detection power (`>= 80%` threshold for B1).

### 2.2 C2 — Same-Image 240-NSD Cross-Dataset Bridge (Signature Analysis)
1. Visually verify image identities and crops for the 240 shared `NSD_special1000_*` images against NSD's shared 1,000.
2. Compute IS-RSA and 30x30 connectivity on those 240 images: within-NSD, within-LAION, and **between NSD and LAION participants**.
3. Compare against repetition- and size-matched (`n = 240`) subsamples of `LAION-natural` and `THINGSplus` to separate acquisition/cohort shift from stimulus-distribution shift.

---

## 3. Confirmatory Primary Tests & Decision Rules (Subject-Level Inference)

All inferential tests run **within each participant** (`N = 5` is never treated as a group `t`-test). Finite-permutation p-values use `p = (1 + exceedances) / (1 + N_perm)` with `N_perm = 10,000`. Stimulus-identity permutations preserve repetition structure (logged as Deviation A6; verify equivalence with authors' trial-level shuffle on NSD in C1).

### 3.1 Global Verdict Rule (B1)
Applied to the single primary test per finding at `p < 0.05` (corrected) in the predicted direction:
- **Replicated:** `>= 4/5` participants significant.
- **Partially Replicated:** `3/5` participants significant.
- **Not Replicated:** `< 3/5` participants significant **AND** C1 NSD matched-size control achieves `>= 80%` power.
- **Inconclusive:** `< 3/5` participants significant **AND** C1 NSD matched-size control is underpowered (`< 80%`).
Always report all 5 individual effect sizes, 95% stimulus-bootstrap CIs, corrected p-values, and note partial cross-subject dependence in leave-one-out tests (F1, F3, F4) vs. full independence (F2).

### 3.2 Finding 1 — Shared Neural Hubs (B2)
- **Primary Test (per participant):** `Delta_hub = mean(IS-RSA of 16 hub parcels) - mean(IS-RSA of 164 non-hub parcels) > 0`, evaluated with 10,000 **hemisphere-mirrored spherical spin permutations** on `fsaverage`.
- **Secondary / Fidelity:** Visually-responsive-only hub contrast; spin-tested spatial correlation with NSD group map; 180-parcel IS-RSA map (10,000 image-identity perms, BH-FDR) + noise ceilings.

### 3.3 Finding 2 — Modality Dissociation & Hierarchy (B3 — Revised)
- **Primary Test 2A (Modality Contrast, per participant & hub):** Session-wise `mean(Vision RSA) - mean(Language RSA)` across 30 sessions (`EVC > 0`, `Ventral > 0`, `LOTC < 0`), tested via **10,000 session sign-flip permutations** (Bonferroni across 3 hubs: `alpha = 0.0167`).
- **Primary Test 2B (Visual Depth Order, per participant):** Session-wise `argmax` peak depth differences (Eq. 6: `Ventral > EVC` and `LOTC > Ventral`), tested via **10,000 session sign-flip permutations** (Bonferroni across 2 steps: `alpha = 0.025`).
- **Secondary / Fidelity:** `signmax` zero-alignment perms (recomputing `signmax` inside every perm); 4x4 model-family consistency table + image-bootstrap CIs; Vision-vs-IS-RSA power-law `R^2`; interpolated layer curves; Bag-of-Words / Tokenizer control (Supp. Note 5).

### 3.4 Finding 3 — Two Processing Routes (B4)
Evaluated on within-ROI normalized connectivity (`similarity / sqrt(self_similarity_x * self_similarity_y)`, verified in `05_rsa_networks.ipynb` cell 49 & `18_revision_analyses.ipynb` cell 36):
- **Primary Test 3A (Hub Separation, per participant):** `S = mean(within-Ventral, within-LOTC) - mean(Ventral-to-LOTC) > 0`, tested via exact permutation of the 12 hub labels (`462` splits) + geodesic-distance-matched control on `fsaverage`.
- **Primary Test 3B (Fork vs. Chain, per participant):** Partial connectivity verifying lateral and ventral pathways remain positive after partialling out the opposing hub RDM averaged over the other 4 participants (10,000 image-identity perms; exact direct vs. intermediate-bridge definition locked immediately after the C1 NSD check).
- **Secondary / Fidelity:** Raw and normalized 30x30 matrices (fixed NSD top-30 and LAION top-30); all 5 participant 3-MST graphs + stimulus-bootstrap edge-selection frequencies (illustrative only).

### 3.5 Finding 4 — Biological-Agent Specialization (B5)
- **Labeling:** Frozen human/animal noun lexicon applied to LAION localized segmentation nouns (`caption_idx = 1` fallback), with blinded manual audit on a stratified random sample across all 3 sources prior to neural analysis.
- **Primary Test (per participant):** Double-difference `(IS-RSA_LOTC[agent] - IS-RSA_LOTC[no-agent]) - (IS-RSA_Ventral[agent] - IS-RSA_Ventral[no-agent]) > 0`, **gated by** `IS-RSA_LOTC[agent] - IS-RSA_LOTC[no-agent] > 0`. Tested via 10,000 permutations of agent labels **within each image source**, fixed subset sizes (`p < 0.05`).
- **Secondary / Fidelity:**
  1. Authors' trial-level KMCCA (`mvlearn==0.5.0`, correlation kernel, `lambda = 0.3`, `q = 0.03`) for fidelity (no full-trial bootstrap).
  2. Split-half cross-validated KMCCA on image-averaged patterns (`1,121` images): verify Component 1 animacy AUC on the training half before labeling it "biological", and report the **absolute** IS-RSA drop on the held-out half.
  3. Agent-present vs. agent-absent connectivity matrices and 3-MSTs.

---

## 4. Generalization, Source Stratification & Cut Order (C6)
- **Method 1 (`tau`) + Baselines:** Independent runs on shared `tau` (897 train / 224 test) and subject `tau` (4,666 train / 1,167 test), **plus** size-matched train subsamples (`n = 224` / `1,167`) and all 5 `random_0..4` 80/20 baselines.
- **Method 2 (`cluster_k5_0..4`):** Official leave-one-cluster-out across all 5 folds with fold variability + per-fold source composition table, plus secondary held-out-cluster-only analyses (128–274 images/fold).
- **Source Stratification:** Independent RDM recomputation within `LAION-natural`, `NSD/MS-COCO`, and `THINGSplus`, plus size-matched `(LAION-natural + NSD)` vs. `THINGSplus`.
- **Method 3 (`ood`, contingent on Board sign-off):** Segregated exploratory stress test on the 371 OOD images.
- **Strict Cut Order (if time/compute tightens):** CKA -> alternate human captions -> full re-run in released functional ROIs (keep overlap QC table) -> 360 unilateral re-run -> Spearman RSA. **Never cut:** C1, C2, C3, image-averaged sensitivity, `random_0..4` baselines, or the clean end-to-end rerun.