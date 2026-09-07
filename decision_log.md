# Decision log

Decisions below were resolved by the re:vision response before confirmatory analysis began. Changes require a dated amendment explaining the reason and whether the affected analysis becomes robustness or exploratory.

## D001 - Cortical parcellation

- **Primary:** symmetric HCP-MMP1, 180 bilateral parcels.
- **Construction:** each primary ROI is the union of homologous left- and right-hemisphere HCP-MMP1 parcels in participant functional space. Do not compute 360 unilateral effects and average them afterward as a substitute for the bilateral ROI analysis.
- **Registration:** standard surface-based registration using the provided participant FreeSurfer reconstructions.
- **Reference implementation:** use the authors' BOLD5000 [`mni_to_functional.sh`](https://github.com/memory-formation/shared-representations/blob/main/1_dataset_preparation/bold5000_hcp_atlas/mni_to_functional.sh) as a reference for atlas-to-functional-space conversion, while validating the final LAION-fMRI masks against its own anatomy and beta grid.
- **Robustness:** asymmetric HCP-MMP1, 360 hemisphere-specific parcels.
- **Secondary only:** released LAION-fMRI functional and retinotopic ROIs; these do not replace HCP-MMP in the primary replication.

Reason: preserves the spatial units and named hubs used by the original paper while allowing hemisphere-specific robustness.

## D002 - Repetition selection and matching

- Sort trials by participant, image, session, run, and beta index to derive chronological repetition order.
- For 4-repeat images, use all four repetitions.
- For 12-repeat images, use the first four chronological repetitions.
- Retain the repetition-shift control as `r -> (r + 1) mod 4` across participants.
- Exclude an image from the common trial-level analysis if any participant lacks the required four repetitions.

Reason: gives every image equal trial weight and implements the re:vision instruction for the 12-repeat images.

## D003 - Primary language caption

- **Primary:** human caption with `caption_idx = 1`.
- **Sensitivity:** other human captions.
- **Not primary:** AI-generated caption.

Reason: `caption_idx = 1` is the highest-quality human caption identified in the LAION-fMRI metadata and is available as a prespecified input before neural results are examined.

## D004 - Cluster generalization Method 2

- Run the frozen analysis on four clusters while excluding the fifth.
- Repeat for all five excluded clusters.
- Average the five results and report variation across exclusions.
- Treat these five runs as a stability analysis across training splits, not as five independent observations and not as a replacement for participant-level permutation inference.
- Analyses on each held-out cluster alone are exploratory and reported separately.

Reason: this is the official re:vision Method 2 definition and resolves the ambiguity in the accepted proposal wording.

## D005 - Stimulus-distribution sensitivity

- **Primary replication:** retain the pooled 1,121-image shared non-OOD set before incomplete-repeat exclusions.
- **Predeclared secondary analyses:** examine LAION-Natural, NSD/MS COCO, and THINGSplus separately where sample size permits.
- **Minimum source contrast:** compare the scene-rich LAION-Natural + NSD/MS COCO pool with the more object-centric THINGSplus pool.
- **Sample-size control:** report full-subset estimates and a repeated size-matched analysis that samples the scene-rich pool down to the retained THINGSplus count.
- **OOD:** analyze the OOD subset only if it is included by the initiative and label it exploratory unless the confirmatory scope is formally amended.

Reason: the original routes depend on scene processing and biological-agent content, both of which can vary substantially across stimulus sources.
