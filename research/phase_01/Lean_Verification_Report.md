> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Lean 4 形式化验证档案

本次在临时目录从原样源文件重新生成五个模块的 .olean，项目模块未复用旧编译产物。依赖使用本机已有、与清单配套的包缓存。五次编译均以警告作错误并退出 0。共 **25 个公开定理及 5 个私有定理**。原文件对所有公开定理已有 #print axioms；对私有定理，另在临时文本的命名空间结尾加入同一查询，保留实测输出。项目五个源文件未出现 sorry、admit、sorryAx 或 axiom 声明。逐声明公理均包含于允许集合。这里没有对 Mathlib 全库作无占位符声明。新编译日志〔原档〕 · 私有声明日志〔原档〕 · 历史 Lake 全项目构建〔原档〕

| 层级 | 本项目中的实例 | 可作的陈述 |
|---|---|---|
| A 内核已证 | 下面列出的 30 个声明 | 可使用所列完整类型，含显式假设。 |
| B 有 Lean 引理的外部证明 | 固定二次图像、锚定种子排除、Pell 规范化、模 13 障碍与有理族 | 只有代码中具体恒等式、有限域引理或条件蕴涵已形式化。 |
| C 外部数学证明 | $M$ 的不可约性、曲线亏格、Faltings 的应用、完整对称像有限性 | 由书面证明与所引定理、精确计算支持。另有纯书面早期几何定理。 |
| D 范围实验 | 整点盒中的数目、有限高度筛选、有限高度有理重构 | 给定算法与范围内的记录，未作为 Lean 证明输入。 |

