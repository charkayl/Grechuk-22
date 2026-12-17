# 跨模数隔离真实因子对

## 无条件定理

采用 [真实因子对](Genuine_Divisor_Hits.md) 的定义，允许 $0\le\lambda\le 2/321$。证明实际只需 $X\le U\le X^{3/2}$。不使用平方标签。记 $\pi_q(P)=(n,u)\bmod q$，$2\le Q\le X$。则对任意 $P\in\mathcal C$ 和任意 $\epsilon>0$，
$$
 \sum_{Q<q\le 2Q}\#\{P'\in\mathcal C:P'\ne P,\ \pi_q(P')=\pi_q(P)\}
 \ \ll_\epsilon X^\epsilon XU/Q^2.                                   \tag{1}
$$
求和取全体整数。给定一族不同模数 $\mathcal Q\subset (Q,2Q]$，大小 L，记
$E=C_\epsilon X^\epsilon XU/(LQ^2)$，常数取 (1) 的上界常数。对任意复权 $a$ 有
$$
 \left|\frac1L\sum_{q\in\mathcal Q}\sum_{\beta\bmod q}
     \left|\sum_{\pi_q(P)=\beta}a_P\right|^2-\sum_{P}|a_P|^2\right|
 \le E\sum_P|a_P|^2.                                                 \tag{2}
$$
内层 $\beta$ 是有序二元剩余类。特别是 $Q\ge (XU)^{1/3}X^\eta$ 时，取全体素数或全体整数，有 $E\le X^{-2\eta}$ 对任意固定 $\eta>0$ 及充分大 X 成立，取 $\epsilon=\eta/2$。此时只需 **固定个数** 的模数就能使每个 P 至少在其中一个模数下占有唯一的剩余类。素数族中也能做到。这里选择可依赖 X,U 和乘积条件，无需检查任何平方。

## 证明

固定 P，对碰撞写 $n'=n+qk,\ u'=u+ql$，有 $|k|\le X/Q,\ |l|\le U/Q$。
若 $l\ne0$，对固定的 k,l 有
$$
 u'\mid l^3((n')^3+2)\equiv(nl-uk)^3+2l^3\pmod{u'} .
$$
右侧整数非零，因为 2 不是有理立方。其绝对值至多 $O((XU)^3)$。每个正除数 $u'$ 唯一确定 q，继而确定 $n',v'$。故每组 k,l 至多 $O_\epsilon(X^\epsilon)$ 次，应用初等除子界时可任意缩小指数。这里无须 l 模 $u'$ 可逆。

若 $l=0$，同一 u 下 $n'$ 必须是 $x^3+2\equiv0\bmod u$ 的根。每个模素数幂的根至多 3 个。除 2,3 外由简单根提升，2 的根 0 不能提升到模 4，3 的根 1 不能提升到模 9。因此根数 $\le3^{\omega(u)}\ll_\epsilon X^\epsilon$。每根在长度 $X\le u$ 的半开区间至多出现一次。排除自身后，q 还要整除非零的 $n'-n$。再次使用除子界，此项共 $O_\epsilon(X^\epsilon)$。合并即 (1)。

展开平方，非对角项用 $2|a_P a_{P'}|\le |a_P|^2+|a_{P'}|^2$，对称后由 (1) 得 (2)。对素数族使用素数定理。每个 P 在至多 EL 个模数处未被隔离。独立均匀抽取 r 个模数，可有放回，P 全部未隔离的概率至多 $E^r$。而 $\#\mathcal C\ll_\epsilon X^{1+\epsilon}$ 由逐 n 除子界得。取 $r=\lceil1/\eta\rceil$ 并用并集界，总失败概率趋零，去重后可补足 r 个。证毕。

## 规模与限度

在 $U=X^{1+\lambda}$ 下，任选 $(2+\lambda)/3<\alpha<1-\lambda/2$，可用 $Q=X^\alpha=o(Y)$，例如 $\alpha=7/10$。这在测量分辨率上没有达到最优证明。若只许 r 个这样的二元直方图且每点至少一次独占，必要条件 $\#\mathcal C\le4rQ^2$。据 XIV [Divisor_Square_Arcs §2](../phase_14/Divisor_Square_Arcs.md) 的固定 $0<\lambda<2/321$ 估计 $\#\mathcal C\asymp X$，固定 r 时必须 $Q\gg\sqrt X$。若只要求线性单射，维数也给同一下界。低模数矩可被复制与这里的高分辨率并不冲突。

结论只保证聚合算子不丢失权信息。它既没有用独立解析公式逐格确定权，也没有推出哪一个格子含平方。见 [统计量检验](New_Statistics.md)。
