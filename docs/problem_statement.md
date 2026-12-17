# The finiteness question

Let $S$ denote the affine surface $x^3+y^2z+z^2=2$ over $\mathbb Q$. Its integral points are ordered triples in the given coordinates. For instance $(0,1,1)$ is a point. Existence is settled. The cardinality question remains open.

The signed factors $u=-z$ and $v=y^2+z$ satisfy

$$
uv=x^3-2,\qquad u+v=y^2.
$$

Conversely a signed factor pair with nonnegative square sum gives $z=-u$ and both signs of $y$, with zero counted once. Since $x^3-2$ never vanishes on integers, each $x$ contributes finitely many triples. The question is equivalent to unboundedness of $\lvert x\rvert$ on the integral points. In [Proof.lean](../research/phase_01/Proof.lean) take the signed pair $d=z,e=y^2+z$ instead.

Let $R(x)$ count these ordered pairs $(y,z)$ at $x$ and $A(N)=\sum_{\lvert x\rvert\le N}R(x)$. An orbit count identifies symmetries such as $y\mapsto-y$ and $z\mapsto-z-y^2$. The convention matters for fixed points. The [cross-stage audit](../research/cross_stage/Contradictions_and_Gaps.md) reconciles two early searches with different regions.

[Phase XII](../research/phase_12/Counting_Lower_Bounds.md) uses a different count $N(T)$. It counts signed pairs $(x,y)$ with $\lvert x\rvert\le T^4$ and $\lvert y\rvert\le T^3$ for which $y^4-4x^3+8$ is a square. Each pair is counted once regardless of the number of roots in $z$.

The projective model is $X^3+Y^2Z+Z^2W=2W^3$. Curve degrees refer to this embedding. Integrality always refers to $W=1$. A rational parametrization may have no usable integral seed on its normalization.

[Sources](bibliography.md) · [Results](main_results.md) · [Back](../README.md)

## Comparing the later searches

[Phase XIII](../research/phase_13/PhaseXIII_Report.md) keeps the signed-pair count of XII. At $T=100$ the closed bounds are $10^8$ and $10^6$ for the absolute values of $x$ and $y$. Positive $x$ above the search interval are excluded for this box by the discriminant. Some points found with unrestricted $y$ first enter a larger box. Their presence gives lower bounds beyond 100 without establishing completeness there.

## Phase XIV conventions

For the search, $u=-z$, $v=z+y^2$ and $u+v=y^2$. With $y\ge0$ and $u<v$, each witness row represents two choices of $z$ and either one or two signs of $y$. The distinct [factor-pair argument](../research/phase_14/Divisor_Square_Arcs.md) instead sets $x=-n$, $u=z$, $v=z+y^2$ and tests $v-u=y^2$. Check the sign convention before comparing tables and formulas.

## Phase XV conventions

The height $H(x,y)=\max(|x|^{1/4},|y|^{1/3})$ is distinct from the equation size 22. The [full shell](../research/phase_15/Hard_Box_Phases.md) counts signed pairs once, with positive $w=\sqrt{D}$ for $D=y^4-4x^3+8$ a square. The two signs give the two integral roots for $z$. In the negative-$x$ subproblem write $n=-x>0$. A [genuine divisor hit](../research/phase_15/Genuine_Divisor_Hits.md) requires $uv=n^3+2$ with positive integers $u\le v$ and $v-u=y^2$. A small nonzero distance to a square fails this test.
