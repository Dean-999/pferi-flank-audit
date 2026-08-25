# Pair-level evidence admission separates retrieval support from human reviewability in wildlife re-identification

**Dean Shen**

Darlington School, Rome, Georgia, USA

Correspondence: [dshen@darlingtonschool.org](mailto:dshen@darlingtonschool.org)

## Abstract

Wildlife re-identification systems retrieve visually similar photographs, but retrieval strength does not determine whether a pair exposes enough shared visual evidence for responsible human comparison. This creates a distinct measurement layer between candidate retrieval and identity review. PF-ERI v2 operationalises this layer as **pair-level reviewability**, while explicitly separating descriptor support, the human-labelled review endpoint, and identity truth.

Four human reviewers supplied labels across model development, human-labelled calibration, and external evaluation. We compared a descriptor-plus-image-quality control model (P3) with a nested extension that added local pair evidence (P5). Development used 1,600 reviewed pairs arranged in 400 endpoint-disjoint components, preventing individual photographs from crossing training and validation folds. After model freeze, the two pipelines underwent human-labelled calibration on 448 separate pairs and outcome-sealed external execution on a queue of 889 candidates.

P5 qualified during development: weighted Brier loss decreased from 0.194909 for P3 to 0.189046 for P5, giving a prespecified P3-minus-P5 difference of +0.005863, with all five development folds favouring P5. External execution produced a different result. Of 889 candidates, 252 met the frozen dual-descriptor support gate and entered the prespecified model comparison. Weighted Brier loss was 0.307246 for P3 and 0.509116 for P5, yielding a difference of −0.201870 with a dyadic 95% confidence interval of −0.224671 to −0.179068. The development ranking therefore reversed decisively under frozen external execution.

The external queue also separated retrieval support from human reviewability: 494 of 637 descriptor-unsupported pairs were nevertheless classified as review-ready by the human endpoint. Together, these findings establish retrieval support and pair reviewability as distinct operational targets and show why pair-evidence proxies require direct human-endpoint measurement and external transport testing rather than validation through retrieval performance alone.

**Keywords:** animal re-identification; camera traps; evidence admission; human review; image pairs; selective prediction; wildlife monitoring

---

## Introduction

Photographic re-identification supports wildlife research when natural markings allow individuals to be recognised across encounters. Camera traps and field photographs contribute to encounter histories, population estimation, movement analyses, behavioural studies, and conservation monitoring (Pereira et al., 2022). Recent advances in learned descriptors, wildlife-specific toolkits, and calibrated matching systems have made large image archives increasingly searchable (Schneider et al., 2019; Vidal et al., 2021; Cermak et al., 2024a, 2024b; Adam et al., 2025).

These systems solve an important retrieval problem: given a photograph, which previously observed images or identities appear most similar? Human review introduces a different question. Before deciding whether two photographs depict the same individual, a reviewer must first determine whether the images expose enough comparable visual evidence to support that decision at all.

This distinction becomes critical in field imagery. Two photographs can be individually sharp and globally similar while exposing opposite body sides, non-overlapping anatomical regions, or insufficient shared markings. Occlusion, scale, illumination, motion blur, and partial body coverage further alter the evidence available for pairwise comparison. Conversely, visually dissimilar photographs can expose enough common anatomy to support a confident exclusion. Retrieval similarity and single-image quality therefore do not fully represent the evidence available to a human reviewer.

Existing work addresses several neighbouring problems. Biometric quality methods estimate whether individual samples are useful for recognition (Schlett et al., 2022). Visibility-aware re-identification systems model common observable regions under occlusion (Yang et al., 2021). Animal re-identification methods combine global descriptors with local correspondences and geometric consistency (Immonen et al., 2023; Cermak et al., 2024b). Selective prediction and conformal risk-control methods formalise abstention under specified losses (Geifman and El-Yaniv, 2019; Hendrickx et al., 2024; Angelopoulos et al., 2024). These approaches improve retrieval, matching, or selective decision-making, but the intermediate question of **whether a retrieved image pair is reviewable by a human** remains a separate operational target.

PF-ERI formalises that target through three distinct layers:

1. **Retrieval support:** whether frozen descriptor systems preserve the same candidate relation.
2. **Pair reviewability:** whether human reviewers judge the pair to contain sufficient shared visual evidence for responsible comparison.
3. **Identity truth:** whether the two photographs depict the same individual.

These layers answer different questions. A pair can be review-ready even when it depicts different individuals, because adequate shared evidence can support confident exclusion. Likewise, a strong retrieval relation does not guarantee that the pair exposes comparable anatomy.

The study implements the first two layers as a two-gate architecture. Gate 1 measures agreement between MegaDescriptor and DINOv2 under frozen retrieval rules. Gate 2 records the human pair-reviewability endpoint. Identity truth remains outside the prediction target.

We then tested whether automatic pair evidence improved prediction of the human endpoint. A descriptor-plus-image-quality control model, P3, was compared with a strict nested extension, P5, that added local-match coverage and explicit local-match failure states. The study used endpoint-disjoint development, prespecified model qualification, model freeze, human-labelled calibration, outcome-sealed external execution, and a one-shot frozen external comparison.