Proof.lean 第 18 行仅定义 InfinitudeQuestion。第 94 行证明两个无穷命题的等价，未证明其中任一命题。PellRoundThree 中 points 是函数参数，只有使用文献给出该参数后，外部数学证明才能去掉这个条件。[原目标定义](Proof.lean#L18) · [条件引理](PellRoundThree.lean#L61)

## PellAnchor.lean

命名空间为 `Grechuk22.PellAnchor`。原样声明列于文末。

| 名称及源行 | 数学范围 | 编译 | sorry | #print axioms 实测集合 | 额外公理 |
|---|---|---|---|---|---|
| [anchored_sextic · L7](PellAnchor.lean#L7) | 在任意交换环，范数关系蕴含锚定六次式的清分母恒等式。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [anchor_residue_obstructions · L20](PellAnchor.lean#L20) | 列明的两个 Horner 多项式分别在模 19、79 上无根。 | 通过 | 无 | propext〔原档〕 | 无 |

## PellCritical.lean

命名空间为 `Grechuk22.PellCritical`。原样声明列于文末。

| 名称及源行 | 数学范围 | 编译 | sorry | #print axioms 实测集合 | 额外公理 |
|---|---|---|---|---|---|
| [norm_identity · L15](PellCritical.lean#L15) | 规范三次因子满足 $FG=HV^3+128(H-2)^3$。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [normalized_surface · L23](PellCritical.lean#L23) | 当 $h^3=H, H\ne2$，原曲面方程与规范六次式的清分母恒等式成立。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [pole_remainder · L36](PellCritical.lean#L36) | 显式计算规范分子模三次范数因子的余式。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [exceptional_fiber · L44](PellCritical.lean#L44) | 指定纤维的六次式等于 $(v^2+4v+15)^3/8$。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |

## PellRoundThree.lean

命名空间为 `Grechuk22.PellRoundThree`。原样声明列于文末。

| 名称及源行 | 数学范围 | 编译 | sorry | #print axioms 实测集合 | 额外公理 |
|---|---|---|---|---|---|
| [slope_to_mordell · L14](PellRoundThree.lean#L14) | 在两项分母非零和给定二次方程下，构造点满足 $v^2=u^3+1$。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [square_ne_three · L27](PellRoundThree.lean#L27)（私有） | 有理平方不等于 3。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [twelfth_power_obstruction · L32](PellRoundThree.lean#L32) | 不存在有理数使 $512b^{12}=27$。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [slope_cases · L41](PellRoundThree.lean#L41) | 给定 Mordell 曲线横坐标分类及斜率方程，得 $t=1$ 或 $3t+1=0$。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [normalized_obstruction · L61](PellRoundThree.lean#L61) | 在同一显式分类前提下，四个归一化有理系数方程不能同时成立。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |

## Proof.lean

命名空间为 `Grechuk22`。原样声明列于文末。

| 名称及源行 | 数学范围 | 编译 | sorry | #print axioms 实测集合 | 额外公理 |
|---|---|---|---|---|---|
| [factor_iff · L20](Proof.lean#L20) | 整数解与带符号因子恒等式等价。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [vieta · L25](Proof.lean#L25) | 交换为另一根 $-y^2-z$ 保持解。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [sq_mod_two · L29](Proof.lean#L29)（私有） | 整数与其平方模 2 同余。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [discriminant_iff · L34](Proof.lean#L34) | 整数 $z$ 的存在与判别式为整数平方等价。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [two_sub_cube_ne_zero · L50](Proof.lean#L50)（私有） | 整数立方不等于 2。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [divisor_bounds · L61](Proof.lean#L61)（私有） | 非零整数的带符号因子绝对值至多等于该数绝对值。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [finite_fiber · L68](Proof.lean#L68) | 每个整数横坐标只有有限个有序解。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [abscissas_eq · L84](Proof.lean#L84) | 全部解的横坐标恰为具有平方差因子对的整数。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [infinitude_iff_factor_pairs · L94](Proof.lean#L94) | 原解集无限当且仅当可行横坐标集合无限。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [norm_identity · L109](Proof.lean#L109) | 两个指定三次范数因子的乘积恒等式。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [excluded_tangent · L114](Proof.lean#L114) | 在整数解处，两种指定的切线等式都不成立。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [sample_solutions · L144](Proof.lean#L144) | 两组明确给出的三元组均为整数解。 | 通过 | 无 | propext〔原档〕 | 无 |
| [tangent_denominator · L150](Proof.lean#L150) | 有正分母、Bézout 等式及指定切线等式时，$W=1$。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [coefficient_obstruction_mod11 · L180](Proof.lean#L180) | 模 11 归一化系数系统在 $q=1$ 无解，在 $q=0$ 仅有平凡解。 | 通过 | 无 | propext〔原档〕 | 无 |

## RoundTwo.lean

命名空间为 `Grechuk22.RoundTwo`。原样声明列于文末。

| 名称及源行 | 数学范围 | 编译 | sorry | #print axioms 实测集合 | 额外公理 |
|---|---|---|---|---|---|
| [residueTable · L13](RoundTwo.lean#L13)（私有） | 模 13 的既约中心方程迫使相应系数为零，剩余常数非立方。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [osculation_obstruction · L19](RoundTwo.lean#L19) | 所有合条件的整中心均排除指定三次等式，包括分母被 13 整除的情形。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [osculating_identity · L40](RoundTwo.lean#L40) | 特定二阶相切多项式的精确因式分解。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |
| [localized_family · L45](RoundTwo.lean#L45) | 任意整数 $n$ 上有理族的分子满足清分母整系数恒等式。 | 通过 | 无 | propext, Quot.sound〔原档〕 | 无 |
| [critical_square · L53](RoundTwo.lean#L53) | 三次差的临界方程蕴含含 $h^3+1$ 的配方恒等式。 | 通过 | 无 | propext, Classical.choice, Quot.sound〔原档〕 | 无 |

## 完整声明与依赖复核

下列类型直接摘取自源文件，保留量词、常数、显式假设和例外参数。辅助定义与证明项见各表源行。

### PellAnchor.lean

~~~lean
theorem anchored_sextic {A : Type*} [CommRing A] (B S L V F G z : A)
    (norm : F*G=V^3-2*B^3) :
    F*(-S^3*G+3*S^2*L*V^2-3*S*L^2*V*F+L^3*F^2-z^2*B^3*S*F) =
      2*B^3*S^3-(S*V-L*F)^3-z^2*B^3*S*F^2

theorem anchor_residue_obstructions :
    (∀ t : Fin 19, horner t [12,16,2,3,4,7,7,0,0,8,11,14,9,11,18,14,5,15,5] ≠ 0) ∧
    (∀ t : Fin 79, horner t [53,13,63,63,68,13,24,32,7,11,71,55,29,48,8,0,59,44,49,78,
      6,65,37,30,35,47,43,13,69,64,54,39,44,29,51,44,30,10,63,6,8,18,62,51,24,33,
      28,23,63,69,74,49,2,30,54,67,27,45,62,3,74] ≠ 0)
~~~

### PellCritical.lean

~~~lean
theorem norm_identity (H v : ℚ) :
    normFactor H v * (-normFactor H (-v)) =
      H*(valueTerm H v)^3+128*(H-2)^3

theorem normalized_surface (h K H C v y : ℚ) (hcube : h^3=H) (good : H-2 ≠ 0) :
    let F := normFactor H v
    let V := valueTerm H v
    let x := -h*(V+4*C*F)/(4*(H-2))
    let z := K*C*F/(H-2)
    64*(H-2)^3*(z^2+y^2*z+x^3-2) =
      F*(64*K*C*(H-2)^2*y^2-sextic H C (K^2) v)

theorem pole_remainder (H C v : ℚ) :
    -normFactor H (-v)+12*H*C*(valueTerm H v)^2 -
      (12*C*H*v-36*C*H+1)*normFactor H v =
      6*H^2*(8*C*H-16*C-1)*v^2 + 96*C*H*(H-2)^2*v +
      2*(24*C*H^3-528*C*H^2+960*C*H-H^2+40*H+32)

theorem exceptional_fiber (v : ℚ) :
    sextic (-1) (-1/8) (-2/3) v=(v^2+4*v+15)^3/8
~~~

### PellRoundThree.lean

~~~lean
theorem slope_to_mordell (t m : ℚ) (h₁ : t-1 ≠ 0) (h₂ : 3*t+1 ≠ 0)
    (h : aa t*m^2+bb t*m+8*t^2=0) :
    let u := -4*t/((t-1)*(3*t+1))
    let v := (3*t^2+1)*(2*aa t*m+bb t)/((t-1)^3*(3*t+1)^2)
    v^2=u^3+1

private theorem square_ne_three (q : ℚ) : q^2 ≠ 3

theorem twelfth_power_obstruction (b : ℚ) : 512*b^12 ≠ 27

theorem slope_cases
    (points : ∀ u v : ℚ, v^2=u^3+1 → u = -1 ∨ u = 0 ∨ u = 2)
    (t m : ℚ) (ht : t ≠ 0) (h : aa t*m^2+bb t*m+8*t^2=0) :
    t=1 ∨ 3*t+1=0

theorem normalized_obstruction
    (points : ∀ u v : ℚ, v^2=u^3+1 → u = -1 ∨ u = 0 ∨ u = 2)
    (a b c m j : ℚ)
    (h₁ : 6*a*c=m-1)
    (h₂ : (m-1)*j=m^3-3*c^2)
    (h₃ : 6*m^2-2*j=12*(a*c^2+c-a*j))
    (h₄ : b^12*((m^2-j)^2-4*m^2*j-4*(c^3-3*c*j)) = -8) : False
~~~

### Proof.lean

~~~lean
theorem factor_iff (x y z : ℤ) :
    Solves x y z ↔ z * (z + y^2) = 2 - x^3

theorem vieta (x y z : ℤ) : Solves x y (-y^2-z) ↔ Solves x y z

private theorem sq_mod_two (t : ℤ) : t^2 % 2 = t % 2

theorem discriminant_iff (x y : ℤ) :
    (∃ z, Solves x y z) ↔ ∃ w : ℤ, w^2 = y^4 - 4*x^3 + 8

private theorem two_sub_cube_ne_zero (x : ℤ) : 2 - x^3 ≠ 0

private theorem divisor_bounds {d n : ℤ} (hd : d ∣ n) (hn : n ≠ 0) :
    -(n.natAbs : ℤ) ≤ d ∧ d ≤ (n.natAbs : ℤ)

theorem finite_fiber (x : ℤ) : (fiber x).Finite

theorem abscissas_eq : Prod.fst '' solutions = admissibleX

theorem infinitude_iff_factor_pairs : solutions.Infinite ↔ admissibleX.Infinite

theorem norm_identity (t : ℤ) :
    (t^3 + 27*t^2 + 171*t - 383)*(t^3 - 27*t^2 + 171*t + 383)
      = 2000000 - (129-t^2)^3

theorem excluded_tangent (x y z : ℤ) (hs : Solves x y z) :
    5*y^2 ≠ 31-27*x ∧ 5*y^2 ≠ 27*x-31

theorem sample_solutions :
    Solves (-2212) 301 68169 ∧ Solves 4557 890 (-146603)

theorem tangent_denominator (U V W r s x y e : ℤ) (hpos : 0 < W)
    (hbez : r*U+s*W = 1)
    (ht : U^3+4*W^6-3*U^2*W^2*x = e*V*W^3*y^2) : W = 1

theorem coefficient_obstruction_mod11 :
    (∀ a b p : Fin 11, ¬ coefficientSystem 1 a.val b.val p.val) ∧
    (∀ a b p : Fin 11, coefficientSystem 0 a.val b.val p.val →
      a = 0 ∧ b = 0 ∧ p = 0)
~~~

### RoundTwo.lean

~~~lean
private theorem residueTable :
    ∀ R B W : Fin 13, R ≠ 0 ∨ B ≠ 0 → W^2 = R^4+8*B^4 →
      B*kCoeff W B = 0 ∧ ∀ v : Fin 13, v^3 ≠ cCoeff R B W

theorem osculation_obstruction (R B W y v : ℤ)
    (primitive : (R : Fin 13) ≠ 0 ∨ (B : Fin 13) ≠ 0)
    (center : W^2 = R^4+8*B^4) :
    v^3 ≠ -2*B*(3*W^4-256*B^8)*y +
      2*R*((3*W^4-256*B^8)-4*(R^4-8*B^4)*W^2)

theorem osculating_identity (y : ℚ) :
    2 - ((-y^2-16*y+44)/27)*(( -y^2-16*y+44)/27+y^2) =
      (y-1)^3*(26*y+478)/729

theorem localized_family (n : ℤ) :
    let X := 72*n^4-168*n
    let Y := 108*n^3-239
    let Z := 676-27*(4*n^3-5)^2
    Z^2+Y^2*Z+13*X^3-2*13^4 = 0

theorem critical_square (h s : ℚ)
    (critical : -6*h^2*s^2 + 12*(h^3+4)^2*s
      -6*h^10+288*h^7-1728*h^4-1536*h = 0) :
    (-12*h^2*s + 12*(h^3+4)^2)^2 =
      (96*(h^3-2))^2*(h^3+1)
~~~
