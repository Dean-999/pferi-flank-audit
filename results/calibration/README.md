# Frozen calibration summaries

These files describe the frozen logistic probability transformations applied to
P3 and P5 after fitting on a separate 448-pair human-labelled calibration
sample. They are included to document the transformed probability scale used
in the frozen external evaluation and in Figure 7.

The transformations are **apparent** and **in-sample** for that calibration
sample. They do not establish calibration transport to the external queue.
The public release does not include the linked fitting records, so it cannot
refit the transformations or reproduce their bootstrap uncertainty.

`p3_calibration_fit.json` and `p5_calibration_fit.json` contain the frozen
intercept, slope, standard errors, convergence status, and clipping rule.
The remaining JSON files provide aggregate balance, bootstrap, and
calibratability summaries only.
