# 两项独立复核

第一项考察改用有界次数 Vojta 的曲线乘积路线，第二项核对 Persistent 第十阶段的三进盘短证。两者逻辑独立。[XI.1](../proofs/Fibre.md) 已采取只用有理点 VQ 的更小乘积，不依赖第一项。

## 一　有界次数时的判别式与截断项

使用 [Vojta 稿定理 A 及推论 1.1 的扩域计算](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L346)。在 $K=\mathbb Q$ 上取固定曲线的乘积 $X=C\times E^m$，$C,E$ 为光滑完备化，边界为基底及各椭圆因子上标记点的逆像约化并。各因子上点互异，不同因子的逆像在每个交点是独立参数，故边界几何简单正规交叉。令 $\pi:C\to\mathbb P^1_s$ 为下表的规范化覆盖，$D_C$ 取有限支撑零点及无穷的**全部**约化逆像。$r$ 表示不同的有限支撑点数。$E$ 的标记为 $D_E$。

|固定坐标 $s$|$t^k=c(s)$|$r$|$g(C)$|$\#D_C$|$\deg(K_C+D_C)/k$|
|---|---|---:|---:|---:|---:|
|$x$|$t^4=x^3-2$|3|3|4|2|
|$y$|$t^6=16(y^4+8)$|4|7|6|3|
|$z$|$t^6=z^3(2-z^2)$|3|4|6|2|

每行至少有一个简单根，故覆盖几何连通且次数 $k$。在阶为 $a$ 的分歧值上几何点数为 $\gcd(k,|a|)$。三行阶列表分别为 $(1,1,1,-3)$、$(1,1,1,1,-4)$、$(3,1,1,-5)$。用 Riemann–Hurwitz 计算如表，更直接有
$$
 K_C+D_C\sim\pi^*(K_{\mathbb P^1}+\text{支撑的 }r+1\text{ 点}),
$$
因为每个分歧点在边界，约化加分歧恢复全重数。因此高度恰为 $(r-1)h(s)+O(1)$，无需把同次数除子误作线性等价。

- 固定 $x$ 令 $U=-z/t^2,\ V=-zy/t^3$，则 $E: V^2=U^3+U$。确实 $t^4=-z(z+y^2)$，直接相乘即验。取 $T=(0,0)$，$D_E=O+T$，因 $\operatorname{div}(U)=2T-2O$，有 $h_{D_E}=h(U)+O(1)=\tfrac12 h(z^2/(x^3-2))+O(1)$。若 $p>3$ 且 $p\nmid c(s)$，则 $z,t$ 均为单位，两个坐标为整且 $U$ 非零，故不会碰 $O,T$。
- 固定 $y$ 置 $A=-4x,\ B=4(2z+y^2)$；固定 $z$ 置 $A=-zx,\ B=z^2y$。两行均有 $B^2=A^3+c(s)$，$E:V^2=U^3+1$ 取 $(U,V)=(A/t^2,B/t^3)$，$D_E=O$。$h_{D_E}=\tfrac16 h(A^3/c(s))+O(1)$，因为 $U^3$ 极除子为 $6O$。$p>3$ 且 $p\nmid c(s)$ 时两坐标均整。固定 $z'$ 交换两个纵坐标即可。

选定同一 $s$ 后，对 $m$ 个同纤维整点选同一个 $t$，得到一个定义在 $L=\mathbb Q(t)$ 上的乘积点，$n=[L:\mathbb Q]\le k$。含基底 $C$ 时 $t$ 本身可从基点读出，最小定义域就是 $L$。即便最小定义域较小，定理 A 的 $d+N^{(1)}$ 扩域不减，故可取 $L$ 作上界。后一事实来自接触位的计数减额恰为相对分歧指数减一乘对数范数并归一化，而相对不同理想指数不小于该减一值。

### 同一素数只能花一次

