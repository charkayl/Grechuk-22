# B34 独立复审记录　X.88–91

核读三份指定证明、C30–32 的相关计算材料、strict24.py 和 Martínez–Sombra 的原文。下文将主结论所需的直接核验与小次数搜索的穷尽性分开。

## 判定

| 命题 | 复核结论 |
|---|---|
| X.88 | 模九必要充分检验成立。C30 的候选生成、筛法和记录相符，两对命中均直接复核。未重新对全部 88,740 个互素对执行多项式除法。 |
| X.89 | 指定对称同余类中存在唯一三进解，且为特征零孤立单根。非对称三维族成立，但唯一性须固定三个自由量的完整三进值。 |
| X.90 | 原文推论 6.9 适用，独立重算一阶坐标的二进对数高度界为 $659567/2$。 |
| X.91 | 直接核验末态代回和格证书通过。$A'(1)\notin\mathbb Q$，所指几何像不能定义在 $\mathbb Q$，普通有理点有限。 |

后三项对指定孤立根的结论只需明确给出的一个命中及对称方程，**不依赖 C30 已找全其余候选**。也不需要假设非对称族的成员与此孤立根有相同下降性质。

## 一　X.88 的首次提升与退化检查

在原恒等式和次数、种子、互素条件下，模三有
$$
 (\bar y^2-\bar K)(\bar y^2+\bar K)=(\bar x+1)^3.
$$
公因子同时整除 $2\bar y^2,2\bar K$，故为单位。两因子在种子处均为 1，都不恒零。有限域的单位亦是立方，故两因子皆为立方。由和差和唯一分解得到 $\bar y=R^3,\bar K=S^3,\bar x=R^4-S^2-1$。次数及常数项正如原稿。若去掉互素或 $K$ 的最高项单位条件，不能照搬这一筛法。

取保次数的整数提升，令 $X=R^4-S^2-1$。改变提升，$X$ 只改动 3 的倍数，$4X^3,S^6,R^{12}$ 的变化都含 9。故 $P$ 与提升无关。同理 $x=X+3J$ 在首次模九残差中不产生修正。余下条件恰为
$$
 P+2S^3L-R^9H=0\quad\text{于 }\mathbb F_3[s].
$$
$\gcd(R,S)=1$ 且 $6m-1<\deg S^3=12m$，所以必须先取唯一低次余式 $H$，再求 $L$。通过检验时，可将 $H,L$ 的常数项提升为精确的 $0,-1$，取 $x=X$ 即得模九解。$R=1$ 的退化情形有 $P=-S^6\bmod3$，从而 $H=0,L=S^3/2$，因 $L(0)=0$ 而失败。

**搜索范围。** C30 的 solve.py 按三进数字无重复地产生全部 $R,S$，对模三互素者用扩展 Euclid 求逆。模九幂运算每步先取余，卷积长度与系数都远低于带符号 64 位上限。余式与商在 $\mathbb F_3$ 中运算，先判 $H$ 再判 $L$，常数条件没有丢失。独立地，互素对数量为
$$
 2\cdot3^{6m-2}\left(1-2\sum_{j=1}^{2m-1}3^{-2j}\right).
$$
这是按首一公因子作 Möbius 反演。常数不为零的首一多项式的 Möbius 和生成函数为 $(1-3T)/(1-T)$，每个正次系数为 $-2$，公因子次数 $j$ 使两项可选总数缩小 $3^{2j}$ 倍。代得 126 与 88,614。读取 pairs.jsonl.gz 得到相同的记录数，摘要与归档一致。因 $H$ 次数淘汰 84,308 对，因 $L$ 常数项淘汰 4,430 对，余两对。此处未将记录计数当作重跑全筛。

对 $t=1\pm s, R=t,S=t^8-1$ 分别按整数卷积计算 $P$，两例都满足给出的 $H=t^7-t^{11},L=-t^{24}+t^{12}-t^8-t^4+1$ 的恒等式，且与 summary.json 中的模三系数吻合。首个 $s^{11}$ 项在 $R^3+3H$ 模九非零，因此精确解的 $y$ 次数确为 11。

