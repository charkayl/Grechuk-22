# 整数 abc、反向高度与共同因子

外部条件为互素正整数 $a+b=c$ 满足 $c\le K_\epsilon\operatorname{rad}(abc)^{1+\epsilon}$。由 VQ 在三标记直线上取有理点也可得到此形式，有限例外并入常数。纸稿定理 A 与 [EffectiveABC 的具体常数](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveABC.lean#L19) 分开，见 [版本核查](agent_lit/audit.md)。仅凭非有效形式不提供算法。

令 $x=-n<0,\ B=y^4+8,\ C=w^2=4n^3+B,\ g=\gcd(4n^3,B)$。本原三项根基至多 $2n(B/g)\sqrt C$，除以 g 不会引入新素数。故
$$
 C^{(1-\epsilon)/2}\le K_\epsilon(2nB)^{1+\epsilon}g^{-\epsilon}.
$$
代 $C\ge4n^3,\epsilon<1/5$，有
$$
 n\le\bigl(2^{2\epsilon}K_\epsilon\bigr)^{2/(1-5\epsilon)}
      B^{\,2(1+\epsilon)/(1-5\epsilon)} .
$$
令 $\epsilon\le\delta/(48+5\delta)$ 为正有理数，即得 $|x|\ll_\delta(1+|y|)^{8+\delta}$。正 x 时 $4x^3\le B$ 更强。该指数已包含在 [X.79](../phase_10_continuation/proofs/Radical_Transfer.md) 的一般估计里，本期只作重验。若采用 Lean 题面中明示的大常数，可把它代入上式。没有计算实际界。

对 z 取 $A=2-z^2\ne0,\ x^3+zy^2=A$。若 $|x|^3\le2|A|$ 已足够。否则 $|y|\ll |x|^{3/2}|z|^{-1/2}$。约去正公因子 g，三项根基至多 $|xzyA|/g$。与上式同理得
$$
 |x|^{(1-5\epsilon)/2}\ll_\epsilon |z|^{5(1+\epsilon)/2}.
$$
故 $|x|\ll_\delta |z|^{5+\delta}$，同样适用于 $z'$，零项单列。反向由 $uv=x^3-2,\ u+v=y^2$ 有 $|y|\le(1+|x^3-2|)^{1/2}$，两因子绝对值至多 $|x^3-2|$。这些控制允许同时无界。相同主指数也可从 [XI.1](proofs/Fibre.md) 单个 q 只计三标记的预算得到。

## 直接根基估计的局限

按 $x,y,w,u,v$ 权 $4,3,6,6,6$ 及方程主权 12，四项根基粗界 $\operatorname{rad}(4x^3y^4w^2\cdot8)\le2|xyw|$ 权 13，换成 $x^3,z^2,y^2z,-2$ 也为 13。三项 $x^3=uv+2$ 的粗界权 16；$w^2+4x^3=y^4+8$ 以整个右端作因子的粗界权 22。三项 $u+v=y^2$ 的粗界权 15 对左侧权 6。这组粗不等式同时容许该增长向量，非负加权求和不会给严格矛盾。这不是所有 abc 分解的不可行性证明。本期收益来自把基底的重复因子损失与两个点的根基损失合并，见 XI.1 (2)。

[独立审查](agent_geo/review.md) 给出了负 x 代入和几何限制。