This design produced two central findings. First, descriptor support and human pair reviewability selected substantially different sets of external pairs. Second, the local-evidence extension achieved a small but consistent development advantage that reversed strongly during external execution. The resulting study therefore examines not only predictive performance, but also the measurement and transport of pair-level evidence in wildlife re-identification.

> **Public-release note.** Figure 1 and Supplementary Figure S1 are retained in the frozen submission package but are withheld from this public-release candidate because they contain derivatives of third-party photographs. A public-safe attribution package is required before their release. See [DATA_AVAILABILITY.md](../DATA_AVAILABILITY.md).

**Figure 1 | Pair-evidence boundaries for human review.** Five rights-cleared development pairs illustrate consensus admission, reviewer disagreement, insufficient shared anatomy, strong local evidence with human rejection, and human admission despite near-absent local evidence. Panels f and g separate common-visible anatomy and local matching from the recorded human endpoint. Full source frames are retained by proportional letterboxing. The examples describe reviewability states and make no identity claim. The photo-containing figure panels, their attribution records, and their source data are withheld from this public-release candidate.

---

## Methods

### Study design

PF-ERI v2 comprised five sequential stages: model development, model freeze, human-labelled calibration, execution freeze, and external evaluation.

Development outcomes were available only within endpoint-disjoint folds. Once P3 and P5 met the prespecified development procedure, model predictors, preprocessing values, coefficients, regularisation, and transformed-column order were frozen.

A separate 448-pair human-labelled sample then supplied one logistic probability transformation for each frozen model. The resulting transforms were added to the frozen execution bundle without altering the base models.

External feature extraction and prediction generation occurred under an outcome-sealed execution contract: human external outcomes were unavailable to the scoring code. The external comparison was performed after prediction-package validation and without model refitting.

The study distinguished five data constructs:

* technical image quality;
* directed descriptor ranks;
* descriptor support;
* recorded pair reviewability;
* identity truth.

Recorded pair reviewability was the supervised target. Identity truth was not a model input or evaluation endpoint.

### Candidate universes and independent samples

The original outcome-free reservoir contained 3,000 images and 85,182 eligible canonical unordered pairs. Its image-pair graph formed one connected component, with image degrees ranging from 24 to 183. To prevent cross-role image reuse, disjoint image sets were allocated to development, calibration, and confirmation roles before within-role pairs were retained.

Image-role allocation removed 56,825 cross-role pairs. A further 62 historically exposed within-role pairs were excluded. The resulting role-isolated frame contained 28,295 eligible pairs: 9,445 development-role pairs, 9,433 calibration-role pairs, and 9,417 confirmation-role pairs.

Final model development used a separate Creative Commons-licensed Eurasian lynx reservoir. Of 4,180 unique licensed image URLs, 4,139 produced valid files. Content-hash deduplication removed 31 duplicate files and retained 4,108 unique images. Source identifiers, URLs, and file hashes showed no overlap with the previously allocated role sets.

Outcome-free pair construction generated 1,600 development pairs in 400 endpoint-disjoint four-edge components.

The human-labelled calibration sample contained 448 pairs selected from unused material in the same independent reservoir, with all development endpoints excluded.

The external queue contained 889 frozen candidate pairs formed from 815 images assigned to the original confirmation role.

![Figure 2. Distinct sampling histories for the original role frame and independent redevelopment.](../figures/main/figure2_data_universe_sampling.png)

**Figure 2 | Distinct sampling histories for the original role frame and independent redevelopment.** **A,** Two separate data lanes. Removing 56,825 cross-role pairs and 62 historically exposed pairs from the original 85,182-pair universe left 28,295 within-role pairs: 9,445 development, 9,433 calibration, and 9,417 confirmation. Independently, 4,180 licensed image URLs yielded 4,139 valid files; content-hash deduplication excluded 31 files and retained 4,108 unique images. Outcome-free pairing produced 1,600 development pairs in 400 endpoint-disjoint components and five outer folds. **B,** Nine descriptor-relation-by-rank strata within each original role. **C,** Graph-degree quintile crossed with ordinary or quality-stress state, together with the three disjoint 1,000-image role allocations. Cross-role image overlap was zero. Source data are provided as a Source Data file.

### Human reviewability endpoint

The review instrument offered three responses:

* `review_ready`
* `not_review_ready`
* `uncertain`

Reviewers also recorded structured reason codes, confidence, and technical-problem fields. The decision concerned the visual evidence available for comparison, not whether the two images depicted the same individual.

Development used two human decisions per pair. The frozen binary endpoint assigned `review_ready` only when both decisions were `review_ready`; every other valid combination mapped to `not_ready_or_uncertain`.

Calibration used the same review fields and binary mapping.

Each external pair received two first-pass reviews. Exact three-category agreements inherited the agreed decision. Three-category disagreements were sent to a fresh blinded third reviewer for adjudication before final binary mapping.

