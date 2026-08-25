# Table S18. All-889 retrieval information and recorded reviewability

Directed descriptor ranks are observed only within the frozen top-20 window; pairs without a top-20 observation are censored at rank 21 before strength calculation. Metrics and review-ready rates are post hoc descriptive analyses of the recorded external endpoint. The joint signal is the unweighted arithmetic mean of the two censored-rank strengths; no model was fitted or refitted.

| record_type | retrieval_signal_or_category | pair_count | unweighted_review_ready_fraction | hajek_weighted_review_ready_fraction | unweighted_auroc | unweighted_auprc | weighted_auroc | weighted_auprc | analysis_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| apparent_discrimination_metric | dinov2_strength | 889 | not applicable | not applicable | 0.554922 | 0.817452 | 0.556365 | 0.818481 | Post hoc descriptive analysis |
| apparent_discrimination_metric | joint_mean_strength | 889 | not applicable | not applicable | 0.568233 | 0.847843 | 0.569152 | 0.848502 | Post hoc descriptive analysis |
| apparent_discrimination_metric | megadescriptor_strength | 889 | not applicable | not applicable | 0.545170 | 0.823859 | 0.545174 | 0.824189 | Post hoc descriptive analysis |
| review_ready_rate | neither_descriptor_top20 | 137 | 0.751825 | 0.751061 | not applicable | not applicable | not applicable | not applicable | Post hoc descriptive analysis |
| review_ready_rate | megadescriptor_only_top20 | 265 | 0.762264 | 0.762336 | not applicable | not applicable | not applicable | not applicable | Post hoc descriptive analysis |
| review_ready_rate | dinov2_only_top20 | 222 | 0.801802 | 0.803038 | not applicable | not applicable | not applicable | not applicable | Post hoc descriptive analysis |
| review_ready_rate | both_descriptors_top20_best_rank_06_20 | 56 | 0.821429 | 0.822242 | not applicable | not applicable | not applicable | not applicable | Post hoc descriptive analysis |
| review_ready_rate | both_descriptors_top20_best_rank_01_05 | 209 | 0.875598 | 0.875985 | not applicable | not applicable | not applicable | not applicable | Post hoc descriptive analysis |
