# Table S17. External endpoint and prediction-scale sensitivities

All rows retain the frozen 252-pair support restriction, full inverse-probability weights, and physical endpoint-clustered interval. The harmonized endpoint maps only two first-pass review-ready decisions to review-ready and does not use third-reviewer adjudication. The three non-reference rows are post hoc reviewer-requested sensitivities; no models or calibration transformations were refit.

| analysis | endpoint | prediction_scale | pair_count | p3_weighted_brier | p5_weighted_brier | p3_minus_p5 | interval_95 | p3_lower_loss_pairs | p5_lower_loss_pairs | analysis_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| External adjudicated / apparent-calibrated | accepted adjudicated external endpoint | frozen apparent-calibrated probability | 252 | 0.307246 | 0.509116 | -0.201870 | [-0.224671, -0.179068] | 187 | 65 | Locked primary reference |
| External harmonized / apparent-calibrated | two-first-pass unanimous external endpoint | frozen apparent-calibrated probability | 252 | 0.306845 | 0.505289 | -0.198444 | [-0.221715, -0.175173] | 185 | 67 | Post hoc reviewer-requested sensitivity |
| External adjudicated / raw | accepted adjudicated external endpoint | frozen base-model raw probability | 252 | 0.419954 | 0.457377 | -0.037423 | [-0.044962, -0.029885] | 187 | 65 | Post hoc reviewer-requested sensitivity |
| External harmonized / raw | two-first-pass unanimous external endpoint | frozen base-model raw probability | 252 | 0.411507 | 0.448731 | -0.037224 | [-0.044663, -0.029785] | 185 | 67 | Post hoc reviewer-requested sensitivity |
