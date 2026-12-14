# Review protocol for 2007.02941v3

Public edition of the first-pass protocol. The decision rules below are selected excerpts from the original records. Codes C1, C2 and so on refer to the original tests. S0 denotes a presentation issue, S1 a local calculation issue and V5 the later critique. Conditions describe planned tests, not outcomes. File names refer to the original analysis. The replay in this package uses saved summaries. [Source fingerprints](SOURCES.json) identify the original files and revisions.

Read the five archived chains after discarding 400 steps, with no thinning. Compare medians and both interval sides to one unit of the last digit. The generation history of the archived chains is unknown.

## PROTOCOL.md (2026-12-08)

SHA-256 `1ceed74799f5b0d4be550d0d74d3a339b0bcc6326749fcb1c422c5c2225ef399`

**Historical values only.** The collaboration [advises against using the joint SDSS result quoted below](https://arxiv.org/pdf/2506.03023v4#page=25) because of underestimated spectroscopic errors. This later warning is separate from the two table cells.

~~~text
- **C1 Table 6, TDCOSMO-only row.** H0 74.5 -6.1/+5.6, lambda_int,0 1.02 -0.09/+0.08, alpha_lambda 0.00 +/- 0.07, sigma(lambda_int) 0.01 -0.01/+0.03, a_ani 2.32 -1.17/+1.62, sigma(a_ani) 0.16 -0.14/+0.50.
- **C2 TDCOSMO+SLACS_IFU row**, **C3 TDCOSMO+SLACS_SDSS row**, **C4 TDCOSMO+SLACS_SDSS+IFU row** (headline 67.4 -3.2/+4.1); values in `paper_values.json`.
- Rule per entry: median and both error bars from the chain are rounded to the printed precision. All equal, or differing by at most one unit in the last printed digit (rounding at a boundary, burn-in choice): `reproduced`. Larger difference in any entry: `not reproduced` for that entry, with the value; S0 if no H0 entry moves by more than 0.5 km/s/Mpc, otherwise an S1 candidate only after V5 checks the chain-to-row mapping. If the notebook does not fix the burn-in, the Stage 2 amendment precommits one (the emcee default of no discard is not assumed) and reports a sensitivity over {0, 25 %, 50 %} of iterations descriptively.
- A row whose chain cannot be identified uniquely from the notebook code: `not_checked`, no severity.
~~~

## PROTOCOL-AMENDMENT-1.md (2026-12-09)

SHA-256 `65fa92bf00dd57c89486a65e62ad2456bd51e9bd79d442d407070f929112d336`

~~~text
- The restricted unpickler is removed. `TDCOSMO_sample/DES0408-5354_processed.pkl` is read as bytes and passed once through `pickletools.genops`; no object is ever constructed.
- The `pickle_allowlist` convention is withdrawn.
- For every group and dataset: name, kind, dataset shape and dtype, and the list of attribute names. No attribute value is fetched except the names in `conventions.json` `h5_bookkeeping_attrs` (nwalkers, ndim, iteration, has_blobs, version), and each of those only after `h5a.open` shows a scalar shape and an integer, boolean or string type; otherwise it is listed as not read with its shape and type.
- No dataset contents are read (`dataset_reads: 0` by construction: no dataset read call exists in the code).
~~~

## PROTOCOL-AMENDMENT-1a.md (2026-12-09)

SHA-256 `ad6963cb865c8f5d0dc442a56fc633e4f4c9ca741921c27ca4f622221e1c1bb9`

See the original revision fingerprint in SOURCES.json. No additional decision rule is quoted here.

## PROTOCOL-AMENDMENT-2.md (2026-12-12)

SHA-256 `505f9a53a4664260d36ac70fad92870cf64a3c7f1ceeecefc14851cfcd8ab50d`

~~~text
- **Files.** The TDCOSMO-only row is the file the joint notebook loads explicitly (cell 12). The three joint rows follow the joint notebook's filename construction under its active flags (`lambda_slope`, `omega_m_prior`, `log_scatter`, `ifu_mst_sampling_separate`, all True), which yields exactly the three archived names. The flat-prior file is the sample notebook's `om_prior=False` branch, labelled U([0.05, 0.5]) in its figure.
- **Column indices** are those of the authors' table-print cell (joint cell 15). Independently, hierarc 1.0.0 `ParamManager.param_list` (cosmo + lens + kin) gives the parameter order for each sampler configuration; the expected ndim from that order equals the frozen `ndim` attribute of every file (7, 9, 8, 10, 7).
- **Transformations: none.** The sampler keyword `log_scatter` is commented out in both notebooks and defaults to False in hierarc 1.0.0, so all columns are linear. The `_log_scatter` file suffix and `CustomPrior(log_scatter=True)` only add log(1/x) prior terms. A logarithmic prior is not a reason to exponentiate a column.
- **Percentiles and format.** `numpy.percentile` 16/50/84 with default linear interpolation, as `corner.quantile` does without weights; the error bars are `q50 − q16` and `q84 − q50`, each formatted separately to the printed decimals (H0 one, others two), as lenstronomy 1.5.1 `plot_util.result_string` does.
- Per entry: printed and computed median and both error bars at printed precision; all within one unit of the last printed digit: `reproduced` (exact matches reported separately). Larger difference: `not reproduced` for that entry with the value; S0 if no H0 entry moves by more than 0.5 km/s/Mpc, otherwise an S1 candidate only after V5 checks the mapping.
- Burn-in sensitivity over {0, 25 %, 50 %} of iterations: descriptive only.
- A row whose bookkeeping differs from the mapping: `not_checked`, no severity.
- C5: macros Htdcosmo, Htdcosmoifu, HtdcosmoSLACS, Hjoint equal to the Table 6 H0 entries (static); HtdcosmoFlatOmega 75.5 +7.0/−6.9 graded against the flat-prior chain with the same rule.
- No S2/S3 can come from this plan.
~~~
