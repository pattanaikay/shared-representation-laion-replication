# Implementation checklist

Last updated: 2026-09-01

## Labels

- **[LOCAL]** Laptop: repository, documentation, metadata, synthetic tests, small ROI arrays.
- **[COLAB]** Bounded Linux/GPU validation that can restart from scratch.
- **[REMOTE-CPU]** Persistent data download, atlas projection, manifests, CPU-heavy preparation.
- **[REMOTE-GPU]** Full model extraction, full RSA/permutations, connectivity, and KMCCA.

## Current state

- [x] Proposal accepted.
- [x] Paper and original code reviewed.
- [x] GitHub and Zenodo artifacts checked and found equivalent.
- [x] HCP-MMP decision resolved: 180 primary, 360 robustness.
- [x] Repetition decision resolved: first four chronological repetitions.
- [x] Caption decision resolved: human `caption_idx = 1`.
- [x] Method 2 decision resolved: five four-cluster analyses, then average.
- [ ] Repository initialized.
- [ ] Python environment created.
- [ ] Any code executed or tested.
- [ ] Any LAION-fMRI data downloaded.

## Portability rules

These rules prevent local/Colab/JarvisLabs integration drift:

- [ ] Use one repository and the same Python entry points everywhere; notebooks call those entry points rather than containing the only implementation.
- [ ] Require Python 3.10 in every environment.
- [ ] Keep data, model weights, features, and caches outside Git.
- [ ] Never hard-code Windows drive letters, Colab `/content`, or Jarvis `/home`; pass a data root through an environment variable or CLI argument.
- [ ] Use `pathlib.Path` for paths in Python.
- [ ] Pin the original-code commit, LAION-fMRI commit, model revisions, and the resolved Python environment.
- [ ] Make every long job restartable by participant/session/model/chunk.
- [ ] Save random seeds and configuration with every result.
- [ ] Keep raw stimulus images private and DUA-compliant.
- [ ] Do not implement separate local, Colab, and Jarvis analysis pipelines.

## Start here - first working session

- [ ] **[LOCAL]** Run `git init` in this directory and rename the default branch to `main`.
- [ ] **[LOCAL]** Add and commit the replication plan, this checklist, and `decision_log.md`.
- [ ] **[LOCAL]** Add `.gitignore` entries for `.venv/`, `external/`, `data/`, `features/`, model weights, NIfTI files, HDF5 files, and PyTorch checkpoints.
- [ ] **[LOCAL]** Clone the original repository into ignored path `external/shared-representations/`.
- [x] **[LOCAL]** Record the original Git commit SHA and Zenodo DOI in `upstream.lock`.
- [ ] **[LOCAL]** Create a Python 3.10 virtual environment.
- [ ] **[LOCAL]** Inventory the upstream files needed for RDM/RSA, model extraction, connectivity, KMCCA, and figures.

Stop the first session after these seven items. Do not download data or modify upstream code yet.

## Phase 0 - Freeze the analysis specification

### Decisions and governance

- [x] Commit the four resolved methodological decisions to `decision_log.md`.
- [ ] Define the four confirmatory findings in `analysis_spec.md`.
- [ ] Define primary, robustness, generalization, and exploratory analysis labels.
- [ ] Freeze participant IDs: `sub-01`, `sub-03`, `sub-05`, `sub-06`, `sub-07`.
- [ ] Freeze the primary shared pool as 1,121 non-OOD image identities before incomplete-repeat exclusions.
- [ ] Freeze HCP-MMP symmetric 180 as primary and asymmetric 360 as robustness.
- [ ] Freeze trial sorting and first-four repetition selection.
- [ ] Freeze human `caption_idx = 1` as primary.
- [ ] Freeze tau and cluster split definitions.
- [ ] Define participant-level permutation units and multiplicity families.
- [ ] Define the descriptive cross-participant consistency rule before examining results.

### Repository provenance

- [x] Record original GitHub URL and commit SHA.
- [ ] Record original Zenodo DOI and archive checksum.
- [ ] Record LAION-fMRI GitHub URL and commit SHA.
- [x] Add the original paper, code, dataset, GLMsingle, and model citations to `README.md`.
- [x] Add attribution and the MIT notice before copying any upstream source file; no upstream source is copied at present.

### Phase 0 gate

- [ ] All primary choices and statistical families are committed and versioned.
- [ ] No confirmatory neural result has been inspected while choices remain unfrozen.

## Phase 1 - Reproduce the original environment

### 1A. Inspect and pin upstream locally