Agreement was described using exact three-category agreement, binary agreement, and Cohen's kappa.

Four human reviewers supplied decisions across the development, calibration, and external stages.

![Figure 3. Human endpoint construction and provenance.](../figures/main/figure3_endpoint_construction.png)

**Figure 3 | Reviewer variation defines the recorded endpoint.** **a,** The development binary rule required two `review_ready` decisions. **b,** All development decisions by reviewer. **c,** Three-category agreement, binary agreement, and binary Cohen's kappa by study stage. **d,** Pair, first-pass response, and adjudication counts together with label provenance. Source data are provided as a Source Data file.

### Descriptor support and automatic measurements

MegaDescriptor-L-384 and DINOv2-ViT-L/14 generated image embeddings and directed within-role retrieval ranks (Cermak et al., 2024a; Oquab et al., 2023).

The descriptor gate identified pairs jointly supported by both systems under frozen top-20 rules.

A `both_reciprocal` pair appeared within the top 20 in both directions for both descriptors.

A `both_agreement` pair showed same-direction top-20 support from both descriptors without satisfying the reciprocal criterion.

Pairs meeting either condition were classified as descriptor-supported. All remaining pairs received the frozen reason:

`no_same_direction_dual_descriptor_top20_consensus`.

Automatic image measurements included native pixel count, sharpness, exposure, measurement-failure states, and a frozen quality-stress state.

Local pair evidence consisted of local-match coverage and explicit local-match failure states. Matching failures were encoded categorically rather than represented as zero coverage.

### Nested P3 and P5 models

P3 served as the control model. Predictors included:

* MegaDescriptor within-role percentile;
* DINOv2 within-role percentile;
* descriptor-support category;
* minimum endpoint percentile for native pixel count;
* minimum endpoint percentile for sharpness;
* minimum endpoint percentile for exposure;
* endpoint quality-failure states;
* endpoint quality-stress states.

P5 was a strict extension of P3. It retained all P3 predictors and added:

* local-match coverage;
* explicit local-match failure indicators.

The nested comparison therefore tested the incremental predictive contribution of the local-evidence block within a common model family.

Both models used ridge logistic regression with an unpenalised intercept and $\lambda=100$.

Continuous missing values were imputed with the training fold median. Features were centred and divided by the training population standard deviation. Continuous features received missingness indicators, and categorical variables used frozen one-hot columns for missing and unknown levels.

Development fitting used the normalised weight

$$
w_i = \{\Pr(i\text{ included})\}^{-1/2},
$$

with inclusion probabilities determined by the frozen outcome-free sampling design. Weights were divided by their sample mean before fitting.

![Figure 4. External data entered a twice-frozen prediction pipeline.](../figures/main/figure4_nested_model_data_use.png)

**Figure 4 | External data entered a twice-frozen prediction pipeline.** **a,** Development fitting, base-model freeze, human-labelled calibration, execution freeze, outcome-free external scoring, and one-shot evaluation. **b,** Exact nested model design. P3 used 18 transformed columns; P5 retained all 18 and added five local-evidence columns. **c,** Objects locked at each freeze. **d,** Training-fold preprocessing during development and apply-only preprocessing during external execution. Source data are provided as a Source Data file.

### Endpoint-disjoint development

The 1,600 development pairs formed 400 endpoint-image connected components containing four pairs each.

Whole components were allocated to five outer folds. Each validation fold therefore contained 320 pairs from 80 components, and no physical image appeared in both the training and validation sets within a split.

The primary development statistic was the normalised inverse-square-root inclusion-probability-weighted difference

$$
\operatorname{Brier}(P3)-\operatorname{Brier}(P5).
$$

Positive values favoured P5.

Model qualification required

$$
\operatorname{Brier}(P3)-\operatorname{Brier}(P5) \ge 0.005
$$

for the pooled estimate and non-negative differences in at least four of five folds.

The regularisation value $\lambda=100$ was selected through outcome-free simulation before human development labels were analysed and was not retuned across folds.

Once P5 satisfied the qualification rule, P3 and P5 were frozen for all subsequent stages.

### Human-labelled calibration

The calibration sample contained 448 pairs in 112 vertex-disjoint components with no endpoint overlap with development.

Frozen raw predictions were transformed using

$$
\operatorname{logit}\Pr(y=1)
=
\alpha+\beta\operatorname{logit}(p_{\text{raw}}),
$$

with $\alpha$ and $\beta$ fitted separately for P3 and P5.

Raw probabilities were clipped to $[10^{-12},\,1-10^{-12}]$ before logit conversion.

Calibration altered no predictor, preprocessing value, base-model coefficient, regularisation parameter, or model-selection decision. It created no action threshold.

Both outcome classes, converged fits, finite parameters, and valid probability ranges were required. Two thousand endpoint-component bootstrap replicates characterised calibration-parameter uncertainty.

### External execution and frozen evaluation

The external queue contained 889 candidate pairs from 815 images.

