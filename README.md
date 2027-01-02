# Codex 版 · 用 Midjourney 做韩漫人物设定

这个 Skill 适合把同一套画法换到新角色上，或用同一个人物比较几种上色方式。仓库只含方法和示例。请使用自己的参考图和情绪板。

## 保留原味，试出新意

想换题材时先用[聪明的模仿](SKILL.md#聪明的模仿)。各自说出第一眼的感受，指出画面依据，再用旧元素组成新的情境。讨论方向时由 Codex 整理共识、补充与分歧，保留能验证不同判断的例子。

> $codex-mj-manhwa-style 请各自拆解这组参考，想想换了场景以后，什么会让人一眼认出同一系列，什么会让人觉得新鲜。只讨论，先不生图。

要从多个方案选图时用[同题赛马与交叉盲评](SKILL.md#同题赛马与交叉盲评)。可用的作者独立写词，各评他人的匿名候选。只有 Codex 时，另开无制作上下文的子代理审核。Codex 汇总原画与各家入选图，保留所有候选、原词和分项成绩。由用户终审。

> $codex-mj-manhwa-style 这两张原画各出一道题。三方独立写词，锁稿后匿名互评。先交提示词和预计用量，暂不提交生成。

## 第一次处理新漫画

直接读 [从一部新漫画提炼一套能复用的画风](New-Work.md)。已有板的用户仍可按人物名查板或指定 A/B 画法。这些任务都使用同一个 Skill。

> $codex-mj-manhwa-style 新作提炼。《作品名》，素材在【位置】。逐话按场景选图，确认人物，提炼跨角色稳定的画法，留出未入板的整场戏。先做本地人物图谱、候选板和一段全书风格词，不上传、不生图。

需要整理台账时，在 Skill 目录运行 `python frame_audit.py "../我的新漫画" --init`。填写后去掉 `--init` 检查页数、复查遗漏、同格、留测和角色门槛。已有线上板记录时加 `--online-records` 核对本地登记数据。只创建缺少的模板，不修改已填的表。具体字段和试图方法见 [手册的离线台账](New-Work.md#离线台账怎么用)。

## 本地查板

已有私人图谱时，运行 `python lookup_board.py A1 --index "P值目录.csv"` 查一块板，或把 A1 换成人物名、别名、作品名。脚本只读本地 CSV，按名称查找能同时列出该人物的不同板。按 [SKILL.md](SKILL.md) 的列名准备目录。正式人物板要求至少 4 个清楚、不同的原作画格，线上至少 4 张。先按话和场景留图，再认人。能保留全身就不裁到肩部，同格扩景与回顾只算一次。少于四张先回查，仍不足则本地保留。既有板的删除要有用户授权。用 `python lookup_board.py --audit --index "P值目录.csv"` 检查本地正式目录。可选「有效画格」列由逐图复核填写，缺列时只能检查在册数量。具体方法见 [人物板归档规则](SKILL.md#从原页到情绪板)。账户的实际 P 值及原图请留在本机。

## 模型选择

**优先使用 V9，只有 V9 不可用时才使用 V8.2。** 三本漫画及所有新角色都遵循此顺序。两者都不可用时不提交任务，不使用 Niji 系列、V8.1 或平台的其他默认模型。

| 当前入口可用版本 | 网页提示词中的版本参数 | Updream 版本字段 |
| --- | --- | --- |
| 可用 V9，包括两个版本都可用的情况 | `--v 9` | `mj_version=v9` |
| 没有 V9，可用 V8.2 | `--v 8.2` | `mj_version=v8.2` |
| 都不可用，或查询失败 | 暂停提交，保留提示词 | 暂停提交，核对模型列表或登录状态 |

在本目录运行 `python select_mj.py --updream` 可以只读查询当前 Updream 账号。也可将已核实的可用版本交给 [选择工具](select_mj.py)，如 `python select_mj.py v8.2 v9` 会输出 `v9`。工具只输出一个版本标识，未选中时以非零状态退出，不会出图或扣除生成积分。

下文用 V9 举例。需要回退时，把示例里的 `--v 9` 替换为 `--v 8.2`，只留一个版本参数。复用旧图时先清除旧模型选项，保留内容、画风词、情绪板与构图。提交后核对实际版本。

## 真人转漫画与纯文生图

选好模型后，参照 [Codex 版双方案与三套画风词](V9-AB.md) 选择画法。先把照片转成画面描述，纯文生图则写原创内容。A 用内容词和一块情绪板。B 在同样的内容与参数之间加入该作品的一段固定画风词。两种方案都保持图片附件为空。界面选板与同一板的 `--p` 二选一。

## 开始使用

将本仓库放在 `~/.codex/skills/codex-mj-manhwa-style/`，确认 `SKILL.md` 就在该目录下。重新开启 Codex 会话后，可直接这样提问。

> $codex-mj-manhwa-style 帮我拆解这组成年角色插画的线条、发束和肤色。先按作品提出选图清单，再写一组全身和一组设定表提示词。

如需在网页实际出图，请明确允许上传哪些图、可以用多少组任务。每次生成可能占用账号额度。

## 第一课　让风格固定下来

1. **备图**　从有权使用的原画中尽量多选不同场景、姿势和穿搭，至少四个合格画格再建人物板。选能看清眉眼、发丝和衣褶的日常单人图。一个画法一块板，避免连续使用同一分镜。
2. **建板**　打开 [Moodboards](https://www.midjourney.com/moodboards)，点 New moodboard，改名、Upload images，等缩略图加载完。点 Add to prompt，确认 Styles 只显示这一块。
3. **首轮**　下面各条先把 CODE 换成自己的板码。已用按钮选板时，去掉末尾的 `--p CODE`。在 [Create](https://www.midjourney.com/imagine) 粘贴，等 Styles 显示对应名称和缩略图再提交。从任务详情检查板名。
4. **留档**　长 ID 写作 `--p m加数字`，使用板当前状态。提交后任务详情里的 `--profile` 短码可写作 `--p 短码`，用于保留当次版本。另存模型、比例、提示词和选图序号。详见 [官方情绪板说明](https://docs.midjourney.com/hc/en-us/articles/39193335040013-Moodboards)。

## 第二课　换人物、换取景

**对照图**　保留同一行文字，只换板码。用相同模型和种子减少比较中的变化。比较颊部色温、发丝亮带边界、衬衣褶皱的硬度。

```text
Korean webtoon panel, one 28-year-old woman with a chestnut bob, ivory bow blouse and high-waisted navy skirt, soft smile by an office window, waist-up portrait, clean artwork --ar 9:16 --v 9 --s 180 --seed 27173 --p CODE
```

**换成自己的角色**　保留最后的参数，替换前面的身份、发型、衣服、动作和场景。下面是一位建筑师。

```text
Korean webtoon panel, one 31-year-old architect with cropped black hair, olive overshirt and round glasses, carrying a model through a bright studio, waist-up portrait --ar 9:16 --v 9 --s 180 --seed 27173 --p CODE
```

**设定表**　按正、侧、背和特写验收。发长、领口、腰线、鞋跟和瞳色均需对应。人物贴边时优先降低风格强度、写清左右留白，必要时重新选种子。

```text
Wide shot Korean webtoon character turnaround sheet, white margins all around, same adult character shown exactly four times, three equal height full length standing figures in front view, strict side profile and rear view, and one large close up head portrait on the right. A 28-year-old woman with a rounded cinnamon bob, ivory bow blouse, navy pencil skirt and brown pumps. Arms down, complete shoes visible, all standing on a single floor line, no text --ar 16:9 --v 9 --s 85 --seed 27173 --p CODE
```

## 第三课　看图决定下一步

| 看见的问题 | 下一轮只试这个改动 |
| --- | --- |
| 输出一眼看不出板间差异 | 核对历史记录的板名，再比较同一人物的 --s 100、180 和 300 |
| 画面偏灰、脸太尖 | 试 round cheeks, peach blush with fine hatching |
| 头发像硬壳 | 试 loose S-waves, fine flyaway hairs |
| 眼睛缺乏通透感 | 试 cool iris gradient, tiny catchlights |
| 侧面变成斜侧面 | 试 exact side profile, visible outline of nose |
| 人物总变脸 | 保存一张角色定稿，固定发型、瞳色和服饰，在支持的模型使用人物参考 |
| 三视图总缺腿 | 用较低的 --s 并加入 wide shot, floor below shoes，单独检查每双鞋 |

推荐记录每轮的板名、短码、版本、种子、原提示、最佳编号、七项评分、一个主要问题和下一步。主观评分不能换算为画风相似百分比。

## 从原画的受光关系入手

打开同目录的 [Codex-Color.html](Codex-Color.html)，直接在本地浏览器运行。选一张适合使用、光源明确的单人近景，先试 10 色、23 像素柔边。左图可点击取色，中图看头发大暗面、脸部中间调和背景的面积，右图保留这些位置关系，抹去细节。保存右图。调色条是整图面积统计，包含背景与衣服。判断肤色时需另外点同一侧的脸颊、下颌和颈部。

1. 在 MJ Create 里用 Attachments 放柔边图。选 Use for inspiration，检查 Edit with prompt 已关闭，这两个开关可能同时打开。每次换图前清除上次附件。不同界面以 Image Prompt 角色为准。
2. 先用简短的主体与光源描述，加自己的 --p 和 --ar 9:16。以下为一次可用的起点。先选好附件，再把 CODE 换成自己已验证的板码。

```text
Smiling adult teacher, white collared shirt, flowing brown waves. Sunlit face, peach cheeks, soft golden rim light, green chalkboard --ar 9:16 --v 9 --s 360 --iw 0.38 --seed 39417 --p CODE
```

3. 轮廓锯齿或眼睛变糊时，检查是否同时开了编辑模式。用柔边图，降低 --iw 至 0.22 左右。发丝与皮肤缺笔触时，把干净原画另外放到 Styles 的 Style Reference，保留柔边图作为 Image Prompt。再试 --s 310 或 420。若求单一变量结论，就固定模型、提示、板、种子、画幅和其他参数，每轮只改一项。不同场景不要照搬这些数值。
4. 读历史详情，记录 Image Prompt、可选 Style Reference、--profile、--iw、模型和作业链接。需要精确复用时保存色块文件，避免只保存文字。画三视图时换成横向的三视图构图块，或移除竖幅色块，用同一块板和相同的风格参考。
5. 分开观察勾线、脸颊、发丝和投影。硬边赛璐璐常用清晰的明暗分区。伪厚涂可以保留眼睫和发梢细线，用多层柔色塑造颧骨与鼻梁，阴影交界局部变硬。厚涂感更靠笔触和冷暖塑形。仅凭成图不能确认作者实际图层。给 MJ 写可见效果，比如“眼下薄桃色，鼻尖小亮点，下颌硬投影”，避免只写一个风格名称。
6. 对比参考和初稿、复稿时，将脸统一到相近大小，去掉作者和参数，打乱顺序。画风盲评可用脸型五官 15%、勾线 10%、头发分束和高光 15%、肤色反光 25%、块面与明暗软硬 20%、色调与空气感 15%。每项 0 至 10 分，加权后乘 10。不同评审轮的分数分开列。至少保留一份失败示例和具体改动。若旧图在同轮反而胜出，保留它。



## 同一角色的多画风对照

- 固定角色的发型、眼睛、发饰、服装、职业和年龄。在每套板上先跑相同的单人图。需要三视图时再单独测试。先保留旧板编号和样图，再按人物、场景、光向、服装、姿态分批补样，排除近重复和连格文字。核对实际图数，重新从生成记录读出本次板码。用同样的文字和种子重做一遍。
- 第二阶段才加入各自作品的柔边色块、风格参考与光影词。把纯板对照和各自调优结果分开。样本数量不是评分，增加素材也可能引入配角或不同的上色习惯。
- 输出两个盲审任务。一个看脸和光影的画法，另一个看正侧背、鞋、发饰、衣褶和横竖图的角色连续性。只给参考、随机编号和量表。记录每个样本原分，并将横图缺陷单列。改动再小也要保留原稿和失败原因。

## 开源与隐私

本项目的代码和文档按 [MIT](LICENSE) 许可发布。插图、第三方素材、云端服务及账号不随本项目分发。离线色块提取器无需联网。使用 Midjourney 生成图片需要你自己的账号和可用额度。提交示例或问题时请先去掉个人板码、作业地址、访问凭证和不宜公开的图像。
