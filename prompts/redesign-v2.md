> **已废弃 / SUPERSEDED（2026-11-30）**  
> 本文件是旧角色（日向穗乃 / 汐见澪 / 藤丘琴叶）的重设计稿，**不要再按本文件出图**。  
> kk 要求从零开始：全新名字、性格、外形与服装。请改用 [`prompts/new-cast-v3.md`](new-cast-v3.md)。若仓库里已有 `characters/*/redesign-v2/` 图片，仅作历史遗留，新预览以 `cast-v3/` 为准。

---

# Redesign v2 — 全身立绘提示词（精致重设计）

给 Codex 内置 image generation 使用。只生成 **3 张全身站姿立绘**（日向穗乃、汐见澪、藤丘琴叶各一），**不要做表情差分**。

人名、年龄、性格、发型轮廓与主配色沿用 `docs/BRIEF.md` 与各角色 `character.md`。本文件把服装、配饰和画面完成度提升到更精致、更有吸引力的层级：分层剪裁、清晰材质、至少四件互不相同的配饰，避免旧版那种单薄、单调的夏装。

保存路径：

- `characters/01-suino/redesign-v2/fullbody.png`
- `characters/02-mio/redesign-v2/fullbody.png`
- `characters/03-kotoha/redesign-v2/fullbody.png`

生成时把下面「共用画风」整段置于每条角色提示词之前，再追加该角色的专属段落。

---

## 共用画风 / Shared style（每人必加）

English prompt body:

High-end semi-realistic anime illustration, refined Japanese galgame heroine sprite, not chibi, not western comic, not photoreal CGI, not flat vector/SVG. Soft porcelain skin with delicate subsurface-like shading, smooth gradients, subtle clavicle and knee definition, adult 18+ college-student proportions (about 7.5 to 8 heads tall), slender but healthy limbs, natural feminine silhouette without exaggerated chest or hips.

Face: large glossy eyes with multi-layered irises, visible limbal ring, several sharp catchlights, individually painted upper and lower lashes, soft pink blush on cheeks and nose tip, slightly glossy lips with a small highlight, clean refined makeup, all-ages beauty. Hair is highly detailed: translucent see-through bangs, individual strands and flyaways, silky flow, soft specular highlights and deeper inner shadows, no helmet-hair.

Clothing must look expensive and considered: layered summer pieces with clearly different materials (cotton, airy knit, voile, lace, satin ribbon, thin leather, metal jewelry). Show fabric construction — ribbed trims, topstitching, pintucks, embroidery, piping, lace edges, buttonholes, buckle metal, weave of sandals. Outfits are light and summery, stylish and attractive, never plain t-shirt-and-shorts, never thick, heavy, or conservative (no jackets, coats, cargo pants, turtlenecks, or bulky knits).

Full-body standing portrait, head-to-toe visible including shoes, classic galgame sprite composition, character slightly turned 3/4 or facing camera with a gentle contrapposto, natural unsexual pose, relaxed hands, appealing but wholesome expression. Soft beauty-lighting: clean key light, gentle warm or neutral fill, faint rim light on hair, soft grounded contact shadow only. Background: plain clean light-grey or warm off-white studio backdrop, sprite-friendly, no scenery, no furniture, no text, no watermark, no logo. High resolution, sharp face, polished commercial illustration quality. Consistent art style with the other two heroines in this set.

Hard constraints: original character, do not copy any existing commercial heroine or any reference girl. Do not reproduce this look: long wavy dark-brown hair, blue snowflake dangle earrings, silver chain with a blue heart crystal pendant, off-shoulder pale-blue cropped knit with white ribbed trim, black shorts, grey thigh-high socks, or black lace-up boots. All-ages: no nudity, no lingerie, no visible underwear, no cleavage focus, no butt focus, no sexual pose, no wet clothes, no camera-from-below. Keep the look cute, refined, and attractive through styling, color, and facial charm only.

---

## 1. 日向穗乃 / Hinata Suino

**身份与性格（保持）：** 18 岁大学一年级学生。元气、行动快，紧张时会先笑。在大学园艺社照料温室，会悄悄记下每株花的第一次绽放。

### 中文设计摘要

