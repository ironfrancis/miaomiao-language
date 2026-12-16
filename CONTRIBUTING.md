# 参与开发

- 猫主人请走[邮件投稿](submissions/)。公开 Issue 和 PR 只讨论技术、文档和合成测试，不贴真实素材或邮件截图。
- 开发者可从[三条路线](experiments/)挑一个问题。Fork 后新建分支，提交小改动，向 main 发 PR，写明改动、复现命令和测试结果。网页编辑 Markdown 也可以直接提 PR。
- Python 3.10+，根目录运行 `python3 tools/demo.py` 和 `python3 -m unittest discover -s tests -v`。仅用合成音做测试。
- 维护者在仓库外执行 `python3 /项目绝对路径/tools/demo.py record.json clip.wav /私有目录/新批次`。输出为待人工复核的目录，程序无法验证真实授权或听出隐私。真实收录要遵循[审核清单](submissions/review.md)。
- 提交的代码按 [MIT](LICENSE) 发布。录音和对应标注另按每条记录的 CC BY 4.0 授权。请只贡献自己有权许可的内容。
