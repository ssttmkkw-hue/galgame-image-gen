# 进度

- 仓库内已有 1122 画质参考包，含雪音、若叶、紫苑的位图立绘与表情分层，见 `assets/1122_galgame女主_配色变体/`。
- 日向穗乃的 [v1](../characters/01-suino/portraits/fullbody-v1.png) 和 [v2](../characters/01-suino/portraits/fullbody-v2.png) 均为内置 image_gen 生成的 1024 × 1536 RGBA PNG。[首审](REVIEW-1.md)和[二审](REVIEW-2.md)均要求继续修整，主要问题是透明外缘。
- 日向穗乃的 [v3](../characters/01-suino/portraits/fullbody-v3.png) 已通过[三审](REVIEW-3.md)。本版使用内置 image_gen 沿用原站姿和服装，简化发卡并采用干净浅白背景，作为表情差分基准。
- [首批表情评审](REVIEW-4.md)通过微笑。平常和开心试稿在眉眼及嘴部以外也出现像素变化，仍需修正对位。先解决这两张的局部一致性，再继续害羞、生气、惊讶、悲伤和眨眼。
- 汐见澪、藤丘琴叶已有角色设定，待日向穗乃的立绘与表情验收后依次制作。

## 本轮

- 使用内置 image_gen 编辑全身 v3，生成并保存 1024 × 1536 的[平常二稿](../characters/01-suino/expressions/neutral-draft-v2.png)和[平常三稿](../characters/01-suino/expressions/neutral-draft-v3.png)。[第五轮评审](REVIEW-5.md)指出二稿嘴角仍上扬、颈部出现色块。[第六轮评审](REVIEW-6.md)确认三稿改善这两处，但仍判定需再修。
- 本轮卡在局部编辑。两次生成都返回了 PNG，但工具重绘了表情范围以外的内容。下一轮先验证平常表情与全身 v3 的切换对位，再返修开心；这两项通过后继续其余表情。

## 2026-11-30 夏装调整

- 简报和三份角色设定已改为成年大学生与轻盈夏装。按仓库角色顺序，将本轮指令中的「雪乃」对应到 `01-suino` 日向穗乃。
- 内置 image_gen 以 v3 为角色身份参考，重绘日向穗乃的[夏装全身 v4](../characters/01-suino/portraits/fullbody-v4.png)。[第七轮评审](REVIEW-7.md)通过，v4 为夏装表情基准。旧版评审与旧服装素材保留作版本记录。
- 以内置 image_gen 编辑 v4，已保存[夏装平常试稿](../characters/01-suino/expressions/neutral-summer-draft-v1.png)。工具返回了 PNG，但未完成指定的局部编辑，脸部以外仍出现重绘。[第八轮评审](REVIEW-8.md)判定需重绘。本轮停在夏装平常表情，下一轮先修对位，再完成日向穗乃其余表情；通过后依次制作汐见澪、藤丘琴叶。

## 夏装平常表情返修

- 核对了 11 月 30 日简报与三位成年大学生的夏装设定。日向穗乃（本轮指令称「雪乃」）的夏装重绘已在 [v4](../characters/01-suino/portraits/fullbody-v4.png)完成，并已通过[第七轮评审](REVIEW-7.md)。本轮沿用 v4 接续表情差分。
- 使用内置 image_gen 编辑 v4，保存[夏装平常二稿](../characters/01-suino/expressions/neutral-summer-draft-v2.png)。[第九轮评审](REVIEW-9.md)认为闭口嘴形可用，但工具未能将改动限定在嘴部，差分需再修。本轮停在平常差分的对位验收。下轮先完成平常差分，再推进其余表情，之后依次制作澪、琴叶。

## 2026-11-30 首轮角色预览

