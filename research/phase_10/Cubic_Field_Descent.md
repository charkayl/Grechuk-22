# X.16　四次幂自由部分的双侧约束

采用 [X.8–9](Unbounded_Odd_Multiplication.md) 的完整路径，$A=x^3-2,\ x\ne0,\ b=m^2+e,\ A=-ebJ^4$。令 $X=\max(2,|x|)$，
$$
 B_4(A)=\operatorname{sgn}(A)\prod_p p^{\,v_p(|A|)\bmod4}
$$
用余数 $0,1,2,3$。所有常数独立于两个倍数。则
$$
 \begin{aligned}
  (\log X)^{1/288}&\ll |B_4(A)|\le |eb|
   \ll \exp\!\big(O(\min(n^2,(\log X)/n^2))\big)
   \le \exp(O(\sqrt{\log X})),\\
 \operatorname{rad}(|A|)&\ll X^{3/4+3/n^2},\qquad
 \operatorname{rad}(|A|)\ll X^{3/4}\exp(O(\sqrt{\log X})).
 \end{aligned}
 \tag{14}
$$
这里 $n$ 是第一个奇倍的绝对值。以 IX.23 的计算证明为前提则 $n\ge15$，第一条根基指数至多 $229/300$。根基指所有不同素因子之积。第二条根基界不需要 IX.23。

**证明。** 在 $\theta=\sqrt[3]2$ 的整数环中，IX.8 给
$$
 x-\theta=\gamma\beta^4,\qquad N\beta=J,\quad N\gamma=-eb.
$$
具体地每个 $p\mid J$ 取 $(p,\theta-x)$ 这一范数为 $p$ 的素理想，以 $v_p(J)$ 为指数相乘，取正范数生成元 $\beta$。商整环模 $x-\theta$ 为 $\mathbb Z/(x^3-2)$，故这些幂的四次方确实整除主理想，类数一保证有生成元。若再抽出 $-eb$ 的全部有理四次幂因子到理想方向，则有另一分解的余项范数 $B_4(A)$。

X.9 第一个高度不等式的推导给 $H(-e/b)\ll X^{4/n^2}$。$m$ 奇使 $(e,b)=1$。独立地 IX.14 的 $m\mid6(2^E-1)$ 和 $E\le2n^2$ 给 $\log |eb|\ll1+n^2$。吸收固定常数即得上界。再由
$$
 \operatorname{rad}(|A|)\le |eb|J=|A|^{1/4}|eb|^{3/4}
$$
得到两条根基界。

**下界所需的外部定理。** 用 [Bérczes、Bugeaud、Győry、Mello、Ostafe、Sha 的命题 4.3](https://arxiv.org/pdf/2310.09704#page=19)，$K=\mathbb Q,\ S=\{\infty\},\ d=s=1,\ Q_S=1$，$f(T)=T^3-2$ 有三个单根，次数为 3，幂指数为 4。方程 $f(x)=B_4(A)j^4$ 的 $j$ 是正整数，系数为非零有符号整数。本处 $H(f)=2,\ N_S(B_4(A))=|B_4(A)|$，该命题给
$$
 \log\max(1,|x|)\le 18^{24192}2^{3456}|B_4(A)|^{288}.
$$
原文中 $N_S$ 的指数为 $2\cdot4^2\cdot3^2$。这一步其实适用于任意整数 $x$，小值单独吸收。故 (14) 成立。

**新素数在哪一层。** 若有一族此类两步路径且 $X$ 无界，则 $|B_4(A)|$ 无界。除 2、3 外，必有无界素数 $p\mid b=m^2+e$ 且 $4\nmid v_p(b)$，并有
$$
 \prod_{\substack{p>3\\4\nmid v_p(b)}}p\gg(\log X)^{1/864}.
$$
确因每个剩余指数至多三，2、3 成本有界。此处 $p$ 必满足 $2$ 为模 $p$ 立方、$-e$ 为模 $p$ 平方，且 $p\nmid m$。X.8 的阶与 Wieferich 限制针对 $m$ 的素因子，不能搬到这些 $b$ 的素因子。特别地，给定此剩余支撑集合后有显式的 $x$ 上界，再按 IX.12–14 列点。未要求 $J$ 或 $b$ 全部素因子受控。

**边界。** 若另证对所有充分大 $|x|$ 都有 $\operatorname{rad}(|x^3-2|)\ge |x|^{3/4+\epsilon}$，某个固定 $\epsilon>0$，则此类两步路径有效与否视该新下界而定，点组至少有限。当前未取得这个额外输入。单次整到整三倍没有 IX.12 的参数关系，不能移用 (14) 的上界部分。此处的指数并不把 $B_4(A)$ 限制在固定有限集内。
