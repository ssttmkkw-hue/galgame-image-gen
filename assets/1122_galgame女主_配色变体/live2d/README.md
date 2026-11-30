# Live2D 半身分层素材

雪音、若叶、紫苑各一套，以统一校服 **P01 日常姿势**为底图。每套含一份 1024×880 的分层 PSD、20 张裁边透明 PNG、坐标清单和动态预览。

| 角色 | PSD | 动态预览 | 图层坐标与参数 |
| --- | --- | --- | --- |
| 雪音 | [下载](yukine/yukine_import.psd) | [播放](yukine/motion-preview.webp) | [layers.json](yukine/layers.json) |
| 若叶 | [下载](wakaba/wakaba_import.psd) | [播放](wakaba/motion-preview.webp) | [layers.json](wakaba/layers.json) |
| 紫苑 | [下载](shion/shion_import.psd) | [播放](shion/motion-preview.webp) | [layers.json](shion/layers.json) |

- 左右眼各有睁开、半闭、全闭三态，可独立眨眼，也可和口型同时使用。左右按角色自身方向命名。
- 嘴部有闭口与 A、I、U、E、O 六态，可作为对白元音贴图。现有 v2 提供闭口、A、E、O，I 和 U 为新生成的差分。
- 眉毛、无五官底皮、外侧发束、身体、红晕和泪水各自分层。两侧外发束在根部保留过渡区，可做小幅摆动。红晕和泪水从已有面颊差分提取，使用时保留其贴图位置。
- 预览包含单眼眨眼、双眼眨眼、六态嘴部、小幅呼吸和发梢摆动，固定半身画幅，无配音。

## 在 Cubism 中使用

将对应的 `*_import.psd` 拖入 Cubism Editor 新建模型。图层采用 8 位 sRGB、普通混合模式，每个部件为单个像素层。备选眼态、口型和特效在 PSD 中默认隐藏，Cubism 导入时仍会读入。需要时可从 `textures/` 取单个 PNG，按 `layers.json` 的 `position` 和 `drawOrder` 放回画布。[Live2D PSD 导入手册](https://docs.live2d.com/en/cubism-editor-manual/psd-import/)

1. 为左右眼分别设置 `ParamEyeLOpen` 与 `ParamEyeROpen`。闭、半开、睁眼对应 0、0.5、1。三态可先用可见度切换，随后用网格微调眼睑轨迹。
2. 用 `ParamMouthOpenY` 控制开口，`ParamMouthForm` 控制嘴形。闭口、小开口和正常开口可分别取 Closed、O、A。需要按语音精确切换 A/I/U/E/O 时，另建离散元音参数或由运行时选择贴图。
3. 把两束外发分别挂到小幅发丝变形器，让发根不动、发梢摆动。清单记录了预览活动范围。给肩胸的变形器绑定 `ParamBreath`。[Live2D 标准参数列表](https://docs.live2d.com/en/cubism-editor-manual/standard-parameter-list/)

这套素材已用 PSD 读取器逐层回读，核对图层像素、尺寸和位置。左右眼和嘴部独立切换时，各自作用范围之外的像素变化为零。三段预览均为 72 帧。[验证记录](verification.json)

当前阶段交付的是建模素材和独立合成预览。仍需在 Cubism 内创建网格、参数关键形与物理绑定，并实机验证导入后再导出 `.moc3`、`.model3.json` 和 `.physics3.json`。若要加视线跟随或明显转头，再补分离的眼白、虹膜及高光，以及刘海下的额头、两侧耳颊、后发和颈肩遮挡补绘。当前发束只为小幅摆动设计。其他姿势和新卡司需要各自的底图和分层坐标。

## 来源与重建

无五官底皮和 I、U 口型用内置 imagegen 生成，原图与确切提示词在 [sources](sources)。其余位图从已验收的 v2 半身区域及局部表情取材。合成脚本只负责配准、裁剪、透明图层和预览导出。重建时在此目录安装 [依赖](requirements.txt)，运行 `python build_parts.py`。
