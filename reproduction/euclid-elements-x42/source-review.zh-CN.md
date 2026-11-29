# X.42 原典与勘误核对

阅读范围：命题 42 全部正文、印本评注及必要的紧邻命题和引理。未转载扫描图、原文或完整译文。作品的约略年代不是单条命题的刊发日期。

| 版本、位置 | 核对结果 |
| --- | --- |
| T. L. Heath, *The Thirteen Books of Euclid’s Elements*, Cambridge University Press, 1908，第 III 卷，[印页 92–93](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/042/) | 起于 92，后半反证、结论和证毕在 93；明确说交换两项是同一种分割。正文标 II.4、X.21、X.26。 |
| Heath，[印页 93–94 评注](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/042/commentary.html)及[印页 94 影像](https://raw.githubusercontent.com/geometor/euclid/main/resources/heath/volume_III/book_x/propositions/0098.png) | 评注排除两长度互换，并将几何唯一性连到根式表示。在平方和写成两项同尺度平方之和的参数下，版面及转录都遗漏双倍矩形式的因子 2。按原证修正，仍为中项面积，反证不变。 |
| Richard Fitzpatrick, *Euclid’s Elements of Geometry*，[希英本印页 327–328](https://farside.ph.utexas.edu/books/Euclid/Elements.pdf#page=327) | 主体自 327 开始；跨页后、X.43 前英栏有结论和根式脚注。镜像句写 AD 与 CB 相等，与希文及 Heath 一致。脚注是现代说明，不是欧几里得写成的方程。 |
| Clay Mathematics Institute，[希英对照及 folio 212](https://www.claymath.org/library/historical/euclid/files/elem.10.42.html) | 希文末尾有唯一性结论和证毕；英栏止于 X.26 的反证，省略这些结尾文字，未改变命题。镜像句的两条剩余段是 AD 与 CB。 |
| D. E. Joyce，[正文及 Guide](https://mathcs.clarku.edu/~djoyce/elements/bookX/propX42.html) | 镜像句误把 AD 写成 AB；由 AC 与 DB 相等和两次分割共享整线即可确定应为 AD。Guide 列出 X.47 的后用。 |

## 卷内依赖与范围

- [X.36](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/036/)给出二项线的组成条件，[II.4](https://mathcs.clarku.edu/~djoyce/elements/bookII/propII4.html)把固定的整线平方分为平方和与双倍矩形。
- [X.41 后的引理](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/041/commentary.html)说明不同无序内分下中点距离与平方和的关系。原证说中点距离不等，未在此显式标引理号。
- [X.21](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/021/)将仅平方公度的有理边映到中项矩形；[X.23 第一推论](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/023/)解释中项性随倍数传递；[X.26](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/026/)排除中项面积之间的非零有理差。[X.47](https://geometor.github.io/euclid/heath/volume_III/book_x/propositions/047/)随后把本结论移用于有理共底上的二项宽。
- 原书按允许倒转端点的分解判断唯一性。逆向判据、选择长短次序的实现、整数枚举和无符号坐标的阐释是现代教学重建。
