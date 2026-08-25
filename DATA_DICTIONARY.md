# Data dictionary

This dictionary describes the scientific quantities used by the public tables,
result summaries, and verifier. It distinguishes the reviewability endpoint
from identity truth and keeps retrieval terminology separate from human
evidence admission.

## Scientific constructs

### P3 and P5

- **P3** — the descriptor-plus-image-quality control model. Its predictors
  include frozen MegaDescriptor and DINOv2 rank summaries, descriptor-support
  categories, endpoint image-quality measurements, and quality-failure or
  quality-stress indicators.
- **P5** — a strict nested extension of P3. It retains every P3 predictor and
  adds local-match coverage plus explicit local-match failure indicators.

Neither model predicts identity truth. Both models estimate the recorded
human pair-reviewability endpoint.

### Reviewability endpoint

- **`review_ready`** — the pair exposes sufficient comparable visual evidence
  for a responsible human comparison. This is an evidence-admission judgment,
  not a claim that the images depict the same individual.
- **`not-ready-or-uncertain`** — the complement of `review_ready` for the
  frozen binary endpoint. It includes `not_review_ready`, `uncertain`, and any
  stage-specific disagreement that is not accepted as review-ready.
- **Endpoint encoding** — development used a unanimous two-reviewer rule:
  both decisions had to be `review_ready`. External evaluation used two
  first-pass reviews with blinded adjudication when the three-category
  responses disagreed. The endpoint-harmonized sensitivity uses the unanimous
  first-pass rule without adjudication. In binary fields,
  `not_ready_or_uncertain_label = 0` means `review_ready` and `1` means
  `not-ready-or-uncertain`.
- **Identity truth** — whether two photographs depict the same individual. It
  is intentionally outside the P3/P5 target and is not supplied by this
  release.

### Retrieval and descriptors

- **MegaDescriptor** — a learned wildlife image descriptor used to produce
  image embeddings and directed retrieval ranks.
- **DINOv2** — a self-supervised visual descriptor used as a second frozen
  embedding and retrieval system.
- **Dual-descriptor support** — a pair satisfies the frozen top-20 support
  relation under both descriptor systems (reciprocal support or same-direction
  consensus as defined by the frozen analysis contract). The primary external
  comparison additionally required complete quality, local-match, and
  prediction records. Support is a retrieval gate; it is not the reviewability
  endpoint.
- **Rank categories** — categorical summaries of directed rank information,
  such as neither descriptor supporting a pair, one descriptor supporting a
  pair, or both descriptors supporting a pair. Best-rank bands summarize the
  strongest observed directed rank, commonly 1–5, 6–10, 11–20, or outside the
  observed top-20 window.
- **Top-20 censoring** — in the all-889 descriptive analysis, a directed rank
  not observed within the top 20 is represented as rank 21. This preserves the
  declared observation window without inventing a precise rank beyond it.

## Model evaluation quantities

- **Sampling weights** — full inverse first-order inclusion probabilities for
  the external estimand. If a row has inclusion probability \(\pi_i\), its
  full sampling weight is \(w_i = 1/\pi_i\). The development screen used a
  separate normalized inverse-square-root weighting rule; it is not the
  external weight.
- **Weighted Brier loss** — for binary endpoint \(y_i\) and predicted
  probability \(p_i\), the row loss is \((p_i-y_i)^2\). The reported weighted
  loss is the Hájek-normalized weighted mean,
  \(\sum_i w_i(p_i-y_i)^2 / \sum_i w_i\).
- **P3 − P5** — the weighted P3 Brier loss minus the weighted P5 Brier loss.
  A positive value favours P5 because P5 has the lower loss; a negative value
  favours P3.
- **Dyadic interval** — the primary external 95% interval uses a cluster-robust
  sandwich calculation over physical image endpoints, because one image can
  occur in more than one pair. The public anonymized rows do not retain the
  endpoint linkages needed to recompute it.

## Calibration terminology

- **Raw probability** — the probability output by the frozen base P3 or P5
  model before the human-labelled probability transformation.
- **Apparent calibration** — a separately fitted logistic transformation of
  each frozen model's raw probability using the 448-pair human-labelled
  calibration sample. It changes the probability scale but does not refit the
  base model or choose a decision threshold.
- **Frozen apparent-calibrated probability** — the transformed probability
  applied without refitting during external execution.
- **Calibration transport** — whether a probability transformation remains
  calibrated under a new distribution. The public results do not establish
  external calibration transport; Figure 7 and its source data are labelled
  accordingly.

## Public anonymized loss table

`results/primary/anonymized_external_pair_losses.csv` contains one row for
each of the 252 externally supported pairs. It deliberately omits pair IDs,
image IDs, reviewer IDs, source URLs, paths, locations, and linkage keys. The
release-level semantic fields are:

| Field | Meaning |
| --- | --- |
| `external_record_index` | Stable row number within this release; it has no cross-file linkage meaning. |
| `first_order_inclusion_probability` | Frozen external first-order inclusion probability \(\pi_i\), used to derive the full sampling weight. |
| `not_ready_or_uncertain_label` | Binary endpoint: 0 for `review_ready`, 1 for `not-ready-or-uncertain`. |
| `p3_calibrated_probability` | Frozen apparent-calibrated P3 probability for the recorded binary endpoint. |
| `p5_calibrated_probability` | Frozen apparent-calibrated P5 probability for the recorded binary endpoint. |
| `p3_brier_loss` | \((p3\_calibrated\_probability-y)^2\). |
| `p5_brier_loss` | \((p5\_calibrated\_probability-y)^2\). |
| `delta_brier_p3_minus_p5` | `p3_brier_loss - p5_brier_loss`. |

The verifier derives the full sampling weight as \(1/\pi_i\) from the
inclusion-probability column. These columns support the frozen point-estimate
calculation only; they do not expose the underlying image or reviewer
linkages.

## Analysis status labels

- **Post hoc** — specified after the frozen primary execution for descriptive
  inspection; it does not replace the primary estimand.
- **Descriptive** — reports associations or aggregate patterns without fitting
  a new predictive model or making a causal claim.
- **Top-20-censored** — uses rank 21 for observations outside the available
  top-20 window.
- **Frozen** — predictions, endpoint rules, or summaries were fixed before
  the relevant outcomes were opened, as stated by the corresponding result
  object.
