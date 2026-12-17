# XIII.9　按既约分子作趋于零的校正

设 $0<\delta<1,\ Q=T^{3+\delta},\ Y=T^3,\ H=Q/Y$。使用 [固定目标光滑和](Fixed_Target_Counting.md) 与相同的整弧。下述结论针对**变权积分**。存在一组与实权 W 无关的弧上常数 $\omega_{q,a}$，满足
$$
 \omega_{q,-a}=\overline{\omega_{q,a}},\quad
 \max_{q\le Q,(a,q)=1}|\omega_{q,a}-1|\ll_\delta T^{-c_\delta},
$$
以及
$$
 \boxed{\ \sum_{q\le Q}\sum_{a\bmod q}^{*}\omega_{q,a}
 \int_{|\alpha-a/q|\le Q/(qT^{12})} S_T(\alpha)\,d\alpha
 =T\mathfrak S\mathfrak J(W)+O_{W,\delta}(T^{1-c_\delta}) .\ }       \tag{1}
$$
$c_\delta>0$ 可缩小。采用实 Gram 版本时可取**正实数且关于 a 对称**。只取 Hermitian 版本时允许复数，积分仍为实数。对各 q 的零频率精确保留。未加权版本仍待证。

## 1. 局部输入与归一化

对单位 a 定义
$$
 A_{q,h}(a)=q^{-2}\sum_{\mathbf v\bmod q}e((a(F(\mathbf v)-2)+h v_y)/q),
 \qquad \sum_a^* A_{q,h}(a)=G(q,h).
$$
若 q=mb 且互素，CRT 将此列分解为 m 与 b 上两列的张量积，频率为 $h\bar b,h\bar m$，分子坐标分别是 $a\bar b,a\bar m$。用**不除长度**的欧氏内积。取固定充分大常数 $p_0$，让 b 是 q 中所有指数恰为一且 $p>p_0$ 的素因子之积。若 b 含 $2\bmod3$ 素数，x 的立方置换使全列为零，保留原权即可。其余 b 无平方因子，所有素数均分裂。

取 $K=\lceil H T^\eta\rceil$，$\eta>0$ 稍后固定。在 b 上对 $0\le h\le K$ 考虑列
$v_h=A_{b,h\bar m}$。因 y 变号，负 h 列完全相同。以下三项来自 [素数及张量 Gram](agent_analytic/Gram.md)，仅需充分大分裂素数。
- $\|v_h\|^2\gg b^{-o(1)}$，$\max_a |v_h(a)|\ll b^{-1/2+o(1)}$，$|\sum_a^*v_h(a)|\ll b^{o(1)}$。
- 对不同 h,k，$|\langle v_h,v_k\rangle|\ll b^{o(1)}((b,h^4-k^4)/b)^{1/2}$。
- 若用实部列 $u_h=\Re v_h$，同样有以上两项，因 $\sum_a v_h(a)v_k(a)\ll b^{-1/2+o(1)}$，包括 $h=k$，并且 $v_h(-a)=\overline{v_h(a)}$。

上式 $o(1)$ 可统一换为任意固定正指数和对应常数。列的扭转单位 $\bar m$ 不改变最大公因子。第二行不假设 $h^4-k^4$ 与 b 互素。

## 2. 同时剔除异常模数

取 $B\le b<2B$。对每一对不同的 h,k，$n=|h^4-k^4|>0$，
$$
 \sum_{B\le b<2B}\frac{(b,n)}b
 \le \frac1B\sum_{d\mid n,d<2B} d(2B/d)
 \ll_\epsilon T^\epsilon.
$$
将 Gram 的每列按范数归一化，故非对角部分的 Frobenius 范数平方在该段 b 上合计 $O_\epsilon(K^2T^\epsilon)$。可用所有 $h,k$ 的上述显式上界定义例外，因此对**所有** m 同时有效，无需再乘 m 的取值数。丢弃 Frobenius 范数上界超过 $1/2$ 的 b，并丢弃 $b<K^2 T^{2\eta}$。在任意二进段，坏 b 个数
$$
 \ll_\epsilon\min(B,K^2 T^{2\eta+\epsilon}).