The frozen execution pipeline generated:

* MegaDescriptor embeddings;
* DINOv2 embeddings;
* directed top-20 relations;
* endpoint-quality measurements;
* local-match measurements;
* model input rows;
* calibrated P3 predictions;
* calibrated P5 predictions.

Validation checked image decoding, manifest counts, embedding dimensions, L2 normalisation, file hashes, failure codes, score-input rows, and prediction coverage.

Descriptor-supported pairs required complete endpoint-quality measurements, one local-match record, and one calibrated prediction from each model.

A total of 252 descriptor-supported pairs entered the prespecified external P3-versus-P5 comparison.

For pair $i$,

$$
\Delta_i = \operatorname{Brier}_i(P3)-\operatorname{Brier}_i(P5).
$$

The primary external statistic was the Hájek-normalised inverse-probability-weighted mean

$$
\hat{\Delta}
=
\frac{\sum_i w_i\Delta_i}{\sum_i w_i},
\qquad
w_i = \frac{1}{\Pr(i\text{ included})}.
$$

Positive values favoured P5.

Because individual photographs could occur in more than one pair, the primary two-sided 95% confidence interval used a dyadic cluster-robust sandwich estimator based on physical image identifiers.

For weighted influence

$$
u_i = \left(\frac{w_i}{\sum_j w_j}\right)(\Delta_i-\hat{\Delta}),
$$

the variance was calculated as

$$
\sum_e \left(\sum_{i:e\in i}u_i\right)^2 - \sum_i u_i^2.
$$

The frozen external criterion required the lower confidence bound for $\hat{\Delta}$ to exceed 0.005.

No model coefficient or calibration parameter was recomputed after external outcomes were opened.

### Reproducibility and claim control

The study linked manuscript claims to frozen CSV or JSON evidence through a source manifest.

The evidence architecture recorded file hashes, row counts, model objects, sampling outputs, and cross-stage invariants. Deterministic builders generated manuscript tables and figure assets.

Automated validation covered:

* headline numerical results;
* descriptor-gate denominators;
* reviewer-agreement counts;
* prediction counts;
* sampling invariants;
* prohibited claim extensions.

The public manuscript package excludes original photographs, sensitive locations, and identity mappings. Derived tables, figure source files, frozen model records, evidence manifests, and analysis code are maintained in the project repository.

---

## Results

### Human-labelled samples differed substantially across study stages

The original outcome-free universe contained 85,182 eligible pairs. Image-role isolation removed 56,825 cross-role pairs, and exclusion of 62 historically exposed pairs left 28,295 within-role pairs.

Final development instead used the independent 4,108-image Creative Commons reservoir and comprised 1,600 pairs in 400 endpoint-disjoint components.

Among the 1,600 development pairs:

* 448 were review-ready;
* 1,152 were not-ready-or-uncertain.

Among the 448 human-labelled calibration pairs:

* 86 were review-ready;
* 362 were not-ready-or-uncertain.

Among the 889 external pairs:

* 712 were review-ready;
* 177 were not-ready-or-uncertain.

The endpoint distribution therefore shifted sharply across stages, with review-ready pairs increasing from 28.0% in development to 80.1% across the complete external queue.

### Reviewer agreement changed across stages

Development reviewers gave the same three-category response for 661 of 1,600 pairs (41.3%). Binary agreement was 855 of 1,600 pairs (53.4%), with Cohen's kappa of 0.0787.

In the calibration sample, the paired human reviews agreed on 341 of 448 three-category responses (76.1%). Binary agreement was 413 of 448 pairs (92.2%), with kappa of 0.7802.

External first-pass reviewers reached three-category agreement on 805 of 889 pairs (90.6%). Binary agreement was 832 of 889 pairs (93.6%), with kappa of 0.8049. The 84 three-category disagreements were resolved by fresh blinded adjudication.

The contrast across stages shows that reviewability is shaped by both pair composition and the human measurement process rather than behaving as a trivial extension of image quality.

### P5 qualified during endpoint-disjoint development

P3 produced a pooled weighted development Brier loss of 0.194909.

P5 reduced the corresponding loss to 0.189046.

The pooled difference was therefore

$$
\operatorname{Brier}(P3)-\operatorname{Brier}(P5) = +0.005863,
$$

exceeding the frozen qualification threshold of +0.005.

The five fold-specific differences were

$$
+0.001002,\quad +0.005906,\quad +0.006635,\quad +0.003953,\quad +0.011818.
$$

All five folds favoured P5.

The local-evidence extension therefore passed both components of the prespecified development rule and advanced to frozen external execution without refitting.

### Descriptor support and human reviewability separated externally

The frozen descriptor gate supported 252 of 889 external candidates (28.3%).

This subset contained:

* 109 `both_reciprocal` pairs;
* 143 `both_agreement` pairs.

The remaining 637 pairs lacked same-direction dual-descriptor top-20 consensus.

The human endpoint selected a substantially different set.

Among the 252 descriptor-supported pairs:

* 218 were review-ready;
* 34 were not-ready-or-uncertain.

Among the 637 descriptor-unsupported pairs:

* 494 were review-ready;
* 143 were not-ready-or-uncertain.

Thus, **77.6% of descriptor-unsupported pairs remained review-ready under the human endpoint.**

This separation provides direct empirical evidence that retrieval support and pair reviewability represent different operational decisions.

All 815 external images passed image-decoding and embedding checks. Every descriptor-supported pair contained the required quality and local-match records. The final external prediction package contained 504 calibrated predictions: one P3 and one P5 prediction for each supported pair.

![Figure 5. Descriptor support and recorded human reviewability were distinct external gates.](../figures/main/figure5_two_external_gates.png)

**Figure 5 | Descriptor support and recorded human reviewability were distinct external gates.** **A,** Joint composition of all 889 external candidates. Descriptor support admitted 252 pairs (28.3%), whereas the human endpoint admitted 712 (80.1%). Among descriptor-unsupported pairs, 494 remained review-ready. **B,** Final three-category human outcomes by descriptor-support stratum and blinded adjudication of first-pass disagreements. **C,** Outcome-free execution branch from 815 images to 889 descriptor-support decisions and 504 frozen model predictions. Source data are provided as a Source Data file.

### Continuous retrieval information had limited apparent discrimination

A post hoc analysis retained all 889 frozen external candidates and treated directed ranks outside the observed top-20 window as censored at rank 21. On inclusion-probability-weighted apparent discrimination, MegaDescriptor rank strength had an AUROC of 0.545174 and an AUPRC of 0.824189, DINOv2 strength had an AUROC of 0.556365 and an AUPRC of 0.818481, and their unweighted mean had an AUROC of 0.569152 and an AUPRC of 0.848502 (Table S18). No model was fitted or refitted.

Recorded review-ready fractions nevertheless increased from 0.751061 among 137 pairs retrieved by neither descriptor within top 20 to 0.875985 among 209 pairs retrieved by both descriptors with a best directed rank of 1–5. Thus, continuous retrieval signals contained limited descriptive information about recorded reviewability, but the frozen dual-descriptor gate and the human endpoint still selected markedly different subsets. This all-candidate analysis is post hoc and does not redefine the gate or replace the 252-pair primary comparison.

### The development ranking reversed under frozen external execution

The prespecified external model comparison included 252 descriptor-supported pairs containing 357 physical image endpoints.

The maximum physical-image degree was seven.

P3 achieved a Hájek-weighted Brier loss of

$$
0.307246.
$$

P5 achieved

$$
0.509116.
$$

The resulting difference was

$$
\operatorname{Brier}(P3)-\operatorname{Brier}(P5) = -0.201870.
$$

The dyadic 95% confidence interval was

$$
[-0.224671,\,-0.179068].
$$

The complete interval fell below zero.

The external result therefore did not merely attenuate the development advantage; it **reversed the model ranking by more than two tenths of Brier loss**.

The change in P3-minus-P5 difference from development to external evaluation was

$$
-0.207733.
$$

No model was refitted after external outcomes became available.

To isolate endpoint construction, a post hoc sensitivity reconstructed the external binary endpoint from only the two recorded first-pass decisions: a pair was review-ready only when both reviewers selected `review_ready`, exactly as in development. It did not use third-reviewer adjudication. Under this harmonized endpoint, frozen apparent-calibrated probabilities gave weighted Brier losses of 0.306845 for P3 and 0.505289 for P5, a P3-minus-P5 difference of −0.198444 with a dyadic 95% confidence interval of [−0.221715, −0.175173].

The same harmonized endpoint on the frozen raw model probability scale gave weighted Brier losses of 0.411507 for P3 and 0.448731 for P5, a difference of −0.037224 with a dyadic 95% confidence interval of [−0.044663, −0.029785]. The direction of the reversal was therefore invariant to endpoint harmonisation and probability scale. These four external comparisons retained the same 252 descriptor-supported pairs, inverse-probability weights, and physical-endpoint clustering; they were post hoc Reviewer #2 sensitivities and do not replace the locked primary analysis (Table S17).

![Figure 6. A small development qualification reversed in the prespecified conditional external comparison.](../figures/main/figure6_development_external_reversal.png)

**Figure 6 | The development ranking reversed under frozen external execution.** **A,** Five endpoint-disjoint development folds and the pooled difference. The pooled value of +0.005863 passed the frozen +0.005 qualification criterion. **B,** External P3-minus-P5 difference of −0.201870 with a dyadic 95% confidence interval of −0.224671 to −0.179068. **C,** Weighted external Brier losses for P3 and P5. **D,** Frozen qualification criteria and observed dispositions. The model difference changed by −0.207733 between stages. Source data are provided as a Source Data file.

### Apparent calibration did not establish probability transport

The 448-pair human-labelled calibration sample contained both outcome classes and produced converged probability transformations.

For P3:

* intercept = −4.108;
* slope = 5.573.

For P5:

