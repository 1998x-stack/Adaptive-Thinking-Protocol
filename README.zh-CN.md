# Adaptive Thinking Protocol

[English](README.md) | [版本记录](CHANGELOG.md) | [路线图](docs/roadmap.md)

面向原生推理模型的自适应任务执行协议，强调证据检索、真实实验、交叉验证、纠错与动态预算。

## 快速使用

选择 [V6.3 精简版](model_instructions/v6.3.txt) 或 [V6.2 完整版](model_instructions/v6.2.txt)，复制到平台支持的自定义指令或任务提示中。协议不能增加平台未提供的工具权限，也不保证模型正确执行。

## 版本管理

保留原始文件及 SHA-256 指纹。早期版本等待原文恢复，不伪造历史。V6.3 使用 LF 换行时为 4497 字符，原始 CRLF 文件为 4547 字符。严格 4500 字符限制需先统一换行。

## 验证

运行 `python3 scripts/validate.py`。文件完整性检查不等于模型行为验证；跨会话实验尚未执行。

参考 [Thinking-Claude](https://github.com/richards199999/Thinking-Claude) 的版本管理体系。项目许可证待维护者选择。


## 历史版本恢复

V1–V6.1 为明确标注的重建稿，不是原始发布文件。V6.2/V6.3 保留原始文件。详见[版本演进](docs/version-history.md)与[清单](manifest.json)。
