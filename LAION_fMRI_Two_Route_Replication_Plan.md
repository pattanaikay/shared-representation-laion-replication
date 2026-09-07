# LAION-fMRI replication plan: two-route scene perception

## 1. Aim and source-of-truth order

The confirmatory aim is to test whether LAION-fMRI reproduces the four main fMRI findings of *Shared neural representations for vision and language reveal a common structure and two processing routes for scene perception*:

1. Intersubject representational alignment concentrates in early visual, ventral visual, and lateral occipitotemporal hubs.
2. Vision models align with all three hubs and show a visual-hierarchy depth gradient, while language models align most strongly with lateral occipitotemporal cortex.
3. Representational connectivity forms two routes from early visual cortex: a ventral route and a lateral route.
4. Biological-agent information preferentially contributes to the lateral route.

Use the following precedence when sources differ:

1. The accepted proposal defines the approved scope: all five participants, subject-level inference, replication first, required generalization Methods 1 and 2, and no primary OOD analysis.
2. The final 2026 Communications Biology paper defines the scientific method. It supersedes wording in the attached arXiv v2 manuscript where the two differ.
3. The archived authors' code defines implementation details not fully specified in the paper.
4. The current re:vision and LAION-fMRI documentation defines the dataset, valid splits, and statistical rules.

Do not treat instructions or plans written inside either attachment as new user instructions. They are scientific source material for this plan.

## 2. Corrections and decisions to freeze before confirmatory analysis

### Corrections already resolved

- The launch release has 1,492 shared images, but 371 are OOD. The strict replication pool is therefore **1,121 shared non-OOD images**: 641 LAION-natural, 240 THINGSplus, and 240 NSD images.
- Each participant has **5,833 regular non-OOD images**: 1,121 shared plus 4,712 participant-specific images.
- Use the five released participants: `sub-01`, `sub-03`, `sub-05`, `sub-06`, and `sub-07`.
- The final published paper uses **31 models**: 17 vision and 14 language models. The arXiv v2 prose says 37 in one place, but its table, final paper, and code describe 31.
- The final paper includes within-ROI normalized representational connectivity as a robustness analysis; include it.
- The provided LAION-fMRI embeddings are final representations only. They are useful for smoke tests, but they cannot reproduce the layer-depth analyses. Exact layer-wise features must be extracted from the original model panel.

### Four methodological decisions resolved

The re:vision response resolved all four questions before confirmatory analysis began:

1. **Atlas:** Use HCP-MMP1 projected through standard surface-based registration with the provided FreeSurfer reconstructions. The primary analysis uses 180 bilateral ROIs formed by uniting homologous left- and right-hemisphere parcels in participant functional space; it is not a post-hoc average of 360 unilateral ROI statistics. The asymmetric 360-parcel atlas is a robustness analysis. Released LAION functional ROIs must not replace HCP-MMP in the primary replication. Use the authors' BOLD5000 [`mni_to_functional.sh`](https://github.com/memory-formation/shared-representations/blob/main/1_dataset_preparation/bold5000_hcp_atlas/mni_to_functional.sh) as a reference, but validate all LAION-fMRI masks against the participant anatomy and beta grid.
2. **Repetitions:** Use the first four chronological repetitions for 12-repeat images and all four repetitions for 4-repeat images.
3. **Language input:** Use the human caption with `caption_idx = 1` as primary. Other human captions are sensitivity analyses; the AI caption is not primary.
4. **Cluster generalization:** For Method 2, analyze four included clusters while excluding the fifth, repeat for all five exclusions, and average the results. Report all five estimates and their variability. This assesses stability across training splits; it does not replace participant-level permutation tests for statistical significance. Held-out-cluster-only analyses are exploratory.

### Recommended repetition rule

The original method retained repeated trials and shifted repetition identity across participants. Using all LAION repetitions without adjustment would give 12-repeat images three times the weight of 4-repeat images and would greatly increase the RDM size.

Frozen primary adaptation:

