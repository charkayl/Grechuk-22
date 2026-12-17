# 三元组分布在 2、3 处的补证与局部平方概率

继承 [三元组主文](../Full_Triple_Distribution.md) 的记号。这里把模数扩展至含 2、3 的情形，同时区分局部可解的概率与局部解的平均个数。

## 1. 可去掉互素条件

对任意 $m\le A^{.0003}$ 定义
$$
 \mathcal V^\circ(m)=\{(n,u,v)\bmod m:
      uv=n^3+2,\ \gcd(u,v,m,6)=1\}.
$$
主文式 (1) 把 $\mathcal V(m)$ 改成 $\mathcal V^\circ(m)$ 后，对这些模数全部成立，误差仍为 $O_\psi(X A^{-.001})$。[删除平方补篇](Triple_NoSquares.md) 式 (3) 的增强版同样成立，允许 $m\le A^{.00202}$，误差 $O_\psi(X A^{-.001004})$。只须补证主文 §6 的局部等重。事实上主文 §3 已把 2、3、$m$ 的所有素因子都放在 $Q$ 以外，§4–5 的除法先除 $b_0$ 再逆 $Q$，允许 $m$ 与 $b_0$ 共享素因子。§7 的 Möbius 截断仍只用 $(k,m)=1$。

整数解一定落在这个开集。偶数 $n$ 给 $n^3+2\equiv 2\bmod4$，而 $n\equiv1\bmod3$ 给 $n^3+2\equiv3\bmod9$，故原始的 2、3 奇点均没有下一层提升。

固定 $p=2$ 或 3，$R=\mathbf Z/p^e$，$S=R[\theta]$，$\theta^3=2$。称 $\alpha=a+b\theta+c\theta^2$ 局部本原，若 $\alpha^\#$ 三个系数中有单位。对这种 $\alpha$，考虑
$$
 \mathcal L_\alpha=\{\lambda\in S:\alpha\lambda=n+\theta
                                  \text{ 对某个 } n\in R\}.
$$
线性方程为 $(b,a,2c)\lambda=1,\ (c,b,a)\lambda=0$，这里 $\lambda$ 带入坐标列向量。这两行的叉积正是 $\alpha^\#$ 的系数，存在单位二阶子式。因此解集恰为 $\lambda_0+t\alpha^\#,\ t\in R$，无重数。这样得到的 $n=n_0+tN\alpha$ 和 $v=N\lambda$ 就是主文 $\overline F_\alpha$ 的参数化。

模 p 有 $S/pS=\mathbf F_p[\epsilon]/(\epsilon^3)$，其中 2 处 $\epsilon=\theta$，3 处 $\epsilon=\theta+1$。任何 $n+\theta$ 均不属于 $(\epsilon^2)$，所以 $\alpha\lambda=n+\theta$ 强制至少一个因子为单位。反之若只给出 $n+\theta$ 和一个单位 $\lambda$，则 $\alpha=(n+\theta)/\lambda$ 必局部本原。确实模 p 乘 $\alpha$ 的秩至少为 2，其伴随矩阵即乘 $\alpha^\#$ 非零。

单位范数 $N:S^\times\to R^\times$ 满射。2 处标量的立方在 $R^\times$ 上双射。3 处 $N\theta=2$ 生成 $R^\times$，由 $v_3(4^{3^j}-1)=j+1$ 即得。故每个指定单位范数恰有
$$
 H_p=\# S^\times/\# R^\times=p^{2e}
$$
个原像。给定 $\mathcal V^\circ(p^e)$ 中任一三元组，若 $u$ 可逆，任取 $N\alpha=u$，则 $\lambda=(n+\theta)/\alpha$ 唯一且 $N\lambda=v$。否则 $v$ 可逆，任取 $N\lambda=v$，由上段 $\alpha$ 唯一且局部本原，$N\alpha=u$。这证明每个三元组都恰有 $H_p$ 重。由模 p 先计再逐层提升，
$$
             \#\mathcal V^\circ(p^e)=(p^2-1)p^{2(e-1)}
                     \qquad(p=2,3).
$$
[枚举脚本](verify_triple.py) 独立遍历 $\mathcal L_\alpha$，在 $2,4,8,16,32,3,9,27$ 及 $5,7,11,13,25,31,49$ 上核验过支集和全体重数。

