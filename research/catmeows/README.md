# CatMeows · 外部实录候选集

仅限非商业用途。与项目的 CC BY 4.0 主人投稿分开，不计入 dataset/。商业使用须另获许可。

来源：[CatMeows: A Publicly-Available Dataset of Cat Vocalizations](https://doi.org/10.5281/zenodo.4008297)，Luca Andrea Ludovico、Giorgio Presti、Simona Cannas、Monica Battini、Silvana Mattiello，米兰大学，2020。[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 适用于原录音及此处整理的子集。再分享请保留作者、来源、许可和改动说明。

| 目录 | 原研究情境 | 片段 |
| --- | --- | ---: |
| [brushing](brushing/) | 梳毛 | 119 |
| [waiting_for_food](waiting_for_food/) | 等饭 | 87 |

共 20 只猫，其中 12 只在两个情境均有记录。排除陌生环境隔离组。场景来自原研究，不能据此推断猫的意图。请勿为复现实验延迟喂饭或诱发不适。

[逐条索引](index.csv) · 同一只猫 BAC01 的[梳毛录音](brushing/BAC01-101.wav)和[等饭录音](waiting_for_food/BAC01-101.wav)。

从 219 段候选中暂扣了 [13 段](excluded.txt)。本地 Silero VAD 筛查参数为 16 kHz、阈值 0.35、最短语音 150 ms。标记可能有误，未标记也不保证无人声。重建直接读取排除清单。

## 在本地重建

在仓库根目录运行，使用新的空输出目录。

```sh
mkdir -p build
curl -fL https://zenodo.org/api/records/4008297/files/dataset.zip/content -o build/catmeows.zip
python3 tools/import_catmeows.py build/catmeows.zip build/catmeows
```

脚本锁定原包 SHA-256，筛选情境，按原猫编号与录制编号重命名，重写 WAV 头。保留原始单声道 8 kHz、16 位 PCM，不剪切、不降噪、不调音量。index.csv 记录源路径、场次、时长、许可和 PCM 校验值。时长含静音。训练与评估时避免同一场次的片段跨组。

这是外部研究资料，部分片段短于普通投稿的 2 秒下限。自动检查不代替逐条试听，合并前仍需检查背景人声和噪声。
