# TDCOSMO IV | Evidence and limits

[Reviewed preprint 2007.02941v3](https://arxiv.org/abs/2007.02941v3) · [Journal record](https://doi.org/10.1051/0004-6361/202038861) · [Source versions, input URLs and checksums](SOURCES.json)

In Table 5 the two widths are distinct. Using zero-based indexing, the joint notebook prints column 5 for both integral-field rows. Column 3 corresponds to the heading. In row order, the printed intervals are 0.07 (−0.05, +0.09) and 0.06 (−0.04, +0.08). The population intervals are 0.01 (−0.01, +0.04) and 0.02 (−0.01, +0.04). The lower prior bounds are 0.01 for the instrument width and 0.001 for the population width. A rounded endpoint of zero is misleading. The widths are conditional on effective radius divided by Einstein radius minus one. Their difference does not isolate a calibration error. A&A retains these entries. Separately, [TDCOSMO 2025, section 10.1.2](https://arxiv.org/pdf/2506.03023v4#page=25) advises against using the historical joint SDSS result because of underestimated spectroscopic errors. That caution concerns a separate issue.

## Author-confirmed minor finding

On 14 December 2026 the lead author confirmed the ambiguity in Table 6 when two scatter definitions apply. He pointed to the notebook for the choice used. The column comparison, numerical values and H₀ checks below are ours. The reply did not endorse particular numbers or announce a correction.

## Source comparisons and saved results

Table 6 reproduces 26 out of 26 printed triplets with the notebook selectors, and 24 out of 26 with the columns corresponding to the headings. The affected rows above are TDCOSMO + SLACS IFU and TDCOSMO + SLACS SDSS + IFU, respectively. Compare [the quantiles](values.json) after the 400-step discard. The four H₀ medians in table order are 74.5, 73.3, 67.4 and 67.4 km/s/Mpc, with a separate flat-prior median of 75.5. The collaboration [advises against using the historical joint SDSS estimate](https://arxiv.org/pdf/2506.03023v4#page=25). Selecting a different scatter column leaves the five H₀ columns unchanged.

## What the code checks

Reconstruct the two sets of scatter intervals and five Hubble constant summaries from archived quantiles. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. All other comparisons are documentary here.

[Original method excerpts](METHOD.md) · [Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Convergence, refitting, the choice of priors and any change in the Hubble tension remain outside the checked scope.