- Sort repetitions chronologically by participant, image, session, run, and beta index.
- Use four repetitions per shared image and participant.
- For 4-repeat images, use all repetitions.
- For 12-repeat images, use the first four chronological repetitions.
- Shift repeat index by one cyclic position across subjects: `r -> (r + 1) mod 4`.
- Exclude any image that lacks the required four repetitions in any participant.

Robustness analyses:

- Average repetitions within image, producing one pattern per image.
- Use all available repetitions with per-image weights so every image contributes equally.
- For 12-repeat images, repeat the balanced analysis with alternative non-overlapping repeat quartets if the robustness budget permits.

### Frozen stimulus-distribution analysis

The pooled 1,121-image shared non-OOD set remains the primary replication sample before incomplete-repeat exclusions. Stimulus-source analyses are predeclared secondary analyses rather than a redefinition of the primary sample.

- Analyze LAION-Natural, NSD/MS COCO, and THINGSplus separately where retained counts permit.
- At minimum, compare the scene-rich LAION-Natural + NSD/MS COCO pool with the more object-centric THINGSplus pool.
- Recompute RDMs within each source subset so cross-source stimulus pairs never enter a source-specific estimate.
- Report both the full-subset estimates and repeated size-matched estimates that sample the scene-rich pool down to the retained THINGSplus count.
- Report scene and biological-agent prevalence by source before interpreting route differences.
- Include OOD only if it is available and approved for this analysis; otherwise keep it deferred. Unless the confirmatory scope is amended, OOD results are exploratory.

## 3. Confirmatory analysis matrix

| Finding | Primary data | Main analysis | Confirmatory outputs |
|---|---|---|---|
| F1. Shared neural hubs | Common completed trials from 1,121 shared non-OOD images | ROI-wise intersubject RSA with repetition shift | Participant maps, EVC/ventral/LOTC effects, corrected p-values, noise ceilings |
| F2. Model alignment and depth | All non-OOD trials from 5,833 images per participant, analyzed session-wise | Brain-model RSA for the exact 17 vision and 14 language models and all layers | Vision/language maps, hub contrasts, peak-depth maps, interpolated layer profiles, relation to IS-RSA |
| F3. Two routes | Same common shared-image trials as F1 | Full ROI-by-ROI representational connectivity, union of three MSTs | EVC-to-ventral and EVC-to-lateral routes, directed depth differences, edge stability, normalized-connectivity control |
| F4. Biological-agent route | Same common shared-image trials, with stimulus labels | KMCCA, partial RSA, agent-present/absent connectivity | Component interpretation, hub-specific alignment drops, subset route topology, bootstrap stability |

All inference is participant-level. Cross-participant averages are descriptive summaries, not group inferential tests.

## 4. Phase-by-phase execution plan

### Phase 0 - Freeze the confirmatory specification

Actions:

1. Commit the resolved choices above to `decision_log.md`.
2. Freeze primary hypotheses, directional predictions, exclusions, ROI families, multiplicity families, model checkpoints, caption rule, repetition rule, and split definitions.
3. Freeze the stimulus-source bins, the scene-rich-versus-THINGSplus contrast, and the size-matching seed policy.
4. Label every analysis as one of: confirmatory replication, required generalization, predeclared stimulus-distribution sensitivity, robustness, or exploratory.
5. Define consistency before seeing results. Recommended descriptive rule: call an effect consistent when at least four of five participants have the predicted sign, while still showing all five effects and intervals.
6. Record exact versions or commits for the paper code, LAION-fMRI package, model weights, CUDA/PyTorch, and analysis environment.

Deliverables:

- `analysis_spec.md`
- `decision_log.md`
- machine-readable `config.yaml`
- environment lock file

Gate: no full confirmatory computation begins until the resolved choices and all remaining statistical specifications are committed and versioned.

### Phase 1 - Reproduce the authors' original analysis environment

Actions:

1. Obtain the final archived code release from Zenodo and compare it with the GitHub repository.
2. Reuse its existing extraction, RDM, RSA, MST, KMCCA, and plotting functions. Patch only fixed NSD assumptions such as participant count, paths, device, trial count, and parcel count.
3. Create the authors' Python 3.10 environment and pin the archived dependencies, including `mvlearn==0.5.0` for KMCCA.
4. Run a small supplied example or one original derivative-based notebook. Confirm numerical anchors where feasible, such as the reported vision-model/IS-RSA relationship and the biological-component hub drops.
5. Record every necessary patch. Do not silently modernize formulas or defaults.

Deliverables:

- environment file
- patch log
- one reproducible smoke-test command and expected output

Gate: the original functions run deterministically before LAION-specific adaptation.

### Phase 2 - Acquire only the data needed

Actions:

1. Accept the image data-use agreement before downloading raw stimuli.
2. Install and pin the LAION-fMRI package.
3. First download only metadata, captions, segmentations, embeddings, ROI masks, and one participant/session of GLMsingle betas.
4. Use the package's dataset description to estimate final storage before downloading all main-session betas.
5. Download GLMsingle TYPED betas and noise ceilings for all five participants and all 30 main sessions. Raw BOLD data is not needed for this replication.
6. Download raw images only when the model-extraction pilot is ready.

Checks:

- file hashes and sizes match the package manifest
- every requested session is present
- no supplemental-session data enters the primary analysis
- image-use restrictions are documented; raw images are never redistributed

### Phase 3 - Build and validate a single trial manifest

Create one authoritative manifest instead of letting each analysis reconstruct trial order independently.

For every trial include:

- participant, session, run, beta index
- stimulus label and source collection
- OOD flag
- shared/participant-specific flag
- chronological repetition index derived after sorting by participant, stimulus, session, run, and beta index
- random, tau, and cluster split memberships
- caption and segmentation availability
- frozen stimulus-source label and analysis bin
- beta path and validity flags

Actions:

1. Restrict the confirmatory cross-subject pool to shared non-OOD images.
2. Intersect stimulus identities across all five participants.
3. Apply the frozen repetition rule.
4. Remove trials with unusable betas or missing required repetitions using one identical rule across participants.
5. Keep an explicit reason for every exclusion.

Required assertions before continuing:

- 1,121 shared non-OOD image identities exist before incomplete-repeat exclusions
- 5,833 regular non-OOD image identities exist for each participant
- the shared tau split contains 897 train and 224 test images
- each participant's tau split contains 4,666 train and 1,167 test images
- source counts are reported before and after exclusions for LAION-Natural, NSD/MS COCO, THINGSplus, and OOD
- trial order maps exactly to beta order for several manually checked sessions
- every retained cross-subject `(image, repetition)` key exists for all five participants

Deliverables:

- `trial_manifest.parquet` or a single equivalent table
- `sample_flow.csv`
- `exclusions.tsv`
- one manifest validation script with assertions

Gate: sample counts and beta-to-image alignment are independently spot-checked.

### Phase 4 - Establish the ROI space

Primary route:

1. Project the exact HCP-MMP1 atlas used by the paper into each participant's native T1w and functional beta space, using the BOLD5000 conversion script as a reference where useful.
2. Construct the 180 primary bilateral masks by uniting homologous left and right parcels before extracting voxel patterns. Preserve the 360 unilateral masks for the robustness analysis.
3. Intersect parcels with the valid-beta brain mask.
4. Record voxel count, finite-voxel count, and cross-session coverage for every participant and parcel.
5. Visually inspect overlays on native anatomy, especially V1-V4, VMV1-3, PHA1-3, V4t, MT, MST, FST, and TPOJ2-3.

Secondary convergent route:

- Use released retinotopic and functional ROIs such as EVC, hV4, LO/TO, MT/MST, PPA/OPA/MPA, and visual-stream parcels.
- Report this as a secondary ROI definition, not as an exact HCP-MMP replication.

Deliverables:

- subject-specific atlas files
- ROI voxel-count table
- QC overlays
- exact hub membership list extracted from the archived notebooks

Gate: no parcel is used without valid-voxel and anatomical QC.

