# Density of integer multipliers with a positive-dimensional ternary Cantor intersection

Timofei Iuzhakov · Reading version of Theorem 14.8 in the [revised manuscript](lagarias_zero_dimension.pdf) · 5 December 2026

Let $\Sigma\subset\mathbb Z_3$ consist of the $3$-adic integers with ternary digits in $\{0,1\}$. For a positive integer $M$, let $C_M=\{x\in\Sigma:Mx\in\Sigma\}$. Hausdorff dimension is taken in the $3$-adic metric. Write $M_H(X)=\#\{1\le M\le X:\dim_H C_M>0\}$.

**Theorem.** As $X\to\infty$,

$$
M_H(X)=\frac{X}{2}+
O\!\left(X\left(\frac{\log X}{\log\log X}\right)^{-9/73}\right).
$$

This sharpens Theorem 14.1 of v4.0.0, which gave $M_H(X)\asymp X$, and gives an asymptotic answer to Problem 1.11 in the journal version of Lagarias's paper. The proof uses the denominator estimate of Theorem 14.2 of v4.0.0. The additional step is a prime-divisor criterion for branching in the carry graph. [Lagarias, Problem 1.11](https://doi.org/10.1112/jlms/jdn080) · [Theorems 14.1 and 14.2, including proofs](https://github.com/ppadfoot/lagarias-zero-dimension/blob/v4.0.0/paper/positive_density_section.tex)

## A prime-divisor criterion

Let $K\subset[0,1]$ be the ordinary middle-thirds Cantor set. Write $\mathscr D$ for the integers $d>1$ coprime to $3$ which occur as reduced denominators of points of $K\cap(0,1)$.

**Lemma.** Suppose $M>1$, $M\equiv1\pmod3$, and $q=M+1$. Suppose an odd prime $p\mid q$, $p\ne3$, satisfies both conditions below.

1. In $(\mathbb Z/p\mathbb Z)^\times$, the residue $2$ lies outside $\{\pm3^j:j\in\mathbb Z\}$.
2. There is no $d\in\mathscr D$ with $p\mid d\mid q$.

Then $\dim_H C_M>0$.

**Proof.** From carry $c=0$, read the input and output trits $a,b\in\{0,1\}$ along edges $3c'=c+Ma-b$. For $c\equiv0,1,2\pmod3$, respectively, the allowed pairs are $\{(0,0),(1,1)\}$, $\{(0,1)\}$ and $\{(1,0)\}$. All reachable carries are nonnegative. After $t$ trits, the input and output prefixes $A,B$ satisfy $3^t c=MA-B$, with $A\le(3^t-1)/2$. Thus $c<M/2$ and the reachable graph is finite. Passing to the $3$-adic limit shows that each infinite path gives a point of $C_M$.

Set $n=2c+1$, so $0<n<q$. The transition rule becomes

$$
3n'=n+2aq+2(1-a-b).
$$

Delete vertices with $p\mid n$ and retain the part reachable from the initial vertex $n=1$. At an original one-exit vertex, $3n'\equiv n\pmod p$. At an original two-exit vertex, the possible residues for $3n'$ are $n+2$ and $n-2$. Since $p$ is odd they cannot both vanish. Every retained vertex therefore has an exit.

Choose a terminal strongly connected component of the retained graph. If a vertex has two exits in it, follow each exit by a path back to that vertex. The resulting return words $U,V$ have different first input trits. The words $UV$ and $VU$ have equal length and different first trits. After a fixed prefix, all their concatenations lie in $C_M$ and form a Cantor set of dimension $\log 2/((|U|+|V|)\log 3)>0$.

Otherwise the component is a directed cycle. If every vertex originally had one exit, then $a+b=1$ throughout the cycle. Writing $r=n/q$ gives $3r'=r+2a$. For a cycle of length $\ell$ this yields

$$
r=\frac{2\sum_{j=0}^{\ell-1}a_j3^j}{3^\ell-1}\in K\cap(0,1).
$$

Its reduced denominator $d$ divides $q$ and is divisible by $p$, since $p\nmid n$. Also $3\nmid q$. This contradicts condition 2. In the remaining case the cycle contains a vertex that originally had two exits. At each such vertex one of the two targets was deleted, so $n\equiv\pm2\pmod p$ and the retained edge satisfies $3n'\equiv2n\pmod p$. If the next such vertex is $k\ge1$ steps away, the intervening one-exit transitions give $3^k n_{\mathrm{next}}\equiv2n\pmod p$. Both endpoints have residue $\pm2$, contradicting condition 1. The branching case follows. ∎

## Counting the multipliers

For each prime $p\equiv13\pmod{24}$, quadratic reciprocity gives $(3/p)=(-1/p)=1$ and $(2/p)=-1$. Thus condition 1 holds. Take a cutoff $Y$. By the lemma, any exceptional $M>1$ with $M\equiv1\pmod3$ and $\dim_H C_M=0$ must satisfy at least one of the following conditions on $q=M+1$:

- Some $d\in\mathscr D$, $d>Y$, divides $q$.
- No prime $p>Y$ with $p\equiv13\pmod{24}$ divides $q$.

Theorem 14.2 gives $\sum_{d\in\mathscr D,\,d>Y}d^{-1}\ll(\log Y)^{-9}+Y^{-\kappa}$, where $\kappa=4/3-2\log_3 2>0$. The first condition therefore accounts for at most $(X+1)$ times this bound when $q\le X+1$. The unconditional arithmetic input to Theorem 14.2 is Lemma 10 of Kurlberg and Pomerance. [Kurlberg and Pomerance, Lemma 10](https://kurlberg.github.io/eprints/rsa.pdf#page=7)

For the second condition take $k=2\lceil50\log\log X\rceil$, $z=X^{1/(10k)}$, and $Y=\exp((\log z)^{1/73})$. Let $P$ consist of the primes $Y<p\le z$ in the progression $13\bmod 24$, and put $\mu=\sum_{p\in P}p^{-1}$. The even Bonferroni truncation bounds the number of $q\le X+1$ avoiding $P$ by

$$
(X+1)\left(\prod_{p\in P}(1-1/p)+\sum_{j>k}\frac{\mu^j}{j!}\right)+O(kz^k).
$$

Indeed each divisibility count differs from $(X+1)$ divided by the product of the selected primes by at most one. There are $O(kz^k)$ products in the truncation, and the omitted elementary symmetric sum of degree $j$ is at most $\mu^j/j!$. For large $X$, $\mu\le2\log\log X$. Using $j!\ge(j/e)^j$ bounds the displayed tail by $O((\log X)^{-10})$. Also $z^k=X^{1/10}$. Mertens' theorem for this progression gives

$$
\prod_{p\in P}(1-1/p)\ll
\left(\frac{\log Y}{\log z}\right)^{1/8}
=(\log z)^{-9/73}.
$$

Here $\varphi(24)=8$. The choices of $Y,z$ give $(\log Y)^{-9}=(\log z)^{-9/73}$ and $\log z\asymp\log X/\log\log X$. This proves that the count of exceptions in the class $1\bmod3$ is $O(X(\log X/\log\log X)^{-9/73})$. [Williams, Mertens' theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

Finally, $C_M=\{0\}$ for $M\equiv2\pmod3$, since the lowest nonzero trit of $Mx$ would be $2$. Also $C_{3^e u}=C_u$ for all $e\ge0$. At each valuation $e$, the admissible class $M=3^e u$, $u\equiv1\pmod3$, contributes $X/3^{e+1}+O(1)$ candidates. Their total is $X/2+O(\log X)$ by the geometric series. For $3^e\le\sqrt X$, the logarithmic factor in the error at $X/3^e$ is comparable to the factor at $X$, and the errors sum geometrically. All higher valuations together account for $O(\sqrt X)$ integers. This proves the theorem. ∎

The density is over positive integer multipliers $M$. Erdős's finiteness question asks how often the single orbit $2^n\cdot1$ meets $\Sigma$. A density over $M$ does not determine the visits of that orbit. [Erdős Problem 406](https://www.erdosproblems.com/406)

## Related results

- Lagarias poses the counting question for positive-dimensional intersections as Problem 1.11 on page 567. The preceding Problem 1.10 counts finite integer quotients. He gives 52 as a multiplier that distinguishes the two conditions. [Lagarias, journal paper](https://doi.org/10.1112/jlms/jdn080)
- Abram and Lagarias compute the dimension for a specified integer multiplier using a finite automaton. Abram, Bolshakov and Lagarias study explicit infinite families and record the residue obstruction modulo 3 and invariance under multiplication by 3. Those two facts already give the upper density bound of one half. Theorem 14.8 supplies the matching lower density and a bound on the number of exceptions. [Part I](https://doi.org/10.4171/JFG/11) · [Part II, introduction](https://arxiv.org/abs/1508.05967)
- Bai, Meleshko, Riasat and Shallit study quotients with a finite numerator and denominator. Rahm, Solomon, Trauthwein and Weiss count rational points in the real Cantor set by denominator, while Shparlinski bounds the largest prime divisor of such a denominator. These are relevant to the finite-witness and denominator questions, respectively. [Finite quotients, §1.4](https://math.colgate.edu/~integers/w96/w96.pdf) · [Cantor rationals](https://arxiv.org/abs/1909.01198) · [Shparlinski, Theorem 1.1](https://doi.org/10.1017/S0004972720000386)
- Han Yu answers a question from §1.6 of Lagarias's paper by estimating how many powers of two omit a ternary digit 2. His counting variable is the exponent of 2. [Yu, Theorem 1.3](https://arxiv.org/abs/2611.35742)
