# Art Studio · 绘图工作室

[打开在线画廊](https://yuanqi-manman.github.io/art-studio/) · [下载项目](https://github.com/YuanQi-manman/art-studio/archive/refs/heads/main.zip)

一个面向中文创作者的 Codex Skill，用参考图延续系列插画的画风。先分清哪些特征需要保留，再设计下一张图。默认只生成一张样图。

## 试试同一片海上的下一个镜头

在 Codex 附上星盘和海景两张参考图，输入以下内容。

> $art-studio 第一张只参考深蓝底、细金线和纸纹，第二张参考海面的层次。画一张 16:9 的海岛灯塔远景，左侧留给片名。灯光后期做动画，先别画光束。只出一张。

如果只想评图，可以这样问。

> $art-studio 对照两张图，看看高光面积、轮廓和颗粒哪里变了，给三条建议，不生图。

[画风记录表](references/style.md) 可复制到每个项目，记录参考图分工和镜头变化。[交付检查](references/production.md) 涵盖视频、海报和游戏素材。

## 素材与署名

线上版包含 6 条原创示例和 288 条社区提示词。272 条有预览，另有 22 条可在「待补图」中查阅。可按作者和许可搜索。详情页可查看原始内容、来源与许可，中文或英文整理稿可能含机译或节选。

[素材来源和许可](CREDITS.md) · [逐条来源数据](references/community.json) · [反馈署名或申请移除](https://github.com/YuanQi-manman/art-studio/issues)

## 离线画廊

下载完整项目并解压，保留 assets 文件夹。双击 index.html 可检索 294 条提示词、在当前浏览器收藏、拼装并复制提示词。六张 SVG 为配套构图示意图。网页本身不调用生图服务。更改 gallery.html 或示例数据后，运行 `python scripts/gallery.py` 更新入口。个人版可用 --studio 指定原工作室根目录、--sail 指定封面文件。个人版引用本机文件，请勿将其提交到公开仓库。

## 安装

下载并解压，将包含 SKILL.md 的目录命名为 art-studio，复制到用户主目录下的 `.codex/skills/`，重新启动 Codex。如果已有同名技能，先备份，避免覆盖个人素材。只想运行脚本可跳过安装。

绘图需要宿主提供内置生图能力，可能消耗相应额度。无需本地显卡推理。生成时参考图会交给生图服务，请只提供允许处理的图片。以下脚本独立离线运行。

## 本地工具

在仓库根目录使用 Python 3.10+。检索只用标准库，内置六条原创示例。

```sh
python scripts/search.py "夜景 帆船"
python scripts/search.py --id sea
```

个人目录可复制 [catalog.json](references/catalog.json) 到 private/catalog.json 修改。每条记录使用唯一编号 id 和 title、tags、body 四个字符串字段。通过空格拆分关键词。

```sh
python scripts/search.py "水墨" --catalog private/catalog.json
```

比较图片时先安装 Pillow。脚本将图片缩小到最长边不超过 256 像素，忽略透明度通道值低于 128 的像素，输出主色比例、最亮 1% 均色和加权亮度低于 64 的比例。它无法判断线条与笔触是否一致。

```sh
python -m pip install -r requirements.txt
python scripts/palette.py "参考.png" "候选.png"
python -m unittest discover -s tests -v
```

## 项目来源

以下项目为设计与检索思路提供参考。仓库未打包第三方技能、提示词合集或项目原图。外部内容的使用条件请查看各自仓库。

- [GPT Image Prompt Library](https://github.com/longyunfeigu/awesome-gpt-image-2-skill)
- [Phil Design Skills](https://github.com/FANzR-arch/Phil-design-skills)
- [Omni-Art-Skills](https://github.com/waterblower/Omni-Art-Skills)
- [花叔提示词方法](https://github.com/alchaincyf/huashu-gpt-image)
- [Codex 生图技能目录](https://github.com/tuteng0915/Awesome-Codex-ImageGen-Skills)
- [中英提示词合集](https://github.com/davidwuw0811-boop/awesome-gpt-image2-prompts)