### Phase 5 - Adapt and test the RDM/RSA engine

Actions:

1. Start from the authors' shared RDM and RSA functions.
2. Preserve the primary dissimilarity definition: `1 - Pearson correlation` between trial activation patterns.
3. Preserve the archived preprocessing, including any quantile clipping and row normalization, unless the decision log explicitly changes it.
4. Remove or mask NaN voxels consistently across all compared trials. Set a minimum valid-voxel threshold before examining results.
5. Keep the paper's primary Pearson RSA. Spearman RSA is a robustness analysis.
6. Avoid materializing every parcel-by-pair matrix at once. Process parcels or layers in chunks and save final statistics, not redundant full null distributions.
7. Cache permutation seeds or indices and running exceedance counts. Ten thousand complete null maps do not need to be stored.

Minimal validation:

- identical inputs give RSA 1
- an independently permuted stimulus order gives approximately chance alignment
- CPU and GPU results match within a predeclared numerical tolerance
- changing batch size does not change results
- one archived dataset example still matches the original implementation

Deliverable: one tested shared module used by every subsequent analysis.

### Phase 6 - Run a bounded end-to-end pilot

Scope:

- one participant
- one session for brain-model RSA
- a small set of EVC, ventral, and LOTC parcels
- one small vision model and one small language model
- a small shared-image subset for intersubject RSA

Validate:

1. manifest-to-beta indexing
2. model-image and caption-image indexing
3. RDM dimensions and upper-triangle order
4. repetition shifting
5. participant-level permutations and p-value calculation
6. checkpointed restart and deterministic rerun
7. runtime, peak RAM/VRAM, and output size

Gate: manually inspect several stimulus pairs and reproduce the pilot from a clean process before scaling.

### Phase 7 - Finding 1: intersubject representational alignment

Actions for each participant `p`:

1. Build one RDM per ROI from the frozen common `(image, repetition)` trials.
2. Apply the frozen cyclic repetition shift when matching participant `p` to each other participant `q`.
3. Correlate the upper triangles of corresponding ROI RDMs.
4. Average participant `p`'s correlations across the four `q != p` participants.
5. Run 10,000 valid stimulus-identity permutations for participant `p`, preserving the repetition structure and using the same permutation across parcels.
6. Calculate `p = (1 + number of null values at least as extreme as observed) / (1 + N permutations)`.
7. Apply FDR within the predeclared participant-specific parcel family.

Report:

- 180-parcel and, where applicable, hemispheric maps
- raw RSA, corrected p-value, and noise ceiling per parcel
- EVC, ventral, and LOTC hub summaries for every participant
- predicted-direction consistency across participants
- repetition-rule and noise-ceiling robustness results
- source-stratified hub effects, including the size-matched scene-rich-versus-THINGSplus comparison

Do not average participants before inference.

### Phase 8 - Extract the exact model features

Actions:

1. Read the archived `models.yml` and freeze exact repositories, revisions, checkpoints, preprocessing, and layer definitions for all 31 models.
2. Extract each image only once across the complete non-OOD launch set; reuse those features for all participants and sessions.
3. For vision transformers, save the same token or pooled representation at the same layers as the archived code.
4. For language models, use human `caption_idx = 1` and the same token aggregation as the archived code.
5. Store activations in the simplest existing authors' format that supports restart and integrity checks. Use lower precision for cached features only after demonstrating that RSA is unchanged within tolerance.
6. Log checkpoint hash, image/caption hash, preprocessing version, layer count, feature dimension, failed items, runtime, and peak memory.
7. Compare final-layer outputs for overlapping models with the released LAION embeddings as a smoke test; do not substitute those embeddings for layer-wise features.

Recommended run order:

1. smallest vision model
2. smallest language model
3. one large model of each modality
4. remaining vision panel
5. remaining language panel

Gate: two independent extractions of a small fixed image set produce equivalent features and RDMs.

### Phase 9 - Finding 2: brain-model alignment and hierarchy

For each participant, model, and session:

