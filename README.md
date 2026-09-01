# LAION-fMRI shared-representation replication

This repository records a reproducible replication of *Shared representations in brains and models reveal a two-route cortical organization during scene perception* using the LAION-fMRI release. The original authors' code is kept as an unmodified Git checkout in `external/shared-representations`; it is not copied into this repository.

## Upstream code and derivatives

- Source repository: [memory-formation/shared-representations](https://github.com/memory-formation/shared-representations)
- Pinned Git commit: `c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5`
- Archived code release: [Zenodo 10.5281/zenodo.19581037](https://doi.org/10.5281/zenodo.19581037)
- Precomputed derivatives: [Figshare 10.6084/m9.figshare.30753239](https://doi.org/10.6084/m9.figshare.30753239)

The provenance record is in [`upstream.lock`](upstream.lock). The smallest valid derivative-only original-result check is [`external/shared-representations/5_notebooks/14_inter_vs_within_rsa.ipynb`](external/shared-representations/5_notebooks/14_inter_vs_within_rsa.ipynb). It reads the shifted subject-subject RSA tables and HCP metadata from the derivative archive; it does not require raw NSD data. The smaller `15b_miniature_shifted_strategy.ipynb` is a toy illustration and is not an original-data result.

## Upstream attribution and MIT notice

No upstream source file has been copied into this repository. If a file is copied later, put this attribution immediately before the copied source:

```text
Original source: https://github.com/memory-formation/shared-representations
Copyright (c) 2025 DMF Research Lab
Licensed under the MIT License; retain the notice below.
```

The upstream source is distributed under the MIT License. Retain this notice with any copied upstream file:

```text
MIT License

Copyright (c) 2025 DMF Research Lab

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Citations

### Paper and code

- Marcos-Manchon, P., & Fuentemilla, L. (2026). *Shared representations in brains and models reveal a two-route cortical organization during scene perception*. Communications Biology, 9, 950. [Paper](https://doi.org/10.1038/s42003-026-10169-0) | [preprint](https://arxiv.org/abs/2507.13941)
- [Original analysis code](https://github.com/memory-formation/shared-representations) and [archived release](https://doi.org/10.5281/zenodo.19581037).

### Datasets and fMRI estimates

- Zerbe, J. et al. (2026). *LAION-fMRI: A densely sampled 7T-fMRI dataset providing broad coverage of natural image diversity*. VSS 2026 conference presentation. [Dataset documentation](https://laion-fmri.hebartlab.com/) | [LAION-fMRI package](https://github.com/ViCCo-Group/LAION-fMRI)
- Allen, E. J. et al. (2022). *A massive 7T fMRI dataset to bridge cognitive neuroscience and artificial intelligence*. Nature Neuroscience, 25, 116-126. [NSD paper](https://doi.org/10.1038/s41593-021-00962-x) | [NSD site](https://www.naturalscenesdataset.org/)
- Chang, N. et al. (2019). *BOLD5000, a public fMRI dataset while viewing 5000 visual images*. Scientific Data, 6, 49. [Paper](https://doi.org/10.1038/s41597-019-0052-3)
- Hebart, M. N. et al. (2023). *THINGS-data, a multimodal collection of large-scale datasets for investigating object representations in human brain and behavior*. eLife, 12, e82580. [Paper](https://doi.org/10.7554/eLife.82580)
- Prince, J. S. et al. (2022). *Improving the accuracy of single-trial fMRI response estimates using GLMsingle*. eLife, 11, e77599. [Paper](https://doi.org/10.7554/eLife.77599) | [GLMsingle code](https://github.com/cvnlab/GLMsingle)

### Models

The exact model identifiers are pinned in [`external/shared-representations/2_model_extraction/models.yml`](external/shared-representations/2_model_extraction/models.yml). Cite the relevant family when using its weights or features:

- Huh, M., Cheung, B., Wang, T., & Isola, P. (2024). *Position: The Platonic Representation Hypothesis*. [PMLR](https://proceedings.mlr.press/v235/huh24a.html)
- Dosovitskiy, A. et al. (2021). *An image is worth 16x16 words: Transformers for image recognition at scale*. [OpenReview](https://openreview.net/forum?id=YicbFdNTTy)
- He, K. et al. (2022). *Masked autoencoders are scalable vision learners*. [CVPR](https://openaccess.thecvf.com/content/CVPR2022/html/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.html)
- Oquab, M. et al. (2024). *DINOv2: Learning robust visual features without supervision*. [OpenReview](https://openreview.net/forum?id=a68SUt6zFt)
- Radford, A. et al. (2021). *Learning transferable visual models from natural language supervision*. [PMLR](https://proceedings.mlr.press/v139/radford21a.html); Cherti, M. et al. (2023). *Reproducible scaling laws for contrastive language-image learning*. [CVPR](https://openaccess.thecvf.com/content/CVPR2023/html/Cherti_Reproducible_Scaling_Laws_for_Contrastive_Language-Image_Learning_CVPR_2023_paper.html)
- Vaswani, A. et al. (2017). *Attention is all you need*. [NeurIPS](https://arxiv.org/abs/1706.03762)
- BigScience Workshop (2022). *BLOOM: A 176B-parameter open-access multilingual language model*. [arXiv](https://arxiv.org/abs/2211.05100)
- Touvron, H. et al. (2023). *LLaMA: Open and efficient foundation language models*; *Llama 2: Open foundation and fine-tuned chat models*. [LLaMA](https://arxiv.org/abs/2302.13971) | [Llama 2](https://arxiv.org/abs/2307.09288); Dubey, A. et al. (2024). *The Llama 3 herd of models*. [arXiv](https://arxiv.org/abs/2407.21783)
- Team Gemma (2024). *Gemma: Open models based on Gemini research and technology*; *Gemma 2: Improving open language models at a practical size*. [Gemma](https://arxiv.org/abs/2403.08295) | [Gemma 2](https://arxiv.org/abs/2408.00118)
- Mistral AI (2024). *Pixtral-12B-2409* model card, used by the upstream caption-generation script. [Model card](https://huggingface.co/mistralai/Pixtral-12B-2409)
