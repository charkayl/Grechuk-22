# IX.10　三倍的精确约分和共同范数限制

以下 $a,b\ne0$ 来自 [IX.6](Primitive_Point_Criteria.md) 的整输入，$g>0$，$y\ne0$。取
$$
 F=a^2-6ab-3b^2=(a-3b)^2-12b^2,\quad
 G=3a^2+6ab-b^2=12a^2-(3a-b)^2 .
$$
它们是 $\mathbb Q(\sqrt3)$ 中的范数及负范数，两式判别式分别就 $a,b$ 取主变量均为另一变量平方的 48 倍。均无有理射影零点。

**约分。** $F+G=4(a^2-b^2)$。公共奇素数会迫使 $a\equiv\pm b$ 且 $b$ 为单位，代回 $F$ 得 $-8b^2$ 或 $4b^2$，矛盾。另可用两个[结果式](certificates/compute/certificates/resultants.json) $-512b^4,-512a^4$ 检查。异奇偶时均奇。都奇时 $g$ 奇，$4\mid y^2$ 迫使 $4\mid a+b$。故 $j=(a-b)/2$ 为奇数，
$$
 F=4(j^2-2bj-2b^2),\qquad G=4(3j^2+6bj+2b^2)
$$
括号皆奇。于是对整输入
$$
 c=\gcd(F,G)=\begin{cases}1&x\text{ 偶},\\4&x\text{ 奇}.\end{cases}
$$
孤立的本原二元式在 $j$ 偶时会有公因子 8，但对应不到这种整输入。

据 VIII.19 的三倍公式及 IX.8，精确条件是
$$
 r=|F|/c,\quad d=|G|/c,\quad M_3=rd=|FG|/c^2,\qquad M_3\mid h .
$$
因此用 $h=M_3 l$，必须同时有 $a+b=mt^2,\ (a,b)=1,\ m$ 正平方自由和
$$
 x^3-2=m^2ab\,M_3^4 l^4,\quad
 y=\pm mM_3lt,\quad z=-ma M_3^2l^2,\qquad l,t>0 .
$$
反向也充分，恢复整输入后上述 $c$ 自动适用。仍需 $y\ne0$。此处保留了全部二进约分。

**奇素数。** $F\equiv a^2,\ G\equiv-b^2\bmod3$。由 $3\nmid M_3$，必 $3\nmid ab$。又 $3\nmid g$，故 $x\not\equiv2\bmod3$。若 $p\mid M_3$，则 $p\ge5,\ p\nmid ab(a+b)$，由两式在三条直线上的值可验。范数式给 $(3/p)=1$，即 $p\equiv\pm1\bmod12$，同时 $2$ 必为模 $p$ 立方，且 $(x-\theta)$ 至少含 $\mathfrak p_{x,p}^{4v_p(M_3)}$。若 $p\mid F$，则 $a/b\equiv3\pm2\sqrt3\bmod p$，若 $p\mid G$，则 $b/a\equiv3\pm2\sqrt3\bmod p$，上述根均简单。带符号的 $F/c\equiv1,\ G/c\equiv-1\bmod12$，由模 3、4 直接代入两种奇偶性得到。这与素数条件相容，未产生全局矛盾。

**边界。** [IX.11](General_Odd_Multiplication.md) 使 $M_3$ 素支撑受限时跨所有 $x$ 的问题有效有限。无支撑限制时 $m,a,b$ 都可变，不能把二次范数等于未固定整数当作固定 Pell 方程。VIII.20 的根基界保留，原先借用 abc 的总有限性仍为条件性。