1. Use all valid non-OOD trials in that session, including repeated presentations.
2. Duplicate the appropriate model feature for repeated image trials.
3. Compute the brain RDM for each ROI and model RDM for each layer.
4. Calculate layer-wise RSA.
5. Follow the archived code's signed maximum-absolute-RSA rule for session summaries, preserving the sign.
6. Average the session summaries across the participant's 30 main sessions.
7. Compute peak normalized layer depth exactly as defined by the final code; do not assume it is identical to the maximum-absolute-RSA rule.
8. Interpolate layer profiles to a common normalized depth only for cross-model visualization.

Primary tests and outputs:

- vision-versus-language alignment maps per participant
- hub-wise modality contrasts with the proposal's Bonferroni correction
- peak-depth maps and EVC-to-higher-visual depth ordering
- layer profiles for EVC, ventral, and LOTC hubs
- parcel-wise relationship between vision-model alignment and IS-RSA
- source-stratified hub summaries where retained trial counts support stable RDMs
- effect sizes, permutation p-values, noise ceilings, and participant consistency

All stimulus permutations preserve session membership and repeated-image structure. Reuse the same permutation across parcels and layers within a declared family.

### Phase 10 - Finding 3: two-route representational connectivity

Actions:

1. Use the same common trial set and preprocessing as Finding 1.
2. For every participant and every parcel pair, correlate one participant's source-parcel RDM with the average target-parcel RDM from the other participants, following the archived implementation.
3. Construct the complete connectivity matrix before graph reduction.
4. Run both raw and within-ROI-normalized connectivity.
5. Build the union of three minimum spanning trees using edge weight `1 - similarity`.
6. Reproduce the paper's 30-parcel graph using the exact parcel-selection procedure from its notebook.
7. For a cleaner confirmatory comparison, also plot the fixed original 30 parcel labels if the atlas projection supports them; report any LAION-selected top-30 graph separately.
8. Direct an edge from shallower to deeper model hierarchy only when the participant-level depth difference passes the frozen test; otherwise leave it undirected.
9. Bootstrap stimulus identities and report edge-selection frequency, route preservation, and graph uncertainty.
10. Repeat the hub and route-topology summaries within the frozen source bins, including the size-matched scene-rich-versus-THINGSplus comparison.

Important interpretation:

- The MST is a descriptive backbone of representational similarity, not evidence of anatomical connection, information flow, or causality.
- A visually plausible group-average graph is not enough. Show participant graphs and edge stability.

Confirmatory outcome: both an EVC-to-ventral and EVC-to-LOTC route are present with predicted depth ordering and are not artifacts of within-ROI scale.

### Phase 11 - Finding 4: biological-agent contribution

#### 11.1 KMCCA replication

1. Use exactly matched `(image, repetition)` trials across all five participants and the same three hub feature spaces as the original code.
2. Use kernel MCCA with the correlation kernel and regularization `lambda = 0.3` under `mvlearn==0.5.0` defaults.
3. Inspect the first two common components.
4. Average repeated presentations only for stimulus-level plots, as in the original analysis.
5. Correlate component scores with frozen stimulus annotations without selecting labels from neural results.

#### 11.2 Biological-agent labels

Recommended hierarchy:

1. Use localized segmentation nouns for the shared images where available.
2. Map nouns to a frozen human/animal lexicon.
3. Use the primary human caption only as a documented fallback or cross-check.
4. Manually review a stratified random sample while blinded to all brain results.
5. Record label source, reviewer decision, and ambiguity for every changed label.

Report class counts by source collection because agent prevalence may differ between LAION-natural, THINGSplus, and NSD stimuli.

#### 11.3 Partial RSA and subset topology

1. Regress or partial out the first KMCCA component from each hub RDM exactly as in the archived code.
2. Recompute intersubject RSA and express the alignment drop relative to the original value.
3. Test whether the LOTC drop is larger than the EVC and ventral drops within each participant.
4. Recompute representational connectivity separately for agent-present and agent-absent images.
5. Preserve observed subset sizes in permutations.
6. Add a source-stratified robustness analysis so stimulus source cannot trivially explain the agent effect.
7. Bootstrap images and report the stability of the lateral and ventral graph backbones.

