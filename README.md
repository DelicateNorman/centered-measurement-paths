# Selected sums via products without repeated settings

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal solver contributions (50% each), including supervision and computing resources.

A further partial result for [proposal #3554](https://github.com/OpenRSI-Foundation/physics-commons/issues/3554), the arbitrary-rank extension of [Designolle and Farkas, Theorem 9](https://arxiv.org/pdf/2609.20728v1#page=7). For **at most 41 settings or at most five outcomes** the spectral lower bound holds, with equality precisely at algebraically unbiased tuples of full order. Either parameter may be unbounded when the other is restricted as stated. We have not proved the bound for all parameters, nor that all equality cases exist.

[19-page proof](proof.pdf) · [continuous text](submission/proof.md) · [theorem](theorem.md) · [sources](sources.md)

The [Gram test](rayleigh.md) retains its [residual](residual.md), including the [anchor contribution](inequality.md). A [support estimate](propagation.md) leads to a [scalar sufficient condition](scalar.md). The [two substitutions](normalized.md) cover infinite rays via bounded intervals.

## Reproduce the scalar proof

From this directory, using only Python 3 standard library:

```sh
python3 -B verify.py cover.json
python3 -B controls.py
```

The [verifier](verify.py) uses exact integer trailing minors and rational bounds with explicit outward rounding. The [cover](cover.json) is the full witness. It contains 2,023 intervals on 42 rays and 630 individual pairs. See [the verification method](certificate.md) and [actual output](check_output.txt). The [negative controls](controls.py) include one out-of-scope cell, which tests failure of the sufficient condition only.

To independently regenerate the cover with python-flint 0.9.0 run `python3 -B interval.py` in a copy (overwrites cover.json). This uses leading minors and 144-bit Arb balls. The printed maximum for each ray is a rounded summary, not an input to the proof. The rational verification does not import the generator. The scalar checks are part of an analytic proof, not an automatic decision procedure for the general problem.

## Additional checks

`python3 -B direct.py` (NumPy 2.5.5) uses random complex frames and explicit permutation sums to compare the identities on 2,734 strings. See [scope](checks.md); floating results may vary. The four small exploratory scripts explore.py, compare.py, carry.py and bonus.py are early estimates with successively different relaxations. They are not required and do not supply any rigorous signs. To rebuild the combined text and PDF run `python3 -B render.py` with Pandoc and pdfLaTeX (newtx, Source Sans Pro).

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, programming, testing and writing; Python 3.12.3. [Research log](log.md) · [67 dated redacted technical tool excerpts](trace/actions.jsonl). The selections include exploratory calculations, the two failed matrix diagnostics and their fixes. They are not a full session export.

Original text and data CC BY 4.0. Code Apache-2.0. Cited works retain their own terms.