- 依照 12:55 的优先顺序，日向穗乃沿用已通过的夏装 v4。此前的夏装平常差分仍为试稿。
- 汐见澪由内置 image_gen 生成[全身 v1](../characters/02-mio/portraits/fullbody-v1.png)和[全身 v2](../characters/02-mio/portraits/fullbody-v2.png)。v1 的背景光晕导致[第十轮评审](REVIEW-10.md)要求重绘，v2 通过[第十一轮评审](REVIEW-11.md)，兼作平常表情。以内置 image_gen 局部编辑 v2 得到[微笑](../characters/02-mio/expressions/smile.png)，通过[第十二轮评审](REVIEW-12.md)。
- 藤丘琴叶由内置 image_gen 生成[全身 v1](../characters/03-kotoha/portraits/fullbody-v1.png)，通过[第十三轮评审](REVIEW-13.md)。以该图局部编辑得到[闭眼开心](../characters/03-kotoha/expressions/happy.png)，通过[第十四轮评审](REVIEW-14.md)。
- 根目录 [index.html](../index.html) 汇集三位角色的全身及表情 PNG，标注当前通过版和试稿，支持点击放大。
- 下一轮继续补齐建议表情，优先增加新差分。三人表情齐备后统一修整留白、背景和表情切换时的轻微色差。

## 汐见澪惊讶差分

- 沿用已通过的全身 v2，以内置 image_gen 编辑眉、眼、嘴，生成 1024 × 1536 的[惊讶差分](../characters/02-mio/expressions/surprised.png)。[第十五轮评审](REVIEW-15.md)通过。衣褶明暗的细微差异留待统一修整。
- 已将惊讶差分加入[静态预览](../index.html)的汐见澪分组。下一轮继续补充三位角色的夏装表情，再统一检查切换对位和色差。

## 藤丘琴叶害羞差分

- 三位角色的夏装全身已通过评审。本轮沿用琴叶的全身 v1，通过内置 image_gen 生成 [害羞差分](../characters/03-kotoha/expressions/shy.png)（1024 × 1536）。[第十六轮评审](REVIEW-16.md)通过，脸颊红晕范围与切换色差留待统一复核。
- 已将害羞差分加入[静态预览](../index.html)的藤丘琴叶分组。后续继续补齐三位角色的夏装表情。

## 日向穗乃夏装开心差分

- 澪与琴叶的夏装全身及首批差分已通过，本轮接续补充穗乃的夏装表情。以内置 image_gen 编辑全身 v4，生成并保存 [开心差分](../characters/01-suino/expressions/happy-summer.png)（1024 × 1536）。[第十七轮评审](REVIEW-17.md)通过，闭眼笑时下颌线的轻微对位变化留待统一复核。
- [静态预览](../index.html)的日向穗乃分组已加入夏装开心差分。后续继续补充三人的夏装表情，平常试稿及切换对位留待统一处理。

## 新卡司 v3

- 按 [new-cast-v3.md](../prompts/new-cast-v3.md) 的共用画风和各角色英文提示词，使用 Codex 内置 image_gen 依次生成[天宮 陽彩](../cast-v3/amamiya-hiiro/fullbody.png)、[黒羽 凛花](../cast-v3/kuroba-rinka/fullbody.png)、[風見 翠葉](../cast-v3/kazami-suiha/fullbody.png)的全身站姿立绘。每人一张，均为 1024 × 1536 的浅灰底 PNG。
- 根目录[预览页](../index.html)以「新卡司 v3」展示三张立绘，点击可打开原图。旧稿已从预览中移除。

## 新卡司 v4 与 v3 表情差分

- 检查了 v3 的三张全身底图，均可正常解码和显示，原文件保持原样。
- 使用 Codex 内置 image_gen，按 [v4 共用画风和英文角色提示词](../prompts/new-cast-v4.md) 依次完成[白崎咲月](../cast-v4/shirasaki-satsuki/fullbody.png)、[桃井璃音](../cast-v4/momoi-rion/fullbody.png)、[神楽灯里](../cast-v4/kagura-akari/fullbody.png)的全身立绘。咲月的透明底首稿外缘有光晕，重画后采用浅灰底，璃音与灯里沿用浅灰底。三张均为 1024 × 1536 PNG。
- [预览页](../index.html)现有「卡司 v3」和「卡司 v4」两个分区，已同步展示六张全身立绘。
- v3 差分停在天宮陽彩的浅笑。两次都用原始全身 PNG 作为局部编辑输入，第二次将改动范围进一步限定到嘴部。重画仍改变了发丝、衣料与身体区域的明暗。以 8 位 RGB 通道差值核对，重画稿在第 280 行以下仍有 1.83% 的通道差值大于 15，未达到直接叠用的要求。两张试稿均未入库，v3 差分完成 0/18。下轮从陽彩的浅笑继续。

