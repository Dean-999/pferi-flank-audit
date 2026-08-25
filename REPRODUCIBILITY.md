# Reproducibility boundary

This release is designed to make the frozen public results inspectable and to
make the primary point estimate recomputable without distributing sensitive
row-level linkages. It is not a claim that every upstream step can be rebuilt
from public files.

## What the public repository can reproduce

Using only files in this repository, the verifier can:

- verify `CHECKSUMS.sha256` and public-file integrity;
- load the 252 rows in
  `results/primary/anonymized_external_pair_losses.csv`;
- recompute the weighted P3 Brier loss;
- recompute the weighted P5 Brier loss;
- recompute `Brier(P3) − Brier(P5)`;
- compare those values with the frozen primary estimates;
- verify the endpoint-harmonized and raw-scale sensitivity values; and
- verify the frozen all-889 aggregate retrieval-information values, including
  the weighted joint rank AUROC.

The primary recomputation uses the public table's endpoint label, sampling
weight, frozen P3/P5 probabilities, and row-level Brier losses. The table is
anonymized: the calculation does not reveal which wildlife images, pairs,
reviewers, or source records generated a row.

## What the public repository cannot independently reproduce

The public files do not contain enough information to independently rebuild:

- the dyadic endpoint-clustered 95% confidence interval;
- original image retrieval, embedding extraction, or model training;
- the human-labelled calibration fit and its bootstrap uncertainty;
- external candidate generation, sampling, or inclusion-probability
  construction;
- human-review endpoint construction from individual decisions and
  adjudication records;
- raw image, identity, location, or provenance linkage; or
- the complete publication-figure build from the original image material.

The verifier therefore checks a frozen confidence-interval summary rather than
re-estimating the interval. It also checks frozen sensitivity and all-889
values rather than pretending that restricted inputs are available.

## Statistical interpretation

The primary external quantity is the Hájek-normalized,
inverse-inclusion-probability-weighted mean of the pair-level Brier-loss
difference:

```text
delta = weighted mean(Brier(P3) - Brier(P5))
```

The external estimate is conditional on the frozen P3/P5 prediction pipeline,
the frozen apparent-calibration transformations, the declared support gate,
and the recorded endpoint. The dyadic interval additionally clusters on
physical image endpoints, which is why anonymized loss rows alone cannot
recreate it.

The all-889 retrieval analysis is labelled **post hoc**, **descriptive**, and
**top-20-censored**. It uses frozen retrieval information and the recorded
human endpoint without fitting a new model. It does not redefine the primary
support gate, establish calibration transport, or evaluate identity accuracy.

## Running the public checks

From the repository root, run:

```bash
python scripts/verify_public_results.py
python -m unittest tests/test_public_results.py
```

Both commands use only standard-library Python and files included in this
repository. A passing result means that the public files are internally
consistent with the frozen release values; it does not remove the access
boundaries listed in [`DATA_AVAILABILITY.md`](DATA_AVAILABILITY.md).