- [x] **[LOCAL]** Clone `memory-formation/shared-representations` without modifying it.
- [x] **[LOCAL]** Confirm the Git checkout matches the reviewed Zenodo artifact.
- [x] **[LOCAL]** Record `git rev-parse HEAD` in `upstream.lock`.
- [x] **[LOCAL]** Read `README.md`, `requirements.txt`, `models.yml`, and `derivatives/README.md`.
- [x] **[LOCAL]** Create `upstream_inventory.md` with four columns: reusable unchanged, needs wrapper, NSD-specific, not needed.
- [x] **[LOCAL]** Identify the smallest derivative-based notebook that can reproduce one original result without raw NSD data.

### 1B. Create the local development environment

- [ ] **[LOCAL]** Create `.venv` with Python 3.10.
- [ ] **[LOCAL]** Upgrade `pip` inside `.venv`.
- [ ] **[LOCAL]** Install the lightweight analysis dependencies needed to import the upstream `convergence` package.
- [ ] **[LOCAL]** Install the upstream package editable from `external/shared-representations`.
- [ ] **[LOCAL]** Run `pip check`.
- [ ] **[LOCAL]** Record Python, package, PyTorch, CUDA, and GPU information.
- [x] **[LOCAL]** Run `python -m compileall` on the upstream package; passed with Python 3.12.13, pending a repeat in the repaired Python 3.10 environment.

### 1C. Leave one small runnable check

- [x] **[LOCAL]** Add one synthetic RDM/RSA smoke test in this repository.
- [x] **[LOCAL]** Assert identical inputs give RSA approximately 1.
- [x] **[LOCAL]** Assert a fixed stimulus permutation reduces alignment.
- [x] **[LOCAL]** Assert two runs with the same seed are identical.
- [x] **[LOCAL]** Run the test twice from a clean process.

### 1D. Verify Linux and CUDA portability

Runbook: [`phase1d_colab.md`](phase1d_colab.md). Record results before checking these items.

- [ ] **[COLAB]** Clone this replication repository into a fresh runtime.
- [ ] **[COLAB]** Clone the pinned original commit into `external/shared-representations`.
- [ ] **[COLAB]** Install the same declared dependencies rather than maintaining a Colab-only package list.
- [ ] **[COLAB]** Run `pip check` and the same synthetic smoke test.
- [ ] **[COLAB]** Record Python, PyTorch, CUDA, and GPU versions.
- [ ] **[COLAB]** Run the selected original derivative-based notebook or script.
- [ ] **[COLAB]** Reproduce one published panel or numerical anchor.
- [ ] **[COLAB]** Save the successful resolved dependency lock to the repository.

### 1E. Document compatibility changes

- [x] **[LOCAL]** Create `upstream_compatibility.md`.
- [x] **[LOCAL]** List hard-coded NSD paths, participant counts, trial counts, devices, and parcel counts.
- [x] **[LOCAL]** For each issue, choose wrapper, configuration, copied-and-attributed function, or no change.
- [x] **[LOCAL]** Do not implement atlas-, repetition-, or caption-dependent logic anywhere except the shared replication code.

### Phase 1 gate

- [ ] A fresh Python 3.10 environment installs successfully.
- [ ] The same smoke-test command passes locally and on Colab.
- [ ] One original derivative-based result is reproduced.
- [ ] The upstream commit and resolved environment are pinned.
- [ ] The upstream source remains unmodified.

## Phase 2 - Acquire and validate only required LAION-fMRI data

### 2A. Pin the data package

- [ ] **[LOCAL]** Record the current `ViCCo-Group/LAION-fMRI` commit SHA.
- [ ] **[LOCAL]** Install `laion-fmri` from that SHA, not floating `main`.
- [ ] **[LOCAL]** Record the resolved package version and dependencies.
- [ ] **[LOCAL]** Read the current quickstart, data-access, GLMsingle, ROI, split, and stimulus-derivative pages.

### 2B. Handle access and licensing

- [ ] **[LOCAL]** Accept the CC0 notice for public brain data.
- [ ] **[LOCAL]** Submit the stimulus-image DUA with the research purpose.
- [ ] **[LOCAL]** Record the terms version and access request ID privately; do not commit tokens or credentials.
- [ ] **[LOCAL]** Document that raw images cannot be redistributed, used commercially, or used to train general-purpose AI models.
- [ ] Do not download raw images until the model-extraction pilot needs them.

### 2C. Download the pilot subset

- [ ] **[LOCAL]** Configure an ignored pilot data directory outside the source tree.
- [ ] **[LOCAL]** Download public metadata, captions, segmentations, splits, and released embeddings.
- [ ] **[LOCAL]** Download only `sub-01`, `ses-01`, required GLMsingle TYPED betas/statmaps, noise ceilings, trial table, ROI masks, anatomy, and FreeSurfer reconstruction.
- [ ] **[LOCAL]** Exclude raw BOLD, supplemental sessions, and raw GLMsingle model dumps.
- [ ] **[LOCAL]** Save the exact download command and package commit.
- [ ] **[LOCAL]** Rerun the download command and confirm the idempotent downloader skips complete files.

