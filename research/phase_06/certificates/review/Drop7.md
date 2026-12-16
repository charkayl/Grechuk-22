# Modulo 7 constant-factor drop

Let $p>3$ and let $x,y,z\in \mathbb Q_p[T]$ have respective degrees $(6,4,9)$ and satisfy $x^3+y^2z+z^2=2$. Write $z'=-z-y^2$, also of degree nine. Suppose there is an integral model with $\deg\bar x=2,\deg\bar y=3$. Then this model is impossible. In particular, this excludes the $p=7$ constant-factor drop.

Indeed, for $p=7$, in any nonconstant reduction $\bar x$ is nonconstant, since $2$ is not a cube. If $\bar z$ is constant, it is nonzero, and unless $\bar z^2=2$ its fiber is a smooth genus-one curve, excluding nonconstant parametrizations by Lüroth. If $\bar z^2=2$, then $3\deg\bar x=2\deg\bar y$; the given degree caps force $(2,3)$. The same reasoning applies to $\bar z'$, using the Vieta substitution. In the initial critical scaling from an integral seed, the reduced positive indices are multiples of the reduced slope's denominator; hence for degrees two and three that denominator is one. Thus the integral model being considered can be taken over $\mathbb Q_p$ itself.

## First equality of Gauss norms

Let $\|\ \|_R$ be the multiplicative Gauss norm at radius $R>0$. For $R>1$ sufficiently close to one, $\|x\|_R=R^2$, $\|y\|_R=R^3$, and $\|x\|_R^3<\|y\|_R^4$. For large $R$, $\|x\|_R^3$ has exponent 18 whereas $\|y\|_R^4$ has exponent 16, so the inequality is reversed. Take the first equality radius $R_*>1$. There $\|x\|_{R_*}>1$, and
$$
\|z\|_{R_*}\|z'\|_{R_*}
=\|x^3-2\|_{R_*}=\|x\|_{R_*}^3=\|y\|_{R_*}^4.
$$
Also $\|z+z'\|_{R_*}=\|y\|_{R_*}^2$. If the larger factor norm were strictly above $\|y\|_{R_*}^2$, the ultrametric inequality would force both norms to equal that larger value, contradicting the product. Both therefore equal $\|y\|_{R_*}^2$.

Choose $\rho$ with $|\rho|=R_*$, a scale $c$ with $|c|=\|y\|_{R_*}$, and $h$ with $h^3=c^4$, in a finite extension. The first equality radius occurs at rational valuation since each norm is a maximum of finitely many monomial functions. Substitute $T=\rho U$ and reduce
$$
P=\overline{x/h},\qquad Q=\overline{y/c},\qquad
A=\overline{-z/c^2},\qquad B=\overline{(z+y^2)/c^2}.
$$
Then $A+B=Q^2,\ AB=P^3$, since $|c|>1$. All these polynomials are nonzero, with degrees at most $6,4,9,9$. Put $i=\operatorname{ord}_0P$, $j=\operatorname{ord}_0Q$. We have $j\ge3$ since the cubic coefficient of $y$ is a unit and $R_*>1$. Just to the left of $R_*$, the minimum exponents among the tied terms govern the two norms. Their cubed-to-fourth ratio is $(R/R_*)^{3i-4j}$. Strict inequality there forces $3i>4j$, even if equality continues on a right-hand interval.

The orders of $A,B$ sum to $3i>4j$. They cannot coincide, since then their sum would have order greater than $2j$. Thus their orders are $2j$ and $3i-2j$. If $j=4$, then $i\ge6$ and the larger order is at least ten, impossible. If $j=3$, then $i\ge5$, and the order bound nine forces $i=5$. Write $P=U^5(a+bU)$, with $a\ne0$. One factor is a nonzero monomial of degree nine; the other is $U^6(a+bU)^3$ times a nonzero scalar. After dividing $A+B=Q^2$ by $U^6$, the cubic term must cancel since $Q/U^3$ has degree at most one. Therefore $b\ne0$, and a nonzero scalar multiple of
$$
(a+bU)^3-b^3U^3=a^3+3a^2bU+3ab^2U^2
$$
must be a square. Its discriminant is $-3a^4b^2\ne0$. This contradiction needs only residue characteristic greater than three, including in any residue extension used for the scaling.
