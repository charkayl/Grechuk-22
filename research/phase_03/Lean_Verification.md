> **Historical record · 历史档案**  
> See the [release guide](../../verification/README.md) for supported commands. 旧编号、阶段状态和命令按成文时点理解。〔原档〕表示未随本版分发。

# Lean 内核验证

本轮使用本机 Lean 4.19.0，提交 6caaee842e94，及 Grechuk22 已缓存的匹配 Mathlib。对新文件启用警告作错误，进程退出码为 0。共 7 条声明，前 6 条在任意交换环上成立，只依赖 propext 和 Quot.sound。最后一条在有理数域上陈述，另依赖 Classical.choice。全部声明均无 sorryAx 依赖。[新源文件](PhaseIII.lean) · 文件哈希及内核输出〔原档〕

| 声明 | 内核验证的内容 |
|---|---|
| quotientCubic | $T(t),L(t)$ 满足商三次关系。 |
| squareCover | 商参数代入三变量原式的清分母恒等式。 |
| cuspJet | 13 进尖点分支二阶系数的整式展开，余项含 $\ell$ 的相关幂次。 |
| unitComposition | 二次范数在相乘时的乘法恒等式。 |
| factorShift | $uv=x^3-2$ 下平移 $x$ 的精确因子更新。 |
| specialElimination | 两个特化方程消去 $z^2$ 后得到 $-2(8x+1)(3x^2-3x+2)$ 的环恒等式。 |
| specialFiberEmpty | 对任意 $x,z\in\mathbb Q$，III.10 中的两个特化方程不能同时成立。 |

可在本目录的 PowerShell 复现。此命令只读取已有 Mathlib 编译缓存。

~~~powershell
$pkgRoot = (Resolve-Path '..\Grechuk22\.lake\packages').Path
$libs = Get-ChildItem -Directory -LiteralPath $pkgRoot | ForEach-Object {
    $libDir = Join-Path $_.FullName '.lake\build\lib\lean'
    if (Test-Path -LiteralPath $libDir) { $libDir }
}
& $leanBin '-DwarningAsError=true' '.\PhaseIII.lean'
~~~

几何模型消解、良好约化、有限域枚举的完备性、Hensel 对称提升、高亏格曲线的有理点及统一 Runge 的应用均依靠书面推导或外部精确计算。归一化、无限性循环以及六次主定理整体尚未在 Lean 中形式化。旧项目的 30 个声明归属前阶段，各自的完整假设见原审计报告〔原档〕。
