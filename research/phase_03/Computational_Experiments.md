> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# 计算证书与可复现步骤

第一组七个 Python 脚本只用标准库。后续的全高度及数域复算使用 FLINT、PARI，具体环境列在本页末尾。以本目录作为当前目录。有限域全枚举的可选独立重建使用 Windows 自带的 .NET Framework C# 编译器，临时可执行文件由脚本置于系统临时目录。本次实际完成了重建以及下列精确检查。

~~~powershell
python -B verify_pole_maps.py --rebuild
python -B sextic_reductions.py
python -B laurent_lifts.py
python -B quotient_residues.py
python -B parameter_slices.py
python -B distinguished_seeds.py
python -B orbital_examples.py
~~~

## 以极点为起点的独立穷举

设 $p=13$，去掉源分式线性变换后，两极点的二元二次式可取 $H=t^2-d$，$d=1$（分裂）或 $2$（非分裂）。$\mathrm{PGL}_2(\mathbb F_p)$ 在每类无序对上传递。分别由 $t\mapsto (a t+d)/(t+a)$、其负号和 $\pm t$ 给出固定无序对的全部变换，枚举 $a^2\ne d$；它们分别为 $2(p-1)$ 和 $2(p+1)$ 个，或直接由固定两点的线性方程推出。四个齐次式规范为 $(X,Y,Z,W)$，次数六，$W=H^3$。缩放公共常数使这里 $W$ 的首项为 1。三坐标各端不消失，故 $Z$ 与 $H$ 互素。$Z$ 在 $\mathbb P^1(\mathbb F_p)$ 无零点：在 $W\ne0$，$Z=0$ 迫使 $(X/W)^3=2$；在极点则 $Z$ 为单位。特别是 $Z$ 在仿射参数中恰为六次。

令 $K=\mathbb F_p[\theta]$，$\theta^3=2$。在 $Z=0$ 上有 $X^3=2W^3$。三个式 $X-\theta^{p^i}W$ 在 $Z$ 的根上两两互素。将 $Z$ 的根按这三个值分组、包括重数，Frobenius 传递置换三组，每组恰两根。因此
$$Z=\rho C,\quad C=N_{K/\mathbb F_p}(t^2+B t+E),\quad \rho\in\mathbb F_p^\times,\quad X\equiv\theta W\pmod{t^2+Bt+E}.$$
遍历 $B,E\in K$，略去有有理根的项，并对极点稳定子去重。规范首一二次因子及其两个共轭必须两两互素。等价地，六个待定的 $\mathbb F_p$ 系数到 $K[t]/(t^2+Bt+E)$ 的余式是可逆的线性变换；共轭互素时这是中国剩余定理，反之域上的公共最小倍式次数小于六。分别解出首一 $C$ 和次数小于六的 $X_0$。全部可能的 $X$ 正是 $X_0+uC$。在 $H=0$ 处必须有 $X/Z=-1/k$。故 $X_0/C\bmod H$ 必是标量 $\gamma$，并且 $u=-\rho/k-\gamma$。模 $H$ 的除法合法，因为上述互素成立；在非分裂的情形若 $H$ 与 $C$ 有公共根，该根次数二，不能允许 $X/W=\theta$ 于 $Z=0$。实现的候选首一范数 $C$ 的不可约因子次数皆为三的倍数（共轭二次因子互素），也直接保证互素。

遍历全部 $\rho,k\ne0$，其中 $k$ 与 $d$ 的平方类相同。这来自两个极点的两个不同边界像 $[\pm\sqrt{k}:1:\mp k^{3/2}]$。对每组参数检验
$$Y^2=(2W^3-X^3)/Z-ZW.$$
右边是次数至多十二的多项式（CRT 保证相除）。先在各有理参数和无穷远筛平方，然后用十三个节点重建全部系数，按最高项向下开多项式平方并回乘。平方根的两个符号只计一个。最后用卷积重新检查齐次原方程的全部十九个系数。[完整枚举](PoleSieve.cs) · [原始 30 组形式](finite_pole_maps.txt)

| $d$ | 首一步骤后稳定子轨道 | CRT 可逆 | $X_0/C\bmod H$ 为标量 | 平方及恒等式均成立 |
|---:|---:|---:|---:|---:|
| 1 | 201117 | 201019 | 17491 | 12 |
| 2 | 172543 | 172458 | 15282 | 18 |

第一阶段程序先固定范数因子，再枚举极点，得到 54 个包含其他边界类型的代表。我们从头固定极点，并没有把 54 项作为搜索输入。两种方法的输出坐标不同。将每组二次式尾项 $a,b,c,d_0$ 作为四个未知数，解 $\mathbb F_{13}$ 上系数线性系统，得到相同的 **30 个内在五元组** $(k,a,b,c,d_0)$，每个恰一次，全部 $b=0$。[旧表逐项核对](sextic_reductions.py) · [两套输出比较](verify_pole_maps.py)