## 二　X.89 的孤立性与非对称族

取 $U=-2+w+2w^2-w^4,V=1+3w-3w^2,W=2-3w+3w^3-3w^4-2w^6$。独立展开 $(4U^3+W^2-w^3V^4-8)/9$ 的升幂系数为
$$
 (-4,4,9,-9,-18,8,13,15,-7,-42,40,-9,0).
$$
系数和为零。任意指定同余和精确种子的解都唯一写作原稿的 $a,c,b$ 形式，因为 $w-1$ 首一。代入并除 $9(w-1)$，所有二次以上修正还含 3。模三线性部为
$$
 U^2a+2(w^2-1)^3 c-w^3 b.
$$
用上述整数多项式代表，列按 $a,c,b$ 分组升幂、行按 0 到 11 排列，独立有理数消元得行列式 64，逐项约化与 C31 一致。因此模三仿射方程恰一根，每一阶 Hensel 提升唯一。特征零中从修正变量到有标记系数空间是仿射同构，除以 $9(w-1)$ 在相应残差空间上亦可逆。这里的孤立性正是 X.90 所需的有标记对称方程组内的孤立性，不要求其在无对称限制下孤立。

若根坐标生成域具有正超越次数，则可取非零有理导子，微分方程组后与可逆 Jacobian 矛盾。故系数同在嵌入 $\mathbb Q_3$ 的数域内。$A,C$ 由模三首项保次数，$B$ 的二次项由模九的 $-3$ 保持非零，故 $x,y,K,z$ 次数分别为 16、11、24、24。前三者次数最大公因数为一，参数到正规化的覆盖次数必须为一。最高项齐次化无基点，故像次数 24。以 $t=1$ 展开清固定分母所得轨道是该数域的代数整数点，非恒定 $x$ 保证无穷互异像。

**唯一性的限定。** 非对称部分两例的 $48\times51$ 矩阵以 $J,H_1,L_1$ 的正次项依次列入，独立消元均得前 48 列可逆，故可选 $L_1$ 中 $s^{22},s^{23},s^{24}$ 的系数为自由量。固定三者在 $\mathbb Z_3$ 中的完整值，剩余 48 个未知量有唯一提升，且依自由量局部解析变化。若只固定三个模三剩余类，唯一性不成立。例如把自由的 $[s^{24}]L_1$ 改动 3 而其余值暂时不动，除以 9 后的方程模九改变 $3\cdot2S^3s^{24}$，其最高项非零模九，故其余参数必须相应改变。对称孤立根不受这一措辞影响。

## 三　X.90 的绝对高度界