## 2. 任意固定素数的平方概率

固定素数 $p$，在上面的光滑局部类上取相容的均匀概率。置 $D=v-u$，并记
$$
 M_p=\#\mathcal V^\circ(p),\quad
 B_p=\#\{\mathbf t\in\mathcal V^\circ(p):D=0\},\quad
 E_p=\#\{(\mathbf t,y):\mathbf t\in\mathcal V^\circ(p),\
                           y\bmod p,\ D=y^2\}.
$$
若 $D=0\bmod p$，则函数 D 在该点为光滑参数。代入 $v=u+D$ 后，对 $(n,u)$ 的梯度为 $(-3n^2,2u+D)$。在 $D=0$ 时，$p>3$ 不可能两项同时消失，$p=3$ 时 u 是单位，$p=2$ 时 n 是单位。故在任意该模 p 类的提升中，D 在 $p\mathbf Z_p$ 上均匀，特别是
$$
  \Pr(p^j\mid D)=(B_p/M_p)p^{1-j}\quad(j\ge1).
$$

奇素数时，非零模 p 平方的提升全部可解。条件于 $D\in p\mathbf Z_p$，其成为 $p$-进平方的概率为
$\frac12\sum_{j\ge1}(p-1)p^{-2j}=1/(2(p+1))$。故
$$
    \Pr(D\in\mathbf Z_p^2)=
          \frac{E_p-B_p}{2M_p}+\frac{B_p}{2(p+1)M_p}.
$$
这里 $\mathbf Z_p^2$ 指平方集合。对 $p=3$，$(M_p,B_p,E_p)=(8,2,8)$，得 $13/32$。对 $p>3,\ p\equiv2\bmod3$，模 p 立方是置换，$(M_p,B_p,E_p)=(p^2,p,p^2)$，得 $p/(2(p+1))$。无需假设模 $p^e$ 的立方仍为置换。

对 $p=2$，三种光滑类中两种 D 奇，此时 $2u+D$ 是单位，D 在奇数中均匀，平方率 $1/4$。最后一种 D 偶，平方率 $\frac14\sum_{j\ge1}2^{-2j}=1/12$。所以总平方率为 $7/36$。

另一方面 $R_{p^k}(D)=\#\{y\bmod p^k:y^2=D\}$ 的**均值**恰为 $E_p/M_p$，对每个 $k\ge1$ 都成立。因为 $u(u+y^2)=n^3+2$ 在所保留的模 p 点光滑，逐层有 $p^2$ 个提升。对奇 p 且 $y\ne0\bmod p$，若对 y 的导数 $2uy$ 为零，便有 $u=0$，从而对 u 的导数 $2u+y^2$ 非零。其余情形由上面的 $D=0$ 检查和 2 处奇数 D 的检查覆盖。2、3 处 $E_p/M_p=1$，故带平方根重数的局部密度分别为 $M_p/p^2=3/4,8/9$，与 [早先的密度复核](DensityAudit.md) 相符。


## 3. 四元组的局部强制与假样本

定义原方程的光滑局部模型
$$
 \mathcal S^\circ(m)=\{(n,u,v,y)\bmod m:
       (n,u,v)\in\mathcal V^\circ(m),\ y^2=v-u\},
