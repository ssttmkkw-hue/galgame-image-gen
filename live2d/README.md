# 展示页角色的 Live2D 素材

[打开角色动态展](https://ssttmkkw-hue.github.io/galgame-image-gen/live2d/)。页面直接读取 `layers.json` 和透明 PNG，用 Canvas 实时预览下表九位角色及雪音、若叶、紫苑。可测试单眼和双眼眨动、说话与手选口型，并切换半身或特写。每位角色的面板也有 PSD 下载和原始动画样片。

本地预览可在仓库根目录运行 `python -m http.server 8000`，然后打开 `http://localhost:8000/live2d/`。选择角色后，地址末尾的 `#角色目录名` 可直接分享。

每位角色的「人设与提示词」包含首版立绘英文原文与中文译文。卡司 v3 至 v5 可展开共用画风前缀，雪音、若叶与紫苑可展开动态立绘所用的统一校服重绘提示词。英文原稿链接随资料一并展示。

下表各套素材沿用对应的 `fullbody.png`，保持角色姿势、发型、服装和配饰。雪音、若叶、紫苑沿用[已有的分层包](../assets/1122_galgame女主_配色变体/live2d/README.md)。

| 批次 | 角色 | 半身分层 | 预览与图层清单 |
| --- | --- | --- | --- |
| v3 | 天宮 陽彩 | [PSD](../cast-v3/amamiya-hiiro/live2d/amamiya-hiiro_import.psd) · [透明 PNG](../cast-v3/amamiya-hiiro/live2d/textures) | [说话与眨眼](../cast-v3/amamiya-hiiro/live2d/motion-preview.webp) · [坐标](../cast-v3/amamiya-hiiro/live2d/layers.json) |
| v3 | 黒羽 凛花 | [PSD](../cast-v3/kuroba-rinka/live2d/kuroba-rinka_import.psd) · [透明 PNG](../cast-v3/kuroba-rinka/live2d/textures) | [说话与眨眼](../cast-v3/kuroba-rinka/live2d/motion-preview.webp) · [坐标](../cast-v3/kuroba-rinka/live2d/layers.json) |
| v3 | 風見 翠葉 | [PSD](../cast-v3/kazami-suiha/live2d/kazami-suiha_import.psd) · [透明 PNG](../cast-v3/kazami-suiha/live2d/textures) | [说话与眨眼](../cast-v3/kazami-suiha/live2d/motion-preview.webp) · [坐标](../cast-v3/kazami-suiha/live2d/layers.json) |
| v4 | 白崎 咲月 | [PSD](../cast-v4/shirasaki-satsuki/live2d/shirasaki-satsuki_import.psd) · [透明 PNG](../cast-v4/shirasaki-satsuki/live2d/textures) | [说话与眨眼](../cast-v4/shirasaki-satsuki/live2d/motion-preview.webp) · [坐标](../cast-v4/shirasaki-satsuki/live2d/layers.json) |
| v4 | 桃井 璃音 | [PSD](../cast-v4/momoi-rion/live2d/momoi-rion_import.psd) · [透明 PNG](../cast-v4/momoi-rion/live2d/textures) | [说话与眨眼](../cast-v4/momoi-rion/live2d/motion-preview.webp) · [坐标](../cast-v4/momoi-rion/live2d/layers.json) |
| v4 | 神楽 灯里 | [PSD](../cast-v4/kagura-akari/live2d/kagura-akari_import.psd) · [透明 PNG](../cast-v4/kagura-akari/live2d/textures) | [说话与眨眼](../cast-v4/kagura-akari/live2d/motion-preview.webp) · [坐标](../cast-v4/kagura-akari/live2d/layers.json) |
| v5 | 星見 戀 | [PSD](../cast-v5/hoshimi-ren/live2d/hoshimi-ren_import.psd) · [透明 PNG](../cast-v5/hoshimi-ren/live2d/textures) | [说话与眨眼](../cast-v5/hoshimi-ren/live2d/motion-preview.webp) · [坐标](../cast-v5/hoshimi-ren/live2d/layers.json) |
| v5 | 槙野 颯 | [PSD](../cast-v5/makino-hayate/live2d/makino-hayate_import.psd) · [透明 PNG](../cast-v5/makino-hayate/live2d/textures) | [说话与眨眼](../cast-v5/makino-hayate/live2d/motion-preview.webp) · [坐标](../cast-v5/makino-hayate/live2d/layers.json) |
| v5 | 瀬川 瑠璃 | [PSD](../cast-v5/segawa-ruri/live2d/segawa-ruri_import.psd) · [透明 PNG](../cast-v5/segawa-ruri/live2d/textures) | [说话与眨眼](../cast-v5/segawa-ruri/live2d/motion-preview.webp) · [坐标](../cast-v5/segawa-ruri/live2d/layers.json) |

每套 PSD 画布为 1024×760，使用 8 位 sRGB，共 18–19 层。每只眼包含睁开、半闭、闭合。嘴部包括闭口及 A、I、U、E、O，另保留展示页原始嘴型作为 PSD 默认画面。底皮、眉毛和外侧发束已分出。WebP 样片各 72 帧，展示单眼和双眼眨眼、口型、小幅呼吸与发梢摆动。

每个角色的 `live2d/` 包含以下文件：

- `*_import.psd` 可用于 Cubism 的 PSD 导入流程。备选眼态和嘴型默认隐藏。
- `textures/` 提供独立透明 PNG。`layers.json` 记录图层位置、顺序和建议参数。L、R 按角色自身左右命名。
- `sources/` 保存原画脸部裁图、imagegen 补绘的表情图集和底皮，以及从原画提取的透明蒙版。
- `verification.json` 保存配准和局部变化检查结果。每套 PSD 已回读，单眼和嘴型独立切换时，其他区域像素无变化。

将 PSD 导入 Cubism 后，仍需创建 ArtMesh、绑定参数和物理，并在编辑器内验证模型导出。预览是栅格图层合成。明显转头和视线跟随需再补头颈遮挡、分离的眼白和虹膜。[Cubism PSD 导入说明](https://docs.live2d.com/en/cubism-editor-manual/psd-import/)

重建时在仓库根目录运行 `python -m pip install -r assets/1122_galgame女主_配色变体/live2d/requirements.txt`，再运行 `python live2d/build_cast.py`。如只重建一位，在命令最后加角色目录名。重建使用已提交的位图与透明蒙版。[内置 imagegen 提示词](imagegen-prompts.json)
