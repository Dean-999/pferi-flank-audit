<div align="center">

# 🐆 Same flank, wrong animal

### An identity-by-flank audit shows that a widely used wildlife re-identification model rewards a shared flank

[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Example runs in seconds](https://img.shields.io/badge/example-no%20data%20needed-brightgreen.svg)](examples/synthetic_audit.py)

</div>

> **Two different lynx photographed on the same flank pass MiewID's match threshold 2.2× as often as two lynx
> photographed on opposite flanks.** The model partly learns *which side of the animal it sees*, and that
> bonus merges different animals in the comparisons people trust most: left flank with left flank.

<p align="center">
  <img src="figures/figure1.png" alt="The identity-by-flank audit: four pair types, three rank contrasts and the side direction in the embedding" width="100%">
</p>

## Key findings

| | Result |
| --- | --- |
| 🎯 **Flank bonus** | Different lynx on the **same** flank passed the threshold at **0.44**; on **opposite** flanks at **0.20** (2.2×). |
| 🔁 **Robust** | The ratio stayed at **1.9–2.3×** with sides from a human observer, from skeleton keypoints and between different camera traps. |
| ⚖️ **Cancellation** | On lynx, the bonus cancelled the cross-flank identity signal: an animal's opposite flank scored like a stranger's same flank. A probit cancellation law predicted cross-flank matching to within **0.023** on all 18 test conditions. |
| 🧭 **One direction** | **Four fifths** of the lynx bonus, and almost all of the leopard bonus, lay along **one linear direction** that encodes which side is shown. MegaDescriptor showed no detectable bonus on the same pairs. |
| ✂️ **Training-free fix** | Projecting that direction out kept rank-based identity contrasts near their original values and, on **165 held-out lynx**, lowered overall false merges from **0.172 to 0.155** at similar recall. |
| 🗂️ **Real cost** | In an automated catalogue, same-flank pairs were 11–12% of different-animal pairs but **54–61% of those merged**. |

<p align="center">
  <img src="figures/figure2.png" alt="MiewID scores for the four identity-by-flank cells with pass rates at the frozen threshold" width="85%">
</p>

## The audit in one idea

Every pair of photographs falls into one of four cells:

|                    | **Same flank** | **Opposite flank** |
| ------------------ | :------------: | :----------------: |
| **Same animal**    | SS             | SO                 |
| **Different animal** | DS           | DO                 |

The audit compares cells with rank probabilities (0.5 = chance):

- **Flank bonus**, `P(DS > DO)`: do strangers score higher just because they show the same side?
- **Cross-flank identity**, `P(SO > DO)`: does identity survive when the flank changes?
- **Cross-flank matching**, `P(SO > DS)`: can the model pick an animal's other flank over a stranger's same flank?

It needs only scored pairs, side labels and identities, so it works for **any matcher and any species whose flanks
differ**.

## Try it in seconds, no data needed

```bash
git clone https://github.com/Dean-999/pferi-reviewability.git
cd pferi-reviewability
python -m pip install -e ".[test]"
python examples/synthetic_audit.py
```

The example builds synthetic embeddings with a hidden "which side is shown" component, runs the audit, erases
that direction and runs the audit again:

```text
240 synthetic images of 40 animals; 0.5 means chance.

Rank contrast                                    raw matcher           side erased
Flank bonus, P(DS > DO)                    0.71 [0.68, 0.74]     0.48 [0.47, 0.48]
Cross-flank identity, P(SO > DO)           0.68 [0.65, 0.73]     0.69 [0.65, 0.74]
Cross-flank matching, P(SO > DS)           0.47 [0.42, 0.54]     0.71 [0.67, 0.75]
Within-flank recognition, P(SS > DS)       0.92 [0.90, 0.94]     0.93 [0.91, 0.94]
```

Brackets are 95% identity-bootstrap intervals. Run it with `--side-strength 0` to see a matcher without a flank
bonus. The numbers above come from synthetic data and illustrate the method; they are not study results.

## Use the audit on your own matcher

```python
from pferi.flank_shortcut import decomposition, side_direction, side_means, project
from pferi.p1_check import SAME_FLANK, OPPOSITE_FLANK

# pairs: [{"identity_a": "A", "identity_b": "B", "pair_class": "SAME_IDENTITY" | "DIFFERENT_IDENTITY",
#          "score": 0.31}, ...]
# categories: SAME_FLANK or OPPOSITE_FLANK for each pair
report = decomposition(pairs, categories, threshold=0.22)
print(report["rank"]["flank_among_strangers"])   # the flank bonus with its 95% interval

# Training-free correction: erase the side direction from image embeddings
direction = side_direction(side_means(embeddings, sides, identities))   # sides: "LEFT" / "RIGHT"
corrected = project(embeddings, direction)
```

<p align="center">
  <img src="figures/figure4.png" alt="Flank bonus, recognition and cross-flank matching as the side direction is erased with increasing strength" width="85%">
</p>

## Repository layout

```text
src/pferi/flank_shortcut.py        the identity-by-flank decomposition, side direction, erasure,
                                   cancellation law, catalogue replay and retrieval analyses
src/pferi/p1_check.py              weighted AUC and the two-way identity bootstrap
src/pferi/side_estimator.py        side and visibility estimator used to label flanks
src/pferi/leopard_replication.py   second-species (leopard) pair construction
src/pferi/matcher.py               pinned MiewID / DINOv2 loading and features (needs the [matcher] extra)
src/pferi/pair_scoring.py, data/,  pair plans, scoring and source-table helpers
  mask_qa/, io.py
examples/synthetic_audit.py        runnable end-to-end example on synthetic embeddings
tests/                             unit tests for the audit and the example
figures/                           figures from the manuscript
```

## What is not included

This is a slim showcase repository. It contains the analysis code and a self-contained example, not the study
data. Camera-trap photographs, model weights, embeddings, pair scores and human labels are not redistributed here.
The lynx images come from [CzechLynx](https://doi.org/10.5281/zenodo.17592004), and MiewID weights from their
original providers. Loading MiewID needs `pip install -e ".[matcher]"` and locally downloaded weights.

## Status

The manuscript is under peer review. The numbers above are taken from it.

## Citation and license

Please cite with the metadata in [`CITATION.cff`](CITATION.cff).

Code is released under the [MIT License](LICENSE). The photographs in Figure 1 are from CzechLynx
(Picek et al. 2025, CC BY 4.0) and remain under their original license.