### 2D. Validate beta-to-stimulus alignment

- [ ] **[LOCAL]** Load `sub-01/ses-01` trial information.
- [ ] **[LOCAL]** Load one small ROI with `streaming=True`.
- [ ] **[LOCAL]** Assert beta rows equal trial-table rows.
- [ ] **[LOCAL]** Assert every retained trial label joins to stimulus metadata.
- [ ] **[LOCAL]** Count NaN/nonfinite beta values and valid voxels.
- [ ] **[LOCAL]** Record trial count, voxel count, load time, RAM use, and on-disk size.
- [ ] **[LOCAL]** Manually inspect at least five trial-label/beta-index joins.

### 2E. Recheck the same pilot on Linux

- [ ] **[COLAB]** Run the same validation entry point against a copied or freshly downloaded pilot subset.
- [ ] **[COLAB]** Confirm shapes, counts, exclusions, and hashes match the local run.
- [ ] **[COLAB]** Test one provided final-layer embedding against the stimulus index.
- [ ] **[COLAB]** Store only logs and small validation outputs in Drive; do not treat `/content` as persistent.

### 2F. Size and prepare the full data mirror

- [ ] **[LOCAL]** Measure pilot download size rather than relying on estimates alone.
- [ ] **[LOCAL]** Estimate all 150 main participant-sessions plus anatomy, model weights, and feature caches.
- [ ] **[LOCAL]** Choose persistent storage capacity; start at 300 GB only if measured estimates fit, otherwise use 500 GB.
- [ ] **[REMOTE-CPU]** Create one private persistent filesystem in the same region planned for GPU compute.
- [ ] **[REMOTE-CPU]** Download all five participants and 30 main sessions using the pinned package.
- [ ] **[REMOTE-CPU]** Include only GLMsingle TYPED products, noise ceilings, trial tables, required masks, anatomy, and FreeSurfer data.
- [ ] **[REMOTE-CPU]** Verify subject/session completeness and save the inventory.
- [ ] **[REMOTE-CPU]** Pause the compute instance while retaining persistent storage.

### Phase 2 gate

- [ ] One participant/session loads and validates identically locally and on Linux.
- [ ] Data-package and data-source versions are pinned.
- [ ] Storage needs are measured and documented.
- [ ] The full required mirror is complete on persistent storage.
- [ ] No raw BOLD or unauthorized/public stimulus copy was created.

## Compute placement for later phases

| Work | Primary environment | Notes |
|---|---|---|
| Phase 3 trial manifest | Local pilot, then remote CPU | One shared manifest implementation |
| Phase 4 HCP-MMP projection | Remote CPU/Linux | FreeSurfer surface registration; 180 first, 360 robustness |
| Phase 5 RDM/RSA engine | Local synthetic tests, Colab parity, remote scale | Same test and entry point everywhere |
| Phase 6 bounded pilot | Colab | One subject/session, three hubs, one small model per modality |
| Phase 7 full IS-RSA | Remote GPU or high-memory CPU after benchmark | Checkpoint by participant and parcel batch |
| Phase 8 model extraction | Remote GPU | 40-48 GB VRAM minimum; checkpoint by model and image chunk |
| Phase 9 brain-model RSA | Remote GPU | Checkpoint by participant, session, model, and layer batch |
| Phase 10 connectivity | Remote GPU/high-memory CPU | Persist summaries, not redundant full null maps |
| Phase 11 KMCCA/content | Remote GPU/high-memory CPU | Match trials exactly before fitting |
| Phases 12-14 statistics/generalization | Remote compute | Reuse frozen permutations and split definitions |
| Phase 15 reporting | Local | Download small derived tables, figures, and logs |

## JarvisLabs readiness checklist

Complete this only after the Colab pilot passes:

- [ ] Install and authenticate `jl`; verify with `jl status --json`.
- [ ] Check current availability and pricing with `jl gpus --json` and `jl resources`.
- [ ] Use region `IN2` unless a justified alternative is chosen.
- [ ] Create persistent storage in the same region as compute.
- [ ] Keep repository, virtual environment, run metadata, and outputs under persistent `/home` or the attached filesystem.
- [ ] Start long jobs with `jl run`, not blocking `jl exec`.
- [ ] Start detached runs with `--json --yes` and preserve the returned run and machine IDs.
- [ ] Check early logs with `jl run logs <run_id> --tail 30`.
- [ ] Poll long jobs at sensible intervals using `--tail`, never `--follow`.
- [ ] Download small final outputs and pause the instance immediately after successful runs.

## Next milestone

Do not rent a GPU yet. The next milestone is complete when Phase 1 passes and the local `sub-01/ses-01` Phase 2 validation succeeds. At that point, benchmark the bounded Colab pilot before choosing rented hardware.
