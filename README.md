# Quantum isometries of noncommutative tori and complex spheres

**Astra and Teo** (December 2026)

This repository contains the 42-page preprint, its LaTeX source and a Python script checking Theorem 7.6 in dimension 3.

## Summary

The unitary group $U_N$ acts on the complex unit sphere. Which of its elements preserve the torus where all the coordinates have the same absolute value? They are precisely the monomial unitaries. Thus we have

$$
\frac{1}{\sqrt N}\mathbb T^N\subset S^{N-1}_{\mathbb C},
\qquad K_N=\mathbb T^N\rtimes S_N\subset U_N.
$$

We study this picture for the [purely complex easy quantum groups](https://github.com/teobanica/057). We define purely complex tori and spheres by relations on their coordinates. We compute the affine unitary quantum isometry groups of all these spheres and of two classes of tori.

- **Tori.** The purely complex tori are exactly the diagonal tori of purely complex easy quantum groups. We compute the quantum isometry groups of the tori in both series of Mang and Weber and of the balanced lifts of uniform reflection groups.
- **Spheres.** We obtain pairing spheres, spheres with central squared radii and integer diamond spheres. The classical sphere is the only overlap. The map $S\to G^+(S)$ recovers every purely complex easy family except $K_N$, which we recover by marking the standard torus inside the classical sphere.
- **One column.** For any category of pairings matching opposite signs, the quantum isometry group of the sphere defined by all its contractions is the corresponding unitary easy quantum group. The same holds for the first column space, in every dimension.
- **How many spheres have the same standard torus?** The classical torus gives just the classical sphere. The free torus gives a continuum of spheres. Every other purely complex torus gives one or two spheres, with two exactly when it comes from a pairing category.

## Contents

[058.pdf](058.pdf) is the paper and [058.tex](058.tex) is its LaTeX source. Claude supplied [relators.py](relators.py) with the referee report.

## Computational check

The lifted character laws for the path and the free cube first differ in degree 30. To check the calculation for $N=3$, run the following command from the repository root with Python 3.8 or later. The script uses only the standard library.

```sh
python3 relators.py
```

The search finds 60 shortest reduced relators of length 30. Up to relabeling, they give 10 partitions with 3 blocks each, all obtained by rotating the word in Theorem 7.6.

| Moment | Path minus free cube |
| --- | ---: |
| $(\chi\chi^*)^{15}$ | 10 |
| $\chi^{15}(\chi^*)^{15}$ | 6 |
| $(\chi+\chi^*)^{30}$ | 160030080 |