写 $e_\mathfrak p,f_\mathfrak p$ 为 $L/\mathbb Q$ 在 $p$ 上的分歧指数与剩余次数，$d_\mathfrak p$ 为不同理想指数，$I_\mathfrak p=0,1$ 为整个约化边界接触的指示量。则该有理素数的总费用为
$$
 \frac{\log p}{n}\sum_{\mathfrak p\mid p} f_\mathfrak p
                         (d_\mathfrak p+I_\mathfrak p).
$$
对 $p>3$，$k=4,6$ 均与 $p$ 互素。先局部加入 $\mu_k$ 为非分歧扩张，再开 $k$ 次根为次数整除 $k$ 的 Kummer 扩张，故分裂域及其子域 $L$ 均温分歧。特别 $k=6,p=5$ 也成立，单说 $n\le6$ 不足以推出这一点。由温分歧有 $d_\mathfrak p=e_\mathfrak p-1$，故该项至多
$$
        \frac{\log p}{n}\sum_{\mathfrak p\mid p}f_\mathfrak p e_\mathfrak p=\log p.
$$
若 $p\nmid c(s)$，判别式 $X^k-c(s)$ 在 $p$ 为单位，域不分歧，所有因子避开边界，费用为零。若 $p\mid c(s)$，$t$ 在所有上方位均约为零，$C$ 的标记已保证每一位命中。用这些覆盖在 $\mathbb Z[1/6]$ 的标准良模型可得等号。也可只用不等式，任意固定模型差异和有限坏位均并入 $O(1)$。$2,3$ 处的判别式也一致有界，因为固定局部域的有界次数扩张只有有限个；或用局部不同理想界 $d_\mathfrak p\le e_\mathfrak p-1+e_\mathfrak p v_p(e_\mathfrak p)$。因此
$$
                    d(L)+N^{(1)}\le\log\operatorname{rad}|c(s)|+O(1)
                       \le r h(s)+O(1).
$$
特别 $z^3$ 只花一次 $\log\operatorname{rad}|z|$，没有 $m$ 倍。$K_X+D$ 为各因子正次数丛的外张量积，故可取误差丛为其自身。左侧为 $(1-\epsilon)((r-1)h(s)+\sum h_{D_E}(P_i))+O(1)$。余量在 $\epsilon\to0$ 时为一份 $h(s)$。

### 一组可行的维数

下面给一个独立交叉核算，额外使用整数 abc，可由 Vojta 在三标记线上推出。各 $o(1)$ 均按固定误差足够小解释，先删去 $q=0,1,\infty$ 有限退化点，见 [移动中心核对](moving.md)。

- 固定 $x$，$u=-z,\ v=z+y^2$，$d=\gcd(|u|,|v|)$，$u=du', v=dv'$，$H=h(u/v)$。$y^2=d(u'+v')$ 使得 $d$ 的无平方因子部分 $\operatorname{sf}(d)\mid u'+v'$。因此 $\operatorname{rad}(d)\le\sqrt{d\,\operatorname{sf}(d)}$，
$$
 \log\operatorname{rad}|x^3-2|\le
 \tfrac14\log|x^3-2|+\tfrac34\log|u'v'|+\tfrac12H+O(1)
 \le\tfrac34 h(x)+2H+O(1).
$$
  由整数 abc 左侧至少 $(2-o(1))h(x)$，故 $h_{D_E}\ge(5/16-o(1))h(x)$。
- 固定 $y$，$A^3/c(s)=4x^3/(y^4+8)$。对 $p\parallel y^4+8,\ p>2$，由 $w^2+4x^3=y^4+8$ 知 $p\nmid x$。故此比值的对数高度至少 $2\log\operatorname{rad}|y^4+8|-\log|y^4+8|-O(1)\ge(2-o(1))h(y)$，从而 $h_{D_E}\ge(1/3-o(1))h(y)$。
- 固定 $z$，$A^3/c(s)=-x^3/(2-z^2)$。加一得到 $zy^2/(2-z^2)$，约分后非零分子含 $|z|/\gcd(|z|,2)$，故 $h_{D_E}\ge h(z)/6-O(1)$。

