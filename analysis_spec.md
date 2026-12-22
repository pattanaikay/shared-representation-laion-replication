# Confirmatory Analysis Specification: Two-Route Scene Perception Replication (LAION-fMRI)

**Target Study:** Marcos-Manchón, P., & Fuentemilla, L. (2026). *Shared representations in brains and models reveal a two-route cortical organization during scene perception*. Communications Biology. DOI: 10.1038/s42003-026-10169-0
**Code & Derivatives:** GitHub (`memory-formation/shared-representations`), Zenodo (`10.5281/zenodo.19581037`), Figshare (`10.6084/m9.figshare.30753239`)
**Status:** Pre-registration freeze (Zero LAION-fMRI confirmatory results inspected prior to commit)
**Deadlines:** Replication report: 15 Feb 2027 (AoE) | Board review: 31 Mar 2027 | Final revised report: 30 Apr 2027

---

## 0. Precedence & Provenance Rules
1. Accepted re:vision proposal + Board-approved amendments (`decision_log.md`).
2. Published 2026 *Communications Biology* paper (supersedes arXiv v2 prose).
3. Archived Zenodo/GitHub authors' code (`[PENDING AUTHOR: Q1, Q2, Q3, Q4]`).
4. Official re:vision & LAION-fMRI dataset documentation.
5. Any test added or modified after viewing LAION-fMRI results bearing on it is permanently labeled **POST HOC** in `decision_log.md`.

---

## 1. Frozen Dataset, Stimuli, and Trial Manifest (`trial_manifest.parquet`)

### 1.1 Cohort & Image Pools
- **Participants:** All 5 released subjects (`sub-01`, `sub-03`, `sub-05`, `sub-06`, `sub-07`), 30 main sessions each. No supplemental sessions enter primary analyses.
- **Primary Shared Pool (Findings 1, 3, 4):** 1,121 shared non-OOD images (641 LAION-natural, 240 THINGSplus, 240 NSD/MS-COCO). 371 OOD images are strictly excluded from primary replication.
- **Primary Subject-Specific Pool (Finding 2):** All 5,833 regular non-OOD images per subject (1,121 shared + 4,712 subject-specific), analyzed session-wise.