## 提升及三重点的证书

在 $\mathbb F_{169}=\mathbb F_{13}[\alpha]/(\alpha^2-2)$ 将 $H$ 的根置到 $s=0,\infty$。用顺序 $s^{-3},\ldots,s^3$ 的 21 个 Laurent 系数，求保持 $x,z$ 并使 $y$ 变号的 $\lambda/s$。每组 $\lambda$ 唯一。导数三列组为 $3x^2,2yz,y^2+2z$，分别乘以相应反变空间的一组基，再提取 $s^1,\ldots,s^9$ 的系数。代码同时测试负系数是相应反变值、零次项消失。30 组 $9\times10$ 矩阵秩都为 9；这是特征零 Hensel 唯一性所需的完整有限输入。对两种不同的坐标清单分别执行。[有限域矩阵](laurent_lifts.py) · [提升论证](Nonsymmetric_Sextics.md)

射影纤维的最大长度用齐次 gcd 计算，仿射多项式 gcd 次数加四坐标差共同的无穷远零阶。30 组在所有 $\mathbb F_{13}$ 目标点上最大均为 2。另检查全部有理源值的仿射像，得到 118 个可用剩余类和 12 个不可能的光滑种子类。商三次的七组必要条件通过枚举两个奇点坐标并核对三个方程取得。[纤维长度](verify_pole_maps.py) · [种子与参数剩余类](quotient_residues.py)

## 数学证据的等级

| 对象 | 证据 |
|---|---|
| 17 个标记 $x_0$，25 个固定 $C$，特殊纤维的残余式 | 精确整数/有理运算和在完整有限域上的无根证书，对相应切片的另一参数无高度限制。 |
| 30 组有限形式、gcd、矩阵秩及跨特征证明 | 计算辅助证明（C），穷尽性及特化引理另有书面推导。 |
| 弦的具体曲线、六个不同极点 | 精确多项式恒等式（B）及模 5 平方自由证书（C），一般论证见构造文件。 |
| 固定移步的 22 个起点、50 种非零步长与最多八次迭代 | 有限实验（A），不归纳到未检查的轨道。 |
| 参数公式、保整迭代、因子函数域障碍、特化排除 | 书面数学证明（D）。6 个代数恒等式及 1 条有理数无解命题已通过 Lean 内核（E）。 |

专审的只读命令为在其目录运行 **python -B check_certificate.py**，本轮已核对两个 Bézout 等式、385 项原多项式与副本一致性。该命令核对它明确读取的整数证书。第一阶段的十二步高次 CAS 与旧 Lean 全项目编译依照已经存档的证据；本次新 Lean 源实际单独编译。[旧证书](../pell_audit/check_certificate.py) · 本轮内核输出〔原档〕

## 固定种子的完整计算

另可在本目录复核以下三项。

~~~powershell
python -B anchor_specialization.py
python -B anchor_system.py
python -B anchor_lifts.py
~~~

第一项用精确 Sylvester 行列式在 11 个有理节点复算特殊六次式的判别式。其系数对 $W$ 至多一次，六次判别式的系数总次数为 10，因此这些节点足以验证完整恒等式。另按二次扩域的基消去特化截面的两个有理坐标。第二项独立核对专审保存的 $E$ 及简化的过点方程。对固定种子，还可运行 **python -B anchor_system.py 8 7 -15** 输出可直接交给 Singular 的零维理想。它读取项目的 $M$ 和 $E$，$K$ 在输出中记为小写 k，原斜率等于 $K/h$。取 $b_0=-8(H-2)C,\ V=Kx_*+z_*h$，过点方程为
$$b_0^2(V^3-2K^3)+(H-2)z_*^2K+b_0Kz_*((H+4)K-3h^2V)=0.$$
另列 $M=E=E_K=0$，这里 $E_K=2K E_W$，用辅助变量反演 $hCK(H-2)$。这个较小的必要系统也零维：在每个 $(h,C)$ 处 $\Phi$ 的一般项平方自由，只有有限临界 $W$；若有支配基曲线的分量，在 $(-1,-1/8)$ 处 $E=E_K=0$ 同样只可能给 $W=-2/3$，与固定有理点矛盾。求出该系统的有理解之后还要筛 III.4 的真实根型及种子。当前已核对生成器与多项式恒等式，未运行该例的完整有理数 Gröbner 基。

第三项将全部 70 个整种子归成 36 个非负 $y$ 的有向种子。对每个种子遍历全部允许的模 13 规范参数，正规分支逐位提升 60 位，全部奇异分支在下一位的相容性由增广矩阵消元判定。每个正规分支在模 $13^{60}$ 上回代八式，再以欧几里得与连分数两法独立检验有理重构。完整的 $h$ 余数与例外数量见保存的标准输出〔原档〕。

## 12 月 4 至 6 日的全高度证书与局部条件

