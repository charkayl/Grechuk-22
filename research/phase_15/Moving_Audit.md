# 移动因子反查与行列式同余计数

## 一、原转换和短向量的反查

以下使用 [移动因子](Moving_Number_Field.md) 的 $n=-x,\ u=z,\ v=z+y^2,\ uv=n^3+2$ 和 $s=v-u$。赋予 $s$ 平方要求以前，正负因子均可。原稿 §§1–2 的结论成立。本文只继承 [原稿 §2](Moving_Number_Field.md) 使用的代数无理数有理逼近定理，后述整数同余计数无需额外解析分布输入。

固定 $v\ne0$，$(b,c)\mapsto b+nc\bmod v$ 满射，故核的指数是 $|v|$。在核上
$$
 2c^3-b^3\equiv(n^3+2)c^3,\qquad nb^2+2c^2\equiv(n^3+2)c^2\bmod v.
$$
因此 $a,b,c,t,k$ 均为整数，$(b,c)\ne(0,0)$ 保证 $k\ne0$。用 $tv=b+nc$ 代入得 $ac=tb^2+k,\ 2tc^2-ab=kn$。对 $\theta^3=2$，
$$
 (a+tb\theta+tc\theta^2)(c\theta-b)
 =(2tc^2-ab)+(ac-tb^2)\theta=k(n+\theta).
$$
第二因子范数是 $kv$，故第一因子范数 $M=k^2u$。在 $k^2s=k(2c^3-b^3)-M$ 中用 $ac=tb^2+k$ 消去交叉项里的 $ac$，即得原稿 (2)。反向只须三项整除和 (2) 右侧为整数平方。令 $kn=2tc^2-ab,\ kv=2c^3-b^3,\ k^2u=M$，上述乘法与范数给 $uv=n^3+2$，并且 $k(b+nc)=t(2c^3-b^3)$。原稿的 $a$ 也能回收，因为
$k(nb^2+2c^2)=a(2c^3-b^3)$，包括 $c=0$。平方根被 $k$ 整除是逐素数赋值的直接推论。该证明不要求互素性、范数符号或类数。若引用历史主理想模型，$\theta\equiv-n\bmod(v,n+\theta)$ 正好说明 $c\theta-b$ 落在该理想内，范数一单位没有改变任何原始参数。

在 $X<n\le2X,\ U<u\le2U,\ U=X^{1+\lambda},\ 0\le\lambda\le 2/321$ 的样本中，记 $Y=X^{1-\lambda/2},\ R=X/Y$。有 $v\asymp Y^2$。抽屉给 $|b|,|c|\le4Y$，$t\ll R,\ |k|\ll Y$。若 $t=0$，则 $b=-nc,\ k=u c^3$，故 $|k|>X$，每样本至多八个这样的短表示。若 $t<0$，同时反号 $b,c,t,k$ 不改变 $a,n,u,v$，计数至多多一个常数。非零 $t$ 下 $c=0$ 会要求 $v\mid b\ne0$，违背短性。

对 $T\le t<2T,\ J\le|k|<2J$，$1\le T\ll R$，有
$$
 c\asymp C=YT/R,\qquad |b-\theta c|\ll L=JY^2/C^2,\qquad
 G=\begin{pmatrix}a&tb\\tb&tc\end{pmatrix},\quad
 \det G=tk.
