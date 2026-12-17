# 三维小乘子的中心化方差和全盒覆盖

本页给出 [一参数覆盖](Gamma_Cover.md) 的强化。乘子从三维整盒中选，范数可要求奇且无平方因子。精确处理两个乘子对应的平面时，先沿另一平面的整数法向量投影，以控制每个非零频率的分子。然后取一个坐标，应用三次根短弧计数。不需要两组素数互素，也没有假设不同乘子的概率独立。

## 1. 命题

固定 $C_0>0$，设 $A\to\infty,\ H=A^{.007}$。在 $\mathcal O=\mathbf Z[\theta]$，$\theta=\sqrt[3]2$ 中，令
$$
 \begin{aligned}
 \Gamma=\{\gamma=x+y\theta+z\theta^2:\ &
    4H<x<5H,\quad H<y,z<1.1H,\\
 &g=N\gamma\text{ 无平方因子且 }(g,6)=1\}.
 \end{aligned}
$$
设 $G=\#\Gamma$。令 $\mathcal P_1,\mathcal P_2$ 分别是下列两个区间内所有 $2\bmod3$ 的素数
$$
 (A^{.60},A^{.6025}],\qquad (A^{.61},A^{.6125}].
$$
记
$$
 \mathcal M=\{p_1p_2:p_i\in\mathcal P_i\},\qquad
 \mu=\sum_{m\in\mathcal M}\frac1m
      \longrightarrow \tfrac14\log(.6025/.60)\log(.6125/.61)>0 .
$$
此处只用模 3 素数定理和分部求和。设 $\alpha=a+b\theta+c\theta^2$，
$\gamma\alpha=a'+b'\theta+c'\theta^2$。定义
$$
 q_\gamma=(a')^3-2(b')^3,\qquad
 Z_\gamma(\alpha)=\mathbf1_{q_\gamma\ne0}
                       \sum_{m\in\mathcal M}\mathbf1_{m\mid q_\gamma}.
$$
则 $G\asymp A^{.021}$，并且
$$
 \sum_{\substack{\alpha\\|a|,|b|,|c|\le C_0 A}}
     \left|\sum_{\gamma\in\Gamma}(Z_\gamma(\alpha)-\mu)\right|^2
      \ll_{C_0} A^3 G .
 \tag{1}
$$
所以除去 $O(A^{3-.021})$ 个三元组外，每个三元组均有 $\gg G$ 个乘子使得 $q_\gamma\ne0$ 且含有某个 $m\in\mathcal M$。这里所有 $m$ 都在 $(A^{1.21},A^{1.215}]$。结论给的是多个可用的乘子，后续做非负上界时可按 $G^{-1}$ 加权求和。

## 2. 可用乘子的数量

直接代入
$N\gamma=x^3+2y^3+4z^3-6xyz$
可见 $g\asymp H^3$。奇且平方自由的 $g$ 保证 $\gamma$ 的三坐标本原，任意两个不同的乘子不在同一条有理直线上。

先在 $2,3$ 处取固定 $(x,y,z)\equiv(1,0,0)\bmod6$。对 $p>3$，满足 $p^2\mid g$ 的模 $p^2$ 三元组只有 $O(p^4)$ 个。理由如下。模 $p$ 的代数为有限域直积，扩张到代数闭包后范数是三个独立线性式的乘积。零点至多 $3p^2$ 个，其中奇点在三条交线上，至多 $3p$ 个有理点。每个光滑零点至多有 $p^2$ 个提升，奇点至多有 $p^3$ 个。于是禁用比例 $\ll p^{-2}$，且严格小于 1。

