# 进度

- 仓库内已有 1122 画质参考包，含雪音、若叶、紫苑的位图立绘与表情分层，见 `assets/1122_galgame女主_配色变体/`。
- 日向穗乃的 [v1](../characters/01-suino/portraits/fullbody-v1.png) 和 [v2](../characters/01-suino/portraits/fullbody-v2.png) 均为内置 image_gen 生成的 1024 × 1536 RGBA PNG。[首审](REVIEW-1.md)和[二审](REVIEW-2.md)均要求继续修整，主要问题是透明外缘。
- 日向穗乃的 [v3](../characters/01-suino/portraits/fullbody-v3.png) 已通过[三审](REVIEW-3.md)。本版使用内置 image_gen 沿用原站姿和服装，简化发卡并采用干净浅白背景，作为表情差分基准。
- [首批表情评审](REVIEW-4.md)通过微笑。平常和开心试稿在眉眼及嘴部以外也出现像素变化，仍需修正对位。先解决这两张的局部一致性，再继续害羞、生气、惊讶、悲伤和眨眼。
- 汐见澪、藤丘琴叶已有角色设定，待日向穗乃的立绘与表情验收后依次制作。

## 本轮

- 使用内置 image_gen 编辑全身 v3，生成并保存 1024 × 1536 的[平常二稿](../characters/01-suino/expressions/neutral-draft-v2.png)和[平常三稿](../characters/01-suino/expressions/neutral-draft-v3.png)。[第五轮评审](REVIEW-5.md)指出二稿嘴角仍上扬、颈部出现色块。[第六轮评审](REVIEW-6.md)确认三稿改善这两处，但仍判定需再修。
- 本轮卡在局部编辑。两次生成都返回了 PNG，但工具重绘了表情范围以外的内容。下一轮先验证平常表情与全身 v3 的切换对位，再返修开心；这两项通过后继续其余表情。
