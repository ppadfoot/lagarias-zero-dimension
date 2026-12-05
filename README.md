# Powers of two in ternary: zero-dimensional exceptional sets

Contact email: <yuzhakovtimofei@gmail.com>

**Timofei Iuzhakov** · Research preprint · **Version 4.0.0 — 12 November 2026**

## Exact multiplier density in Lagarias's Problem 1.11

Let $\Sigma\subset\mathbb Z_3$ be the set with ternary digits $0,1$. Among positive integers $M\le X$, let $M_H(X)$ count those for which $\{x\in\Sigma:Mx\in\Sigma\}$ has positive Hausdorff dimension. The supplement proves

$$
M_H(X)=\frac{X}{2}+O\!\left(X\left(\frac{\log X}{\log\log X}\right)^{-9/73}\right).
$$

The leading constant $1/2$ is the density of integers whose lowest nonzero ternary digit is $1$. Almost every integer in that class gives a positive-dimensional intersection. Version 4, Theorem 14.1, established the order of growth $M_H(X)\asymp X$. [Proof of the asymptotic, added 5 December 2026](paper/multiplier-density.md) · [Lagarias's Problem 1.11](https://doi.org/10.1112/jlms/jdn080)

For Erdős's original Problem 406, the starting point is fixed at $1$ and the multipliers are $2^n$. Finiteness of those visits remains open. The dimension results for this doubling map appear below.

## Manuscript v4.0.0

The paper proves the dimension assertions in two conjectures of Lagarias: the 3-adic conjecture and the real conjecture. In both settings, it also proves the stronger conclusion of packing dimension zero. Version 2 added uniform finite-visit control. Version 3 added generic absence of three visits, digital rigidity and linear-order multiplier counting. **Version 4 now determines the generalized exceptional dimension exactly, computes the typical multiplicative-intersection dimension, and resolves the circle dimension question.**

[**Read the current paper — 54 pages**](https://github.com/ppadfoot/lagarias-zero-dimension/releases/download/v4.0.0/lagarias_zero_dimension.pdf) · [v4 release](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v4.0.0) · [v3](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v3.0.0) · [v2](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v2.0.0) · [Original v1](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v1.0.0) · [How to cite](#citation)

## Version 4: exact dimensions and the circle problem

**The same article, extended with three complete proof sections. The author, title and citation key `iuzhakov2026lagarias` stay the same. All proofs from v1–v3 remain included.**

The new results distinguish three different questions: infinitely many **integer multipliers**, a **typical 3-adic multiplier**, and visits **modulo one**. They give exact dimension answers in each stated setting.

| New result | Mathematical advance |
| --- | --- |
| **Exact generalized exceptional dimension — Section 15** | $`\dim_H E_*=\dim_P E_*=\Gamma_*=\tfrac12\log_3 2`$. The new upper bound matches the known lower bound and identifies the generalized nesting constant. |
| **Quantitative and local strengthening — Section 15** | A convergence rate for finite intersections and the sharp bound $`\dim_A\bigcap_{\lambda\in\Lambda}\lambda^{-1}\Sigma\le\tfrac12\log_3 2`$ for every **fixed infinite family** of distinct unit multipliers. |
| **Exact typical intersection dimension — Section 16** | For Haar-almost every $`\lambda\in1+3\mathbb Z_3`$, Hausdorff, packing and both box dimensions of $`C_\lambda=\Sigma\cap\lambda^{-1}\Sigma`$ equal $`\log_3(4/3)`$. |
| **All-unit coding and the sharp dimension gap — Section 16** | An isometric coding extends the golden-ratio bound to arbitrary nonidentity 3-adic units and gives exact punctured dimension limits near $`\lambda=1`$. |
| **Circle exceptional-set dimension — Section 17** | Zero Hausdorff and packing dimension for infinitely many visits modulo one, with the stated extension to fixed moving targets. |

### 1. The generalized dimension is exactly one half of the Cantor dimension

Let $`E_*`$ consist of points of $`\Sigma`$ for which infinitely many positive integer multipliers prime to 3 send the point back into $`\Sigma`$. Then

```math
\boxed{\dim_H E_*=\dim_P E_*=\Gamma_*=\frac{\log 2}{2\log 3}.}
```

**Why this matters.** Abram–Lagarias had already proved the lower bound using a construction of Bolshakov. Version 4 proves the matching upper bound and determines the constant $`\Gamma_*`$ from their generalized exceptional-set problem. It also quantifies convergence of the finite-visit dimensions. The new two-window argument is proved in full, including its causal coding and entropy estimates. [Original question and lower bound](https://ems.press/content/serial-article-files/37215)

The generalized set $`E_*`$ is different from the dyadic set $`E_2`$: its dimension is positive, while the retained v1 theorem gives dimension zero for $`E_2`$. The Assouad estimate above concerns a **fixed common family** of multipliers; it is not an Assouad bound of one half for $`E_*`$ itself.

### 2. A typical intersection has an exact dimension

For almost every multiplier in $`1+3\mathbb Z_3`$,

```math
\boxed{\dim_H C_\lambda=\dim_P C_\lambda
=\underline{\dim}_B C_\lambda=\overline{\dim}_B C_\lambda
=\log_3(4/3).}
```

**Why this matters.** This computes the Haar-typical value in the parameter programme of Abram–Lagarias, §2.4. The proof combines an exact second moment, positivity of a convolution density and a separate block-measure argument for the homogeneous intersection. For every multiplier congruent to 2 modulo 3 the intersection is just $`\{0\}`$, so the two residue classes must be distinguished.

This answers the typical-value question, not the full exceptional spectrum or the Baire-category problem. It does not choose a prescribed rational multiplier such as $`4^n`$.

### 3. The circle question also has dimension zero

For the ternary Cantor set $`K_{01}\subset[0,1/2]`$ with digits 0 and 1 after the ternary point, let $`E_{\mathbb T}`$ contain the points of the circle for which $`2^n x\bmod1\in K_{01}`$ infinitely often. Version 4 proves

```math
\boxed{\dim_H E_{\mathbb T}=\dim_P E_{\mathbb T}=0.}
```

**Why this matters.** This answers the separate circle question in §5 of Lagarias's arXiv manuscript. The same dimension conclusion holds for the standard middle-thirds target $`K_{02}=2K_{01}`$. A uniform affine transfer also handles the precisely stated fixed moving targets. The circle set still contains the dyadic rationals; dimension zero does not mean emptiness. [Lagarias's paper](https://arxiv.org/abs/math/0512006)

[Version-4 source map and reviews](audit/v4/README.md) · [Version-4 checks](verification/v4/summary.json) · [Version history](CHANGELOG.md)

## Version 3: two further qualitative advances

**Version 3 extended the same article with the following results; they remain in version 4 with their original theorem numbering.**

| New result | Mathematical advance |
| --- | --- |
| **Generic absence of three visits — Theorem 13.1** | For Haar-almost every unit base, **simultaneously every nonzero starting point** has at most two Cantor visits: $`E_b^{(3)}=\{0\}`$. |
| **Exact digital rigidity — Theorem 13.2** | Complete classification of unit-coefficient ternary equations with maximal branching, with every permitted target at every finite depth. |
| **Linear multiplier count — Theorem 14.1** | $`M_H(X)\asymp X`$. This determines the order of growth in Lagarias's Problem 2 (journal Problem 1.11). |
| **A linear gap between two representation notions — Theorem 14.1** | $`\#((\mathcal M_H\setminus\mathcal M_C)\cap[1,X])\gg X`$: finite integer witnesses omit linearly many positive-dimensional intersections. |
| **Summable Cantor denominators — Theorem 14.2** | A convergent reciprocal sum with a quantitative tail bound supplies the infinite divisibility sieve. |

These are complete qualitative results for infinite families. The first argument uses digital rigidity and exact nonlinear prefix blocks. The second independently connects carry graphs, rational Cantor points, multiplicative orders and a divisibility sieve. Neither uses the earlier dimension theorem as an unproved shortcut.

For # Powers of two in ternary: zero-dimensional exceptional sets

Contact email: <yuzhakovtimofei@gmail.com>

**Timofei Iuzhakov** · Research preprint · **Version 4.0.0 — 12 November 2026**

## Exact multiplier density in Lagarias's Problem 1.11

Let $\Sigma\subset\mathbb Z_3$ be the set with ternary digits $0,1$. Among positive integers $M\le X$, let $M_H(X)$ count those for which $\{x\in\Sigma:Mx\in\Sigma\}$ has positive Hausdorff dimension. The supplement proves

$$
M_H(X)=\frac{X}{2}+O\!\left(X\left(\frac{\log X}{\log\log X}\right)^{-9/73}\right).
$$

The leading constant $1/2$ is the density of integers whose lowest nonzero ternary digit is $1$. Almost every integer in that class gives a positive-dimensional intersection. Version 4, Theorem 14.1, established the order of growth $M_H(X)\asymp X$. [Proof of the asymptotic, added 5 December 2026](paper/multiplier-density.md) · [Lagarias's Problem 1.11](https://doi.org/10.1112/jlms/jdn080)

For Erdős's original Problem 406, the starting point is fixed at $1$ and the multipliers are $2^n$. Finiteness of those visits remains open. The dimension results for this doubling map appear below.

## Manuscript v4.0.0

The paper proves the dimension assertions in two conjectures of Lagarias: the 3-adic conjecture and the real conjecture. In both settings, it also proves the stronger conclusion of packing dimension zero. Version 2 added uniform finite-visit control. Version 3 added generic absence of three visits, digital rigidity and linear-order multiplier counting. **Version 4 now determines the generalized exceptional dimension exactly, computes the typical multiplicative-intersection dimension, and resolves the circle dimension question.**

[**Read the current paper — 54 pages**](https://github.com/ppadfoot/lagarias-zero-dimension/releases/download/v4.0.0/lagarias_zero_dimension.pdf) · [v4 release](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v4.0.0) · [v3](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v3.0.0) · [v2](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v2.0.0) · [Original v1](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v1.0.0) · [How to cite](#citation)

## Version 4: exact dimensions and the circle problem

**The same article, extended with three complete proof sections. The author, title and citation key `iuzhakov2026lagarias` stay the same. All proofs from v1–v3 remain included.**

The new results distinguish three different questions: infinitely many **integer multipliers**, a **typical 3-adic multiplier**, and visits **modulo one**. They give exact dimension answers in each stated setting.

| New result | Mathematical advance |
| --- | --- |
| **Exact generalized exceptional dimension — Section 15** | $`\dim_H E_*=\dim_P E_*=\Gamma_*=\tfrac12\log_3 2`$. The new upper bound matches the known lower bound and identifies the generalized nesting constant. |
| **Quantitative and local strengthening — Section 15** | A convergence rate for finite intersections and the sharp bound $`\dim_A\bigcap_{\lambda\in\Lambda}\lambda^{-1}\Sigma\le\tfrac12\log_3 2`$ for every **fixed infinite family** of distinct unit multipliers. |
| **Exact typical intersection dimension — Section 16** | For Haar-almost every $`\lambda\in1+3\mathbb Z_3`$, Hausdorff, packing and both box dimensions of $`C_\lambda=\Sigma\cap\lambda^{-1}\Sigma`$ equal $`\log_3(4/3)`$. |
| **All-unit coding and the sharp dimension gap — Section 16** | An isometric coding extends the golden-ratio bound to arbitrary nonidentity 3-adic units and gives exact punctured dimension limits near $`\lambda=1`$. |
| **Circle exceptional-set dimension — Section 17** | Zero Hausdorff and packing dimension for infinitely many visits modulo one, with the stated extension to fixed moving targets. |

### 1. The generalized dimension is exactly one half of the Cantor dimension

Let $`E_*`$ consist of points of $`\Sigma`$ for which infinitely many positive integer multipliers prime to 3 send the point back into $`\Sigma`$. Then

```math
\boxed{\dim_H E_*=\dim_P E_*=\Gamma_*=\frac{\log 2}{2\log 3}.}
```

**Why this matters.** Abram–Lagarias had already proved the lower bound using a construction of Bolshakov. Version 4 proves the matching upper bound and determines the constant $`\Gamma_*`$ from their generalized exceptional-set problem. It also quantifies convergence of the finite-visit dimensions. The new two-window argument is proved in full, including its causal coding and entropy estimates. [Original question and lower bound](https://ems.press/content/serial-article-files/37215)

The generalized set $`E_*`$ is different from the dyadic set $`E_2`$: its dimension is positive, while the retained v1 theorem gives dimension zero for $`E_2`$. The Assouad estimate above concerns a **fixed common family** of multipliers; it is not an Assouad bound of one half for $`E_*`$ itself.

### 2. A typical intersection has an exact dimension

For almost every multiplier in $`1+3\mathbb Z_3`$,

```math
\boxed{\dim_H C_\lambda=\dim_P C_\lambda
=\underline{\dim}_B C_\lambda=\overline{\dim}_B C_\lambda
=\log_3(4/3).}
```

**Why this matters.** This computes the Haar-typical value in the parameter programme of Abram–Lagarias, §2.4. The proof combines an exact second moment, positivity of a convolution density and a separate block-measure argument for the homogeneous intersection. For every multiplier congruent to 2 modulo 3 the intersection is just $`\{0\}`$, so the two residue classes must be distinguished.

This answers the typical-value question, not the full exceptional spectrum or the Baire-category problem. It does not choose a prescribed rational multiplier such as $`4^n`$.

### 3. The circle question also has dimension zero

For the ternary Cantor set $`K_{01}\subset[0,1/2]`$ with digits 0 and 1 after the ternary point, let $`E_{\mathbb T}`$ contain the points of the circle for which $`2^n x\bmod1\in K_{01}`$ infinitely often. Version 4 proves

```math
\boxed{\dim_H E_{\mathbb T}=\dim_P E_{\mathbb T}=0.}
```

**Why this matters.** This answers the separate circle question in §5 of Lagarias's arXiv manuscript. The same dimension conclusion holds for the standard middle-thirds target $`K_{02}=2K_{01}`$. A uniform affine transfer also handles the precisely stated fixed moving targets. The circle set still contains the dyadic rationals; dimension zero does not mean emptiness. [Lagarias's paper](https://arxiv.org/abs/math/0512006)

[Version-4 source map and reviews](audit/v4/README.md) · [Version-4 checks](verification/v4/summary.json) · [Version history](CHANGELOG.md)

## Version 3: two further qualitative advances

**Version 3 extended the same article with the following results; they remain in version 4 with their original theorem numbering.**

| New result | Mathematical advance |
| --- | --- |
| **Generic absence of three visits — Theorem 13.1** | For Haar-almost every unit base, **simultaneously every nonzero starting point** has at most two Cantor visits: $`E_b^{(3)}=\{0\}`$. |
| **Exact digital rigidity — Theorem 13.2** | Complete classification of unit-coefficient ternary equations with maximal branching, with every permitted target at every finite depth. |
| **Linear multiplier count — Theorem 14.1** | $`M_H(X)\asymp X`$. This determines the order of growth in Lagarias's Problem 2 (journal Problem 1.11). |
| **A linear gap between two representation notions — Theorem 14.1** | $`\#((\mathcal M_H\setminus\mathcal M_C)\cap[1,X])\gg X`$: finite integer witnesses omit linearly many positive-dimensional intersections. |
| **Summable Cantor denominators — Theorem 14.2** | A convergent reciprocal sum with a quantitative tail bound supplies the infinite divisibility sieve. |

These are complete qualitative results for infinite families. The first argument uses digital rigidity and exact nonlinear prefix blocks. The second independently connects carry graphs, rational Cantor points, multiplicative orders and a divisibility sieve. Neither uses the earlier dimension theorem as an unproved shortcut.

b=2`$, the point # Powers of two in ternary: zero-dimensional exceptional sets

Contact email: <yuzhakovtimofei@gmail.com>

**Timofei Iuzhakov** · Research preprint · **Version 4.0.0 — 12 November 2026**

## Exact multiplier density in Lagarias's Problem 1.11

Let $\Sigma\subset\mathbb Z_3$ be the set with ternary digits $0,1$. Among positive integers $M\le X$, let $M_H(X)$ count those for which $\{x\in\Sigma:Mx\in\Sigma\}$ has positive Hausdorff dimension. The supplement proves

$$
M_H(X)=\frac{X}{2}+O\!\left(X\left(\frac{\log X}{\log\log X}\right)^{-9/73}\right).
$$

The leading constant $1/2$ is the density of integers whose lowest nonzero ternary digit is $1$. Almost every integer in that class gives a positive-dimensional intersection. Version 4, Theorem 14.1, established the order of growth $M_H(X)\asymp X$. [Proof of the asymptotic, added 5 December 2026](paper/multiplier-density.md) · [Lagarias's Problem 1.11](https://doi.org/10.1112/jlms/jdn080)

For Erdős's original Problem 406, the starting point is fixed at $1$ and the multipliers are $2^n$. Finiteness of those visits remains open. The dimension results for this doubling map appear below.

## Manuscript v4.0.0

The paper proves the dimension assertions in two conjectures of Lagarias: the 3-adic conjecture and the real conjecture. In both settings, it also proves the stronger conclusion of packing dimension zero. Version 2 added uniform finite-visit control. Version 3 added generic absence of three visits, digital rigidity and linear-order multiplier counting. **Version 4 now determines the generalized exceptional dimension exactly, computes the typical multiplicative-intersection dimension, and resolves the circle dimension question.**

[**Read the current paper — 54 pages**](https://github.com/ppadfoot/lagarias-zero-dimension/releases/download/v4.0.0/lagarias_zero_dimension.pdf) · [v4 release](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v4.0.0) · [v3](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v3.0.0) · [v2](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v2.0.0) · [Original v1](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v1.0.0) · [How to cite](#citation)

## Version 4: exact dimensions and the circle problem

**The same article, extended with three complete proof sections. The author, title and citation key `iuzhakov2026lagarias` stay the same. All proofs from v1–v3 remain included.**

The new results distinguish three different questions: infinitely many **integer multipliers**, a **typical 3-adic multiplier**, and visits **modulo one**. They give exact dimension answers in each stated setting.

| New result | Mathematical advance |
| --- | --- |
| **Exact generalized exceptional dimension — Section 15** | $`\dim_H E_*=\dim_P E_*=\Gamma_*=\tfrac12\log_3 2`$. The new upper bound matches the known lower bound and identifies the generalized nesting constant. |
| **Quantitative and local strengthening — Section 15** | A convergence rate for finite intersections and the sharp bound $`\dim_A\bigcap_{\lambda\in\Lambda}\lambda^{-1}\Sigma\le\tfrac12\log_3 2`$ for every **fixed infinite family** of distinct unit multipliers. |
| **Exact typical intersection dimension — Section 16** | For Haar-almost every $`\lambda\in1+3\mathbb Z_3`$, Hausdorff, packing and both box dimensions of $`C_\lambda=\Sigma\cap\lambda^{-1}\Sigma`$ equal $`\log_3(4/3)`$. |
| **All-unit coding and the sharp dimension gap — Section 16** | An isometric coding extends the golden-ratio bound to arbitrary nonidentity 3-adic units and gives exact punctured dimension limits near $`\lambda=1`$. |
| **Circle exceptional-set dimension — Section 17** | Zero Hausdorff and packing dimension for infinitely many visits modulo one, with the stated extension to fixed moving targets. |

### 1. The generalized dimension is exactly one half of the Cantor dimension

Let $`E_*`$ consist of points of $`\Sigma`$ for which infinitely many positive integer multipliers prime to 3 send the point back into $`\Sigma`$. Then

```math
\boxed{\dim_H E_*=\dim_P E_*=\Gamma_*=\frac{\log 2}{2\log 3}.}
```

**Why this matters.** Abram–Lagarias had already proved the lower bound using a construction of Bolshakov. Version 4 proves the matching upper bound and determines the constant $`\Gamma_*`$ from their generalized exceptional-set problem. It also quantifies convergence of the finite-visit dimensions. The new two-window argument is proved in full, including its causal coding and entropy estimates. [Original question and lower bound](https://ems.press/content/serial-article-files/37215)

The generalized set $`E_*`$ is different from the dyadic set $`E_2`$: its dimension is positive, while the retained v1 theorem gives dimension zero for $`E_2`$. The Assouad estimate above concerns a **fixed common family** of multipliers; it is not an Assouad bound of one half for $`E_*`$ itself.

### 2. A typical intersection has an exact dimension

For almost every multiplier in $`1+3\mathbb Z_3`$,

```math
\boxed{\dim_H C_\lambda=\dim_P C_\lambda
=\underline{\dim}_B C_\lambda=\overline{\dim}_B C_\lambda
=\log_3(4/3).}
```

**Why this matters.** This computes the Haar-typical value in the parameter programme of Abram–Lagarias, §2.4. The proof combines an exact second moment, positivity of a convolution density and a separate block-measure argument for the homogeneous intersection. For every multiplier congruent to 2 modulo 3 the intersection is just $`\{0\}`$, so the two residue classes must be distinguished.

This answers the typical-value question, not the full exceptional spectrum or the Baire-category problem. It does not choose a prescribed rational multiplier such as $`4^n`$.

### 3. The circle question also has dimension zero

For the ternary Cantor set $`K_{01}\subset[0,1/2]`$ with digits 0 and 1 after the ternary point, let $`E_{\mathbb T}`$ contain the points of the circle for which $`2^n x\bmod1\in K_{01}`$ infinitely often. Version 4 proves

```math
\boxed{\dim_H E_{\mathbb T}=\dim_P E_{\mathbb T}=0.}
```

**Why this matters.** This answers the separate circle question in §5 of Lagarias's arXiv manuscript. The same dimension conclusion holds for the standard middle-thirds target $`K_{02}=2K_{01}`$. A uniform affine transfer also handles the precisely stated fixed moving targets. The circle set still contains the dyadic rationals; dimension zero does not mean emptiness. [Lagarias's paper](https://arxiv.org/abs/math/0512006)

[Version-4 source map and reviews](audit/v4/README.md) · [Version-4 checks](verification/v4/summary.json) · [Version history](CHANGELOG.md)

## Version 3: two further qualitative advances

**Version 3 extended the same article with the following results; they remain in version 4 with their original theorem numbering.**

| New result | Mathematical advance |
| --- | --- |
| **Generic absence of three visits — Theorem 13.1** | For Haar-almost every unit base, **simultaneously every nonzero starting point** has at most two Cantor visits: $`E_b^{(3)}=\{0\}`$. |
| **Exact digital rigidity — Theorem 13.2** | Complete classification of unit-coefficient ternary equations with maximal branching, with every permitted target at every finite depth. |
| **Linear multiplier count — Theorem 14.1** | $`M_H(X)\asymp X`$. This determines the order of growth in Lagarias's Problem 2 (journal Problem 1.11). |
| **A linear gap between two representation notions — Theorem 14.1** | $`\#((\mathcal M_H\setminus\mathcal M_C)\cap[1,X])\gg X`$: finite integer witnesses omit linearly many positive-dimensional intersections. |
| **Summable Cantor denominators — Theorem 14.2** | A convergent reciprocal sum with a quantitative tail bound supplies the infinite divisibility sieve. |

These are complete qualitative results for infinite families. The first argument uses digital rigidity and exact nonlinear prefix blocks. The second independently connects carry graphs, rational Cantor points, multiplicative orders and a divisibility sieve. Neither uses the earlier dimension theorem as an unproved shortcut.

1`$ has three known visits at exponents # Powers of two in ternary: zero-dimensional exceptional sets

Contact email: <yuzhakovtimofei@gmail.com>

**Timofei Iuzhakov** · Research preprint · **Version 4.0.0 — 12 November 2026**

## Exact multiplier density in Lagarias's Problem 1.11

Let $\Sigma\subset\mathbb Z_3$ be the set with ternary digits $0,1$. Among positive integers $M\le X$, let $M_H(X)$ count those for which $\{x\in\Sigma:Mx\in\Sigma\}$ has positive Hausdorff dimension. The supplement proves

$$
M_H(X)=\frac{X}{2}+O\!\left(X\left(\frac{\log X}{\log\log X}\right)^{-9/73}\right).
$$

The leading constant $1/2$ is the density of integers whose lowest nonzero ternary digit is $1$. Almost every integer in that class gives a positive-dimensional intersection. Version 4, Theorem 14.1, established the order of growth $M_H(X)\asymp X$. [Proof of the asymptotic, added 5 December 2026](paper/multiplier-density.md) · [Lagarias's Problem 1.11](https://doi.org/10.1112/jlms/jdn080)

For Erdős's original Problem 406, the starting point is fixed at $1$ and the multipliers are $2^n$. Finiteness of those visits remains open. The dimension results for this doubling map appear below.

## Manuscript v4.0.0

The paper proves the dimension assertions in two conjectures of Lagarias: the 3-adic conjecture and the real conjecture. In both settings, it also proves the stronger conclusion of packing dimension zero. Version 2 added uniform finite-visit control. Version 3 added generic absence of three visits, digital rigidity and linear-order multiplier counting. **Version 4 now determines the generalized exceptional dimension exactly, computes the typical multiplicative-intersection dimension, and resolves the circle dimension question.**

[**Read the current paper — 54 pages**](https://github.com/ppadfoot/lagarias-zero-dimension/releases/download/v4.0.0/lagarias_zero_dimension.pdf) · [v4 release](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v4.0.0) · [v3](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v3.0.0) · [v2](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v2.0.0) · [Original v1](https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v1.0.0) · [How to cite](#citation)

## Version 4: exact dimensions and the circle problem

**The same article, extended with three complete proof sections. The author, title and citation key `iuzhakov2026lagarias` stay the same. All proofs from v1–v3 remain included.**

The new results distinguish three different questions: infinitely many **integer multipliers**, a **typical 3-adic multiplier**, and visits **modulo one**. They give exact dimension answers in each stated setting.

| New result | Mathematical advance |
| --- | --- |
| **Exact generalized exceptional dimension — Section 15** | $`\dim_H E_*=\dim_P E_*=\Gamma_*=\tfrac12\log_3 2`$. The new upper bound matches the known lower bound and identifies the generalized nesting constant. |
| **Quantitative and local strengthening — Section 15** | A convergence rate for finite intersections and the sharp bound $`\dim_A\bigcap_{\lambda\in\Lambda}\lambda^{-1}\Sigma\le\tfrac12\log_3 2`$ for every **fixed infinite family** of distinct unit multipliers. |
| **Exact typical intersection dimension — Section 16** | For Haar-almost every $`\lambda\in1+3\mathbb Z_3`$, Hausdorff, packing and both box dimensions of $`C_\lambda=\Sigma\cap\lambda^{-1}\Sigma`$ equal $`\log_3(4/3)`$. |
| **All-unit coding and the sharp dimension gap — Section 16** | An isometric coding extends the golden-ratio bound to arbitrary nonidentity 3-adic units and gives exact punctured dimension limits near $`\lambda=1`$. |
| **Circle exceptional-set dimension — Section 17** | Zero Hausdorff and packing dimension for infinitely many visits modulo one, with the stated extension to fixed moving targets. |

### 1. The generalized dimension is exactly one half of the Cantor dimension

Let $`E_*`$ consist of points of $`\Sigma`$ for which infinitely many positive integer multipliers prime to 3 send the point back into $`\Sigma`$. Then

```math
\boxed{\dim_H E_*=\dim_P E_*=\Gamma_*=\frac{\log 2}{2\log 3}.}
```

**Why this matters.** Abram–Lagarias had already proved the lower bound using a construction of Bolshakov. Version 4 proves the matching upper bound and determines the constant $`\Gamma_*`$ from their generalized exceptional-set problem. It also quantifies convergence of the finite-visit dimensions. The new two-window argument is proved in full, including its causal coding and entropy estimates. [Original question and lower bound](https://ems.press/content/serial-article-files/37215)

The generalized set $`E_*`$ is different from the dyadic set $`E_2`$: its dimension is positive, while the retained v1 theorem gives dimension zero for $`E_2`$. The Assouad estimate above concerns a **fixed common family** of multipliers; it is not an Assouad bound of one half for $`E_*`$ itself.

### 2. A typical intersection has an exact dimension

For almost every multiplier in $`1+3\mathbb Z_3`$,

```math
\boxed{\dim_H C_\lambda=\dim_P C_\lambda
=\underline{\dim}_B C_\lambda=\overline{\dim}_B C_\lambda
=\log_3(4/3).}
```

**Why this matters.** This computes the Haar-typical value in the parameter programme of Abram–Lagarias, §2.4. The proof combines an exact second moment, positivity of a convolution density and a separate block-measure argument for the homogeneous intersection. For every multiplier congruent to 2 modulo 3 the intersection is just $`\{0\}`$, so the two residue classes must be distinguished.

This answers the typical-value question, not the full exceptional spectrum or the Baire-category problem. It does not choose a prescribed rational multiplier such as $`4^n`$.

### 3. The circle question also has dimension zero

For the ternary Cantor set $`K_{01}\subset[0,1/2]`$ with digits 0 and 1 after the ternary point, let $`E_{\mathbb T}`$ contain the points of the circle for which $`2^n x\bmod1\in K_{01}`$ infinitely often. Version 4 proves

```math
\boxed{\dim_H E_{\mathbb T}=\dim_P E_{\mathbb T}=0.}
```

**Why this matters.** This answers the separate circle question in §5 of Lagarias's arXiv manuscript. The same dimension conclusion holds for the standard middle-thirds target $`K_{02}=2K_{01}`$. A uniform affine transfer also handles the precisely stated fixed moving targets. The circle set still contains the dyadic rationals; dimension zero does not mean emptiness. [Lagarias's paper](https://arxiv.org/abs/math/0512006)

[Version-4 source map and reviews](audit/v4/README.md) · [Version-4 checks](verification/v4/summary.json) · [Version history](CHANGELOG.md)

## Version 3: two further qualitative advances

**Version 3 extended the same article with the following results; they remain in version 4 with their original theorem numbering.**

| New result | Mathematical advance |
| --- | --- |
| **Generic absence of three visits — Theorem 13.1** | For Haar-almost every unit base, **simultaneously every nonzero starting point** has at most two Cantor visits: $`E_b^{(3)}=\{0\}`$. |
| **Exact digital rigidity — Theorem 13.2** | Complete classification of unit-coefficient ternary equations with maximal branching, with every permitted target at every finite depth. |
| **Linear multiplier count — Theorem 14.1** | $`M_H(X)\asymp X`$. This determines the order of growth in Lagarias's Problem 2 (journal Problem 1.11). |
| **A linear gap between two representation notions — Theorem 14.1** | $`\#((\mathcal M_H\setminus\mathcal M_C)\cap[1,X])\gg X`$: finite integer witnesses omit linearly many positive-dimensional intersections. |
| **Summable Cantor denominators — Theorem 14.2** | A convergent reciprocal sum with a quantitative tail bound supplies the infinite divisibility sieve. |

These are complete qualitative results for infinite families. The first argument uses digital rigidity and exact nonlinear prefix blocks. The second independently connects carry graphs, rational Cantor points, multiplicative orders and a divisibility sieve. Neither uses the earlier dimension theorem as an unproved shortcut.

0,2,8`$. The varying-base statement is an extension of Lagarias’s programme. The [subsequent multiplier-density proof](paper/multiplier-density.md) sharpens the counting part of Theorem 14.1 to $`M_H(X)\sim X/2`$.

[Complete inventory and selection](INVENTORY.md) · [Question attribution](audit/v3/source_question_map.txt) · [Fresh reviews](audit/v3/README.md) · [Checklist](PUBLICATION_CHECKLIST.json)

## Results introduced in versions 1 and 2

Repeatedly double a number and look at its base-3 digits. Which starting values avoid the digit **2** infinitely often? Lagarias formulated dimension conjectures for these exceptional starting values over both the 3-adic integers and the real numbers.

| Result | What the paper proves | First appeared |
| --- | --- | --- |
| **3-adic exceptional set** | $`\dim_H E_2=\dim_P E_2=0`$. Establishes the Hausdorff assertion of **Lagarias's Conjecture 1.7**, with the additional packing conclusion. | **v1.0.0**, 5 November 2026 |
| **Uniform finite-visit theorem** | $`\Gamma_H=\Gamma_P=0`$. For every positive dimension threshold, a sufficiently large **finite** number of visits already forces dimension below that threshold. | **v2.0.0**, 6 November 2026 |
| **Real exceptional set** | $`\dim_H E_{\mathbb R}=\dim_P E_{\mathbb R}=0`$. Establishes the Hausdorff assertion of **Lagarias's Conjecture 1.4**, again with the additional packing conclusion. | **v2.0.0**, 6 November 2026 |

Conjecture numbers refer to Lagarias's [2009 journal paper](https://doi.org/10.1112/jlms/jdn080). In its [arXiv version](https://arxiv.org/abs/math/0512006), the real and 3-adic assertions are called **Conjectures A and B**, respectively.

## Version 1: the 3-adic dimension conjecture

Let $`\Sigma\subset\mathbb Z_3`$ be the 3-adic Cantor set: its digits are all **0 or 1**. Define

```math
E_2=\{x\in\mathbb Z_3:2^n x\in\Sigma\text{ for infinitely many }n\ge0\}.
```

Version 1 proves

```math
\boxed{\dim_H E_2=\dim_P E_2=0.}
```

**Why this matters.** A published bound of Abram, Bolshakov and Lagarias was $`\dim_H E_2\le\log_3\varphi\approx0.438018`$, where $`\varphi`$ is the golden ratio. The v1 theorem reaches **zero**, the value conjectured by Lagarias, and controls packing dimension as well. See their [paper on multiplicative translates of 3-adic Cantor sets](https://arxiv.org/abs/1508.05967) for that earlier bound.

Version 1 also supplies the shared combinatorial ingredient: a **finite causal-container theorem**, with a complete proof. It turns digit constraints that depend on the already-read prefix into compatible products of conditional alphabets, with controlled information cost.

**Where to read it:** [v1 PDF, Theorem 1.1 and Appendix A](https://github.com/ppadfoot/lagarias-zero-dimension/releases/download/v1.0.0/lagarias_zero_dimension.pdf). The same dimension conclusion appears as **Corollary 6.2** of v2.

## Version 2: two further advances

### 1. A finite number of visits already controls dimension

Let $`F_k`$ contain the 3-adic starting values whose doubling orbit visits $`\Sigma`$ at least $`k`$ times, at distinct nonnegative times. Version 2 proves

```math
\boxed{\Gamma_H:=\lim_{k\to\infty}\dim_H F_k=0,
\qquad\Gamma_P:=\lim_{k\to\infty}\dim_P F_k=0.}
```

The stronger covering statement is explicit: for every $`\delta>0`$, there is a finite $`J`$ such that $`F_J`$ has a countable cover by compact sets, each of upper box dimension at most $`\delta`$. **The number $`J`$ is chosen before the visit times are given.**

This strengthens v1: zero dimension for the infinite-visit set alone does not imply that the dimensions of the finite-visit sets tend to zero. The new proof provides that uniform control. Its arithmetic core is a uniform finite extraction theorem, proved using unit equations, finite Ramsey theory and valuation-minimal determinants.

**Where to read it:** v2 **Theorem 1.1**, with the extraction theorem in **Theorem 2.1** and the dimension argument in **Section 6**.

### 2. The real dimension conjecture, including packing dimension

Let $`E_{\mathbb R}`$ consist of positive real numbers $`\lambda`$ for which the **full ternary expansion** of $`2^n\lambda`$ uses only 0 and 1 for infinitely many $`n`$. The condition includes every digit after the ternary point. Version 2 proves

```math
\boxed{\dim_H E_{\mathbb R}=\dim_P E_{\mathbb R}=0.}
```

**Why this matters.** This is the real exceptional set in Lagarias's Conjecture 1.4. The paper proves its conjectured Hausdorff dimension and the stronger packing conclusion. The proof includes a separate transfer from real digit prefixes to finite affine 3-adic constraints, uniform over the finitely many possible shifts.

The full-digit condition is essential: Lagarias's different problem using only the integer parts $`\lfloor2^n\lambda\rfloor`$ has exceptional-set Hausdorff dimension $`\log_3 2`$.

**Where to read it:** v2 **Theorem 7.1**, with the complete proof in **Sections 8–11**. The causal-container proof from v1 is reproduced unchanged in **Appendix A**; the required two-translate capacity estimate is proved in **Lemma 9.1**.

## What this means for Erdős Problem 406

These results determine the dimensions of the exceptional sets and strengthen the 3-adic result to a uniform finite-visit statement. Erdős's original question asks whether the particular starting value **1** is exceptional. **The assertion $`1\notin E_2`$ remains open here:** a zero-dimensional set can still contain that point. Countability and emptiness are also not established by these dimension theorems.

## Papers, proofs and verification

| Resource | Contents |
| --- | --- |
| [Current paper](paper/lagarias_zero_dimension.pdf) and [LaTeX source](paper/lagarias_zero_dimension.tex) | Complete v4 manuscript: all v1–v3 proofs, three new sections, and the unchanged causal-container appendix |
| [Version history](CHANGELOG.md) | Results introduced in each manuscript version, with links to the corresponding papers |
| [Verification code](code/) and [recorded results](verification/combined_summary.json) | Original finite-container checks, exact linear checks, 632,835 real-transfer identities and 5,400 affine-carry identities |
| [New v4 checks](code/v4/) and [recorded results](verification/v4/summary.json) | Five additional programs: generalized bounds, capacities and coding, generic-intersection identities, and exact circle transfer |
| [Internal review reports](audit/README.md) | Final-source mathematical reviews, their scope and exact source hashes |
| [Publication checklist](PUBLICATION_CHECKLIST.json) | Build, PDF inspection and package checks for the v4 release |
| [Companion paper: integer quotients of ternary Cantor numbers](https://github.com/ppadfoot/ternary-cantor-quotients) | A separate paper on a power lower bound and an infinite exceptional family |

Run all checks with **Python 3.10 or newer**, with assertions enabled. The original checks use the standard library; the new generic-dimension checks additionally use NumPy:

```bash
python3 -m pip install -r requirements-checks.txt
python3 run_all_checks.py
```

Build the PDF with Tectonic 0.17.0:

```bash
cd paper
tectonic lagarias_zero_dimension.tex
```

The finite programs supplement the general proofs. The manuscript and code received internal AI-assisted reviews; these are **not external peer review or proof-assistant verification**. AI assistance was used in mathematical development, editing, code and internal review. Sole author: **Timofei Iuzhakov**.

## Citation

**Keep the same citation key and identify the version:** v1 for the original 3-adic theorem; v2 for finite visits or the real theorem; v3 for rigidity, generic-base and linear-counting results; v4 for the exact generalized and typical dimensions or the circle theorem. The v1, v2, v3 and v4 releases retain their own papers, source archives and dates. The repository's current README may receive explanatory updates between manuscript releases; use a versioned release for a fixed reference.

[CITATION.cff](CITATION.cff) and [CITATION.bib](CITATION.bib) describe the current manuscript:

```bibtex
@unpublished{iuzhakov2026lagarias,
  author = {Timofei Iuzhakov},
  title = {Zero dimension for the real exceptional set and vanishing 3-adic nesting constants},
  year = {2026},
  note = {Version 4.0.0; research preprint},
  url = {https://github.com/ppadfoot/lagarias-zero-dimension/releases/tag/v4.0.0}
}
```

For computational reproduction, also identify the code commit. No DOI or arXiv identifier has been assigned to this preprint.

