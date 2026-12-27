# Residual Conductors and Heights in Semistable Elliptic Families

**[Published in certXiv.org](https://certxiv.org/abs/certxiv:2612.00201v1)** · certxiv:2612.00201v1 · 2026-12-27

Tom Maciejewski · [Linked PDF](article.pdf) · [LaTeX source](article.tex) · [Original verification snapshot](https://github.com/tommac/abc-residual/tree/bdc08060430dca025c60e1d6537c102f6f230063)

certXiv reports TCB-2 for the article. The TCB-2 replay checked finite computations at the linked commit. The general theorems rely on the written proofs.

A fixed irreducible representation of conductor 55 is realized by infinitely many semistable elliptic curves with prescribed multiplicative reduction at selected primes. In two families with large rational torsion, every input prime away from the residual characteristic disappears from the residual conductor. The paper contrasts this loss with a finiteness result for bounded residual conductor.

The script checks finite cases only. The general mathematical arguments are written proofs.

## Replay

Use Python 3.9 or later with only its standard library.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -I -B verify_residual.py
~~~

## Suggested citation

Tom Maciejewski. “[Residual Conductors and Heights in Semistable Elliptic Families](https://certxiv.org/abs/certxiv:2612.00201v1).” *certXiv*, 2026, certxiv:2612.00201v1. [BibTeX](citation.bib)

The distribution PDF adds a clickable edition link on page one. The archived edition at certXiv preserves the original submission. The mathematical text is identical.
