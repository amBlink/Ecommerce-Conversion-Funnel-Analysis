# Recommendations
1. Investigate mobile checkout: review form usability, payment errors and load times. Test a simplified checkout with randomized assignment; primary metric checkout completion, guardrails payment errors and refunds. The simulated 37-point gap is a prioritization signal, not proof of a real problem.
2. Investigate product-to-cart friction: test clearer shipping information and add-to-cart placement. Measure product-to-cart conversion and purchase conversion together.
3. Instrument stage events consistently; validate session deduplication and sequential event definitions. Collect real timestamps and order values before estimating revenue impact.

## Interview talking points
Explain why session conversion and checkout completion use different denominators. Describe the largest drop (824 sessions), then compare mobile and desktop checkout completion. Explain that the dataset is simulated and the device effect is intentionally encoded. Describe how SQL totals were reconciled with Python and how filter logic was tested. Propose an A/B test rather than claiming causation.