第一套环境为本机 Python 3.13.5、python-flint 0.9.0 和 gmpy2 2.2.1。gmpy2 用于加速整数运算。第二套为 Python 3.12、cypari 2.5.7 和 PARI 2.15.4。路径取自本机现有目录。在其他机器上，使用有相应包的解释器即可。按本项目相对位置保留旧数据目录，运行时启用 Python 断言。

~~~powershell
python -B critical_value_cover.py --save
$pyFlint = 'python'
& $pyFlint -B verify_algebraic_sextic.py
& $pyFlint -B critical_projection.py
& $pyFlint -B critical_ramification.py
& $pyFlint -B dyadic_seeds.py
& $pyFlint -B verify_dyadic.py
& $pyFlint -B validate_anchor_data.py
~~~

- 第一项生成数域多项式、平方因子及两个实根隔离区间。第二项独立以有理多项式作模运算、Sturm 符号变化和十点插值，直接验证原式。[数域证书](algebraic_sextic.json)
- 第三项在 $W=1,\dots,209,\ H=3,\dots,315$ 的 65417 个整节点计算整个 $C$ 判别式等式。两变量次数界分别为 208 和 312，所以这是完整的恒等式验证。一次额外的多元直接消元耗时较长，已停止该重复计算。分歧脚本验证首尾项、Newton 边与三个二重剩余根的一阶导数，得到几何奇阶点数 6 与 16，覆盖亏格 32 与 109。[推导](High_Genus_Rational_Points.md)
- 两套二进计算各自核验单位部分。一个从存档 $E$ 约化，另一个从 $F,p$ 的范数关系重建 $\Phi$ 和判别式，代回原方程。均得到 256 个模 128 三元组及同样的整点同余。无界赋值部分由支撑直线的仿射不等式证明。原计算〔原档〕 · [原式复核](verify_dyadic.py)
- 最后一项独立分解 $x^3-2$ 得 76 个非负 $y$ 种子，核对三份数据与原始剩余方程，验证 142 个格的最短向量均越过绝对界。III.15 后只有 8 个非负 $y$ 种子，其中 3 个没有模 13 初值，其余 5 个共有 14 个可提升分支。对这 5 个种子重新计算消元多项式及其界，固定所给 $h$，从七式重建其余七元并回代八式，全部达到原精度。此复核路线无需处理奇异换图或调用第一阶段的 $y=0$ 结果式。[复算程序](validate_anchor_data.py)

如需从零重新生成整种子余数，可在上述 FLINT 环境执行下一组命令。各程序将重建本目录对应 JSON。最后执行核验器。所有步骤在本轮都已实际运行。

~~~powershell
& $pyFlint -B anchor_height.py 8 7 -15
& $pyFlint -B unbounded_anchors.py --all --save
& $pyFlint -B singular_unbounded.py
& $pyFlint -B additional_anchors.py
& $pyFlint -B validate_anchor_data.py
~~~

三份 JSON 分别包含 24、3、37 个非负 $y$ 的有向种子。正规分支中存有初值、二进制界的位数、终止精度指数以及十六进制 $h$ 余数。换图分支另存换图初值。每次给定种子的绝对界是从本原判别式除去已验证的非零因子后计算的，位数 11394 至 41857。提升精度指数取 8192、16384、32768，均验证 $13^e>2B_*^2$。数值高度限制只在较早的初步实验中使用。[全高度证明与统计](Genus_Zero_Sections.md)

## 3 进复算与旧表以外的首个种子

采用上面的 FLINT 环境。若不重建证书可直接跳过倒数第二行，最后一项会读取已保存的大整数。

~~~powershell
& $pyFlint -B triadic_seeds.py
& $pyFlint -B verify_triadic.py
& $pyFlint -B filtered_seeds.py 33880 --check-first
& $pyFlint -B unbounded_anchors.py --save -33880 1099 5661401
& $pyFlint -B local_seed.py
~~~

两套 3 进程序分别从旧档和专审副本读取系数。一个核对支撑直线和所有项的距离，另一个逐对求斜率，并用 $H=\pm1+9r$ 检查两单位图。代入 $B_3=C/(3H),J_3=3HK$ 后按 $v_3(H)\ge3$ 保留精确的模 243 系数。另用 9 个 $H\bmod243$ 的代表在原式上做带整除检查的代入复算。得到相同的 4 个旧种子，均不满足模 8 条件。[III.16](Genus_Zero_Sections.md)

定向种子脚本的首次命令为 **filtered_seeds.py 1000000 --first**，在 33880 即停。上列复现命令在实际终点另用素数试除检查。最后的核验器由整数多项式长除法生成四个方程，检查 2、3 进初值、行列式及七个开条件，重枚举模 13 初值，重算全高度界，并对两条 13 进记录做格验证及反向重建。三个局部真解的证明依赖 Hensel 收敛不等式。全高度排除另依赖绝对的结果式系数界。均为计算辅助证明。[III.17 的完整推导](Integral_Orbit_Candidates.md) · 局部与全局核验器〔原档〕
