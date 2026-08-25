# Pair-level evidence admission separates retrieval support from human reviewability in wildlife re-identification

This repository is the PF-ERI v2 reproducible public-release candidate. It
contains the reader-facing manuscript source, publication displays, public-safe
derived data, frozen aggregate results, and a small verifier for the headline
numbers. It is a curated research release rather than a complete archive of
the underlying study materials.

## The scientific question

Wildlife re-identification has three distinct layers:

```
retrieval support → pair reviewability / evidence admission → identity truth
```

Retrieval support asks whether frozen descriptor systems preserve a candidate
relation. Pair reviewability asks whether the two images expose enough
comparable visual evidence for responsible human review. Identity truth asks
whether the images depict the same individual. PF-ERI v2 models the middle
layer; it does not assign identity truth.

## Main result

The nested P5 model added local pair evidence to the descriptor-plus-quality
control model P3. P5 passed the prespecified development screen by a small,
consistent margin, but the frozen external evaluation reversed that ranking.
The sign convention is `Brier(P3) − Brier(P5)`, so a positive value favours P5
and a negative value favours P3.

| Comparison | P3 − P5 |
| --- | ---: |
| Development P3-P5 | **+0.005863** |
| Frozen external P3-P5 | **-0.201870** |
| Endpoint-harmonized sensitivity | **-0.198444** |
| Raw-scale sensitivity | **-0.037224** |

For the prespecified frozen external comparison, 252 of 889 candidate pairs
met the dual-descriptor support gate. The weighted Brier losses were
0.307245886211 for P3 and 0.509115667784 for P5, giving:

```
P3 - P5 = -0.201869781573
95% CI  = [-0.224671, -0.179068]
```

The interval is a frozen dyadic endpoint-clustered interval. The public
release contains the anonymized loss records needed to recompute the point
estimate, but not the linked identifiers needed to recreate that interval.

The external queue also separated retrieval support from the human endpoint:
494 of the 637 descriptor-unsupported pairs were still classified as
`review_ready`. Thus, retrieval support and pair reviewability selected
different subsets of the same queue. The external comparison is a frozen
transport evaluation of the recorded reviewability endpoint; it is not a
claim of identity accuracy or universal deployment performance.

## Descriptive retrieval analysis

The all-889 analysis retained the frozen candidate queue and treated directed
ranks outside the observed top-20 window as censored at rank 21. It was a
post hoc, descriptive analysis of retrieval information and the recorded
human endpoint, not a refitted model or a replacement for the primary
comparison.

**All-889 joint rank AUROC: 0.5692.** The exact frozen value is
0.569151844631 for the inclusion-probability-weighted arithmetic-mean joint
rank signal. The result provides
limited descriptive information about reviewability and does not establish a
calibrated identity decision rule.

## What is included

- Frozen Markdown manuscript source in `manuscript/PF-ERI-v2.md` (no rendered
  manuscript PDF).
- PNG and PDF versions of Figures 2–8 and the graphical abstract in
  `figures/`.
- Six main tables and 18 supplementary tables in Markdown and CSV form under
  `tables/`.
- Public-safe figure source data and provenance notes in `source_data/`.
- Frozen primary, sensitivity, retrieval-information, and calibration summaries
  in `results/`.
- `results/primary/anonymized_external_pair_losses.csv`, containing the
  anonymized loss records used by the public verifier.
- `scripts/verify_public_results.py` and its standard-library test in `tests/`.
- `CHECKSUMS.sha256`, which binds the public files included in this release.

Figure 1 and Supplementary Figure S1 are not part of public release v1. Their
photo-containing panels and associated photo-selection/rights manifests are
withheld pending a public-safe attribution package. The frozen manuscript and
reviewer package retain those scientific materials, so their omission here is
a rights and provenance boundary, not a change to the manuscript's scientific
scope.

## Repository map

```
manuscript/PF-ERI-v2.md                    reader-facing manuscript source
figures/main/                              Figures 2–8 (PNG and PDF)
figures/graphical_abstract/                graphical abstract (PNG and PDF)
tables/main/                               six main tables (Markdown and CSV)
tables/supplementary/                      18 supplementary tables (Markdown and CSV)
source_data/figures/                       public-safe figure source data
source_data/provenance/                    public release provenance notes
results/primary/                           frozen primary estimate and loss table
results/sensitivities/                     endpoint/scale sensitivity summaries
results/retrieval_information/             post hoc all-889 aggregates
results/calibration/                       public-safe calibration summaries
scripts/verify_public_results.py           checksum and result verifier
tests/test_public_results.py               public verification tests
```

## Reproducibility boundary

The public verifier recomputes the weighted P3 and P5 Brier losses and their
difference from the 252 anonymized rows, checks the public checksum manifest,
and verifies the frozen sensitivity and all-889 aggregate values. It cannot
recreate the dyadic confidence interval, original model training, calibration
fit, candidate generation, human endpoint construction, raw image linkage, or
the complete publication-figure build. These boundaries are documented in
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) and
[`DATA_AVAILABILITY.md`](DATA_AVAILABILITY.md).

## Licensing

Original code is released under the MIT License in [`LICENSE`](LICENSE).
Original manuscript text, tables, public derived data, and wholly original
figures are released under CC BY 4.0 as described in
[`CONTENT_LICENSE.md`](CONTENT_LICENSE.md). Third-party photographs, source
records, trademarks, and other third-party material remain under their own
terms and are not relicensed by this repository.

## Citation

Citation metadata are provided in [`CITATION.cff`](CITATION.cff). The release
identity and frozen source references are recorded in
[`RELEASE_IDENTITY.md`](RELEASE_IDENTITY.md).

This directory is a local/private public-release candidate. Its presence does
not imply that a public hosting repository or release has been created.