$$
其中 $x=-n,\ z=u$，故 $v=z+y^2$。对 $m\le A^{.0018}$ 和任意 $|H|\le1$ 定义在 $\mathcal S^\circ(m)$ 上，有
$$
\begin{aligned}
 &\sum_{\substack{n,u,v\in\mathbf Z,\ U<u\le V_0\\
                 uv=n^3+2,\ |v-u|\ \mathrm{非平方}}}
    \psi(n/X)\sum_{\substack{y\bmod m\\ y^2=v-u\bmod m}}
                   H(n,u,v,y)\\
 &\quad= c_K X\widehat\psi(0)\log(V_0/U)\,
         \frac{1}{\#\mathcal V^\circ(m)}
            \sum_{\mathcal S^\circ(m)}H
             + O_\psi(X A^{-.0001}).
\end{aligned}
$$
恢复真平方亦然。证明只须用上面的增强版和 [删除平方补篇](Triple_NoSquares.md) 式 (1)，因为内和绝对值至多 $O_\epsilon(m^{1/2+\epsilon})$。事实上在 $p^e$ 处，若 $p^e\mid D$，有 $p^{\lfloor e/2\rfloor}$ 个根。否则只有 $v_p(D)=2j<e$ 时才可能有根，个数至多 $4p^j$。由 CRT 和 $4^{\omega(m)}\ll_\epsilon m^\epsilon$ 即得。取 $\epsilon=.001$ 时 $.001004-.0018(.5+.001)>.0001$。

该主项在 $H=1$ 时，不会因每个素数的损失而降到误差以内。由 §2，
$$
  \frac{\#\mathcal S^\circ(m)}{\#\mathcal V^\circ(m)}
         =\prod_{p\mid m} E_p/M_p\ \gg_\epsilon\ m^{-\epsilon}.
$$
给出不需曲线估计的证明。各 $E_p>0$ 可取 $(n,u,v,y)=(-1,1,1,0)$。在 $p>3$ 时，用二次特征 $\chi$ 并记
$T(s)=\sum_{u\ne0}\chi(u)\chi(s-u^2)$。
$u=0$ 处对 v 求和的特征和为零，故 $E_p-M_p=\sum_n T(n^3+2)$。由
$$
 \sum_{s\bmod p}\chi(s-a)\chi(s-b)=p\mathbf1_{a=b}-1
$$
得 $\sum_s |T(s)|^2\le2p(p-1)$。这个恒等式在 $a\ne b$ 时由变量 $(s-a)/(s-b)$ 遍历除 1 以外的全部类得到。每个 s 至多来自三个 n，Cauchy 不等式即给 $E_p-M_p=O(p^{3/2})$。因 $M_p\asymp p^2$，每个足够大的素数都有 $E_p/M_p\ge p^{-\epsilon}$，有限小素数并入常数。

更具体地，若 $V_0/U\ge1+c$、$\psi\ge0$ 且 $\int\psi>0$，对 **每个** $m\le A^{.0005}$ 及 **每个** $\mathcal S^\circ(m)$ 上的点，左边限定为该点后给出
$$
   \frac{c_K X\,\widehat\psi(0)\log(V_0/U)}
        {\#\mathcal V^\circ(m)}
     +O_\psi(X A^{-.001004})
       \gg_{\epsilon,c,\psi} X m^{-2-\epsilon}.
$$
因为这时给定了 y 类，测试函数上界为 1，不损失平方根因子。又
$\#\mathcal V^\circ(m)\ll_\epsilon m^{2+\epsilon}$，比较主误差时例如取 $\epsilon=.002$。这些点的 $(n,u,v)$ 是真实整数因子对，同时连 $|v-u|$ 都不是整数平方。换言之，仅依赖这样小模数的**任意**局部条件，包括给定平方根本身，都无法单独强制出整数平方。

## 4. 强制两个坏素数上的无限层可解

取 $m\le A^{.0003},\ (m,6)=1$。对原主文的有界测试函数 F，把求和进一步限制为 $|v-u|$ 非整数平方，且 $D=v-u$ 在 $\mathbf Z_2,\mathbf Z_3$ 上均为平方。则主项为
$$
 \frac{7}{36}\frac{13}{32}\,
 c_K X\,\widehat\psi(0)\log(V_0/U)
     \frac{\sum_{\mathcal V(m)} F}{\#\mathcal V(m)},
 \qquad\text{误差为 }O_\psi(X A^{-.00085}).
$$
这是两个完全的局部平方条件。取 $2^{k_2},3^{k_3}$ 分别为不超过 $A^{.00085}$ 的最大相应素数幂，则 $m 2^{k_2}3^{k_3}\le A^{.002}$。每处先用 $D\bmod p^{k_p}$ 为平方这一测试，与真正可解的差集包含在 $p^{k_p-2}\mid D$ 内，由 §2 及增强分布用光滑大权计其贡献 $O_\psi(X A^{-.00085})$。主项由 CRT 分离，删除真平方代价更小。同理任何有限固定素数集的无限层可解约束都能加入，误差指数可依赖该集合。
