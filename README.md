![喵喵语 · 一起听听猫在说什么](assets/banner.svg)

# 喵喵语 · MiaoMiao Language

**[投稿一段猫叫](submissions/README.md)**　·　**[参与开发](CONTRIBUTING.md)**

同一只猫，**等饭时和在门口等人时，哪一声喵拖得更长？音调会更高吗？**

我们想邀请猫主人和开发者一起做个小实验。你记录猫叫前后的故事，我们把声音画出来，看看同一只猫在不同场景里有没有稳定的规律。

> 目前公开猫叫 **0 条**。请用[邮件模板](submissions/form.txt)私下投稿。请勿把录音贴到 Issue、评论或 PR。

## 一声喵，记三件事

| 谁来记 | 记什么 | 举个例子（虚构情境） |
| --- | --- | --- |
| 猫主人 | 亲眼看到的事 | 我拿起饭碗，它跑到脚边叫了一声，随后蹭了蹭碗 |
| 猫主人 | 自己的猜测，可留空 | 它可能在催我开饭 |
| 程序 | 能测量的声音 | 这段录音有多长、声音能量集中在哪些频率 |

猜测单独保存。即使能分辨场景，也不能据此给猫叫配上翻译。

## 我们打算怎么试？

```mermaid
flowchart TD
    A[自然录音 + 前后发生的事] --> B{私下检查授权和隐私}
    B -->|需修改| C[退回给投稿人]
    B -->|通过| D[公开匿名录音和观察记录]
    D --> E[① 画出声音]
    D --> F[② 猜猜场景]
    D --> G[③ 找相似的叫声]
    E & F & G --> H[换一批录音再试，公开失败案例]
```

| 路线 | 怎么做 | 用什么 |
| --- | --- | --- |
| [① 画出声音](experiments/01-sound/) | 把每段声音画成图，先用肉眼找区别 | Python 标准库，已有演示 |
| [② 猜猜场景](experiments/02-context/) | 只给电脑听声音，看它猜等饭还是等人能否超过瞎猜 | librosa + scikit-learn，计划中 |
| [③ 找相似的叫声](experiments/03-audio-ai/) | 用声音找邻居，再看它们发生在什么场景 | PyTorch + 音频编码器，计划中 |

## 先听一段测试音

下载仓库并解压，在根目录用 Python 3.10+ 运行，无需安装依赖。

```bash
python3 tools/demo.py
python3 -m unittest discover -s tests -v
```

打开 `build/tone.wav` 听合成的滑音，再打开 `build/spectrum.svg` 看亮线怎样随音高移动。横轴是时间，纵轴是频率。**这不是猫叫，演示文件不会进入数据集。**

![合成滑音频谱，频率随时间上升再下降](assets/spectrum.svg)

[数据格式与复用](dataset/) · [审核和撤回](submissions/review.md) · [代码许可 MIT](LICENSE) · [录音与配套标注 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
