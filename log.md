# Development record

26 December 2026. The [timestamped excerpts](actions.jsonl) contain selected technical inputs from development, with unrelated work omitted.

1. Revisited the exact fixed-aperture formula and checked normalization using free path time and the invariant collision measure. Extracted phase weights from the divisor sum.
2. Derived the two-window optimum by summing the fourth-order Fourier series and splitting denominators by parity. Tested small three-window denominators with continuous drift. A pair on the same side and a third window across the disk gave a competitive score.
3. Partitioned the two parity classes at crossings. Replaced exploratory quadrature with exact affine-gap integration. Derived a separate rational expression inside one box and certified its curvature and value.
4. Analyzed the remaining cases by Fourier projection. Independent review exposed insufficient justification for an absolute derivative bound. Revised it using two sine norms and checked the constants for tails, large drift and the prime-power product again.
5. Compared with an independent exact implementation and finite-width sums. The resulting cutoff is too large for the exploratory search to establish global optimality.