* intercept = −3.164;
* slope = 4.386.

All 2,000 endpoint-component bootstrap replicates completed successfully.

The not-ready-or-uncertain fraction was:

* 72.0% in development;
* 80.8% in the calibration sample;
* 13.5% in the descriptor-supported external subset.

Median transformed not-ready-or-uncertain probabilities in the supported external subset were:

* 0.602 for P3;
* 0.818 for P5.

The apparent calibration stage therefore supplied a frozen probability transformation for external execution, but it did not establish probability transport across the observed distribution shift.

The primary dyadic interval quantified external pair-sampling uncertainty conditional on the frozen fitted base models and apparent-calibration transformations. It did not include training or calibration-estimation uncertainty. The raw-scale sensitivity in Table S17 nevertheless showed that the P3-favouring direction was already present before the frozen apparent-calibration transformations were applied.

![Figure 7. Human-labelled apparent calibration across three study stages.](../figures/main/figure7_human_calibration.png)

**Figure 7 | Human-labelled apparent calibration across study stages.** **A,** Equal-frequency reliability bins for P3 and P5 in the 448-pair fitting sample. **B,** Frozen logistic transformation curves with bootstrap envelopes. **C,** Probability distributions across development, calibration, and descriptor-supported external pairs. **D,** Observed not-ready-or-uncertain fractions and corresponding mean transformed probabilities. Source data are provided as a Source Data file. Data provenance and interpretation are documented in the Figure 7 interpretation notes.

### External failure was distributed across the supported sample

Pair-level losses favoured P3 on 187 of 252 supported pairs and P5 on 65.

The external result therefore reflected a broad paired pattern rather than a small set of extreme observations.

Among the 218 review-ready pairs, the weighted P3-minus-P5 loss difference was

$$
-0.244347.
$$

Among the 34 not-ready-or-uncertain pairs, the corresponding descriptive difference was

$$
+0.071556.
$$

The independent-row standard error was 0.011323, compared with the dyadic standard error of 0.011634.

P5 assigned a higher not-ready-or-uncertain probability than P3 on 213 of 252 supported external pairs.

![Figure 8. Failure anatomy on 252 descriptor-supported external pairs.](../figures/main/figure8_failure_anatomy.png)

**Figure 8 | Failure anatomy on 252 descriptor-supported external pairs.** **A,** Frozen P3 and P5 probabilities for every supported pair. **B,** Pair-level Brier differences by final human outcome. **C,** Pair counts with lower loss under P3 or P5. **D,** Endpoint-degree distribution and independent-row versus dyadic standard errors. Pair-level Figure 8 source data are restricted because they contain linked records; aggregate results are available in this repository. Data provenance and interpretation are documented in the Figure 8 interpretation notes.

---

## Discussion

PF-ERI v2 identifies a distinct measurement layer in wildlife re-identification: whether an image pair contains sufficient shared evidence for human comparison. The study separates this question from both retrieval support and identity truth, then evaluates it directly with human-labelled pair outcomes.

The clearest evidence for this separation came from the external queue. Only 252 of 889 pairs satisfied the frozen dual-descriptor support rule, whereas 712 were classified as review-ready by the human endpoint. Most strikingly, 494 of 637 descriptor-unsupported pairs remained review-ready. A post hoc all-candidate analysis showed that continuous top-20-censored retrieval signals retained limited apparent discrimination of recorded reviewability, while the frozen dual-descriptor gate and human endpoint still selected substantially different subsets of the same queue.

This result clarifies the role of retrieval systems in human-assisted re-identification. MegaDescriptor and DINOv2 answer whether image relations are preserved strongly enough to enter a frozen retrieval gate. Human reviewability asks whether the visible anatomy and markings permit responsible comparison. The two decisions are related but non-equivalent. Treating retrieval rank as a substitute for reviewability collapses separate stages of the workflow into a single proxy.

The nested P3/P5 experiment provides a second result. Adding local pair evidence improved development performance across all five endpoint-disjoint folds and satisfied the prespecified qualification rule. The gain was deliberately modest: the pooled difference was +0.005863 against a +0.005 screen. Its value lay not in magnitude alone, but in its consistency under leakage-controlled development and its ability to justify a genuine frozen transport test.

External execution then overturned the development ranking. P3 outperformed P5 by 0.201870 Brier-loss units, with the complete dyadic confidence interval below zero. Pairwise losses favoured P3 on 187 of 252 supported pairs. The external result therefore represents a broad reversal rather than degradation driven by a few observations.

The reversal persisted after reconstruction of the same unanimous two-reviewer endpoint used during development: the post hoc harmonized difference was −0.198444. It also remained negative on the frozen raw model scale (−0.037224). Endpoint harmonisation and the raw-scale comparison therefore reduce two concrete alternative explanations for the observed reversal, while remaining sensitivity analyses rather than replacements for the locked primary result.

