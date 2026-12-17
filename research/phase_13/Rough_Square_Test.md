# XIII.24 · 粗除子、局部平方与固定目标的平方检验

采用 [粗除子证明](agent_analytic/Irving_AP.md) 的 $n^3+2=u v,\ x=-n,\ z=u,\ \Delta=v-u$。$X<n\le2X$，记 $\delta=1/321$。**无条件结论是有很多候选。** 尚无 $\Delta$ 为整数平方的无界下界。

## 1. 加入同余的下界

对 $m\le X^\delta/6$，任意两类 $n\equiv r,\ u\equiv t\bmod m$，$(t,m)=1$，有
$$
  \gg_\epsilon X/m^{2+\epsilon}
$$
个不同 n 配有一个 $X^\delta$ 粗的 $X^{1+\delta}<u<X^{1+2\delta}$。若限定
$X^\theta<u<2X^\theta$，固定 $1+\delta<\theta<1+2\delta$，则右边损失一个 $\log X$。多个不同模类对的下界可相加，只损失绝对常数。此处粗意为没有小于阈值的素因子。详证见上引稿 §§2–6。直接用 [Irving 引理 2.3](https://arxiv.org/pdf/1412.0024#page=5) 只能保证不指定同余的粗除子，本节另用 [Heath-Brown 原文定理 2](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=3) 的短和估计。

**选取无理 $\theta$**，例如 $1+\sqrt2/321$。可同时要求所有 $p\le c\log X$ 上 $\Delta\in\mathbb Z_p^{\times2}$，其中固定 $0<c<\delta$。仍有 $X^{1-o(1)}$ 个不同 n。模数取 8 乘这些奇素数的积；小素位用 $n=0,u=1$ 的类。对 $p\ge11$，每个单位 $u$ 且 $u^2\ne2\bmod p$ 时，光滑三次 $uY^2=n^3+2-u^2$ 的 Hasse 界给出至少 $(p-2\sqrt p-3)/2$ 个 n 类使右边除以 u 为非零平方。各地允许类合并的损失为 $X^{o(1)}$，模数由素数定理至多 $X^{c+o(1)}$。再用任意小 $\epsilon$ 的下界即得。也可固定任意额外有限组相容单位条件。

任一无穷多不同 n 的真命中必 Zariski 稠密。因为不同单项式 $n^i u^j$ 的大小为 $\asymp X^{i+\theta j}$，指数互异。任何固定非零多项式最终都不为零，再用 [投影与范数](Divisor_Transfer.md) §5 即可。对该无理数，清分母取二次域范数得 $|b\theta-a|\gg1/|b|\ (b\ne0)$，故对非零整系数多项式，若次数 $1\le D=o(\sqrt{\log X})$ 且最大系数绝对值满足 $\log H=o((\log X)/D)$，领先项至少按 $\exp(\Omega((\log X)/D))$ 倍数胜过任一次项，吸收 $2^{O(D)}HD^2$ 后仍占优。系数条件不能删去。XIII.23 允许原始粗因子的指数不可控，重分配后对数关系也可排除。

## 2. 相同的候选也能强制为假

上面固定的全部小素位条件不变，额外在 $c\log X<\ell<2c\log X$ 取一个素数，要求 $\Delta$ 非平方模 $\ell$。附加的模数只有 $X^{o(1)}$，大 X 时仍不超过 $X^\delta/6$。Hasse 界的另一侧保证正比例类可供选择，或仅取一个可用的类也足够。故仍有 $X^{1-o(1)}$ 个不同 n 能满足前述全部小素位条件，但所选因子对确实不是真解。对同一 n 的其他因子不作判断。

## 3. 一个足够的实相位估计

在 §1 的无理指数区间，令 $\mathcal A_X$ 为任取的候选对，每个 n 只取一对，$A=\#\mathcal A_X=X^{1-o(1)}$。令 $Y=X^{(3-\theta)/2}=X^{1-\eta}$，其中 $\eta=(\theta-1)/2>0$。有 $\sqrt\Delta\asymp Y,\ \sqrt\Delta\le4Y$。固定偶非负光滑函数 $g$，支于 $(-1/12,1/12)$，$g(0)=1$。对 $\alpha\in\mathbb R/\mathbb Z$ 定义
$$
 Z_X(\alpha)=\sum_{\mathcal A_X}\sum_{j\in\mathbb Z}
       g\big(Y(j-\sqrt\Delta-\alpha n)\big).
$$
在 $\alpha=0$，命中必有 $|j^2-\Delta|<1$，故 $Z_X(0)$ **恰好**是不同 n 的真命中数。Poisson 公式给
$$
 Z_X(\alpha)=\frac{A\widehat g(0)}{Y}+
  \frac1Y\sum_{h\ne0}\widehat g(h/Y)
              \sum_{\mathcal A_X} e\big(h(\sqrt\Delta+\alpha n)\big). \tag{1}
$$
在固定目标 0，只要能在无界的 X 上证明未除以 Y 的非零频实部大于 $-A(\widehat g(0)-c_1)$，其中 $c_1>0$ 固定，就有 $X^{\eta-o(1)}$ 个真点。特别，若有 $O_\epsilon((AY)^{1/2} X^\epsilon)$ 的整体平方根抵消便足够。分别对 h 使用平方根界再取绝对值仍不够。该阈值是充分条件，尚未建立。

若上述估计成立，则在 $T\asymp Y^{1/3}$ 有 $N(T)\gg T^{3\eta/(1-\eta)-o(1)}$（沿相同尺度）。这里 $T^4$ 覆盖 x，$T^3$ 覆盖 y。即使没有这个幂次下界，只要固定这一组 $\theta$ 区间有无界真命中就足以解决无限性和稠密性。

## 4. 二阶矩及不能从中得到的结论

无条件有
$$
 \int_{\mathbb R/\mathbb Z}\left| Z_X(\alpha)-
              \frac{A\widehat g(0)}Y\right|^2 d\alpha
                   \ll_{g,\epsilon} X^\epsilon A/Y .
$$
确实，对 $h n=k\ne0$ 分组，每组至多 $\tau(|k|)$ 项，因为 n 无重复。组内 Cauchy，组间正交，利用 $\tau(|hn|)\ll_\epsilon |hn|^\epsilon$ 和 $\widehat g$ 速降，调整 $\epsilon$ 即得。故对任意长度 $\ge X^{-\eta+\epsilon}$ 的区间，在其中相对测度趋一的 $\alpha$ 上有正主项。即使对 §2 的全假集合，这个平均结果仍然成立。固定中心在该集合上非零频恰好全额抵消主项。可见缺的是真正使用算术筛选信息的固定相位估计。

更精确地，任意选取的候选中，若所有 $\Delta$ 都在某个素数处非平方，则当 $\|\alpha\|<1/(100XY)$ 时 $Z_X(\alpha)=0$，由同一整数间隙即知。均值好区间与该强制真点区间之间尚有幂次缺口。
