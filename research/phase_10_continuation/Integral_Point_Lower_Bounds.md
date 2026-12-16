# 直接下界与未知的非零频率项

**已核对的绝对下界**为 $N\ge5000$ 时 $A(N)\ge158$，依据为 C1 的逐行复算〔原档〕。这不随 $N$ 增长。下列三个不同问题不应合并。

## 候选底数的正下界

用昨日 14X.18 的引文范围，$\delta=1/321$，令
$$
  \mathcal D_N=\{(n,d):N<n\le2N,\ N^{1+\delta}<d\le N^{1+2\delta},\ d\mid n^3+2\}.
$$
由 [Irving §2 的带权理想因子估计](https://www.impan.pl/shop/en/publication/transaction/download/product/91014#page=4) 可得至少常数乘 $N$ 个不同 $n$ 作为第一分量。这里只能使用具体的中间范数区间与有界权，不可只把最大素因子超过线性尺度作为理由。取 $x=-n,u=-d,v=(n^3+2)/d,w=v-d$，则 $w\asymp N^3/d$ 为正整数。候选的数量充分大，但是否有一项恰是整数平方尚未得出。

## 可分离的误差

写 $s=\sqrt w,\ R=2s,\ e(a)=\exp(2\pi i a)$，
$$
 K(w)=\sum_{h\in\mathbb Z}\frac{(R-|h|)_+}{R^2}e(hs).
$$
14X.17 给出 $0\le K(w)-1_{w=\square}\le4/w$。该界用到 $w$ 为整数。具体地，将三角和按 $R$ 两侧的整数 $l$ 线性插值，每项为 $\sin^2(\pi l s)/(R^2\sin^2(\pi s))$。设 $b=s-j\ne0$ 为离最近整数的有符号差，$ls=lj+w-j^2+(l-s-j)b$，且 $|l-s-j|\le3/2$。故非平方时所述界成立，平方时直接求和。

于是常数项 $P_N=\sum_{\mathcal D_N}1/(2\sqrt w)\gg N^{1/642}$，而全体非平方项的泄漏至多
$O_\epsilon(N^{-1+2/321+\epsilon})$，由每个 $n$ 的除数数目上界得出。把所有非零频率的合计记为 $V_N$。真正的无序平方命中数在 $P_N+V_N$ 与它减去上述误差之间。每个命中给出 4 个原方程整数点。

## 必须另外完成的步骤

只需对无界的 $N$ 得到 $V_N\ge-P_N+1/2$。对充分大 $N$，这与盒内至少一次命中等价。核非负只给 $V_N\ge-P_N$。若把全部真平方删去，剩余集合逐项仍满足非负和小泄漏，足见不能单由这些性质求出正下界。

混合幂文献核对〔原档〕 中的大变量个数、变化右端和接近平方的结论都没有提供所要求的单边估计。交换求和顺序后固定 $d$ 的三次型，按模素数做较大筛能给上界。该上界也不证明正贡献。另一目标是直接在无界底数上给出 [X.3 的合格小理想](proofs/Small_Ideals.md)，绕开频率抵消。

## 固定右端的正主弧 X.64–70

使用 $F=x^3+z^2+y^2z,\ e(t)=\exp(2\pi i t)$。取光滑非负紧支权 $W$，支集在 $X<0,Y>0,Z>0$，在 $(-1,1,(\sqrt5-1)/2)$ 附近为正。定义
$$
 S_B(\alpha)=\sum_{\mathbb Z^3}W(x/B^4,y/B^3,z/B^6)e(\alpha(F-2)),\qquad
 c=\mathfrak S\int_{F=0}W\,dS/|\nabla F|.
$$
$\mathfrak M(Q)$ 为分母 $q\le Q$ 处各既约分数半宽 $Q/(qB^{12})$ 的弧之并。这里 $B$ 是尺度，和 $A(N)$ 中的 $N$ 约有 $N\asymp B^4$。

- [X.64](proofs/Local_Trace.md) 用两个有限群特征描述原曲面的全部素数密度。2、3 处分别为 $3/4,8/9$。[X.65](proofs/Singular_Series.md) 用固定的二次和四次域上的射线类格计数与双曲线拆分，证明自然分母截断的奇异级数为 $\mathfrak S+O(Q^{-1/6})$，且有序欧拉积 $\mathfrak S>0$。因此 $c>0$。
- [X.66](proofs/Major_Arcs.md) 对固定 $0<\delta<3,\ Q=B^{3-\delta}$ 有 $\int_{\mathfrak M(Q)}S_B=cB+O(B Q^{-1/6})$。
- [X.67](proofs/First_Harmonic.md) 利用一次幂惰性素因子上的完全消失、其他素数上乘加混合 Weil 界、固定最短变量频率的素数均方及 Shiu 上界，得扭转完全和的对数节省。[X.68](proofs/Extended_Arcs.md) 因此对 $0\le\tau<\kappa=1-1/\sqrt2,\ R=B^3(\log B)^\tau$ 有
$$
 \int_{\mathfrak M(R)}S_B=cB+O_\epsilon(B(\log B)^{\tau-\kappa+\epsilon}).
$$
- [X.69 的独立证明](certificates/recheck/Singular_Series_Recheck.md) 在 X.66 的范围将每弧半宽乘 $\rho_0(q/Q)$，固定光滑系数在 $[0,1/2]$ 为 1、在 $[1,\infty)$ 为 0 且介于 0 和 1 之间。这时误差改进为 $O(BQ^{-1/2}\log^{21}(2Q))$，当 $0<\delta<1$ 时趋于零。关键是两个主理想格的双 Poisson，校正因子在临界线用绝对值估计。[Sol 复核](certificates/review/Smooth_Audit.md)。
- [X.70 的独立证明](certificates/recheck/Extended_Recheck.md) 在 $Q=B^{4-\delta},\ 0<\delta<1$ 下，从 $\mathfrak M(Q)$ 保留全部 $q\le R$ 的弧及所有 $R<q\le Q$ 中有 $p>3,\ p\equiv2\bmod3,\ p\parallel q$ 的弧，半宽均保持 $Q/(qB^{12})$。积分仍有 X.68 的主项和误差。保留的测度至少为 $\mathfrak M(Q)$ 的 $1-O((\log B)^{-1/2})$ 倍。原因是新增分母的 $x$ 零频在每个分子下分别全消失。全弧测度本身仅 $\asymp Q^2 B^{-12}$。[Sol 复核](certificates/review/Thin_Arcs_Audit.md)。

**当前目标。** 对任一个上述弧集，仅需补集的有符号积分沿无界的 $B$ 严格大于已有积分的负数。X.69 的误差甚至可以小于 1，但该误差指所选弧与主项的差。补集的抵消仍未控制。X.70 中稀少的遗漏分母也可能贡献很大，不能以相对测度代替积分估计。