$$
因 $v\gg Y^2\gg |b|$，从 $c=(tv-b)/n$ 得上述带正号估计。若 $L\ge C$，由 $|b|^3\ll C^2 L$ 得 $|b|^2/c\ll C^{1/3}L^{2/3}\ll L$，且 $J\ll L$。若 $L<C$，取相邻的 $\theta$ 连分数收敛分数，分母横跨 $\sqrt{C/L}$，由 [Roth 定理](https://pub.math.leidenuniv.nl/~evertsejh/Subspace.pdf#page=1) 如原稿取 $q_i\ll_\nu\sqrt{C/L}X^\nu,\ |\theta q_i-p_i|\ll\sqrt{L/C}$，任意固定 $\nu>0$。写
$$
 G((q,-p),(q',-p'))=\frac{t(bq-cp)(bq'-cp')+k q q'}c.
$$
两项分别是 $O_\nu(T L X^{2\nu})$ 和 $O_\nu((J/L)X^{2\nu})$。因 $L\gg J\ge1$，可合并。两种情况均有固定于 $T,J$ 的整幺模换基，使矩阵各项不超过
$$
                    E\ll_\nu T L X^{2\nu}=\frac{R^2J}T O_\nu(X^{2\nu}). \tag{1}
$$
原稿按非对角项及对角乘积分解计数，即得 $O_\epsilon(X^\epsilon R^2K^2)$。对角积为零时相应非对角项至多两个，确实无需再乘一次该范围长度。一致性不要求 $\lambda$ 有正下界，但 Roth 步骤不提供有效阈值。

## 二、同时保留线性与立方整除

**定理。** 在上述同一盒中，对任意 $K\ge1,\ \epsilon>0$，所有满足 $|b|,|c|\le4Y,\ 0<|k|\le K$ 的真乘积分解及短表示总数为
$$
                 O_\epsilon\big(X^\epsilon R^2 K^{4/3}\big).       \tag{2}
$$
同样以向量逐个计数，未要求 $s$ 为平方。对 $k=2t^3$ 的全部短表示另有 $O_\epsilon(X^\epsilon R^3)$ 界。以下给出证明。

### 1. 本原矩阵的模方向

只需计 $t>0$；$t=0$ 时用上一节及逐 $n$ 除子界 $O_\epsilon(X^{1+\epsilon})$，在 $K>X$ 时足够。固定 $t,k$，令
$$
 g=(b,c),\quad b=g b_1,\quad c=g c_1,\quad h=(a,tg),\quad
 a=h a_1,\quad t g=h t_1,\qquad m=k/(gh).
$$
由 $ac-tb^2=k$ 知 $g\mid k$ 且 $m$ 为非零整数，
$$
 a_1c_1-t_1 b_1^2=m,\qquad 2t_1c_1^2-a_1b_1=mn,\qquad
 (b_1,c_1)=(a_1,t_1)=1 .
$$
若 $p\mid c_1,m$，则第一式使 $p\mid t_1$，第二式使 $p\mid a_1$，矛盾。若 $p\mid t_1,m$，同样由第一式矛盾。故 $(t_1c_1,m)=1$。乘第二式以 $c_1$，再用第一式，得
$$
 \rho=b_1/c_1\bmod |m|,\qquad \rho^3\equiv2\bmod |m|.
$$
在 2、3 处模 4、9 无根，其他素数处根均简单，因此候选 $\rho$ 至多 $3^{\omega(|m|)}=X^{o(1)}$。模 1 取唯一的类。$g,h$ 分别是 $|k|,tg$ 的因子，也只有 $X^{o(1)}$ 个选择。

令 $D=tk/h^2=t_1m,\ N=|D|$。本原矩阵 $G/h$ 在模 $|m|$ 时为单位 $t_1c_1$ 乘 $(\rho,1)^{\mathsf T}(\rho,1)$，在模 $t_1$ 时为单位 $a_1$ 乘 $(1,0)^{\mathsf T}(1,0)$。这两个模数互素。经 (1) 的固定换基后记矩阵为
$$
 G'=\begin{pmatrix}x&w\\w&y\end{pmatrix},\quad xy-w^2=D,\quad
 \max(|x|,|w|,|y|)\le E/h.
$$
这里小写 $x,y$ 仅为矩阵元素。CRT 与换基给出一个因 $t,k,g,h,\rho$ 而定的向量 $z=(z_1,z_2)^{\mathsf T}\bmod N$，满足
$$
 (z_1,z_2,N)=1,\qquad G'\equiv\gamma zz^{\mathsf T}\bmod N       \tag{3}
$$
其中 $\gamma$ 为某个可变的单位。计数时不对 $\gamma$ 求和，因为下文只用与它无关的整除。每个矩阵至多决定一组原参数，因 $t,k,h$ 已定，且换基可逆。

### 2. 一个通用的二维格估计

对 (3) 的全部矩阵，固定 $D,z$，置 $Z=E/h$。有
$$
        \#G'\ll_\epsilon X^\epsilon(1+Z/\sqrt N).                \tag{4}
$$
若 $N=1$，直接用原先的非对角计数。其余取指标 $N$ 的格 $\{v\in\mathbb Z^2:z^{\mathsf T}v\equiv0\bmod N\}$ 中非零短向量 $v=(r,s)$，$\|v\|\ll\sqrt N$，可由抽屉得到。若 $D=-j^2,\ j>1$，还要求 $v\notin j\mathbb Z^2$。为此先取欧氏最短向量，若两坐标都被 $j$ 整除，其长度在 $[j,O(j)]$ 之间。它在该格中本原，可补成一组格基。将另一基向量减去适量整数倍，平行分量长度至多首向量长度的一半，垂直分量长度为 $j^2/\|v\|\le j$。两基向量不可能都属于 $j\mathbb Z^2$，因 $(z_2,-z_1)$ 在格中却不在 $j\mathbb Z^2$。故能取到所需向量。

必要时交换坐标，设 $r\ne0$，在 $D=-j^2$ 时还使 $j\nmid r$。由 (3)
$$
 l=rw+sy\equiv0\bmod N,\qquad
 y(r^2x+2rsw+s^2y)=r^2D+l^2.
$$
右侧非零。若为零，则 $-D=j^2$ 且 $l=\pm rj$，与 $N\mid l,\ j\nmid r$ 冲突。$l$ 只有 $O(1+Z/\sqrt N)$ 个可能。每个 $l$ 的 $y$ 为非零整数的带号因子，确定后由 $l,D$ 依次恢复 $w,x$。所有量均按 $X$ 的固定幂有界，除子界给 (4)。

### 3. 当 $-D$ 不是平方时的三元线性条件

本段假定 $-D$ 不是整数平方。记 $d(n)=\prod_{p^e\parallel n}p^{\lfloor e/2\rfloor}$ 为最大平方因子的正平方根，限 $n\ge1$。有更精细的界
$$
          \#G'\ll_\epsilon X^\epsilon(1+Z\,d(N)/N^{2/3}).       \tag{5}
$$
取不全为零的三元组 $(A,B,C_1)$，要求
$$
 A z_1^2+Bz_1z_2+C_1z_2^2\equiv0\bmod N .
$$
从 $0$ 到 $\lceil N^{1/3}\rceil$ 的整数立方盒内作差即得各项 $O(N^{1/3})$。若 $\Delta=B^2-4AC_1=0$，该二次式在整数上写成 $l(rX_1+sX_2)^2$，其中 $(r,s)=1,\ l\ne0$，可由本原一次式平方与 Gauss 引理，或直接约分得到。于是
$$
 N\mid l(rz_1+sz_2)^2
 \quad\Longrightarrow\quad N\mid l\,d(N)(rz_1+sz_2)
$$
逐素数检验即可。若 $r\ne0$，改用 $l\,d(N)(rX_1+sX_2)X_2$，否则改乘 $X_1$。所得二次式仍满足模条件，判别式非零，各项 $O(d(N)N^{1/3})$。因此总能选到此界内且 $\Delta\ne0$ 的三元组。

由 (3) 可用的线性值 $f=Ax+Bw+C_1 y$ 都是 $N$ 的倍数，故只有 $O(1+Z d(N)/N^{2/3})$ 个。给定 $f$，若 $A=C_1=0$，则 $w$ 已定，$xy=D+w^2\ne0$ 可用除子界。否则可交换坐标使 $A\ne0$。消去 $x$ 得
$$
        (\Delta y+2Af)^2-\Delta(2Aw+B y)^2
                     =4A^2(f^2+\Delta D).                       \tag{6}
$$
左端括号的两个整数唯一决定 $y,w,x$。右端为零时 $\Delta$ 不可能是平方，否则 $-D$ 是平方；因而两个括号均为零，至多一个解。非零时由下述初等估计，每个 $f$ 只有 $X^{o(1)}$ 个解，得 (5)。

**用到的二次方程估计。** 对 $u^2-\Delta v^2=w_0\ne0,\ \Delta\ne0$，所有参数和未知数的绝对值均以 $X$ 固定幂为上界。去掉 $\Delta$ 的平方因子并吸收进 $v$，化为平方自由 $D_1$，允许负号。$D_1=1$ 可分解。其余先去掉 $u,v$ 的公因子（其平方整除 $w_0$），只需处理 $(u,v)=1,\ u^2-D_1v^2=n_0\ne0$。有 $(v,n_0)=1$，故 $u/v\bmod |n_0|$ 是 $D_1$ 的平方根。$D_1$ 平方自由使根数至多 $4\cdot2^{\omega(|n_0|)}$，包括 2 处和模 1 的约定。同根的两解 $u+v\sqrt{D_1},u'+v'\sqrt{D_1}$ 的比值属于 $\mathbb Z[\sqrt{D_1}]$，因为共轭相乘后的两个整数系数都被 $n_0$ 整除。比值范数为 1。$D_1<0$ 时选择有绝对常数界；$D_1>1$ 时每个实绝对值大于 1 的这种单位，绝对值至少 $2+\sqrt3$，由实部是整数可知。各解绝对值及倒数均按 $X$ 的固定幂有界，故同根者至多 $O(\log X)$ 个。结合各次除子界即为所需的 $X^{o(1)}$。

### 4. 合并

因 $N=|tk|/h^2,\ d(N)=d(|tk|)/h,\ Z=E/h$，(5) 在 $-tk$ 非平方时给出每个 $t,k$ 至多
$$
       \ll_\epsilon X^\epsilon\left(1+\frac{E\,d(|tk|)}{|tk|^{2/3}}\right)
$$
组原矩阵，已计入 $g,h,\rho$ 的除子损失。若 $-tk$ 是平方，用 (4) 给 $O_\epsilon(X^\epsilon(1+E/\sqrt{|tk|}))$，仍受上式控制，因为这时 $d(|tk|)=\sqrt{|tk|}$。对每个二进盒，
$$
 \sum_{t\asymp T,\ |k|\asymp J} d(|tk|)
 \ll\sum_{1\le n\le4TJ}\tau_{\rm div}(n)d(n)
 \ll_\epsilon (TJ)^{1+\epsilon}.
$$
最后一步因 $\sum_{n\le Z} d(n)\le\sum_{r\le\sqrt Z}r\lfloor Z/r^2\rfloor\ll Z\log(2Z)$。用 (1) 合并得
$$
 \ll_{\epsilon,\nu} X^{O(\epsilon)+2\nu}
 \left(TJ+ R^2 J^{4/3}T^{-2/3}\right)
 \ll_{\epsilon,\nu} X^{O(\epsilon)+2\nu} R^2 J^{4/3}.
$$
取任意小的 $\epsilon,\nu>0$ 后吸收所有对数与除子损失。因 $T\ll R,\ J\ll Y$，只需 $O(\log^2 X)$ 盒。得 (2)。在 $k=2t^3$ 的分支直接用 (4)，此时 $E/\sqrt{|tk|}\ll_\nu R^2 X^{2\nu}$，每个 $t$ 的 $k$ 已定，故至多 $O_\epsilon(X^\epsilon R^3)$。

**含义。** 若 $K=X^{3(1-\lambda)/4-\delta}\ge1$，(2) 为 $O_\delta(X^{1-\delta})$。固定 $0<\lambda<2/321$ 时，与历史 $\#\mathcal C\asymp X$ 合并得绝大多数因子样本的每个短表示都有更大的 $|k|$。这没有排除真命中集中于小范数分支。计数中的两项关键是 $n$ 的整除把模方向限制成三次根，以及在幺模变换后仍保留该方向。

## 三、退化参数的回代与迭代限制

对任意 $t\ne0,\ k=2t^3$，在正负号一般的原转换中设
$$
 B=b/t,\qquad C=c/t,\qquad A=a/t^2 .
$$
有
$$
 AC=B^2+2,\quad B=v-nC,\quad
 2C^3-B^3=2v,\qquad u C^3-3n^2 C^2+3nv C-v^2-2=0.
$$
最后一式由代入 $B=v-nC$ 并除以非零的 $v$ 得。取 $l=uC-n^2$，则
$$
 l^3+6nl+2n^3-4-2u^2=0.
$$
故 $l$ 为有理代数整数，必为偶整数。置 $l=2z_1$，得到
$$
         u^2=n^3+4z_1^3+6nz_1-2=N(n-\theta+z_1\theta^2),\qquad
         s=(4-4z_1^3-6nz_1)/u .
$$
反过来给定 $uv=n^3+2$ 和整数 $z_1$ 满足此范数平方，设 $C=(2z_1+n^2)/u,\ B=v-nC$。由相同代数恒等式倒推 $2C^3-B^3=2v$。这里 $C=0$ 会使 $v^2=-2$，不可能。置 $A=(B^2+2)/C$，取清除 $A,B,C$ 分母的正整数 $t$，再用 $a=t^2 A,\ b=t B,\ c=t C,\ k=2t^3$ 即得原始表示。这一步**未要求短性**。有 $s=y^2$ 时才得到真点。

因此换 $t$ 时必须防止重复。固定 $n,u,v$ 只有至多三个归一化的参数三元组；在 $n>0$ 时 $l^3+6nl$ 严格递增，至多一个。表面变换
$$
       (a,b,c,t,k)\longmapsto (j^2a,jb,jc,jt,j^3 k)
$$
对任意非零整数 $j$ 只给同一原点。一般幺模换基保持行列式，但若不同时满足 (3) 的三次根同余和原平方条件，不能作为生成规则。以上变换和计数均未给出无限高度轨道或有限性反证。第二节是内部新推导，待另行反查。
