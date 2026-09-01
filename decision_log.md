# Decision log

Decisions below were resolved by the re:vision response before confirmatory analysis began. Changes require a dated amendment explaining the reason and whether the affected analysis becomes robustness or exploratory.

## D001 - Cortical parcellation

- **Primary:** symmetric HCP-MMP1, 180 bilateral parcels.
- **Registration:** standard surface-based registration using the provided participant FreeSurfer reconstructions.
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
- Analyses on each held-out cluster alone are exploratory and reported separately.

Reason: this is the official re:vision Method 2 definition and resolves the ambiguity in the accepted proposal wording.