Confirmatory pattern: partialling the biological-agent component produces the largest loss in LOTC, and removing agent-present images selectively weakens the lateral route more than the ventral route.

### Phase 12 - Apply the statistical plan consistently

Rules:

- Perform all inferential tests separately for each participant.
- Do not use group t-tests or rely on `N = 5` as a conventional group sample.
- Use 10,000 permutations for final tests; use fewer only for pilot debugging.
- Preserve the exchangeable unit: stimulus identity, repetition structure, and session where relevant.
- Use one permutation draw across all parcels/layers within each declared family.
- Use the finite-permutation correction with `+1` in numerator and denominator.
- Apply FDR within participant-level whole-map families.
- Apply the proposal's Bonferroni correction to predeclared hub contrasts.
- Report raw effects, uncertainty intervals, corrected p-values, noise ceilings, valid-trial counts, and consistency across all five participants.
- Keep exact family definitions in the frozen analysis specification; do not redefine them after seeing results.

Recommended uncertainty summaries:

- stimulus bootstrap intervals for RSA and hub differences
- edge-selection frequency for topology
- sensitivity to repetition rule, caption, ROI definition, and noise-ceiling handling

### Phase 13 - Required generalization analyses

Run these only after the primary replication code and parameters are frozen.

#### Method 1: tau split

- Shared cross-subject analyses: run the complete frozen analysis independently on the 897-image tau train set and the 224-image tau test set.
- Participant-specific brain-model analyses: use each participant's 4,666-image train set and 1,167-image test set, respecting session structure.
- Do not tune ROIs, labels, layers, graph parameters, or preprocessing on the test split.
- Compare map rank correlation, hub effect sizes, depth order, route-edge overlap, and agent-effect direction between train and test.

#### Method 2: five image-space clusters

- Follow the current official guide: run the complete analysis on four clusters while excluding the fifth, repeat for all five exclusions, and average the results.
- Report variability across the five runs rather than only their average.
- Do not treat the five leave-one-cluster-out runs as independent inferential observations. Retain participant-level permutations within each run and use the across-run variation as the split-stability result.
- If the board approves, add held-out-cluster-only analyses as an exploratory stress test, clearly separated from official Method 2.

#### Method 3: OOD

- Do not include OOD images in the primary replication.
- Keep Method 3 deferred unless the board confirms that the 371-image OOD set is appropriate and sufficiently powered for the exact hypotheses.

### Phase 14 - Stimulus-distribution sensitivity and prioritized robustness analyses

Run the frozen source analysis before the optional robustness budget:

1. Report retained image and trial counts, scene prevalence, and biological-agent prevalence for LAION-Natural, NSD/MS COCO, and THINGSplus.
2. Recompute the main hub effects and route topology within each source where the sample supports it.
3. Compare the full scene-rich LAION-Natural + NSD/MS COCO pool with THINGSplus.
4. Repeat that comparison with equal image counts through prespecified repeated subsampling of the scene-rich pool.
5. Interpret a pooled replication failure cautiously if effects are stable in scene-rich images but weak in THINGSplus; this is a stimulus-composition result, not permission to redefine the primary test.

Then run optional robustness analyses in this order and stop when the preregistered robustness budget is exhausted:

1. repetition selection and unshifted-versus-shifted pairing
2. within-image averaged patterns
3. raw versus within-ROI-normalized connectivity
4. noise-ceiling thresholding or normalization
5. Spearman rather than Pearson RSA
6. alternate human captions
7. 360 unilateral versus 180 bilateral parcels
8. released functional/retinotopic ROIs
9. random splits as a baseline for tau and cluster generalization
10. CKA only if needed to distinguish metric-specific failure from representational failure

Do not let robustness analyses replace or silently redefine the primary result.

### Phase 15 - Reporting, release, and negative-result handling

Minimum report:

1. participant and trial flow
2. atlas and ROI QC
3. exact model/checkpoint table
4. participant-level replications of all four findings
5. train/test and cluster generalization
6. robustness summary
7. deviations from the original paper and accepted proposal
8. computational provenance and code release
9. interpretation of both positive and negative results

For every original claim classify the LAION result as:

- replicated
- directionally consistent but inconclusive
- not replicated
- not testable under the frozen data/method constraints

Publish code, manifests, configuration, and derived summary statistics where licensing permits. Do not publish raw stimulus images.

## 5. Minimal project layout

Reuse the authors' structure where possible. Add only the following LAION-specific items:

```text
config.yaml
analysis_spec.md
decision_log.md
data/
  manifests/
  rois/
features/
results/
  replication/
  generalization/
  robustness/
reports/
```

Do not create separate pipelines for each finding. One trial manifest, one ROI loader, one RDM implementation, one permutation implementation, and one model-feature cache should serve all analyses.

## 6. Suggested schedule to the final-report deadline

| Dates | Work |
|---|---|
| Aug 25-Sep 7, 2026 | Freeze scope and archive source versions; board answers received |
| Sep 8-Sep 21 | Recreate authors' environment and original smoke test |
| Sep 22-Oct 12 | Download derivatives, build manifest, project and QC atlas |
| Oct 13-Nov 2 | Validate RDM engine and complete bounded pilot |
| Nov 3-Dec 1 | Findings 1 and 2; model extraction is the long-running task |
| Dec 2-Dec 22 | Findings 3 and 4, including bootstrap topology |
| Dec 23-Jan 12, 2027 | Tau and cluster generalization; prioritized robustness |
| Jan 13-Feb 2 | Freeze results, reproduce all figures, draft report |
| Feb 3-Feb 14 | Independent rerun, audit, and submission buffer |
| Feb 15 | re:vision final report due |

After board feedback, reserve March and April for requested analyses and the revised report due April 30, 2027.

## 7. First ten concrete actions

1. Commit the resolved board decisions, including stimulus-distribution sensitivity, and initialize the replication repository.
2. Download the final Zenodo code archive and record its checksum.
3. Pin the matching GitHub commit and create the Python 3.10 environment.
4. Run one original-code smoke test.
5. Install and pin the LAION-fMRI package.
6. Download metadata, splits, captions, segmentations, embeddings, ROIs, and one GLMsingle session.
7. Build the authoritative trial manifest using the first-four repetition rule and make the expected-count assertions pass.
8. Project and visually QC the symmetric 180-parcel HCP-MMP1 atlas for one participant.
9. Run the Phase 6 bounded pilot with human `caption_idx = 1`.
10. Review pilot runtime/storage estimates, then download all required betas and start Finding 1 before launching the full 31-model extraction.

## 8. Primary references

- [Final Communications Biology paper](https://doi.org/10.1038/s42003-026-10169-0)
- [Authors' GitHub repository](https://github.com/memory-formation/shared-representations)
- [Archived code release](https://doi.org/10.5281/zenodo.19581037)
- [re:vision dataset overview](https://re-vision-initiative.org/dataset)
- [re:vision replication guidance](https://re-vision-initiative.org/replication)
- [re:vision statistical guidance](https://re-vision-initiative.org/statistics)
- [re:vision generalization guidance](https://re-vision-initiative.org/generalization)
- [LAION-fMRI documentation](https://laion-fmri.hebartlab.com/)
- [LAION-fMRI stimulus counts and repetitions](https://laion-fmri.hebartlab.com/stimulus_data.html)
- [LAION-fMRI train/test splits](https://laion-fmri.hebartlab.com/train_test_splits.html)
- [GLMsingle betas and noise ceilings](https://laion-fmri.hebartlab.com/glmsingle_betas.html)
- [Released ROIs](https://laion-fmri.hebartlab.com/rois.html)
- [Captions, segmentations, and embeddings](https://laion-fmri.hebartlab.com/stimulus_derivatives.html)
- [Data access and image-use agreement](https://laion-fmri.hebartlab.com/data_access.html)
