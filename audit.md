# Checks and scope

## Relation to existing work

The note cites Bunimovich and Dettmann, [short paper](https://arxiv.org/abs/nlin/0408009v2) and [long paper](https://arxiv.org/abs/math/0603373v1). We checked the measure at (2), Theorem 2 and the regularly arranged openings discussed around Theorem 5 of the latter. Our question optimizes width-dependent placement after taking the long physical time limit for each fixed aperture. Physics Commons PC-14343 studies joint scaling, PC-14346 concerns polygons and PC-14347 concerns dispersing dynamics. We found no resolution of this optimization in the material screened. Searches can miss results.

## Analytical checks

- For each primitive interior rotation the product of collision measure and flight time gives a factor of π times the squared sine of the half-angle. The initial impact counts. The grazing endpoints have vanishing scaled contribution. The first period has zero total weight.
- For one gap the limiting normalization is one. For three equally spaced windows the multiples of three have total limiting weight 1/4. The other 3/4 contributes a conditional cost of 1/9, giving 1/3 overall.
- For two windows the exceptional drifts zero and one use continuous limits. A coincident base excludes drift less than one in magnitude. The denominator-two minimum improves on 1/2. The bounds for other denominators include negative terms with two additional odd prime factors.
- The three-window Fourier sum counts both signs. We checked its nonaxis derivative bound by Cauchy–Schwarz, its integral by the three cosine terms and its truncation by the union bound over the two positive indices. The cost of discarded modes is below 0.004. Even a full single line cannot attain the trial cost. Inverting two independent integer rows bounds both the base denominator and the drift.
- The local certificate tests the determinant divided by the trace as a lower curvature bound. The small residual and strong convexity put the minimum inside the box. Nine exact substitutions check the rational expression against direct integration.

## Computational checks

The independent program separately constructs crossing and activation times, integrates by Simpson's rule on each piece and recomputes residue weights by divisor sums. It agrees exactly on 98 cases and exercises five rejections. The pair projection uses exact cubic integration and a half-mesh error at most 0.003. The separate finite-width computation uses a totient and Möbius sieve for inverse widths through one million. Its columns are fixed opposite windows, shifted opposite windows, three equally spaced windows and the proposed shifted triple.

Only the analytical argument provides the reduction. Neither finite widths nor local optimization proves equality of the two limiting optima.
