# III.13 特殊值替代证明审稿

**裁决：通过。** 对任意代数闭特征零域 $k$，若 $HC(H-2)P_0(C,H)\ne0$，且存在 $a,b\in k$ 使 $(v^2+av+b)^2\mid\Phi$，则 $M(C,H)=U(W,H)=0$。这个结论涵盖开集内的奇点、同时碰撞及高重根，无需 $\operatorname{disc}_C M$。III.13 中“给出 $Z(\mathbb Q)$ 的点”还需要有理分支，见末节。有限域轻证书已在历史切片 $(p,H)=(17,13)$ 核验通过。

## 1. 关联簇及全体特殊值

在 $\mathbb A^5_k$ 的上述开集取 $g=v^2+av+b$，以 $\Phi$ 除以 $g^2$ 的四个余式作方程，记所得约化闭子簇为 $I$。首一除法保证这些方程是多项式，且恰见证二次平方因子。对局部化中四方程理想的每个极小素理想用 Krull 高度定理，其高度至多四，故 $I$ 的每个分量维数至少一。

- **差商选出 $M$。** $\operatorname{Res}_v(p,F)\ne0$ 保证 $\Phi$ 的根处 $q\ne0$，$\operatorname{Res}_v(F,J)\ne0$ 保证差商乘积的分母在 $J$ 的根处为单位。若 $g$ 有两个不同根，它们是两个有限临界点，且 $R=p/q$ 在二者的值均为 $W$，对应差商为零。若 $g=(v-\alpha)^2$，则 $\Phi$ 在 $\alpha$ 至少四重，$R'=R''=R'''=0$，$\alpha$ 在 $J$ 根表中出现至少两次，对角线差商 $R'''(\alpha)/6$ 为零。由 §4 正则延拓后的 $P^2=\mathrm{unit}\cdot M^2$ 得 $M=0$，包括 $T_0=0$ 处。单个三重根本身未给出二次平方因子。[旧差商恒等式与单位](../pell_audit/Algebra.md)
- **纤维有限。** 固定 $(C,H)$，由 $\operatorname{disc}_v\Phi=0$ 得 $E(C,W,H)=0$。其 $W$ 首项 $2^{36}C^{12}(H-2)^6\ne0$，故 $W$ 只有有限选择。对每个 $W$，$\Phi$ 的六次首项 $64H^5C^3\ne0$，其首一二次平方因子由各根的有限重数决定，故 $g$ 也只有有限选择。$M$ 几何整，故每个分量支配 $M=0$ 的开曲线。若像的闭包是点，该分量便落在有限纤维内，与维数下界矛盾。这里无需断言投影为有限态射。[首项](../pell_audit/Algebra.md) · [几何整性](../pell_audit/AuditReport.md)
- **泛点约束沿分量延拓。** 在 $I$ 上，$\Phi,\Phi_v$ 的 gcd 次数至少二，故固定次数 $6,5$ 的 Sylvester 矩阵余秩至少二。行列式及其一阶偏导都为零，故 $E=E_W=E_C=0$，其中偏导保持其他参数不变。用到的 $\operatorname{lc}_v\Phi$ 和从判别式到 $E$ 的因子都是开集上的单位。第 2–3 节给出 $k(M)$ 中 $\gcd_W(E,E_W)=W-\omega$ 和 $U(\omega,H)=0$。在每个分量的函数域，gcd 经扩域仍为一次，因而该分量上的 $W$ 等于 $\omega$。正则函数 $U(W,H)$ 在每个分量的泛点为零，故在整个 $I$ 的所有几何点为零。这里采用的是点集结论，也就是相应的根理想结论。

## 2. 有限域轻证书如何提升

证书的准确条件是存在一对素数 $p$ 与 $r\in\mathbb F_p$，使 $\bar M(C,r)$ 次数为 $28$ 且在 $\mathbb F_p$ 不可约。再在 $L=\mathbb F_p[C]/(\bar M(C,r))$ 中检验 $\deg_W \bar E=8$、$\deg_W\overline{E_W}=7$、首一 gcd 为 $W-w$，以及 $[\mathbb F_p(w):\mathbb F_p]=28$。这最后一项须另验。即使 $L$ 有次数 $28$，其中的 $w$ 仍可能落在真子域。若选用一般有限扩域作为起始常数域，所需条件是 $w$ 在该起始域上的次数为 $28$。

取 $r$ 的整数代表，令 $\mathfrak m=(p,H-r)$、$A=\mathbb Z[H]_{\mathfrak m}$、$\ell=\operatorname{lc}_C M$，并令 $B=A[C]/(M/\ell)$。$\ell$ 在 $A$ 中是单位，$B$ 是秩 $28$ 的自由 $A$-模，$B/\mathfrak mB=L$，且 $B\otimes_A\mathbb Q(H)=\mathbb Q(M)$ 是域。最后一项使用历史 $M$ 不可约性。在本例中，模纤维自身证明 $\mathbb Q(H)$ 上不可约还可用 Gauss 引理，但 $\mathbb Q[C,H]$ 中须单独排除仅含 $H$ 的因子，几何不可约性也须另证。审计用 $(C,H)=(0,0)$ 的有理光滑点证明几何不可约性。[历史证明](../pell_audit/AuditReport.md)

- **gcd 次数。** $15\times15$ 的 Sylvester 矩阵模 $\mathfrak m$ 有非零 $14$ 阶子式，该子式在泛点也非零。另一方面历史恒等式 $\operatorname{disc}_W E=\mathrm{unit}\cdot T_0^3 M^2$ 在 $M=0$ 给出判别式零，故泛点 gcd 恰为一次。这里两项输入的固定次数都已检验。
- **根的正则性及次数。** 用固定次数的标准一次子结式 $s_1W+s_0\in B[W]$。因其与良好约化相容且剩余 gcd 一次，$\bar s_1\ne0$。乘 $s_1$ 在 $B$ 上的行列式模 $\mathfrak m$ 非零，所以 $s_1$ 在 $B$ 可逆。于是 $\omega=-s_0/s_1\in B$ 且约化为 $w$。在自由基 $1,C,\ldots,C^{27}$ 中写出 $1,\omega,\ldots,\omega^{27}$ 的坐标矩阵，其约化可逆，故特征零下也线性独立。由 $B$ 的秩得到 $[\mathbb Q(H,\omega):\mathbb Q(H)]=28$ 以及 $\mathbb Q(H,\omega)=\mathbb Q(M)$。只清分母并要求系数在 $\mathbb Z[H]$ 中本原会留下余维二特化漏洞，例如 $p$ 与 $H-r$ 在 $\mathfrak m$ 中同时为零。此处用可逆矩阵避免该问题。
- **常数扩张。** 历史几何整性保证对任意代数闭特征零 $k$，$M$ 在 $k(H)[C]$ 仍不可约且次数仍为 $28$。函数域相等式及一次 gcd 也延续到 $k(M)$，因为可在同一域扩张中使用特征零的有理表示及 Bézout 恒等式。一元模纤维的不可约性是在 $\mathbb F_p$ 上使用的。

### 单点复核

直接使用历史 [不可约证书 JSON](../pell_audit/irreducibility-certificate.json) 的 $(17,13)$ 和 [只读检查器](../pell_audit/check_certificate.py)。后者从 385 项展开重算模纤维并验证了 Frobenius 与 Bézout 恒等式，本次运行通过。[轻证书脚本](certificates/degree28/verify_incidence_witness.py) 从第四阶段 [输入快照](../phase_04/certificates/inputs/) 读取 `PellCriticalFactors.json` 和 `ee.txt`，重核模纤维系数，再对 $E,E_W$ 做一次欧几里得算法。Python 标准库即可复算，未搜索其他纤维。

~~~text
python -B certificates/degree28/verify_incidence_witness.py
p, H: 17 13
M mod p: degree 28, leading coefficient 16, irreducible
Euclidean degrees (-1 denotes zero): [8, 7, 6, 5, 4, 3, 2, 1, -1]
w coefficients, ascending: [7, 5, 0, 11, 3, 7, 6, 13, 10, 2, 13, 3, 2, 16, 8, 2, 11, 2, 4, 15, 1, 3, 7, 5, 7, 1, 16, 5]
Frobenius fixed: {4: False, 14: False, 28: True}
~~~

$28$ 的每个真约数都整除 $4$ 或 $14$，故最后一行证明 $w$ 的次数等于 $28$。

## 3. 选出泛点因子 $U$

在 $M$ 的泛点，$T_0\ne0$，因其 $C$ 次数小于 $28$。$\operatorname{disc}_v J\ne0$ 与 $E=e\prod_{J(\alpha)=0}(W-R(\alpha))$ 给出八个互异的有限临界点。泛点 gcd 一次说明 $\omega$ 为唯一二重临界值，恰由两个临界点同值给出。在扩域中取它们的首一二次因子 $g$，即得 $g^2\mid\Phi$ 和第 1 节的 $E=E_C=0$。

把 $E$ 看成新 $C$ 变量的多项式，代入 $W=\omega$ 并保持 $H$ 不变。$\operatorname{lc}_C E$ 关于 $W$ 的次数至多 $8$，小于 $\omega$ 的次数 $28$，故该首项不消失。由泛点的原 $C$ 坐标给出有限重根，故历史 $\operatorname{disc}_C E$ 多项式在 $W=\omega$ 消失。其精确恒等式的因子依次是 $W,H,H-2,B_{3,6},U,B_{20,22}$，关于 $W$ 的次数为 $1,0,0,3,28,20$。结合 $\omega$ 的次数，只有 $U$ 能消失。无需假设其余因子已逐个不可约，完整因式恒等式及次数即可。若要写成整张仿射曲线的双有理陈述，沿用 $U$ 关于 $W$ 的本原性，排除纯 $H$ 因子。[独立消元恒等式](../pell_audit/Algebra.md) · [III.13 的历史输入](../phase_03/High_Genus_Rational_Points.md)

## 4. 有理分支及适用边界

分量论证只要求所有见证 $W$ 满足 $U(W,H)=0$，它允许 $M$ 的奇点处不同分支给出不同值，也允许有理像点缺少有理归一化分支。例如几何整曲线 $y^2=x^2(x-1)$ 的 $(0,0)$ 有理，而归一化参数 $t=y/x$ 在其上方满足 $t^2=-1$。因此，如要保留完整的 $Z(\mathbb Q)$ 结论，仍须沿用 III.13 的允许有理点光滑性检验，或者独立证明相关点有有理分支。

在已知 $M$ 点光滑时，可直接省下旧临界点分组和唯一性论证。$E$ 的首项是单位，$\omega$ 在基曲线的正规局部环上整，故在那里正则。于是每个支配基曲线的关联分量上的泛点等式 $W=\omega$ 在该点上方仍成立。有理 $h,K$ 满足 $h^3=H,K^2=W$ 且 $hK\ne0$ 时，两次开根在该点无分歧，确定 $Z$ 的有理点。$HC(H-2)P_0=0$ 上的值及紧化边界须仍以原有切片与分歧计算处理。
