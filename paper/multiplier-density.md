# Density of integer multipliers with a positive-dimensional ternary Cantor intersection

Timofei Iuzhakov · 5 December 2026 · [Theorem 14.8 and Lemma 14.9 in the manuscript](lagarias_zero_dimension.pdf)

Let Σ ⊂ ℤ<sub>3</sub> be the set with ternary digits 0 and 1, and let <i>M</i><sub>H</sub>(<i>X</i>) count the positive integers <i>M</i> ≤ <i>X</i> for which <i>C</i><sub>M</sub> = {<i>x</i> ∈ Σ : <i>Mx</i> ∈ Σ} has positive Hausdorff dimension. For every fixed 0 &lt; ε &lt; 1,

<img src="figures/multiplier-density.png" width="390" alt="M_H(X) = X/2 + O_ε(X / (log X)^(1−ε)).">

The implied constant may depend on ε. Theorem 14.1 gave linear order of growth. The new estimate gives the natural density and bounds the exceptions among the arithmetically admissible integers. [Full proof in §14.6](positive_density_section.tex) · [Lagarias, Problem 1.11](https://doi.org/10.1112/jlms/jdn080)

## Why the same exponent must work for several primes

Let $\mathscr D$ be the reduced denominators $d>1$ coprime to 3 of rational points strictly between 0 and 1 in the ordinary middle-thirds Cantor set. Fix $M>1$ with $M\equiv1\bmod3$ and put $q=M+1$. Suppose $g>1$ is an odd squarefree divisor of $q$ and no prime dividing $g$ divides an element of $\mathscr D$ that divides $q$. If $C_M$ has dimension zero, then for a single sign $s$ and exponent $k\ge1$ we have

$$
2\equiv s3^k\pmod g .
$$

To see this, read input and output trits $a,b$ from low to high. With carry $c$, the next carry satisfies $3c'=c+Ma-b$. The reachable graph is finite and $n=2c+1$ satisfies $0<n<q$. Delete the vertices with $g\mid n$ and retain the part reachable from $n=1$. At an original one-exit vertex, $3n'\equiv n\bmod g$. At an original two-exit vertex the targets satisfy $3n'\equiv n\pm2\bmod g$. Their difference is 4, so at least one exit survives.

In a terminal strongly connected component, a vertex with two retained exits supplies two return words with different first trits. Concatenating the returns in either order gives two distinct equal-length blocks, whose arbitrary concatenations give positive Hausdorff dimension. In dimension zero the component must therefore be a cycle.

If each vertex on the cycle originally had one exit, the recurrence $3(n'/q)=n/q+2a$ yields a purely periodic ternary expansion of $n/q$ with digits 0 and 2. Because $g$ is squarefree and $g\nmid n$, some $p\mid g$ survives in the reduced denominator, contradicting the hypothesis. On the other hand, at each vertex that lost an exit we have $n\equiv\pm2\bmod g$ and $3n'\equiv2n\bmod g$. From one such vertex to the next, say $k$ steps later, $3^kn_{\rm next}\equiv2n\bmod g$. Cancelling 2 gives the asserted congruence. Working modulo the product is what enforces a common sign and exponent.

## Counting the exceptions

For a zero-dimensional multiplier let $d$ be the largest element of $\mathscr D$ dividing $q$, taking $d=1$ if there is none. Use for $g$ the product of **all** primes $p\mid q$ with $p>\max(3,d)$. Fix a squarefree $h>1$ composed of primes at least 5. Choose $0\le b<h$ with $b\equiv-k\bmod h$. Then $s\,2\,3^b\equiv3^{k+b}\bmod g$. Every prime divisor of $g$ outside $6h$ admits an $h$th root of the same integer $u=s\,2\,3^b$. When $g=1$ the condition holds vacuously.

For each of the finitely many $u$, the primes $p\nmid6h$ for which $T^h=u$ has **no root** in $\mathbb F_p$ have a Mertens product of order $(\log t)^{-\delta_h}$ up to $t$, where $\delta_h=1-\varphi(h)/h$. Indeed, 2 is unramified in $\mathbb Q(\zeta_h)$ and $u$ has valuation one above 2. Eisenstein's criterion gives splitting-field degree $h\varphi(h)$ over $\mathbb Q$. Its action on the roots is therefore the full group of permutations $j\mapsto v+tj$ modulo $h$, with $t$ a unit. Having a root modulo $p$ means that the Frobenius permutation fixes a root. For $\ell\mid h$ prime the fraction of affine maps of $\mathbb F_\ell$ with a fixed point is $(\ell-1)/\ell$. The Chinese remainder theorem multiplies these fractions, giving $\varphi(h)/h$. Applying the Mertens theorem for Chebotarev sets to the complementary conjugacy classes gives the product estimate. [Arango-Piñeros, Keliher and Keyes, Theorem A](https://doi.org/10.1142/S1793042122500932)

Write $L(t)=\log(2t)$. If a fixed prime set has product of order $L(t)^{-\delta}$, the number of $m\le N$ avoiding its primes larger than $d$ is $\ll N(L(d)/L(N))^\delta$ uniformly for $1\le d\le N$, $N\ge2$. For the completely multiplicative indicator $f$, the identity $\log n=\sum_{r\mid n}\Lambda(r)$ and Chebyshev's estimate give $\sum_{n\le N}f(n)\log n\ll N\sum_{m\le N}f(m)/m$. Adding the terms with $\log(N/n)\le N/n$ and bounding the reciprocal sum by the Euler product of the allowed primes gives the claim.

Set $x=X+1$. For $d\le\sqrt x$ apply this bound to $m=q/d\le x/d$ and sum over the possible $s,b$. Theorem 14.2 gives $\sum_{d\in\mathscr D,\ d>Y}1/d\ll(\log Y)^{-9}+Y^{-\kappa}$ for some $\kappa>0$. Partial summation gives $\sum_{d\in\mathscr D}L(d)^{\delta_h}/d<\infty$. The small $d$ therefore contribute $O_h(x/L(x)^{\delta_h})$. Multiples of $d>\sqrt x$ contribute $O(x/L(x)^9)$ by the same tail bound. Choosing $h$ once for each $\varepsilon$, with $\varphi(h)/h<\varepsilon$, gives the asserted exceptional count in the class $1\bmod3$. The choice of field depends on $\varepsilon$.

Finally $C_u=\{0\}$ for $u\equiv2\bmod3$ by the lowest nonzero trit, and $C_{3^eu}=C_u$ since a power of 3 shifts digits. Summing over the valuations gives $X/2+O(\log X)$ candidates. For $3^e\le\sqrt X$ the errors at $X/3^e$ sum geometrically, and all higher valuations together account for at most $\sqrt X$ integers.

The manuscript also gives a proof of the exponent $1/2$ that uses only quadratic characters for the prime product. The common sign and the parity of $k$ select one of $2,-2,6,-6$, which must be a square modulo every $p\mid g$. Each of the four characters excludes half of the reduced residue classes modulo 24. [Williams, Mertens' theorem for progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

The finiteness of visits to $\Sigma$ by the particular orbit $2^n\cdot1$ remains open here. [Reproduce the finite check](../verification/verify_multiplier_density.py)

## Related results

- Lagarias poses the counting question for positive-dimensional intersections as Problem 1.11 on page 567. The preceding Problem 1.10 counts finite integer quotients. He gives 52 as a multiplier that distinguishes the two conditions. [Lagarias, journal paper](https://doi.org/10.1112/jlms/jdn080)
- Abram and Lagarias compute the dimension for a specified integer multiplier using a finite automaton. Abram, Bolshakov and Lagarias study explicit infinite families and record the residue obstruction modulo 3 and invariance under multiplication by 3. Those two facts already give the upper density bound of one half. Theorem 14.8 supplies the matching lower density and a bound on the number of exceptions. [Part I](https://doi.org/10.4171/JFG/11) · [Part II, introduction](https://arxiv.org/abs/1508.05967)
- Bai, Meleshko, Riasat and Shallit study quotients with a finite numerator and denominator. Rahm, Solomon, Trauthwein and Weiss count rational points in the real Cantor set by denominator, while Shparlinski bounds the largest prime divisor of such a denominator. These are relevant to the finite-witness and denominator questions, respectively. [Finite quotients, §1.4](https://math.colgate.edu/~integers/w96/w96.pdf) · [Cantor rationals](https://arxiv.org/abs/1909.01198) · [Shparlinski, Theorem 1.1](https://doi.org/10.1017/S0004972720000386)
- Han Yu answers a question from §1.6 of Lagarias's paper by estimating how many powers of two omit a ternary digit 2. His counting variable is the exponent of 2. [Yu, Theorem 1.3](https://arxiv.org/abs/2611.35742)
