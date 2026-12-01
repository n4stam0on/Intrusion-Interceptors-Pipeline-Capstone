# Full-paper review — December 1, 2026

Supports #28, #8 and the final comparison. Kien's Codex-assisted source review
uses the user-supplied 22-page PDF of [XMID-MQTT, DOI
10.1007/s10207-025-01036-w](https://doi.org/10.1007/s10207-025-01036-w).
Page references below count PDF pages from 1. The relevant figures/tables were
visually checked as well as searching the full extracted text.

PDF SHA-256: `551e7931084da155a537e7482c698416a75d9ebe707adcdccc511d017b22291b`.
The copyrighted PDF is not redistributed in this repository.

| Location | Source finding | Consequence for our report |
| --- | --- | --- |
| p.6, Section 4 and Figure 2 | CSV combination, encoding, Min-Max scaling and 80/20 preparation precede classification | The ratio aligns; our omitted scaling and removed IPs remain deviations |
| p.7, Section 4.2 | Describes categorical encoding including IP fields and Min-Max normalization | Do not describe the numeric-only team pipeline as the identical paper recipe |
| p.8, Section 4.3, RF item | Describes RF's ensemble/majority mechanism without a numeric tree-count/depth/seed recipe | Our 100 trees, seed 42 and effective scikit-learn defaults are team settings |
| p.10, Section 5 | Discusses RF performance and possible tuning without giving a reproducible parameter search | Do not invent a paper search grid or attribute defaults to the paper |
| p.11, Table 2 | RF Bi-flow accuracy is 99.99% | This is the selected comparison |
| p.11, Table 3 | Linear SVM Bi-flow accuracy is 99.16% | This is a different classifier |

No RF tree count, maximum depth, random seed or executable tuning/search recipe
was found in the supplied full PDF. This finding concerns that PDF; it does not
assert that unavailable author code or supplementary material cannot contain
additional details. Effective team parameters are saved in each RF metrics JSON.

## Additional fidelity gap: class distribution

Figure 4 on PDF p.7 reports these Bi-flow proportions. Our figures below use
the complete deduplicated prepared dataset, not the raw-file inventory.

| Class | Paper Figure 4 | Our prepared records | Our prepared share |
| --- | ---: | ---: | ---: |
| normal | 37.31% | 86,008 | 72.34% |
| mqtt_bruteforce | 25.65% | 14,544 | 12.23% |
| scan_A | 12.35% | 2,001 | 1.68% |
| scan_sU | 12.35% | 2,232 | 1.88% |
| sparta | 12.35% | 14,116 | 11.87% |

Paper percentages sum to 100.01% because of rounding. These are different
populations/stages; the discrepancy alone does not identify its cause. Source
version, row selection, balancing, duplication and preparation choices need
reconciliation before an identical reproduction can be claimed. Our code does
not implement balancing to match that chart. Accuracy closeness is insufficient
when class proportions and preparation differ.

## Follow-up that would resolve uncertainty

Ask the paper authors for the exact Bi-flow file/version, selection/balancing
steps, split membership, feature list and RF settings. Compare official-archive
checksums with our recorded mirror. If the team runs a paper-style variant,
specify its encoding and scaling precisely, fit learned transforms on training
data only, and report it as a separate experiment. None of these unrun checks
should be marked as a completed result.
