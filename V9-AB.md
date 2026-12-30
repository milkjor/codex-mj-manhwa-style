# Codex 版 · 把照片写成文字，用情绪板对照两种画法

适合从一张生活照提取人物、动作、服饰与场景，再套用漫画画风。纯文生图时，直接写原创角色即可。

## 根据成片选择模型

用户指定模型时遵循要求。用户说“哪个效果好就用哪个”时，优先复用已获认可的作品、板和参数，保留用户喜欢的版本作为可选项。A、B 描述画法的控制方式，两者都可以换用其他受支持的模型。V9 只是这次对照用的一个版本。

| 作品 | 可先试的组合 | 主要观察点 |
| --- | --- | --- |
| 富家女姐姐 | Niji 8 + B，`--niji 8 --s 320 --seed 931247` | 侧光、暖肤、发丝反光与暗面衔接 |
| 堕落物语2 | V9 + B，`--v 9 --s 250 --seed 831723` | 柔和灰调、肤色中间调和鼻侧阴影 |
| 恋爱任务 | 保留 Hailey Eun 对应板的 V9 + A，同时提供 V9 + B | A 看线条与气质，B 看鼻侧粉色块和颈影 |

这是同一张照片上已有成片的选图经验。请使用自己的板码。C1 在这个示例中是 Hailey Eun 的板标签。换模型时替换版本参数，只写一个模型。先看历史任务中的实际版本，Niji 8 和其他小版本分开记录。跨模型比较若换了板、种子或文字，只能用于挑图。要看固定词的效果，在同一模型下只改这一段。

快速选择时把每部画风的入围图交给一组新评审，按文末量表重打分，单独记下用户对审美的偏好。优先推荐这次表现好的组合。把用户认可的 A 方案另存成完整可复制的预设，不因为 B 方案赢了就丢掉它。

## 先定内容，再定画法

1. 照片只供观察。描述景别、成年人物、头发与配饰、朝向与表情、双手各自的位置、衣物版型、前后景以及光源方向。左右容易混淆时，标出画面左侧或右侧。保留观察到的肩线高低差、头与肩的相对宽度。不要猜被挡住的身材比例。
2. 将这段内容写成一段英文。去掉姓名、账号、摄影设备和对画法的评价。A、B 共用完全相同的内容。换照片只改这一段。
3. 在 [Midjourney Create](https://www.midjourney.com/imagine) 选定模型，本例使用 V9。检查没有图像附件、风格参考或角色参考。每次只选一块目标情绪板。可以从 [Moodboards](https://www.midjourney.com/moodboards) 添加，也可以在末尾填写自己的 `--p CODE`。两种方式选同一块板时只用其一。提交前核实 Styles 显示的板名，完成后核实任务里的板名和 `--profile`。
4. **A 方案**用内容词与情绪板。**B 方案**只在内容词后、所有参数前插入下文对应的一段固定画风词。保留同一块板、模型、画幅、种子和 stylize。不要把三部作品的词叠加。
5. 单次试用按需要选择 A 或 B。做完整对照时，每本两次任务，三本共六次。已有完全匹配的任务就复用。先查可用额度和用户预算，额度不足保留未测项，避免重复提交或自动付款。

### 一段内容词示例

```text
Medium shot from crown to hips, waistline visible, both arms in frame. Korean webtoon panel, one adult woman in her late twenties with long straight black hair half tied back, falling over one shoulder, and small pearl studs. Seated at a wooden cafe table, facing forward, head tilted slightly, gentle closed-lip smile. Left knuckles under her chin on the right of the picture, right hand holding a clear water glass on the table at left. Fitted charcoal gray short-sleeve crewneck T-shirt, black skirt with tiny white dots. White ribbed cup, mint counter, espresso machine and two sage pendant lights. Soft window light.
```

### 两个方案共用的参数

将 CODE 替换为自己的板码。已在界面选中目标板时删去 `--p CODE`。同一参数只保留一次。

```text
--ar 9:16 --v 9 --s 250 --seed 831723 --p CODE --no text, speech balloons, watermark, collage
```

## B 方案的三段固定画风词

每部只选一段，描述皮肤明暗、色块、发丝高光和伪厚涂的软硬边。用自己有权使用的素材建立对应情绪板。示例不附原作图片或私人板码。

### 《富家女姐姐》　暖桃肤色与深色反光

眼下保留薄而集中的暖红，深色发束上留断续铜光。看脸颊到下巴的转折，避免把整只手臂涂成一个色块。

```text
Fine tapered espresso ink. Luminous peach skin, a soft band of warm coral just below the lashes, tiny ivory glints. A compact warm cast shadow under the chin melts into peach reflected light. Deep plum blacks, broken copper highlights across glossy hair, rose rim light. Broad shadow shapes with softly painted midtones over curved forms.
```

### 《堕落物语2》　低饱和灰调与柔和中间色

用暖灰过渡表现眼窝、颈侧和腕部的体积，最暗处留给接触面。留意鼻梁阴影是否过宽，亮点是否被磨掉。

```text
Delicate sepia contours dissolving into soft painted halftones. Warm ivory skin with a sheer peach flush, subtle taupe around the eyes and rose satin lips. A narrow shadow at each contact softens into reflected cream light. Muted slate and warm grey color masses, layered brushwork following the curves of skin, hair and fabric, sparse satin highlights.
```

### 《恋爱任务》　粉白亮面与冷紫灰分色

把透粉集中在眼下、鼻侧和颈影，脸颊亮面留白。发束亮带要有宽窄变化。检查下颌是否出现很厚的黑边。

```text
Fine tapered black ink, pale luminous skin with a thin pink veil just under the lashes, a tiny rose triangle on the nose. A clean pale coral shadow under the jaw fades into reflected pink at the neck. Cool charcoal and muted violet masses, broad broken lavender hair ribbons of light. Crisp cel shapes softened selectively with painted midtones.
```

## 怎样判断多加一段词有没有帮助

- 每部选三个能看清皮肤、颈影、发束与衣褶的原画分镜，尽量与情绪板素材分开。避开 Q 版、遮挡和低清图。先核对实际任务的完整正文、参数、附件和任务 ID。A 的正文是 B 的开头，仅靠前半句会错配。
- 同一作品 A、B 各四张都保留。隐藏文件名、方案、作者和参数，打乱组序与图序。要求独立盲评时，让评审只看原画、匿名候选与评分规则。每图四项各 25 分，依次看皮肤质感、光影、色块和伪厚涂。25 代表近乎难辨，20 代表接近但有明显差距，15 代表局部接近。姿势、衣款、头肩关系和残字单列验收。
- 先算各方案全部候选和全部评审的均分，再列每张图的评审均分和最佳编号。保留 A 更好的情形。比较同一批评审、相同照片与参数下的分差。换照片、换模型或换评审后另开一轮。
- 一次咖啡馆半身照测试中，三位独立 AI 评审给 24 张 V9 图完成了 72 次打分。三本等权，A 均分 73.0，B 均分 79.2。该结果只代表这一张照片及当时使用的三块板，分数表示主观判断。换人物或换光源时可先做一对 A/B，再决定是否沿用固定词。