The external result demonstrates that development improvement alone was insufficient evidence of transportability. Cross-validation can establish that an added feature block improves prediction within the development system. It cannot establish that the same relationship survives a new image reservoir, a shifted endpoint distribution, and frozen external execution. By preventing post-outcome refitting, PF-ERI exposes this distinction directly.

The result also sharpens the interpretation of local matching in wildlife re-identification. Local appearance and geometric evidence remain powerful tools for identity retrieval, as demonstrated by systems such as ALFREID and WildFusion (Immonen et al., 2023; Cermak et al., 2024b). PF-ERI asks a different question: whether local pair evidence predicts the human ability to review a pair. The external reversal shows that the tested local-evidence representation was not a transportable proxy for the recorded reviewability endpoint in the frozen P5 pipeline.

Human agreement provides a third finding. Development binary agreement was only 53.4%, whereas calibration and external agreement exceeded 92%. Pair reviewability therefore behaves as a measurement outcome produced jointly by image evidence and a human review instrument, rather than as a trivial deterministic function of image quality. This makes endpoint construction itself part of the scientific problem.

The methodological contribution of PF-ERI is consequently broader than the performance of either P3 or P5. The study combines endpoint-disjoint pair development, content-hash deduplication, prespecified qualification, frozen model bundles, human-labelled calibration, outcome-sealed execution, dyadic inference, and hash-bound evidence manifests into a single auditable evaluation architecture. The fact that the stronger development model subsequently failed is precisely the type of result this architecture is designed to reveal.

For conservation machine learning, the broader implication is straightforward: **different stages of a human-AI workflow require different validation targets**. Retrieval support, evidence admission, and identity judgement should not be assumed to measure the same latent quantity. Direct measurement of each operational endpoint makes it possible to determine how automatic proxies perform and which parts of a pipeline transport.

---

## Limitations

The human endpoint was produced by a specific four-reviewer measurement system. Development used unanimous two-reviewer admission, whereas external categorical disagreements underwent blinded third-reviewer adjudication. A post hoc sensitivity reconstructed the development rule from the two recorded external first-pass decisions, changing six of the 252 supported-pair binary labels while preserving the negative model difference. The study nevertheless evaluates the recorded operational endpoint generated by these review procedures rather than reviewer-independent human consensus. Reviewer-specific effects, reviewer-pair effects, and generalisation to an unseen reviewer population were not separately estimated.

The development and external comparisons also differed in statistical construction. Development used inverse-square-root inclusion-probability weighting, whereas the external estimand used full inverse-probability weighting. In addition, P3 and P5 received separately fitted logistic probability transformations before frozen external execution. The raw-scale sensitivity shows that apparent calibration was not necessary for the P3-favouring direction, but the present design does not decompose the reversal uniquely into contributions from the local-evidence block, probability transformation, weighting scheme, or distribution shift.

External collection contained a documented prospective-protocol deviation involving the recorded release gate and application-version audit. Original response files were preserved unchanged, and retrospective reviewer attestations supported human authorship of the decisions. These records do not establish interface-version equivalence, so the external stage is best interpreted as a frozen outcome-sealed external execution rather than a fully compliant prospective trial.

Finally, PF-ERI evaluates pair reviewability rather than identity correctness. It does not estimate same-individual classification accuracy, review time, encounter-history accuracy, population-estimation effects, conservation outcomes, or deployment utility. Those quantities represent downstream stages of the re-identification workflow and require separate validation.

---

## Conclusion

PF-ERI v2 establishes pair reviewability as an explicit operational target between candidate retrieval and identity review in wildlife re-identification.

The external queue showed that retrieval support and human reviewability are not interchangeable: 494 descriptor-unsupported pairs were nevertheless judged review-ready. The tested P5 specification then produced a consistent development advantage before undergoing frozen external execution, where its ranking reversed decisively against the descriptor-plus-quality control model. The post hoc sensitivity showed that this reversal persisted under the same unanimous two-reviewer endpoint used during development and on the frozen raw model scale.

Together, these results show that retrieval support, pair-level evidence admission, and identity judgement should be validated as separate stages of a wildlife re-identification pipeline.

Outcome-sealed external testing separated development qualification from external transport. A model that qualified under endpoint-disjoint development was allowed to fail without post-outcome rescue, revealing a transport boundary that development performance alone could not expose.

PF-ERI therefore contributes both an operational measurement target and an auditable framework for testing whether automatic pair-evidence proxies survive external transport.

---

## Data and code availability

This curated repository is retained as a local/private public-release candidate during submission preparation. A public hosting location may be added later in accordance with venue policy.

This release contains frozen aggregate model and calibration records, checksums, automated public-result validation, editable derived tables, and public-safe figure source files. It does not distribute restricted upstream records or the private end-to-end analysis and display builders.

Original photographs, sensitive locations, and identity mappings are not distributed with the manuscript. Access to restricted material remains governed by source licences and conservation safeguards.

---

## Ethics statement

The study used existing wildlife photographs from public databases and derived pair measurements. It involved no capture, handling, intervention, or experimentation with live animals.

The human task consisted of wildlife-image review. Reviewer identities are represented by pseudonymous codes, and only aggregate response statistics are reported.