### 1.2 Repetition Rule & Incomplete-Repeat Assertions (A6, C4, C5)
- Sort trials chronologically per `(participant, image_id, session, run, beta_idx)`.
- **Primary selection:** First 4 chronological repetitions for 12-repeat images; all 4 repetitions for 4-repeat images.
- **Cross-subject pairing:** Cyclic repetition shift `r -> (r + 1) mod 4`.
- **Assertion (C5):** Exclude only images lacking 4 valid repetitions in any participant. Assert at most **1** shared non-OOD image drops (sub-03's single 4-repeat image with 3 showings, if non-OOD).
- **Predeclared Sensitivity (C5):** Exclude all images marked incomplete across any repetition count (per LAION-fMRI cross-participant guidance).
- **Predeclared Timing Control (C4):** Plot session-number distributions by stimulus source (`LAION-natural`, `THINGSplus`, `NSD`) for retained trials; include a `same-session` binary RDM control and a session-matched repetition subset check.

### 1.3 Atlas & ROI Space (A3)
- **Primary Atlas:** HCP-MMP1.0 projected from `fsaverage` via `mri_surf2surf` -> participant `fsnative` -> native T1w beta grid (`mri_surf2vol`/`mri_label2vol`), retaining `mni_to_functional.sh` **only** for 180/360 parcel label numbering. *(Check during Phase 2 whether LAION `space="fsnative"` GLMsingle betas are available and equivalent; keep native T1w volumetric beta grid as primary for NSD parity).*
- **Bilateral Pooling:** Unite homologous left- and right-hemisphere voxels into **180 bilateral ROIs** prior to RDM computation (not post-hoc averaging of 360 statistics). Intersect with finite valid-beta brain masks and record minimum valid-voxel threshold before seeing results.
- **Anatomical QC Gate:** Visual overlays on native anatomy + quantitative Dice/overlap QC table comparing projected HCP-MMP1 hubs against LAION's released functional localizers (`Ventral <-> PPA`, `LOTC <-> EBA/pSTS-faces/MT+`, `EVC <-> laion-EVC`).
- **Frozen Hub Definitions `[PENDING AUTHOR: Q3]`:**
  - **EVC (4 parcels):** `V1, V2, V3, V4`
  - **Ventral Hub (6 parcels):** `VMV1, VMV2, VMV3, PHA1, PHA2, PHA3`
  - **LOTC Hub (6 parcels):** `V4t, FST, MST, MT, TPOJ2, TPOJ3`
  - **Lateral Bridge Parcels (6 parcels, for F3 fork-vs-chain):** `LO1, LO2, LO3, PIT, PH, FFC`
  - **Fixed Original Top-30 Subgraph:** Extracted verbatim from authors' notebook (`[PENDING AUTHOR: Q3]`).

### 1.4 Beta Scaling, Preprocessing & Model Panel (A2, A4, C3)
- **Primary Beta Preprocessing:** Exact authors' `GLMsingle TYPED` handling with **no within-session z-scoring**; quantile clipping at `q = 0.003` for RSA (`compute_flat_rdm`) and `q = 0.03` for KMCCA (`prepare_betas`) `[PENDING AUTHOR: Q2]`. Dissimilarity: `1 - Pearson r`; RSA: Pearson `r` between upper triangles.
- **Predeclared Top-Tier Sensitivities (C3 + FAQ):**
  1. Within-session per-voxel z-scoring prior to RDM extraction.
  2. Within-image trial-averaged betas (1 pattern per image) alongside shifted single-trial RDMs.
- **Model Panel (A2) `[PENDING AUTHOR: Q1]`:** Exact **31 models** from `models-info.csv` / Table 1 (17 vision: ViT AugReg [4], CLIP [3], CLIP-ft-12k [3], DINOv2 [4], MAE [3]; 14 language: BLOOMZ [5], Gemma-2 [2], OpenLLaMA [3], HuggyLLaMA [2], Llama-3/3.1 [2] — excluding `Llama-2-7b` and `Llama-2-13b`).
- **Language Input:** Human caption `caption_idx = 1` as primary. Exact token/CLS pooling per authors' extraction script `[PENDING AUTHOR: Q1]`.
- **Precision Gate:** Verify `fp16` cached model activations match `fp32` RSA within `< 1e-4` max absolute difference on the pilot before scaling.

---

## 2. Positive Control & Cross-Dataset Bridge (Run Before Full LAION Scaling)

### 2.1 C1 — NSD Positive Control & Power Calibration (Mandatory First Step)
1. Reproduce the authors' published NSD headline numbers from Figshare derivatives (`10.6084/m9.figshare.30753239`).
2. Validate all amended confirmatory tests (B2–B5) on NSD using our exact codebase.
3. Run repeated 5-subject NSD subsamples matched to LAION's shared image count (1,121 images / 4 repeats or max available 3 repeats) and session counts to compute empirical detection power (`>= 80%` threshold for distinguishing **Not Replicated** vs. **Inconclusive** in B1).

### 2.2 C2 — Same-Image 240-NSD Bridge (Signature Diagnostic Analysis)
1. Visually confirm image identities and crops for the 240 shared `NSD_special1000_*` images against NSD's shared 1,000.
2. On these 240 identical images, compute IS-RSA and 30×30 connectivity:
   - within NSD participants
   - within LAION participants
   - **between** NSD and LAION participants (cross-dataset alignment)
3. Contrast against repetition- and size-matched (`n = 240`) subsamples of `LAION-natural` and `THINGSplus` to cleanly disentangle *acquisition/cohort shift* from *stimulus-distribution shift*.

---

## 3. Confirmatory Primary Tests & Decision Rules (Subject-Level Inference)

All inferential tests are conducted **within each participant** (`N = 5` never treated as a group `t`-test). Finite-permutation p-values use `p = (1 + exceedances) / (1 + N_perm)` with `N_perm = 10,000`. Image-identity permutations preserve repetition structure (logged as Deviation A6; verify equivalence to authors' trial-level shuffle on NSD in C1).

### 3.1 Global Verdict Rule (B1 — Board Approval Requested)
Applied to the **one primary confirmatory test per finding** at `p < 0.05` (corrected) in the predicted direction:
- **Replicated:** `>= 4/5` participants significant.
- **Partially Replicated:** `3/5` participants significant.
- **Not Replicated:** `< 3/5` participants significant **AND** C1 NSD matched-size control demonstrates `>= 80%` power.
- **Inconclusive:** `< 3/5` participants significant **AND** C1 NSD matched-size control is underpowered (`< 80%`).
*Reporting requirement:* Always report all 5 individual effect sizes, 95% stimulus-bootstrap CIs, corrected p-values, and note partial cross-subject dependence in leave-one-out metrics (Findings 1, 3, 4) vs. full independence in Finding 2.

### 3.2 Finding 1 — Shared Neural Hubs (B2)
- **Primary Test (per participant):** `Delta_hub = mean(IS-RSA of 16 hub parcels) - mean(IS-RSA of 164 non-hub parcels) > 0`, evaluated against 10,000 **hemisphere-mirrored spherical spin permutations** on `fsaverage` (preserving bilateral homology).
- **Secondary / Fidelity Outputs:**
  - Visually-responsive-cortex control (`16 hub parcels` vs. remaining significant/visual parcels).
  - Spin-tested spatial correlation (`r`) between each LAION subject's 180-parcel map and the NSD group map.
  - Full 180-parcel IS-RSA maps (10,000 image-identity perms, BH-FDR) + noise ceilings.

### 3.3 Finding 2 — Modality Dissociation & Visual Hierarchy (B3 — Revised)
- **Primary Test 2A (Modality Contrast, per participant & hub):** Mean vision-model RSA minus mean language-model RSA across each participant's 30 sessions (`EVC > 0`, `Ventral > 0`, `LOTC < 0`), tested via **10,000 session sign-flip permutations** across the 30 sessions (Bonferroni-corrected across 3 hubs: `alpha = 0.05 / 3 = 0.0167`). *Eliminates model-family pseudoreplication while maintaining full permutation resolution.*
- **Primary Test 2B (Visual Hierarchy Depth Ordering, per participant):** Hub-to-hub differences in vision-model normalized `argmax` peak depth (Eq. 6: `Ventral > EVC` and `LOTC > Ventral`), tested via **10,000 session sign-flip permutations** across 30 sessions (Bonferroni-corrected across 2 steps: `alpha = 0.025`).
- **Secondary / Fidelity Outputs:**
  - `signmax` zero-alignment permutation tests per parcel/model, recomputing `signmax` **inside every permutation**.
  - 4×4 Model-Family consistency matrix (checking sign/magnitude across all 4 vision vs. 4 language training families) + stimulus-bootstrap CIs.
  - Vision-model vs. IS-RSA power-law scaling (`R^2`), interpolated layer curves, and **Bag-of-Words / Tokenizer control** (Supp. Note 5).

### 3.4 Finding 3 — Two Processing Routes (B4 — Board Approval Requested)
Evaluated on **within-ROI noise-ceiling-normalized representational connectivity** (`[PENDING AUTHOR: Q2]` for exact diagonal normalization formula):
- **Primary Test 3A (Hub Separation, per participant):**
  `S = mean(within-Ventral pairs, within-LOTC pairs) - mean(Ventral-to-LOTC cross-pairs) > 0`.
  Tested via exact permutation of the 12 hub parcel labels (`462` unique splits; min `p = 0.0022`). Accompanied by a **geodesic-distance-matched** separation control on `fsaverage`.
- **Primary Test 3B (Fork vs. Chain, per participant):**
  *(Exact operationalization verified on NSD in C1 before locking)*:
  - Test that the lateral route via intermediate bridge parcels (`EVC <-> Lateral-Bridge [LO1-3, PIT, PH, FFC]` AND `Lateral-Bridge <-> LOTC`) stays significantly positive after partialling out the **other-4-subjects-averaged Ventral hub RDM**, AND the ventral link (`EVC <-> Ventral`) stays positive after partialling out the **other-4-subjects-averaged LOTC hub RDM** (10,000 image-identity perms; `p < 0.05`).
- **Secondary / Fidelity Outputs:** Raw and normalized 30×30 matrices (both fixed NSD top-30 and LAION top-30); all 5 individual participant 3-MST graphs + stimulus-bootstrap edge-selection frequencies (illustrative, not pass/fail criteria).

### 3.5 Finding 4 — Biological-Agent Specialization of the Lateral Route (B5)
- **Labeling Protocol:** Frozen human/animal noun lexicon applied to LAION localized segmentation nouns (primary) with `caption_idx = 1` fallback; blinded manual audit on a stratified random sample across all 3 stimulus sources prior to any neural analysis. Report agent prevalence by source.
- **Primary Test (per participant):**
  Double-difference interaction `D = (IS-RSA_LOTC[agent] - IS-RSA_LOTC[no-agent]) - (IS-RSA_Ventral[agent] - IS-RSA_Ventral[no-agent]) > 0`, **gated by** the simple effect `IS-RSA_LOTC[agent] - IS-RSA_LOTC[no-agent] > 0`. Tested via 10,000 permutations of agent labels **within each image source** (`LAION-natural`, `THINGSplus`, `NSD`) keeping subset sizes fixed (`p < 0.05`).
- **Secondary / Fidelity Outputs:**
  1. **Exact Authors' KMCCA Fidelity:** `mvlearn==0.5.0` correlation kernel (`lambda = 0.3`, `q = 0.03`) on matched trials (`[PENDING AUTHOR: Q4]` regarding memory/runtime & partial-RSA residualization). No full-trial bootstrapping (avoiding 22,420² ~4 GB matrices).
  2. **Out-of-Sample Cross-Validated KMCCA:** Fit on image-averaged patterns (`1,121` images) on a 50% training split, verify Component 1's animacy AUC/correlation on the training half before labeling it "biological", and measure the **absolute** IS-RSA drop on the held-out 50% test split.
  3. Agent-present vs. agent-absent connectivity matrices and 3-MSTs.

---

## 4. Required Generalization & Stimulus-Distribution Suite (C6)

Run strictly on frozen parameters (zero retuning on test splits):
1. **Method 1 (`tau` split) + Random Baselines:** Run on shared `tau` train (897) vs. test (224) and subject `tau` train (4,666) vs. test (1,167). **Mandatory additions:** (a) size-matched train subsamples (`n = 224` shared / `1,167` subject) for fair magnitude comparison; (b) all 5 bundled `random_0..4` 80/20 baselines.
2. **Method 2 (`cluster_k5_0..4`):** Official leave-one-cluster-out across all 5 folds with fold-level variability and explicit source-composition table (highlighting Cluster 2 = 169/240 THINGSplus; Clusters 3–4 = 162/240 NSD), plus predeclared secondary **held-out-cluster-only** stress tests (128–274 images/fold).
3. **Predeclared Source Stratification:** Independent RDM recomputation within `LAION-natural`, `NSD/MS-COCO`, and `THINGSplus`, plus size-matched `(LAION-natural + NSD)` vs. `THINGSplus` comparisons.
4. **Method 3 (`ood`, Contingent on Board Approval):** Clearly segregated exploratory stress test on the 371 OOD images (e.g., comparing EVC vs. LOTC retention across OOD subtypes).

---

## 5. Prioritized Cut Order (If Compute/Time Tightens)
Cut strictly in this order:
1. CKA -> 2. Alternate human captions (`caption_idx != 1`) -> 3. Full re-run in released functional ROIs (keep overlap QC table!) -> 4. 360 unilateral parcel re-run -> 5. Spearman RSA.
**Never cut:** C1 (NSD positive control), C2 (240-NSD same-image bridge), C3 (voxel z-scoring sensitivity), trial-averaged beta sensitivity, `random_0..4` baselines, or the clean end-to-end rerun.