暖色夏日调：杏橘、奶油、橄榄绿与蜂蜜金。保留栗铜高马尾和额前偏右分束，把原来的杏叶发卡升级成带金边与露珠水晶的珐琅叶夹。杏棕瞳、浅珊瑚唇，表情明亮、将笑未笑。服装改为双层：米白细褶吊带外叠杏橙露肩短上衣（奶油罗纹/蕾丝滚边，点缀极小的花叶刺绣），再配编织细腰带与高腰橄榄短裤（明线与袋口小叶绣）。脚上是奶油蕾丝短袜和编织凉鞋。配饰至少有杏叶发夹、小金花耳坠、押花树脂吊坠、细金手镯加编绳手链、以及细金脚链，看起来精致、清爽、有朝气，而不是一件单薄上衣配一条素裤。

### English prompt body

Character: Hinata Suino (日向穗乃), original heroine, 18-year-old college freshman, energetic and quick, a bright almost-smile as if she laughs when nervous, horticulture-club girl who tends a greenhouse. Warm, sunlit, inviting presence.

Color theme: apricot, cream, sunlit olive, honey gold, soft coral. Hair color chestnut-copper `#c98853` with inner shadows `#62372c` and honey strand highlights `#ffcc88`. Eyes warm amber-brown `#ad672e`. Top apricot `#e79659` with cream trim `#f9db9e`. Shorts olive `#747d59`.

Hair: high, lively chestnut-copper ponytail with volume and soft movement, see-through bangs parted slightly to the right, a few loose face-framing wisps, never stiff. At the right-front of the ponytail base, a refined enamel apricot-leaf hair clip with a polished gold edge and a tiny dewdrop crystal (upgrade of her signature leaf clip, still a leaf, not a snowflake or flower-only clip).

Face: large glossy amber-brown eyes with golden catchlights and detailed lashes, warm porcelain skin, soft peach blush, glossy coral-peach lips, cheerful wholesome expression, looking toward the viewer with a slight head tilt.

Outfit, layered summer daywear:
- Inner layer: cream camisole with fine vertical pintucks and a small satin ribbon bow at the center of the neckline.
- Outer layer: apricot off-shoulder cropped summer blouse in airy cotton (light, not a thick sweater), short flutter sleeves resting off the shoulders, cream ribbed or lace trim along the neckline and sleeve edges, tiny sparse blossom-and-leaf embroidery, neatly finished hem that shows a sliver of the cream camisole.
- Waist: thin braided honey-tan leather belt with a small enamel flower buckle.
- Bottoms: tailored high-waisted olive short shorts (fashion shorts, not athletic or cargo), cream topstitching, a tiny embroidered leaf near one pocket, clean scalloped or finely bound hem, mid-thigh length, modest and stylish.
- Legwear and shoes: cream ankle socks with a narrow lace cuff; tan woven-leather flat sandals with a slender ankle strap and a tiny leaf charm on the buckle.

Accessories, all visible and distinct (at least four, use all five):
1. Enamel apricot-leaf hair clip with gold rim and dewdrop crystal.
2. Small gold five-petal blossom drop earrings (tiny, delicate, not snowflakes, not hoops only).
3. A fine gold chain necklace with a small oval pressed-flower resin pendant in warm amber (a real petal sealed in clear resin, not a heart-shaped crystal, not a gem heart).
4. A thin gold bangle stacked with a braided cream-and-olive cord bracelet and one small round bead.
5. A slim gold chain anklet on the left ankle.

Pose: full-body standing sprite, weight on the back leg, front knee softly bent, one hand relaxed near the shorts pocket, the other slightly raised in a small greeting, wholesome and lively, feet fully visible. Plain light-grey studio background, soft warm morning light, faint golden rim on the hair. High-detail, same refined semi-realistic anime style as the other two heroines.

---

## 2. 汐见澪 / Shiomi Mio

**身份与性格（保持）：** 19 岁大学生。慢热、细致，谈起熟悉的事就停不下来。在大学图书馆修补旧地图，喜欢从褪色的标记猜测旅人的路线。

### 中文设计摘要