At the time of writing, no institutional determination regarding exemption or review requirements had been obtained.

---

## Author contributions

Dean Shen completed the conceptualisation, methodology, software, validation, formal analysis, investigation, data curation, visualisation, project administration, original drafting, and manuscript revision.

The author approved the manuscript and accepts responsibility for the work.

---

## Acknowledgements

The author thanks the professor who helped connect the project to a wildlife-computing opportunity, the Urban Wildlife Information Network, and the four human reviewers.

The reviewers contributed blinded development, calibration, and external evaluation judgements but did not participate in study conception, model development, statistical analysis, interpretation, or authorship.

---

## Funding

This research received no external funding.

## Competing interests

The author declares no competing interests.

## References

Adam, L., Cermak, V., Papafitsoros, K., and Picek, L. (2025). WildlifeReID-10k: Wildlife re-identification dataset with 10k individual animals. *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops*. https://doi.org/10.1109/CVPRW67362.2025.00197

Angelopoulos, A. N., Bates, S., Fisch, A., Lei, L., and Schuster, T. (2024). Conformal risk control. *International Conference on Learning Representations*. https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

Cermak, V., Picek, L., Adam, L., and Papafitsoros, K. (2024a). WildlifeDatasets: An open-source toolkit for animal re-identification. *Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision*. https://doi.org/10.1109/WACV57701.2024.00585

Cermak, V., Picek, L., Adam, L., Neumann, L., and Matas, J. (2024b). WildFusion: Individual animal identification with calibrated similarity fusion. *arXiv*. https://doi.org/10.48550/arXiv.2408.12934

Geifman, Y., and El-Yaniv, R. (2019). SelectiveNet: A deep neural network with an integrated reject option. *Proceedings of Machine Learning Research, 97*, 2151–2159. https://proceedings.mlr.press/v97/geifman19a.html

Hendrickx, K., Perini, L., Van der Plas, D., Meert, W., and Davis, J. (2024). Machine learning with a reject option: A survey. *Machine Learning*. https://doi.org/10.1007/s10994-024-06534-x

Immonen, V., Nepovinnykh, E., Eerola, T., Stewart, C. V., and Kalviainen, H. (2023). Combining feature aggregation and geometric similarity for re-identification of patterned animals. *Camera Traps, AI and Ecology*. https://doi.org/10.48550/arXiv.2308.06335

Oquab, M., Darcet, T., Moutakanni, T., Vo, H., Szafraniec, M., and others. (2023). DINOv2: Learning robust visual features without supervision. *arXiv*. https://doi.org/10.48550/arXiv.2304.07193

Pereira, K. S., Gibson, L., Biggs, D., Samarasinghe, D., and Braczkowski, A. (2022). Individual identification of large felids in field studies: Common methods, challenges, and implications for conservation science. *Frontiers in Ecology and Evolution, 10*, 866403. https://doi.org/10.3389/fevo.2022.866403

Schlett, T., Rathgeb, C., Henniger, O., Galbally, J., Fierrez, J., and Busch, C. (2022). Face image quality assessment: A literature survey. *ACM Computing Surveys, 54*(10s). https://doi.org/10.1145/3507901

Schneider, S., Taylor, G. W., Linquist, S., and Kremer, S. C. (2019). Past, present and future approaches using computer vision for animal re-identification from camera trap data. *Methods in Ecology and Evolution, 10*(4), 461–470. https://doi.org/10.1111/2041-210X.13133

Tuia, D., Kellenberger, B., Beery, S., Costelloe, B. R., Zuffi, S., and others. (2022). Perspectives in machine learning for wildlife conservation. *Nature Communications, 13*, 792. https://doi.org/10.1038/s41467-022-27980-y

Vidal, M., Wolf, N., Rosenberg, B., Harris, B. P., and Mathis, A. (2021). Perspectives on individual animal identification from biology and computer vision. *Integrative and Comparative Biology, 61*(3), 900–916. https://doi.org/10.1093/icb/icab107

Villon, S., Mouillot, D., Chaumont, M., Subsol, G., Claverie, T., and Villeger, S. (2020). A new method to control error rates in automated species identification with deep learning algorithms. *Scientific Reports, 10*, 10972. https://doi.org/10.1038/s41598-020-67573-7

Whytock, R. C., Swiezewski, J., Zwerts, J. A., Bara-Slupski, T., Pambo, A. F. K., and others. (2021). Robust ecological analysis of camera trap data labelled by a machine learning model. *Methods in Ecology and Evolution, 12*(6), 1080–1092. https://doi.org/10.1111/2041-210X.13576

Yang, J., Zhang, J., Yu, F., Jiang, X., Zhang, M., Sun, X., Chen, Y.-C., and Zheng, W.-S. (2021). Learning to know where to see: A visibility-aware approach for occluded person re-identification. *Proceedings of the IEEE/CVF International Conference on Computer Vision*. https://doi.org/10.1109/ICCV48922.2021.01167