因此选 $m=4,4,7$ 均有严格余量。对充分大的 $h(s)$，全部这样的 $m$ 元组落在 Vojta 的某个固定真闭集内。若该闭集在某基点上包含整张 $E^m$，这类基点只有有限个，因为其补开集到 $C$ 的投影为非空开。其他纤维在固定仿射图用有限组方程限制，至少一条不恒零。对每个 $E$ 变量的极点次数一致有界，逐个变量用根数检验即可得同一纤维整点数一致上界。每行到椭圆因子的映射在固定 $s,t$ 后可恢复整点（$z\ne0$）。有限个底值用固定曲线 Siegel 或因子分解。该推导展示归一化的一致性，不主张维数最优。


## 二　Persistent X.139 续稿 §9 的短证

**独立复核通过，限定为以下推论。** 在 X.130、X.131、X.138、X.139 所列前提和前置结果下，[Local_Disc_Remainder.md](../proofs/Local_Disc_Extract.md) L5–35、L39–49 中 (c) 的后两式、L241–295 构成对单端次数 $n=21$ 的有效排除。未使用也未审定该稿 §§3–8。$1/96$ 只适用于 X.130 的一次二倍回整点对上界，保留该稿的外部条件。

### 1. 从前置计数到一个亏缺盘

沿用 [X.130](../../phase_10_continuation/proofs/Double_Curves.md) L15–37 的单端记号。参数曲线有一个有理端点，故可将其置于无穷，原 $L,X,J$ 均在 $\mathbb Q[t]$，尤其在 $\mathbb Q_3[t]$。特征零中有
$$
 eJ^2=4X^3+8+cL^4,\qquad J\mid X^2,\quad J\mid L',\quad
 F=3LX'-4XL',\quad G=L'/J
$$
且 $e,c$ 为三进单位。$n=\deg L=21$ 时，$5n/6+1/2\le w=\deg J\le n-1$ 和 $4\mid w$ 给 $w=20$。$\deg F=2w-5n/3-1=4,\ \deg G=0$，二者非零。

由 [X.139](../../phase_10_continuation/proofs/Local_Disc_Budget.md) L58–72，$\{|L|\le1\}$ 的根盘相同或不交，覆盖 $J$ 的全部根。即便不使用一般的 $w-8$ 恒等式，$3\deg F=12<20=w$ 也迫使有一个盘满足 $3f<W$。这里 $N,W,f,b$ 依次为盘内 $L,J,F,G$ 的零点重数和。选定该盘，仿射换元至单位闭盘，以下导数对此参数。$b=0,\ N\le21,\ W\le20,\ f\le4,\ 3W\le8N$。记
$$
 p=|3|=1/3,\quad R=\|J\|,\quad\mu=\|X'/X\|,\quad\tau=\|J'/J\|,\quad\nu=\|L'\|.
$$
依 X.139 L13–27、L65–69 及 [X.138](../../phase_10_continuation/proofs/Local_Log_Derivatives.md) L34–43，
$$
 R\le\sqrt p<1,\quad\|X\|=\|L\|=1,\quad
 0<\mu\le\tau,\quad\nu\le p\mu,\quad R^2\tau\le p\mu .
$$
约化 $H$ 非零。此处用不到 $R>3^{-3/4}$。

### 2. 归一化与次数