冷雾色调：雾蓝、象牙、深靛与古董银，气质比穗乃更安静、更利落。保留蓝黑齐颌短发和左侧内扣，把银色双线夹升级成带微型罗盘雕刻的精致发夹。灰蓝瞳、雾玫瑰色唇，神情温和而专注。服装改为内外两层：象牙尖领无袖内搭，外叠雾蓝真丝棉露肩短衫（细褶、象牙滚边、胸口一条细靛蓝缎带结成小蝴蝶结）；下装是高腰深靛短裙，裙摆有浅象牙包边和极淡的线缝罗盘纹。脚上是象牙薄短袜（靛色齿边）和蓝灰细带平底凉鞋。配饰有银双夹、海蓝石耳坠、袖珍罗盘或古董钥匙吊坠、地图珠银手链、浅色表带细银表。整体是图书馆女孩的精致夏装，绝对不要做成浅冰蓝色露肩针织、蓝心水晶吊坠或雪花耳环那一套。

### English prompt body

Character: Shiomi Mio (汐见澪), original heroine, 19-year-old college student, slow to warm up, meticulous, quietly absorbed, a map restorer in the university library. Composed, intellectual, softly attractive.

Color theme: dusty mist blue, ivory, deep indigo, antique silver, pale aqua accents. Hair slate-blue-black `#70799e` with shadows `#36384e` and cool silk highlights `#b8c5ed`. Eyes grey-blue `#487b96`. Blouse mist blue `#8daec0` with ivory `#eef4eb`. Skirt deep indigo `#515a80`. Her palette is cool, but it must stay dusty and academic — not icy baby-blue, not a pale-blue knit lookalike.

Hair: precise jaw-length bob, left side softly tucked inward, translucent see-through bangs, silky individual strands, no helmet-hair. On the left, a pair of slim silver double-line hair clips, upgraded with a tiny engraved compass-rose on one clip (still clearly her silver double clips).

Face: large glossy grey-blue eyes with layered iris detail and crisp catchlights, slightly thoughtful half-smile, cool-pink blush, glossy dusty-rose lips, porcelain skin with a cool undertone, calm refined makeup, looking toward the viewer.

Outfit, layered summer daywear:
- Inner layer: ivory sleeveless blouse with a small pointed collar and two tiny mother-of-pearl buttons, close and neat.
- Outer layer: mist-blue cotton-silk short blouse with a dropped off-shoulder neckline, fine pintucks down the bodice, ivory piping, short soft flutter sleeves, and a narrow indigo satin ribbon tied in a small tidy bow at the center chest (decorative, not revealing). Light summer fabric, not a heavy knit, not a cropped pale-blue sweater.
- Bottoms: high-waisted deep indigo short A-line skirt, above the knee but modest, ivory contrast binding at the hem, a very subtle tone-on-tone stitched compass or faint map-grid motif near one side of the hem, opaque lining, no underskirt flash.
- Optional slim ivory fabric sash or a thin silver-chain belt at the waist, understated.
- Legwear and shoes: ivory sheer ankle socks with a thin indigo picot edge; blue-grey strappy flat sandals with a slender heel strap and a small silver buckle.

Accessories, all visible and distinct (at least four, use all five):
1. Silver double-line hair clips with a tiny engraved compass rose, left side.
2. Small silver teardrop earrings with pale aquamarine cabochons (simple drops, not snowflakes, not hearts).
3. A short silver chain necklace with a tiny antique-key pendant or a tiny flat compass-rose charm (silver metal, not a blue heart crystal, not a gem heart).
4. A delicate silver chain bracelet with one small round map-bead charm.
5. A slim silver watch with a pale ivory leather strap on the left wrist.

Pose: full-body standing sprite, slightly turned three-quarter, contained posture, one hand holding a slim closed notebook at her side or against her midriff, the other hand relaxed, feet fully visible, elegant and reserved. Plain light-grey studio background, soft cool-neutral daylight, faint silver rim on the hair. High-detail, same refined semi-realistic anime style as the other two heroines.

---

## 3. 藤丘琴叶 / Fujigaoka Kotoha

**身份与性格（保持）：** 20 岁大学生。温和、耐心，擅长听出弦音里的微小偏差。在校园乐器室做维护，课余给旧琴谱补写指法。

### 中文设计摘要

