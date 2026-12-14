# TDCOSMO IV: Hierarchical time-delay cosmography -- joint inference of the Hubble constant and galaxy density profiles

[2007.02941v3](https://arxiv.org/abs/2007.02941v3) · Review 0.1.0-rc3

**Reproduced in scope.** The notebook reproduces all 26 printed entries. The lead author confirmed that Table 6 is ambiguous where two definitions of scatter apply.

**Limit:** We found that switching scatter columns leaves all five archived H₀ summaries unchanged. The author confirmed only the ambiguity.

## Checked scope

- TDCOSMO IV · Read the five archived chains after discarding 400 steps, with no thinning. Compare medians and both interval sides to one unit of the last digit. The generation history of the archived chains is unknown.

Not checked: Convergence, refitting, the choice of priors and any change in the Hubble tension

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Table 6 and text — The notebook column choices recover 26 medians with both errors. All four table-linked H₀ summaries and the additional flat-prior result agree. Both checks used the same archived chains. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Table 6, two rows with integral-field data — Author-confirmed minor finding. Table 6 has one scatter heading where two definitions apply. The lead author confirmed this ambiguity and pointed to the notebook for the definition used. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Reconstruct the two sets of scatter intervals and five Hubble constant summaries from archived quantiles. The full analysis and documentary observations are outside this replay.
