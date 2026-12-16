# 公开数据 · 0 条真实录音

每条在独立的 rec-xxxxxxxx/ 下，包含 clip.wav 和 record.json。仅使用经审核、仍在当前目录中的记录。[合成字段示例](../submissions/synthetic.json)只供测试，不能作为真实数据。

| 字段 | 真实记录约定 |
| --- | --- |
| cat_id / recording_id | cat- / rec- 加 8 位小写十六进制字符，随机生成，检查唯一性 |
| kind / status / license | cat、approved、CC BY 4.0，缺一不收 |
| context | 根据观察给出的场景，如饭碗旁、门口 |
| before / behavior / after | 叫之前、当时行为、叫之后的事实描述 |
| guess | 主人猜测，不知道填空字符串 |
| changes | 剪裁、转码等处理说明 |
| sample_rate / channels / bits / frames | 整数，8000–96000 Hz、单声道、16 位、总帧数。PCM WAV，2–30 秒 |

复用时请标明匿名作者编号、录音编号、原记录链接、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 链接和修改情况。请勿尝试识别投稿人。
