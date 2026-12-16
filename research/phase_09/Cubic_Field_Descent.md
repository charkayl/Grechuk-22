# IX.8–IX.9　三次数域的统一下降

## IX.8　整数环、理想方向与两个幂次

取 $\theta=\sqrt[3]2,\ K=\mathbb Q(\theta),\ A=x^3-2$。有
$$
 \mathcal O_K=\mathbb Z[\theta],\quad \Delta_K=-108,\quad
 {\rm Cl}(K)=1,\quad \mathcal O_K^\times=\{\pm\varepsilon^j:j\in\mathbb Z\},
 \quad\varepsilon=1+\theta+\theta^2.
$$

证明。幂基判别式为 $-108$。在 2 处 $T^3-2$ 为 Eisenstein，在 3 处 $(T-1)^3-2$ 为 Eisenstein。两处局部整基分别由 $\theta,\theta+1$ 的幂给出（用统一化元的幂展开，三项赋值模三不同），故无指数因子，两素数均全分歧。Minkowski 界 $(4/\pi)(6/27)\sqrt{108}<3$，唯一范数二理想为 $(\theta)$，故类数一。

$\varepsilon=(\theta-1)^{-1}$ 是实嵌入下大于一的单位。若有 $1<e<\varepsilon$ 为单位，两个复嵌入模长均为 $e^{-1/2}$。对 $e=a+b\theta+c\theta^2$ 用三次 Fourier 反演，三项 $a,b\theta,c\theta^2$ 各与 $e/3$ 相差至多 $2/(3\sqrt e)$。因 $\varepsilon<4$，必 $a,b,c\in\{0,1\}$。范数 $a^3+2b^3+4c^3-6abc$ 等于 1 只给两端点。任意正单位可乘 $\varepsilon$ 的幂移到 $[1,\varepsilon)$，故得所述全部单位。可与 [LMFDB 3.1.108.1](https://www.lmfdb.org/NumberField/3.1.108.1) 交叉核对。

对每个 $p\mid A$，
$$
 \mathfrak p_{x,p}=(p,\theta-x),\quad N\mathfrak p_{x,p}=p,\qquad
 (x-\theta)=\prod_{p\mid A}\mathfrak p_{x,p}^{v_p(A)}. \tag{10}
$$
因为商环 $\mathcal O_K/(x-\theta)\simeq\mathbb Z/(x^3-2)$，每个 $p$ 只能出现这个方向，再比范数。特别是 2、3 的指数至多一，后者由模 9 立方剩余类直接得出。任意 $l^4\mid A,\ l>0$，可取 $(\beta)=\prod_{p\mid l}\mathfrak p_{x,p}^{v_p(l)}$，调符号使 $N\beta=l$，即有 $x-\theta=\gamma\beta^4,\ N\gamma=A/l^4$。此处 $\gamma$ 一般不是单位。使用 $l=rd$ 即为奇倍整步指定的方向。

对**任意整点** $y\ne0$，令 $u=ga,\ v=gb,\ (a,b)=1,\ g>0,\ H=\max(|a|,|b|)$。因 $g(a+b)=y^2$，有唯一 $m=\operatorname{sf}(a+b)>0,\ h,t>0$ 使
$$
 g=mh^2,\quad a+b=mt^2,\quad y=\pm mht,\qquad
 x^3-2=m^2ab\,h^4 . \tag{11}
$$
因此可取 $N\beta=h,\ |N\gamma|=m^2|ab|\le4H^4$。若有奇倍整步，$(rd)^2\mid g$ 等价于 $rd\mid h$，第四次幂提取可同时包含 $rd$ 全部素理想。反过来满足 (11) 全部关系的整数直接给整点 $z=-mh^2a$。$y=0$ 则 $a=-b=\pm1,\ A=-g^2$，单独处理。

## IX.9　固定平方类的有效恢复

对任意指定有限的带符号平方自由整数集，只要 $A$ 的平方类落在其中，就能**有效**列出全部整点。特别适用于 $|a|,|b|$ 有给定上界，或 $ab$ 的奇数赋值素因子都落在给定有限集合的情况。无须限制 $g$，包括 $y=0$。

逐个写 $A=d w^2$，$d$ 固定带符号平方自由，$w>0$。按 (10) 对 $p\mid d$ 选一次素理想，每个仅有有限个选择，取其乘积的生成元 $\gamma_0$，调到范数为 $d$。其余理想指数全偶，类数一与单位模平方给
$$
 x-\theta=\gamma\alpha^2,\qquad
 \gamma\in\{\gamma_0,\varepsilon\gamma_0\},\quad \alpha\in\mathcal O_K .
$$
范数符号已固定，负号不再需要。生成元可用枚举整基坐标并试范数和理想相等来找，主理想性保证停止。

在包含全部共轭及 $\sqrt{\gamma_i}$ 的固定数域中，令 $w_i=\sqrt{\gamma_i}\alpha_i$，下标为三个嵌入。则 $w_i^2=x-\theta_i$，是代数整数。两两有
$$
 (w_i-w_j)(w_i+w_j)=\theta_j-\theta_i\ne0 .
$$
右端在 2、3 以外是单位，所以全部和差都是 $S$-单位，$S$ 取该域的无穷处和 2、3 上方的素位。求解
$$
 U+V=1,\qquad U=\frac{w_1-w_2}{w_1-w_3},\quad
 V=\frac{w_2-w_3}{w_1-w_3}
$$
是有限个有效的二项单位方程问题，见 [Alvarado 等](https://arxiv.org/abs/1903.00977)。为说明确能恢复绝对尺度，置 $L=w_1-w_3,\ c_{ij}=\theta_j-\theta_i$。将
$2w_1=L+c_{13}/L=UL+c_{12}/(UL)$
相等得
$$
 L^2=(c_{12}/U-c_{13})/(1-U).
$$
$U,1-U$ 均非零，丢弃 $L=0$。由此恢复 $x=w_1^2+\theta_1$，只保留有理整数，再遍历 $A$ 的有符号因子。故上述过程确实有限且可终止。未在本轮实际解所有单位方程。

此处 $S$ 只在 2、3 上方，但**所在数域随平方类变化**。若不控制平方类或其他参数，不能把整个曲面压成有限个这样的方程。