对 $3<p\le P_0$ 用固定模数 CRT，取去掉这些坏类后的正比例，比例下界可以独立于固定的 $P_0$，因对应无穷乘积正。对 $P_0<p\le H^{.1}$，直接在长 $O(H)$ 的盒中按模 $p^2$ 计数，损失 $O(H^3\sum_{p>P_0}p^{-2})$。将 $P_0$ 先固定得足够大即可。对 $p>H^{.1}$，每个固定 $g$ 的乘子数为 $O_\epsilon(H^\epsilon)$。确实，理想数至多 $\tau_3(g)$，同一理想的生成元在正实嵌入下均位于 $[c_1H,c_2H]$ 这个固定比例区间内，相差基本单位的有界多个幂；见 [Heath-Brown 关于单位的 (2.13)](https://ora.ox.ac.uk/objects/uuid%3A141ff1ff-9698-4f09-a74c-8cdeb78df8ce/files/mc4c1fec12cd34ddb7ec70272d6cc0fed#page=9)。所以大素数的损失
$$
 \ll_\epsilon H^\epsilon\sum_{H^{.1}<p\ll H^{3/2}}
        (1+H^3/p^2)\ll_\epsilon H^{2.9+\epsilon}.
$$
这证明 $G\asymp H^3$。

## 3. 不同乘子的法向量

将 $(a,b,c)$ 视为列向量 $\mathbf a$。乘法矩阵 $M_\gamma$ 的前两行记为
$$
 L_\gamma=(x,2z,2y),\qquad K_\gamma=(y,x,2z).
$$
于是 $a'=L_\gamma\mathbf a,\ b'=K_\gamma\mathbf a$。设 $v_\gamma$ 为代数整数 $\gamma^\#\theta^2$ 的三坐标列向量，其中 $\gamma^\#=g/\gamma$。有
$M_\gamma v_\gamma=(0,0,g)^t$，故
$$
 L_\gamma v_\gamma=K_\gamma v_\gamma=0,\qquad
 0<\|v_\gamma\|_\infty\ll H^2.
$$
对另一乘子 $\gamma'\ne\gamma$，定义
$$
 D_0=L_\gamma v_{\gamma'},\qquad D_1=K_\gamma v_{\gamma'}.
$$
两者大小均为 $O(H^3)$，且不同时为零。否则 $v_{\gamma'}$ 与 $v_\gamma$ 成比例，因二者分别对应 $g'\theta^2/\gamma'$ 和 $g\theta^2/\gamma$，故 $\gamma'$ 与 $\gamma$ 也成有理比例，矛盾。

对 $m\in\mathcal M$，模 $m$ 有唯一的 $w_m^3=2$。置
$$
 F_{\gamma,m}=L_\gamma-w_m K_\gamma,\qquad
 d_{\gamma,\gamma',m}=D_0-w_m D_1\bmod m .
$$
于是 $m\mid q_\gamma$ 当且仅当 $F_{\gamma,m}\mathbf a=0\bmod m$，包括 $b'$ 不可逆的情形，因为逐素数立方是置换。$d_{\gamma,\gamma',m}$ 在模 $m$ 上总可逆。若某 $p\mid m$ 整除它，则 $p\mid D_0^3-2D_1^3$，但这是非零整数，大小 $O(H^9)=O(A^{.063})$，小于任一这样的 $p$。互换 $\gamma,\gamma'$ 相同。

## 4. 三次分式的短弧计数

取一个坐标 $i$，使
$$
 D_1 L_{\gamma,i}-D_0 K_{\gamma,i}\ne0 .
$$
这样的 $i$ 存在，因为 $L_\gamma,K_\gamma$ 线性无关，且 $(D_0,D_1)\ne(0,0)$。定义
$$
 \kappa_m=(L_{\gamma,i}-w_m K_{\gamma,i})
          (D_0-w_m D_1)^{-1}\bmod m .
$$
固定小 $\epsilon_0>0$，令 $\Delta=A^{-1+\epsilon_0}$。在 $\mathcal M$ 的任一倍区间 $M<m\le2M$ 中，对任意固定 $0<|t|\le A^2$ 和任意长 $2\Delta$ 的圆弧 $I$，有
$$
 \#\{m\in\mathcal M\cap(M,2M]:t\kappa_m/m\bmod1\in I\}
      \ll_\epsilon M \sqrt{\Delta}\,A^\epsilon .
 \tag{2}
$$
这里 $M\gg A^{1.21}$，故 $M\sqrt\Delta\gg1$。

取圆弧中心的实提升 $\xi$，由 Dirichlet 逼近选整数 $a_0,b_0$，
$1\le b_0\le\Delta^{-1/2},\ |b_0\xi-a_0|\ll\sqrt\Delta$。
若某个模数被计入，选整数 $z_m\equiv t\kappa_m\bmod m$，满足 $|z_m/m-\xi|\le\Delta$。令
$v=b_0z_m-a_0m$，则 $|v|\ll M\sqrt\Delta$ 且
$$
 m\mid
 (D_0 v-b_0tL_{\gamma,i})^3
       -2(D_1 v-b_0tK_{\gamma,i})^3 .
$$
这是因为前一括号模 $m$ 等于 $w_m$ 乘后一括号。右侧整数非零，否则由 $\theta$ 无理，两括号均为零，与坐标 $i$ 的选择及 $b_0t\ne0$ 矛盾。它的大小为 $A^{O(1)}$。固定 $v$ 后用除数上界，再对 $v$ 求和即得 (2)。

## 5. 一对乘子的中心化 Fourier 和

固定非负 $W\in C_c^\infty(\mathbf R^3)$，在 $[-C_0,C_0]^3$ 上至少为 1。令 $Z_\gamma^+$ 为不删 $q_\gamma=0$ 的计数。由逐模直交性
$$
 Z_\gamma^+(\alpha)-\mu
   =\sum_{m\in\mathcal M}\frac1m
       \sum_{h=1}^{m-1} e\left(\frac{h F_{\gamma,m}\mathbf a}{m}\right).
$$
这里 $e(t)=e^{2\pi it}$。要估计
$$
 \sum_{\mathbf a\in\mathbf Z^3} W(\mathbf a/A)
          (Z_\gamma^+-\mu)\overline{(Z_{\gamma'}^+-\mu)}.
$$
一对非零频率产生向量
$$
 \xi=\frac{h}{m}F_{\gamma,m}
      -\frac{h'}n F_{\gamma',n}\quad\bmod\mathbf Z^3.
$$
三维 Poisson 求和给对应的格点和 $\ll_W A^3$。若 $\|\xi\|_{\mathbf T^3,\infty}>\Delta$，则该格点和小于任意给定的负幂，因为 $A\Delta=A^{\epsilon_0}$，$W$ 固定光滑。所有这样的频率组合计数为固定幂次，故可以一并略去。

把 $m,n$ 分在各自的倍区间 $M<m\le2M,\ N<n\le2N$。若 $\|\xi\|_{\mathbf T^3,\infty}\le\Delta$，先取与 $v_{\gamma'}$ 的点积，第二项严格消失，得
$$
 \left\|\frac{h\,d_{\gamma,\gamma',m}}m\right\|_{\mathbf T}
                  \ll H^2\Delta.
$$
因该剩余类可逆且 $h\ne0\bmod m$，有非零代表 $t$ 满足
$$
 h\,d_{\gamma,\gamma',m}\equiv t\bmod m,\qquad
 0<|t|\ll M H^2\Delta .
\tag{3}
$$
类似地 $h'$ 对应非零 $t'$，满足 $0<|t'|\ll N H^2\Delta$。注意右侧远小于模数。给定 $m,t$ 即唯一确定 $h\bmod m$，给定 $n,t'$ 同理。

现在固定 $t,t'$ 以及 $n$，则 $h'$ 已定。在 §4 的坐标 $i$，频率 $\xi$ 的第一个分量来源 $hF_{\gamma,m,i}/m$ 模 1 等于 $t\kappa_m/m$。因此它处在以 $h'F_{\gamma',n,i}/n$ 为中心、长 $2\Delta$ 的弧内。由 (2)，至多有 $O_\epsilon(M\sqrt\Delta\,A^\epsilon)$ 个 $m$ 可用。此处从未要求 $(m,n)=1$。即使 $m=n$，同样被 (3) 和 (2) 计入。

合并所有选择和 Fourier 的系数 $1/(mn)$，该对倍区间的贡献
$$
 \begin{aligned}
 &\ll_\epsilon
 \frac{A^{3+\epsilon}}{MN}
     (M H^2\Delta)(N H^2\Delta)\,
       N\,(M\sqrt\Delta)\\
 &\ll_\epsilon A^{3+\epsilon} MN H^4\Delta^{5/2}.
 \end{aligned}
$$
因 $M,N\le A^{1.215}$，其幂指数至多
$$
 3+2(1.215)+4(.007)-5/2+(5/2)\epsilon_0+\epsilon
       =2.958+(5/2)\epsilon_0+\epsilon .
$$
对 $\epsilon_0$ 及其余小量取足够小，所有倍区间的总和可写为 $O_\epsilon(A^{2.958+\epsilon})$。

$q_\gamma=0$ 恰好是 $L_\gamma\mathbf a=K_\gamma\mathbf a=0$，在 $W$ 的支集中至多 $O(A)$ 个整点。两条这样的直线仅在原点相交。在 $q_\gamma\ne0$ 处 $Z_\gamma^+$ 有绝对常数界，在 $q_\gamma=0$ 处至多 $A^{1.215}$。故用 $Z_\gamma,Z_{\gamma'}$ 替换两个未截断的计数时总损失至多 $O(A^{2.215}+A^{2.43})$。综上
$$
 \left|\sum_{\mathbf a} W(\mathbf a/A)
          (Z_\gamma-\mu)(Z_{\gamma'}-\mu)\right|
       \ll_\epsilon A^{2.958+\epsilon}\qquad (\gamma\ne\gamma').
\tag{4}
$$

## 6. 完成方差估计和说明接口

用非负 $W$ 放大整个平方和，展开后对角项各至多 $O(A^3)$，异项用 (4)，得
$$
 \sum_{\mathbf a}W(\mathbf a/A)
       \left|\sum_{\gamma\in\Gamma}(Z_\gamma-\mu)\right|^2
 \ll A^3 G + A^{2.958+\epsilon}G^2 \ll A^3G.
$$
这证明 (1)。应用 Chebyshev 时若总计数小于 $\mu G/2$，则平方项至少 $(\mu G/2)^2$，所以例外数 $O(A^3/G)$。其余点用单个 $Z_\gamma$ 的常数上界即得 $\gg G$ 个可用乘子。

若固定 $\gamma$，在 $\beta=\gamma\alpha$ 的三个系数上求和，固定 $a',b'$ 后，$c'$ 必在模 $g$ 的唯一剩余类中。事实上 $\mathcal O/(\gamma)$ 的阶为平方自由数 $g$，其加法群循环，故自然映射 $\mathbf Z/g\to\mathcal O/(\gamma)$ 为同构。又 $g$ 为奇数，$\theta^2$ 在该环中可逆。由 $a'+b'\theta+c'\theta^2\equiv0\bmod(\gamma)$ 即可解出 $c'$。所以 $c'$ 的级数长度上界为
$$
 \ll 1+AH/g\ll A^{.986}.
$$
对一个成功的 $q_\gamma$，若去掉平方部分及坏素数后的平方自由模数 $q_*$ 仍含选出的 $p_1p_2$，则
$q_0=q_* /(p_1p_2)\ll A^{3.021-1.21}=A^{1.811}$。
这两项正是后续两轮差分估计的长度和剩余模数上界。

**参数范围。** 若把 $H=A^\tau$，把两段素数的指数上界之和改成 $b$，并仍保证各段下端指数 $>9\tau$，则本证明的异项上界变为 $O_\epsilon(A^{1/2+2b+4\tau+\epsilon})$，前提是 $b>1$、两个模数的下端指数之和大于 1、$2\tau<1$，且 $b<3/2$ 以便控制原点。若 $2b+7\tau<5/2$，主方差仍为 $O(A^3G)$，例外数为 $O(A^{3-3\tau})$。
