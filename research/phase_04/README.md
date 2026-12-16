> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Project Grechuk 22 · 第四阶段

**研究日期** 2026 年 12 月 7 日启动，12 月 9 日续算，12 月 10 日归档。

**结论**　对 $S:z^2+y^2z+x^3=2$，本阶段给出六次 Pell 无穷整数轨道不存在的计算辅助证明。更一般地，对每个固定非零 $q\in\mathbb Q[x,y,z]$，只要总次数至多二，$S(\mathbb Z)\cap\{q=0\}$ 就是有限集。该结论使用历史几何归约和二进、三进证明，新增部分由二次互反律及两个例外素数的精确证书完成。按项目标准评为 **A级**。整个曲面的整点总数仍待判定。

## 最短阅读路径

1. [全局障碍证明](Global_Obstruction.md) 证明 $L=h^3C$ 在每个 $p\equiv5,7\bmod12$ 上赋值都是偶数。去掉 $L$ 的 2、3 部分后，局部种子条件要求剩余数模 12 为 5，唯一分解却只允许 $1,11$。
2. [定理登记](Proven_Lemmas.md) 和 [独立审查](Symmetry_Independent_Audit.md) 列出从任意六次像到上述参数的归约，注明直接复算和历史引用。
3. [计算证书](Computational_Certificates.md) 给出公式、输入、原始结果及复现方式。[模 13 复算](Finite_Field_Verification.md) 涵盖全部 30 个代表和反变雅可比。
4. [全二次截面推论及九次构造](Alternative_Constructions.md) 说明曲线研究的下一道门槛。

## 其他交付

- [一般素数的赋值表](General_Prime_Valuations.md) · [分母和局部参数](Denominator_Restrictions.md) · [四条覆盖与 Runge](Effective_Runge.md)
- [文献核查](Literature.md)
- [开放问题](Open_Problems.md) · 后续任务〔原档〕

第三阶段以前的几何与消元文档仍在相邻的原目录内。第四阶段新算术证明的系数快照、验证程序和原始结果保存在本目录下。新结果的验证层级为书面数学证明与精确计算证书，尚无整条证明链的 Lean 内核验证或外部同行评审。
