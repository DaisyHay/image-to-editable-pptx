# 图片转可编辑 PPTX

一个面向 Codex 的 Skill，用于把幻灯片截图、学术信息图和竖版海报重建成可继续编辑的 PowerPoint。支持单张图片、多图合并和文件夹批量处理。

## 安装

在终端中执行以下命令。若本地已有同名技能，请先检查已有版本。

**Windows PowerShell**

```powershell
git clone https://github.com/DaisyHay/image-to-editable-pptx.git "$HOME/.codex/skills/image-to-editable-pptx"
```

**macOS / Linux**

```bash
git clone https://github.com/DaisyHay/image-to-editable-pptx.git "$HOME/.codex/skills/image-to-editable-pptx"
```

如已自定义 `CODEX_HOME`，请将仓库克隆到该目录的 `skills/image-to-editable-pptx` 下。重启 Codex 后，附上图片或指定本地文件夹，在对话中调用技能。

## 调用示例

> 请使用 $image-to-editable-pptx 把这个文件夹里的图片按页码合并成一个 PPTX。保留原配色和图文位置，文字用直接格式，表格可编辑。请附上逐页预览，并标明哪些内容仍是图片。

## 哪些内容可以编辑

- 标题、正文和图注使用原生文本框，可直接调整字号、颜色和粗细。
- 表格、箭头和流程图优先使用 PowerPoint 原生对象。复杂公式优先使用 Office Math。
- 有可靠数据时可创建原生图表。仅有曲线截图时保留原图，不猜测数据点。
- 照片、标识和实验图像作为独立图片保留，清晰度取决于素材分辨率。

## 检查生成结果

[SKILL.md](SKILL.md) 定义了重建和复核流程。[实现参考](references/implementation.md) 介绍像素定位和文字格式设置。实际重建由 Codex 根据图片内容和本地可用工具完成。

可在仓库根目录用 Python 3 运行检查脚本，无需第三方依赖。

```bash
python scripts/inspect_pptx.py "output.pptx"
```

脚本按页统计文本对象、表格、图表、公式和图片。`missing_direct_size_or_bold` 表示未直接指定字号或粗细的普通文字片段数。脚本仅检查已有 PPTX 的结构，无法独立将图片转换成 PPTX。请在 PowerPoint 中复核换行、遮挡和编辑效果。