核对 [Martínez–Sombra 原文第 1 页的孤立零循环定义](https://www.maia.ub.edu/~sombra/publications/Arithmetic_BKK/arith_BKK.pdf#page=1)、[第 16 页命题 4.7](https://www.maia.ub.edu/~sombra/publications/Arithmetic_BKK/arith_BKK.pdf#page=16) 和[第 28 页推论 6.9](https://www.maia.ub.edu/~sombra/publications/Arithmetic_BKK/arith_BKK.pdf#page=28)。推论使用射影空间无穷超平面的典范度量，左侧是孤立环面零循环的高度。基变换到分裂域不改变总高度，分裂后按几何点及其重数线性求和。因此这里不再把全循环高度除以解数或除以某个共同分裂域次数。其他正维零集不影响使用该推论。

令 $q=w-1$。第 $j$ 个残差系数的每个单项式中，变量下标之和至多 $j$，因为 $(1+q)^3$ 只能占用非负的额外次数。每个下标为 $i$ 的不同变量分别代入 $r_i=s_i^i-\delta_i$，取指定解中零坐标的 $\delta_i=1$，其他的取 0。此映射由首一方程给出，有限。给定解的每个根方程右端都非零，故在特征零恰有 $4!2!6!=34560$ 个不同环面原像。若一条正维不可约分支穿过其中一点，其像因有限映射闭且同维，会穿过原孤立解，矛盾。所有方程代入后总次数至多 $j$，没有因代入变成零多项式，因为此有限映射满射，原 12 个方程均不恒零。

对整系数式的算术长度，有限位贡献非正，故可先以 $\log\|f_j\|_1$ 代替，再按 $\deg f_i\le i$ 放大次数积。典范高度在 $[1:\xi]$ 上非负，且任一未移位的一阶坐标的绝对对数高度都不超过它。若一阶坐标为零，直接取乘法高度 1 即可。因此每个非零一阶坐标 $r$ 满足
$$
 34560\log H(r)\le12!\sum_{j=1}^{12}\frac{\log L_j}{j}.
$$
按原稿正系数多项式作普通卷积，重得
$$
 (L_j)=(23,75,253,600,1060,1448,1472,1156,704,316,120,36).
$$
以整数位长计算 $\lceil\log_2 L_j\rceil$，再以分数精确相加，所得上界是 $659567/2$，所以 $H(r)\le2^{329784}$。若计入系数生成域的所有共轭，移位方案不变，不同共轭上方的原像互不相交，所比较的一阶高度相等。原稿进一步除以域次数的说明成立，但排除有理性无需此加强。

## 四　X.91 的末态与格

本次只读取末态和格基，并额外对比 C31 前缀，未执行高精度 Newton 迭代，也未重新做格约化。输入摘要如下。

| 相对 symmetric24_full 的输入 | SHA-256 |
|---|---|
| checkpoint.json.gz | `60485df1c8196ab441f792baef707ebf65c90028e92672b8ea68a5502d98e54f` |
| lattice.json | `f927c8645dee8fbb311945e9a1a71b5938c293de464a90a56f391c2ff67372ee` |

取 $M=3^{420000}$。用 12 个修正代表在整数中先恢复多项式，**不先把恢复后的三个多项式截断模 $M$**。三者在 1 处的值恰为 $0,1,-3$。各自与 C31 末态模 $3^{650}$ 一致。独立直接卷积确认分子在 $w^0,\ldots,w^{12}$ 的 13 项全被 $9M$ 整除。种子固定使其除 $w-1$ 余数严格为零，首一除法保持整除性，故修正方程的 12 项全为零模 $M$。由逐级唯一性，这给精确解的修正变量模 $M$。

由系数求导与 $1+3a(1)$ 两式独立求得相同的 $\alpha=A'(1)\bmod M$。从 lattice.json 只读取 A 的两个基向量。两行都满足 $a-\alpha b\equiv0\pmod M$，行列式绝对值为 $M$，而该同余格本身指数正是 $M$。两行因而为整格基。复核 $2|u\cdot v|\le\|u\|^2\le\|v\|^2$，从而每个非零组合的范数平方至少为 $(i^2-|ij|+j^2)\|u\|^2\ge\|u\|^2$。实测 $\|u\|^2$ 位长 665684，超过 $2^{659569}$ 的位长 659570。任一满足 X.90 的三进整有理数，其既约分母为三进单位，分子分母会组成非零格向量且平方长度不超过该阈值。故 $A'(1)\notin\mathbb Q$。

**复现说明。** strict24.py 的代数检查逻辑正确。当前默认 Python 未安装 flint，存档下脚本引用的相对备用目录也不存在。因此此次使用独立标准库代码直接核验证书，见附录，未把原脚本记为本机运行通过。

## 五　几何像的下降

在给定三进嵌入的代数闭包中，$K(t)$ 次数 24、首项为单位，其余系数整，因而负赋值的 $t$ 不会给种子。整 $t$ 必满足 $\bar t^3=1$，在特征三只有 $\bar t=1$。由 $x(1)=0$ 和 $x'(1)=4A'(1)\equiv1\pmod3$，整多项式 $x(t)/(t-1)$ 在该盘恒为单位，故种子的几何原像恰为 1。正规化上还只有一个无穷点。

假设几何像定义在 $\mathbb Q$。两个唯一原像受全部有理 Galois 作用固定，均为有理点。对合 $(x,y,K)\mapsto(x,-y,K)$ 本身有理且稳定几何像，升至正规化后由双有理性确定为 $t\mapsto-t$。其两个不动点不同，已知无穷点有理，另一点 0 也有理。这一步不要求四阶作用中的 $i$ 属于定义域。三个相异有理标记 $0,1,\infty$ 固定唯一坐标，故 $t$ 在 $\mathbb Q$ 上定义。于是 $x\in\mathbb Q[t]$，从 $x=A(t^4)$ 读出 $A'(1)\in\mathbb Q$，矛盾。因为曲线已在数域上定义，若全部共轭都相同，对消失理想的逐次行最简基作 Galois 下降即回到有理定义。故存在不同共轭曲线，普通有理点落在两曲线有限交中。结论只涉及指定解，不能据此判定其他提升。

## 附录　此次直接核对末态的标准库代码

在 Python 3.12 中以标准输入运行。red 对非负 x 使用预计算倒数的向下截断。因 $x<2^{\rm bits}$，近似商比真商至多小一，余数只须再减一次模数。负数取相反代表。模运算不依赖近似浮点数，输入模型及格基均从指定文件取得。

```python
import pathlib,hashlib,json,gzip,time
p=base/'symmetric24_full'
clock=time.monotonic()
for name in ('checkpoint.json.gz','lattice.json'):
 data=(p/name).read_bytes()
 digest=hashlib.sha256(data).hexdigest()
 print(name,len(data),digest,flush=True)
 assert digest in (p/'SHA256SUMS.txt').read_text()
checkpoint=json.loads(gzip.decompress((p/'checkpoint.json.gz').read_bytes()))
assert checkpoint['precision']==420000
M=3**420000
q=9*M
vec=[int(u,16) for u in checkpoint['v']]
assert len(vec)==12 and all(0<=v<M for v in vec)
def lift(init,co,scale):
 assert len(init)==len(co)+1
 return [a+scale*(b-c) for a,b,c in zip(init,[0]+co,co+[0])]
A=lift([-2,1,2,0,-1],vec[:4],3)
B=lift([1,3,-3],vec[10:],9)
C=lift([2,-3,0,3,-3,0,-2],vec[4:10],9)
assert list(map(sum,[A,B,C]))==[0,1,-3]
prefix=json.loads((base/'symmetric24'/'lift.json').read_text())['final']
for name,arr in zip('ABC',[A,B,C]):
 assert len(arr)==len(prefix[name])
 assert all((x-y)%3**650==0 for x,y in zip(arr,prefix[name]))
print('seed and prefix ok',flush=True)
bits=2*q.bit_length()+8
inv=(1<<bits)//q
def red(a):
 if a<0:return -red(-a)
 assert a.bit_length()<bits
 r=a-((a*inv)>>bits)*q
 assert 0<=r<2*q
 return r if r<q else r-q
def conv(x,y):
 c=[0]*(len(x)+len(y)-1)
 for i,a in enumerate(x):
  for j,b in enumerate(y):
   if x is y and j<i:continue
   c[i+j]+=(a*b)*(2 if x is y and i!=j else 1)
 return [red(a) for a in c]
AA=conv(A,A)
AAA=conv(A,AA)
BB=conv(B,B)
BBBB=conv(BB,BB)
CC=conv(C,C)
assert len(AAA)==len(CC)==13 and len(BBBB)==9
assert all((4*AAA[i]+CC[i]-([0]*3+BBBB+[0])[i]-(8 if i==0 else 0))%q==0 for i in range(13))
alpha=sum(j*x for j,x in enumerate(A))%M
assert alpha==(1+3*sum(vec[:4]))%M
print('all 13 coeffs ok',time.monotonic()-clock,flush=True)
basis=json.loads((p/'lattice.json').read_text())['certificates']['A']['basis']
(a,b),(c,d)=[[int(j,16) for j in v] for v in basis]
assert abs(a*d-b*c)==M and red(a-b*alpha)%M==red(c-d*alpha)%M==0
n=a*a+b*b;k=c*c+d*d
assert 2*abs(a*c+b*d)<=n<=k
assert n>2*(1<<329784)**2
print('index and both residues, Gauss ok, shortest norm bits',n.bit_length(),'seconds',time.monotonic()-clock)

```