### v3 浅笑对位复核

- 复核六张全身 PNG，v3 与 v4 各三张均可正常显示，发型、配色和夏装符合对应角色设定。已在预览页标注 v3 的立绘与差分进度。
- 从天宮陽彩的 `fullbody.png` 继续，用内置 image_gen 两次局部编辑，将张嘴表情改为闭口浅笑。第二次指定仅编辑嘴部矩形范围，并要求原图其余像素保持原样。两个 1024 × 1536 结果仍重绘了衣料和身体明暗。第 280 行起，8 位 RGB 通道差值大于 15 的比例分别为 2.09% 和 1.88%。试稿未入库，正式差分仍为 0/18，下轮从陽彩的 `smile` 继续。

### 2026-12-01 Live2D 分层样例

- 基于已验收的雪音、若叶、紫苑 P01 底图，使用内置 image_gen 补绘无五官底皮和 I、U 元音口型。完成 [三套半身分层 PSD、透明 PNG 和动态预览](../assets/1122_galgame女主_配色变体/live2d/README.md)。每套 20 层，支持左右眼独立切换、闭口及五元音口型、外发束小幅摆动。
- PSD 逐层回读通过。眼睛与嘴部独立切换时，局部之外没有变化。下一阶段是在 Cubism 内绑定网格与参数，并验证模型导出。新卡司须基于各自验收后的立绘与表情制作独立分层。

### 展示页卡司 v3/v4 的 Live2D 分层

- 从仓库的 v3 与 v4 原画为六位角色补齐 [半身分层 PSD、透明 PNG、参数清单与动态预览](../live2d/README.md)。补绘使用内置 image_gen，每人一份对齐的表情图集和一份底皮。
- [第十八轮评审](REVIEW-18.md)通过分层素材检查。根目录展示页的六张角色卡现可打开各自的动态预览。雪音、若叶、紫苑继续沿用已有分层包。

### 剧情短章《海边车站重逢》

- 使用内置 image_gen 为卡司 v3 的天宮陽彩和黒羽凛花补齐[短章美术](../stories/seaside-reunion/README.md)。交付日景、黄昏、重逢 CG 和六张剧情表情。
- 增加[试玩入口](../stories/seaside-reunion/index.html)，包含对话、双选项和 CG 转场。[第十九轮评审](REVIEW-19.md)记录美术对位与桌面、手机验证。

### 海边步道与候车室分支

- 在重逢 CG 后增设两条分支。使用内置 imagegen 生成[海边步道](../stories/seaside-reunion/art/boardwalk.webp)与[候车室](../stories/seaside-reunion/art/waiting-room.webp)背景，以及[海浪的声音](../stories/seaside-reunion/art/coast-cg.webp)与[车票背面](../stories/seaside-reunion/art/waiting-cg.webp)两张结尾 CG。
- 風見翠葉沿用卡司 v3 的原画，新增[垂眼倾听、微讶、闭眼笑](../stories/seaside-reunion/art/sprites/suiha/)三张静态差分。原始 PNG 和[生成提示词](../stories/seaside-reunion/sources/branch-prompts.json)随素材入库。
- [第二十轮评审](REVIEW-20.md)通过图像与试玩检查。后续可继续补同一场景的时段差分，或扩充剧情中的道具特写。

### 角色动态展

- Galgame 展示页新增[角色动态展](../live2d/index.html)，直接调用九位角色的图层与坐标，支持自动演示、左右眼独立眨眼、五种元音口型和半身／特写。每张角色卡可直接进入该角色的预览，PSD 与 WebP 样片也可从预览页打开。
- 在桌面和手机尺寸下验证了九套资产、口型、左右眨眼、特写、触屏切换、减少动态效果偏好及加载失败后的重试。

