# 海边车站重逢

一段用于验证场景与角色美术的 Galgame 短章。夏日午后，天宮陽彩在临海车站遇见黒羽凛花。那本她曾忘了拿的书里，夹着一张两人都记得的旧车票。

[打开短章](index.html)。在展示页中可直接进入，也可以从本地打开 `index.html`，用鼠标、触屏或键盘推进。第一次选择会改变凛花的回应，再接回递书场景。收到书后，可以沿海边步道遇见風見翠葉，或和凛花去候车室。两条分支各有一张结尾 CG，看完可以直接回到分岔。

| 美术 | 游戏用文件 | 内容 |
| --- | --- | --- |
| 海边车站背景 | [白天](art/station-day.webp) · [黄昏](art/station-dusk.webp) | 同一机位，1664×936 |
| 重逢 CG | [黄昏递书](art/reunion-cg.webp) | 陽彩与凛花，1664×936 |
| 分支背景 | [海边步道](art/boardwalk.webp) · [临海候车室](art/waiting-room.webp) | 蓝调时刻的海岸与暖灯下的室内，1664×936 |
| 分支 CG | [海浪的声音](art/coast-cg.webp) · [车票背面](art/waiting-cg.webp) | 陽彩与翠葉录海浪、陽彩与凛花在旧车票上写字，1664×936 |
| 天宮陽彩 | [透明立绘与差分](art/sprites/hiiro/) | 原表情、惊讶、害羞、释然笑 |
| 黒羽凛花 | [透明立绘与差分](art/sprites/rinka/) | 原表情、认真、动容、闭眼微笑 |
| 風見翠葉 | [透明立绘与差分](art/sprites/suiha/) | 原表情、垂眼倾听、微讶、闭眼笑 |
| 对话界面 | [样式](scene.css) · [场景结构](index.html) | 姓名牌、对话框、选项与按键状态 |

三位角色沿用卡司 v3 的原画、服装、站姿与道具。全身半透明边缘沿用原有的 Live2D 剪影，表情只在固定的脸部区域贴回。透明立绘为 1024×1536 无损 WebP。短章使用静态剧情表情切换，建模可使用仓库中的 [Live2D 分层资源](../../live2d/README.md)。

原始 PNG 和提示词保存在 [sources](sources/)。分支背景与 CG 的原始尺寸为 1672×941，试玩版以 1664×936 WebP 加载。[素材验证记录](verification.json) 包含昼暮对位和九张表情的局部变化。重建时，在仓库根目录安装 [图层工具依赖](../../assets/1122_galgame女主_配色变体/live2d/requirements.txt)，再运行 `python stories/seaside-reunion/build_art.py`。