取 $|\eta|=R,\ |\lambda|=\mu$。在代数闭剩余域中置
$$
 \ell=\bar L,\ x=\bar X,\ j=\overline{J/\eta},\
 A=\overline{X'/\lambda},\
 B=\overline{L'/(3\lambda)},\
 C=\overline{e\eta J'/(6\lambda)},\
 H=\overline{F/(3\lambda)}.
$$
最后的 $C$ 在约化前范数为 $R^2\tau/(p\mu)\le1$。由 $4x^3+8+c\ell^4=0$ 在特征三求导得 $\ell'=0$，故 $\ell=P^3,\ x=aP^4+\gamma$，$a^3=-\bar c,\gamma^3=-8$。于是 $(x,\ell)=1$，$\deg x=4N/3$。原方程在特征零求导再除以 $12\lambda$ 给
$$
 jC=x^2 A+\bar c\,\ell^3 B,\qquad
 H=\ell A-xB,\qquad \ell jC=x^2 H-8B.
$$
$A\ne0,\ H\ne0,\deg H=f<W/3\le8N/9<N$。若 $B=0$，则 $H=\ell A$ 矛盾。故 $\nu=p\mu,\ B=jG_0$，其中 $G_0=\overline{\eta G/(3\lambda)}$ 非零，次数 $b$。由 $H+\gamma B=\ell(A-aPB)$，若 $W+b<N$ 则 $H=-\gamma B$，与 $f<W$ 冲突。故 $W+b\ge N$。若 $\mu=1$，选 $\lambda=1$，则 $A=x'$ 次数小于 $4N/3$，反而 $xB$ 次数至少 $4N/3+N$，无从消去其最高项。故 $\mu<1$；此时 $x'=0$，从 $x'=aP^3P'$ 得 $P'=0$，$9\mid N$，$x$ 为立方。

因为 $J\mid X^2$，归一化相除后 $U=x^2/j$ 是多项式，满足
$$
      UH=8G_0+\ell C,\qquad \deg U=8N/3-W.
$$
若 $C=0$ 则 $b=8N/3-W+f$；若 $C\ne0$，$b<W/5<N$ 时 $\deg C=5N/3-W+f$。这是一般 §1 的次数计算。此处 $b=0$，所以 $N\in\{9,18\}$ 且 $N\le W\le20$。$C=0$ 将给 $W=8N/3+f\ge24$，不可能。因此 $C\ne0$，记 $c_*=\deg C$。这也表明 $R^2\tau=p\mu$。

### 3. 严格不等式分支

假设 $\tau>\mu$。在 $x$ 的任一剩余根处记 $i,k,h,d$ 分别为 $x,j,H,C$ 的消失阶，$0\le k\le2i$。取 $|\xi|=\tau$，则
$$
     \xi^{-1}(J'/J-a X'/X),\quad a=0,1,2
$$
范数均为 1，且约化为同一个非零常数倍的 $C/j$。理由是 $C\ne0$ 保证所归一化的 $J'$ 恰取最高范数，而严格不等式使 $X'/X$ 的贡献消失。若特征零零点的 $X,J$ 阶依次为 $r,s$，则第 $a$ 个有理式只在 $s\ne ar$ 时有一个单极。归一化最简分母并约化只会因相消降低极阶。故 $k-d$ 不超过该类中的极点数。

- $a=2$ 时，可有极点的点数至多 $\sum(2r-s)=2i-k$，故 $d\ge2k-2i$。
- 对三式等权平均。$r=1$ 时 $s\in\{0,1,2\}$，恰两式有极，平均 $2/3$；$r\ge2$ 时平均至多 $1\le2r/3$；$r=0$ 时 $s=0$ 无贡献。因此 $k-d\le2i/3$，即 $d\ge k-2i/3$。

若 $k<2i$，则 $U$ 消失，$\ell$ 为单位，由 $UH=8G_0+\ell C$ 与 $G_0$ 非零常数知 $d=0$，故 $k\le2i/3$。若 $k=2i$，则 $d\ge2i$，$U$ 为单位，故 $h=0$。设 $s_*=\sum_{k=2i}i$，则 $3\mid s_*$，且
$$
 M=\sum_{x=0}\min(i+h,k)=W-s_*,\qquad M\ge W/2,\qquad 2s_*\le c_* .
$$
若 $T_*=jG_0+xH/\gamma^2$ 恒零，每个根均要 $k=i+h$，与上述两类均矛盾。由 $H\equiv-\gamma jG_0,\ x\equiv\gamma\pmod{\ell}$，有 $\ell\mid T_*$。$(\ell,x)=1$，故
$$
 M\le\max(W,4N/3+f)-N.
$$
若右侧最大项取 $W$，则 $W\ge2N$, $s_*\ge N$，与 $2s_*\le5N/3-W+f$ 及 $f<W/3$ 冲突。余下
$$
 W-f-N/3\le s_*\le(5N/3-W+f)/2
 \quad\Longrightarrow\quad W-f\le7N/9.
$$
$N=9$ 时 $W-f>2W/3\ge6$，故差为 7，强制 $s_*=4$；$N=18$ 时 $W-f\ge18-4=14$，故差为 14，强制 $s_*=8$。两者均违反 $3\mid s_*$。

### 4. 等范数与共轭

只剩 $\tau=\mu<1$。由 $R^2\tau=p\mu$ 知 $R=3^{-1/2}$。$j'=0$，故 $j$ 为立方，$3\mid W$ 且每个 $k$ 也是 3 的倍数。原有理参数上 Galois 作用保持盘族及 $N,W,f$，因为原 $L,J$ 和参数换元前的 $F$ 均定义在 $\mathbb Q_3$，换元后 $F$ 只多一个非零常数因子。

若所选盘稳定，设其原半径为 $\rho$，取盘内代数点 $\alpha$。$J_o,L_o$ 为盘外根的首一乘积，均在 $\mathbb Q_3[t]$，令 $a_J,a_L$ 为原首项系数。由
$$
 |a_J J_o(\alpha)|\,\rho^W=R,\qquad
 |a_L L_o(\alpha)|\,\rho^N=1
$$
知 $W=N$ 时可取 $v=a_JJ_o(\alpha)/(a_LL_o(\alpha))$，$v_3(v)=1/2$；$N$ 奇时可取 $v=(a_JJ_o(\alpha))^N/(a_LL_o(\alpha))^W$，$v_3(v)=N/2$。任一共轭点 $\alpha'$ 仍在盘内，每个盘外线性因子的值之比都与 1 同余，故所有共轭 $v'$ 满足 $|v'/v-1|<1$。若 $D=[\mathbb Q_3(v):\mathbb Q_3]$，取 $r=3^{v_3(D)}$，则 $(1+T)^D=(1+T^r)^{D/r}$ 在模 3 下的 $T^r$ 系数非零。故第 $r$ 个初等对称函数除以 $v^r$ 为单位，赋值 $r v_3(v)$ 是半奇数，与该对称函数属于 $\mathbb Q_3$ 矛盾。

$N=18$ 时只能 $W=18$，任意两个不同共轭盘中的 $L$ 根总数已超 21，故盘稳定，与上面冲突。$N=9$ 时无论 $W$ 如何均不能稳定。至少两盘使 $2W\le20$, $2f\le4$，故 $W=9,\ f\le2$。此时 $T_*$ 两项次数不同，非零。前述整除和根数上界仍适用，故 $M\le N/3+f\le5$。而
$$
       M\ge\sum\min(i,k)\ge W/2=4.5.
$$
中间和为 3 的倍数，至少为 6，矛盾。此处没有在等范数分支套用严格主项的两个不等式。

### 5. 输出次数及计数范围

[X.131 L7–48](../../phase_10_continuation/proofs/Double_Expansion.md) 排除 $n<21$ 的两个候选。现在 $n=21$ 也被排除。由 $3\mid n,\ 4\mid w,\ 5n/6+1/2\le w\le n-1$，$n=24$ 时 $20.5\le w\le23$ 无解，$n=27$ 只余 $w=24$，给 $d=16n/3-2w=96$。$n\ge30$ 时 $d\ge10n/3+2\ge102$。按 X.130 L52–63，单端固定 $d$ 次有理多项式的有理参数分母有界，输出绝对值 $\le B$ 给 $O(1+B^{1/d})$ 个；双端实二次共轭情形仅 $O(\log(2B))$。固定有限条曲线的和故为
$$
                       \#\mathcal E_2(B)\ll B^{1/96}.
$$
全局归入有限曲线仍依赖 X.130 的整数 abc、四项 HA、Siegel 及其前置归约。没有据此计算曲线清单或隐常数，也未断言全体 $S(\mathbb Z)$ 有限。
