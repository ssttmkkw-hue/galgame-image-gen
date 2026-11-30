# 海边车站重逢

一段用于验证场景与角色美术的 Galgame 短章。夏日午后，天宮陽彩在临海车站遇见黒羽凛花。那本她曾忘了拿的书里，夹着一张两人都记得的旧车票。

[打开短章](index.html)。在展示页中可直接进入。也可以从本地打开 `index.html`，用鼠标、触屏或键盘推进。两项选择有不同的回应，随后合流到黄昏和递书 CG。

| 美术 | 游戏用文件 | 内容 |
| --- | --- | --- |
| 海边车站背景 | [白天](art/station-day.webp) · [黄昏](art/station-dusk.webp) | 同一机位，1664×936 |
| 重逢 CG | [黄昏递书](art/reunion-cg.webp) | 陽彩与凛花，1664×936 |
| 天宮陽彩 | [透明立绘与差分](art/sprites/hiiro/) | 原表情、惊讶、害羞、释然笑 |
| 黒羽凛花 | [透明立绘与差分](art/sprites/rinka/) | 原表情、认真、动容、闭眼微笑 |
| 对话界面 | [样式](scene.css) · [场景结构](index.html) | 姓名牌、对话框、选项与按键状态 |

两位角色沿用卡司 v3 的原画、服装、站姿与道具。全身半透明边缘沿用原有的 Live2D 剪影，表情只在固定的脸部区域贴回。透明立绘为 1024×1536 无损 WebP。已有 Live2D 分层可继续用于后续建模，这个短章演示使用静态剧情表情切换。

原始生图和提示词保存在 [sources](sources/)。车站背景、重逢 CG 和两份表情图集由内置 imagegen 生成。可以按 [素材验证记录](verification.json) 核对昼暮对位及六张表情的局部变化。重建时，在仓库根目录安装 [图层工具依赖](../../assets/1122_galgame女主_配色变体/live2d/requirements.txt)，再运行 `python stories/seaside-reunion/build_art.py`。