烟紫、象牙、葡萄灰，点缀玫瑰金。保留烟紫长发和右肩前垂的粗辫，把花结升级成带珍珠的象牙-薰衣草丝绸花结，另加一枚小小的薰衣草发簪。mauve 紫瞳、玫瑰粉唇，眼神柔软、带一点浅笑。服装是分层夏裙：内里象牙蕾丝方领细褶吊带，外罩薰衣草露肩薄棉布 A 字连衣裙（短荷叶袖、象牙蕾丝拼贴、腰侧象牙缎带、裙摆一圈葡萄灰织带，内衬不透）。脚上是象牙蕾丝短袜和淡紫绊带平底鞋。配饰有花结、玫瑰金小花耳饰、迷你八音盒或谱号吊坠、象牙珍珠手链、薰衣草发簪，也可加细玫瑰金脚链。整体温柔端整、有音乐室的精致感，裙装把她和穗乃的短裤、澪的短裙明确区分开。

### English prompt body

Character: Fujigaoka Kotoha (藤丘琴叶), original heroine, 20-year-old college student, gentle and patient, a campus instrument-room caretaker who can hear tiny pitch deviations and annotates old scores. Soft, graceful, quietly radiant.

Color theme: smoky lavender, ivory, grape-gray, soft rose-gold, dusty mauve. Hair smoke-lilac `#aa8fb7` with shadows `#574360` and pearly highlights `#eac9ea`. Eyes mauve-violet `#8e5c84`. Dress lavender `#a59bcd` with ivory lace `#f3e6df` and a grape-gray hem ribbon `#725e80`.

Hair: long silky smoke-purple hair with a soft wave, a thick neat braid falling over the right shoulder, long see-through bangs slightly swept, a few loose face-framing strands. At the end of the braid, a refined ivory-and-lavender silk flower-knot ribbon with a small pearl at the center (her signature flower knot, more elegant). A small vintage-style hair pin with a tiny dried-lavender sprig sits near the crown, off-center.

Face: large glossy mauve-violet eyes with petal-like iris layers, long lashes, gentle half-lidded kind expression and a soft closed-mouth smile, peach-rose blush, glossy rose-pink lips, warm porcelain skin, the softest, most graceful beauty of the three, looking toward the viewer with a slight head tilt.

Outfit, layered summer daywear:
- Inner layer: ivory lace-trimmed square-neck camisole with tiny pearl buttons and fine pintucks, modest and pretty.
- Outer layer: lavender cotton-voile off-shoulder A-line summer dress, short flutter sleeves, ivory lace insets along the neckline and sleeve edges, a natural waist with a slim ivory satin sash tied in a soft bow at the left side, skirt to mid-thigh. A grape-gray woven ribbon runs around the hem. The dress is fully opaque with a clean lining; any soft voile overlay stays decorative and never looks like a petticoat or underwear. Light summer cloth, not heavy formal fabric.
- Legwear and shoes: ivory ankle socks with a lace cuff; dusty-mauve flat ballet-style sandals or Mary-Jane flats with thin ribbon ties around the ankle, delicate and summer-light, not boots.

Accessories, all visible and distinct (at least four, use all five or six):
1. Ivory-and-lavender silk flower-knot ribbon with a center pearl, on the right-shoulder braid.
2. Small rose-gold blossom earrings (tiny five-petal flower studs or short drops, not snowflakes).
3. A fine rose-gold chain necklace with a tiny music-box locket or a very small treble-clef charm (elegant and understated, not a heart crystal).
4. A single-strand ivory pearl bracelet.
5. The small lavender-sprig hair pin near the crown.
6. Optional slim rose-gold chain anklet on the right ankle.

Pose: full-body standing sprite, graceful closed stance, feet close together, one hand lightly touching the braid or the sash bow, the other relaxed at her side, wholesome and gentle, feet fully visible. Plain light-grey studio background, soft pearly diffused light, faint warm rim on the hair. High-detail, same refined semi-realistic anime style as the other two heroines.

---

## 生成注意事项

- 三人必须能一眼区分：穗乃暖色高马尾+短裤；澪冷色短发+短裙；琴叶烟紫长辫+连衣裙。配饰主题分别是花叶庭园、地图/罗盘、乐器/花结，不要互相借用，更不要共用同一套冰蓝色首饰语言。
- 质量优先：一次只认真生成一名角色。若解剖、手、服装结构或五官明显失败，可立刻重画该角色一次，再进入下一名。不要做表情差分，不要改回旧版单调服装。
- 背景保持干净浅底，方便当立绘素材。优先透明底；若模型不易出透明，就用干净浅灰或暖白纯色底。
- 全部原创，全年龄，成年大学生体态。