$$
若 $b=1$ 也归坏类。在其余 b 上归一化 Gram 可逆，逆算子范数至多 2。这里的好坏仅决定是否改权，不从原弧中删除点。

## 3. 逐模数线性方程

实版本取 $u_h$ 并置 $w_h=u_h/\|u_h\|$。解
$$
 \sum_a^*\Delta(a)w_h(a)=
 \begin{cases}0&h=0,\\ -\sum_a^* w_h(a)&1\le h\le K.\end{cases}
$$
取 $\Delta$ 为各 $w_h$ 的线性组合。逆 Gram 给系数向量二范数 $O_\epsilon(K^{1/2}T^\epsilon)$，故
$$
 \|\Delta\|_\infty\ll_\epsilon K b^{-1/2}T^\epsilon\ll T^{-\eta/2}.
$$
因 $\Delta$ 为实偶函数，对每列虚部的内积为零，实约束即完整复约束。Hermitian 版本改用 $v_h/\|v_h\|$，以其共轭列作线性组合。Gram 元与右端都实（按正负分子配对），系数仍为实数，$\Delta(-a)=\overline{\Delta(a)}$。令 $\omega_{q,a}=1+\Delta(a\bar m\bmod b)$。张量积使完整 q 上的零频保持，$1\le|h|\le K$ 同时归零。坏 b 取原权。以上不声称不同 q 或不同 T 上使用同一函数。

## 4. 坏模数、长频与积分

设 $M(m)$ 为 m 局部完全和的逐素幂乘积上界，包含有限小素数。对 $p>3,\nu\ge2$ 可用
$$
 M(p^2)=4,\quad M(p^\nu)=C p^{\nu/6}\quad(\nu\ge3).
$$
第一式由 [X.67](../phase_10_continuation/proofs/First_Harmonic.md) 的证明在 $\nu=2$ 保留 $|C_2 C_3|=p^2$，y 方向至多四根各贡献 $p^2$。在 2、3 与其余有限小素数可用同稿上界并放宽常数。因此
$$
 \sum_m M(m)m^{-1/2-\epsilon}<\infty
$$
其中 $p>p_0$ 在 m 中只有指数零或至少二。注意若仅用 $M(p^2)=Cp^{1/3}$，此处不足以得到 $1/2$。

对坏 b 的全部非零频，由 $\Phi_T$ 关于 $\xi$ 一致 Schwartz 及 $\sum_{h\ne0}(1+|h|Y/q)^{-A}\ll q/Y$，代价除以 T 至多为
$$
 \begin{aligned}
 &\ll_\epsilon Y^{-1}T^\epsilon
  \sum_{B\ {\rm dyadic}\le Q}\min(B,K^2T^{2\eta})
        (Q/B)^{1/2}\\
 &\ll_\epsilon T^\epsilon (Q^{1/2}/Y)K T^\eta
 \ll_\epsilon T^{(3\delta-3)/2+2\eta+\epsilon}.
 \end{aligned}
$$
取 $\eta=(1-\delta)/10$ 并调整 $\epsilon$ 即节省幂次。对好模数 $|h|>K$，有 $|h|Y/q\ge T^\eta$，使用平凡变权上界及任意次衰减。其余 x,z 非零对偶频由 $Q/T^4=T^{\delta-1}$ 按 [X.68](../phase_10_continuation/proofs/Extended_Arcs.md) 任意次积分，权有界。零频完全不变，故 (1) 成立。

## 5. 不能由一致逼近直接撤权

未加权积分与 (1) 的差是 $-\sum_{q,a}\Delta_{q,a}\int_{\mathrm{arc}}S_T$。每个好 q 的每个短非零频率中，该差恰等于原来的频率贡献。这说明一致趋于 1 在此不保证乘上 $S_T$ 后的小误差。一般的积分绝对值上界远超 T。更明确地，若权全为实正，乘子在零弧恒为 1，其整数 Fourier 系数在非零整数中必有正值，见 [乘子检验](Multiplier_Test.md)。故正主项不提供固定右端真解的下界。