### 卡司 v5

- 内置 ImageGen 完成星見戀、槙野颯、瀬川瑠璃三张 1024×1536 全身立绘。[人设和英文生图原稿](../prompts/new-cast-v5.md)记录角色专属提示词与共用画风前缀。
- 三人各自补绘无五官底皮和六格口型／眼态图集，完成透明图层、18 层 PSD、72 帧样片及网页实时预览。角色面板含人设、英文提示词和中文译文。[第二十一轮评审](REVIEW-21.md)

### 第二套服装与动作

- 天宮陽彩、白崎咲月、黒羽凛花各新增一套服装，分别用于清晨采声、学生会审稿及古本咖啡店值班。每套内置 ImageGen 全身 PNG 共两张，包含常态站姿和角色专属动作。[第一版原图索引与提示词](https://github.com/ssttmkkw-hue/galgame-image-gen/blob/6e3c9d0b1df108d20f88fc0b386cb78e532c1b67/prompts/second-outfits.md)
- [画廊并排预览](../index.html#outfits-02)收录六张 1024×1536 浅灰底原画。三位角色的动态展示面板可直接打开对应服装。[第二十二轮评审](REVIEW-22.md)

### 第二套服装 · 盛夏版

- 以内置 ImageGen 重画天宮陽彩、白崎咲月、黒羽凛花的第二套衣装。陽彩改杏金挂脖上衣与亚麻短裤，咲月改银蓝单肩上衣与短裙裤，凛花改莓红细肩带斜裁缎裙。
- 常态与动作共六张原生 1024×1536 PNG，画廊与动态展入口指向盛夏版。[原图索引与提示词](../prompts/second-outfits.md) · [第二十三轮评审](REVIEW-23.md)

### 第三套服装

- 用内置 ImageGen 为天宮陽彩、白崎咲月和黒羽凛花补充第三套夏装与新动作。服装分别为海盐蓝泡泡纱裙、珠灰短上衣与雾紫褶裙、象牙丝巾式上衣与墨梅色阔腿裤。每套保存常态和动作两张原生 1024×1536 PNG。[原图与提示词](../prompts/third-outfits.md)
- [画廊](../index.html#outfits-03)可并排查看回身举帽、摘下墨镜和抬手展扇三个动作。动态展的三张角色面板均增加对应入口。[第二十四轮评审](REVIEW-24.md)

### 翠葉第二套与三位角色第四套夏装

- 翠葉新增灰桉绿亚麻连体短裤的常态与轻嗅薄荷动作。陽彩、咲月、凛花分别新增柚橙汽水、雾玫花礼、墨玉茶歇的常态和动作。[原图与提示词](../prompts/summer-wardrobe-04.md)
- 陽彩、咲月、凛花另新增忍笑弯眼、害羞移开视线、垂眸浅笑三张同姿势全身差分，以及对应透明脸部图层。每张差分的遮罩外及透明度变化均为零。[第二十五轮评审](REVIEW-25.md)

### 雪音、若叶、紫苑的夏装

- 内置 ImageGen 用三位的原画与统一校服立绘为身份参考，分别完成冰蓝读书裙、薄荷散步装、暮紫交领裙装。每人一张原生 1024×1536 全身 PNG。[原图与提示词](../prompts/original-trio-summer.md)
- [夏装画廊](../index.html#legacy-summer)与三位的动态展角色面板已加入入口。

### 第四套服装 · 清凉版

- 用内置 ImageGen 调整陽彩、咲月、凛花的第四套常态和动作。新衣装分别采用杏橘细带短吊带与弧边短裤、雾玫单肩短上衣与裙裤、墨玉交叉挂脖与蚝白短裹裙。[原图与提示词](../prompts/summer-wardrobe-04-light.md)
- 三张表情对齐新常态后重新合成，配有透明脸部图层。画廊的第四套入口展示清凉版。[第二十六轮评审](REVIEW-26.md)

### 第五、六套夏装

- 用内置 ImageGen 为陽彩、咲月、凛花各补两款清凉造型。共六张原生 1024×1536 浅灰底 PNG，每款以不同姿势展示。[设计稿与英文提示词](../prompts/summer-looks-05-06.md)
- [画廊](../index.html#outfits-05-06)并排展示新款，三位的动态展面板可跳到各自的服装。[第二十七轮评审](REVIEW-27.md)

### 陽彩第七至第九套

- 用内置 ImageGen 为陽彩生成海蓝运动装、杏橘斜裁缎裙、奶白钩针与青釉裹裙。三张原生 1024×1536 全身图分别展示侧步接球、回身轻触吊坠、举起拍立得照片。[原图和英文提示词](../prompts/hiiro-looks-07-09.md)
- [画廊](../index.html#hiiro-looks-amamiya-hiiro)与陽彩的动态展面板已加入这组造型。[第二十八轮评审](REVIEW-28.md)

### 戀、璃音、灯里的清凉夏装

- 以随机抽到的星見戀、桃井璃音、神楽灯里为对象，用内置 ImageGen 完成黑莓斜肩两件式、柠檬冰汽连体短裤和香槟交叉背带裙。每人一张原生 1024×1536 全身 PNG，分别呈现递纸条、举汽水和侧身回望。[原图与提示词](../prompts/random-summer-looks.md)
- [画廊](../index.html#summer-draw)并排展示三个角色的夏装，动态展增加对应跳转。[第二十九轮评审](REVIEW-29.md)

### 颯、瑠璃、楓、凪的夏装

- 用内置 ImageGen 为槙野颯、瀬川瑠璃、有栖川楓和恵比寿凪各画一套夏装，并设计调整腕带、侧身持画册、抬手看编绳、举小扳手四个全身动作。每张为原生 1024×1536 PNG。[原图与中英提示词](../prompts/summer-four-looks.md)
- [画廊](../index.html#summer-four)并排展示新衣装。颯、瑠璃可从动态展跳转，楓、凪可从角色卡跳转。[第三十轮评审](REVIEW-30.md)

### 凛花第七、八套夏装

- 内置 ImageGen 生成两张原生 1024×1536 全身 PNG。雾蓝月弧裙配举玻璃风铃的姿势，柿绯罗纹与烟灰短裤配倾身递车票的姿势。[原图与中英提示词](../prompts/rinka-looks-07-08.md)
- [画廊](../index.html#rinka-looks-kuroba-rinka)并排展示新款。凛花的静态角色卡和动态展面板均可直接跳转。[第三十一轮评审](REVIEW-31.md)

### 陽彩第十至第十二套

- 内置 ImageGen 生成三张原生 1024×1536 全身 PNG。复古圆点短裙配摘墨镜，户外轻徒步装配屈膝系鞋带，靛蓝长礼裙配侧身提裙。[原图与中英提示词](../prompts/hiiro-looks-10-12.md)
- 画廊首页、陽彩角色卡及动态展均可进入[新衣装展区](../index.html#hiiro-looks-10-12-amamiya-hiiro)。[第三十二轮评审](REVIEW-32.md)

### 咲月第七套衣装与表情

- 内置 ImageGen 生成松针绿棉麻马甲与燕麦色开衩中裙的原生 1024×1536 常态立绘，补绘「忍笑破功」并贴回同一画幅。[原图、图层坐标与中英提示词](../prompts/satsuki-look-07.md)
- [画廊](../index.html#satsuki-look-07-shirasaki-satsuki)并排展示常态和表情差分。咲月角色卡与动态展面板均增加跳转入口。[第三十三轮评审](REVIEW-33.md)

### 两种画风各新增一位角色

- 沿用截图中的前六位和后三位，在同类衣装和画幅下，用内置 ImageGen 各画一位全新成年角色。久世澄重细发丝与面部体积，藤野こより重圆眼、亮色带和干净的明暗。交付两张 1024×1536 PNG 和等尺度的头像裁切。[观察、人设与中英提示词](../prompts/style-cast-v7.md)
- [画廊](../index.html#style-cast)放置并排头像和全身图入口，动态展的选角区增加对照链接。
