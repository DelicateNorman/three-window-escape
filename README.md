# Escape through three small windows

[Research note](proof.pdf) · [Checks](audit.md) · [Development](log.md)

Which arrangement minimizes late survival in a circular billiard? We establish the best two-window offset and reduce the three-window problem to bounded continuous optimizations over finitely many rational base layouts. The global three-window comparison is open.

![One trial and a slice through its limiting cost](windows.png)

## Reproduction

Run **sh run.sh** with assertions enabled and compare with [output.txt](output.txt). Tested with Python 3.12.3, python-flint 0.9.0, SymPy and NumPy. Floating results can differ in their last digits. Use **python3 figure.py** with Matplotlib to regenerate the illustration and run **pdflatex proof.tex** twice with newtx installed. Optional **python3 search.py** uses SciPy and NumPy. Its local estimates for base denominators through 18 depend on discretization and optimizer behavior.

## Checking a proposed counterexample

Run **python3 verify.py trial.json** on a JSON list of six integers [s,i,j,d,u,v]. The starting points in turns are 0, i/s + a u/d and j/s + a v/d for width a in turns. Require s,d positive and 0 ≤ i,j < s. At equal base positions the corresponding drift speeds must differ by at least one. The example

    [2,0,1,10000,14178,11036]

should be rejected. Acceptance requires exact cost less than 0.25965783481047799776, a sufficient condition for a strict improvement. For closer comparisons a sharper enclosure may be necessary. A rejection leaves global optimality undecided. Use trusted input sizes. The program iterates over all s residues and resolves every integer crossing in relative displacement.

## Attribution

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposer shares of 50% each including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with literature, derivations, testing, code, graphics and writing. Original text, figures and data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
