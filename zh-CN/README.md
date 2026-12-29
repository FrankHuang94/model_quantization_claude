# 边缘 AI 模型量化技术参考（简体中文译本）

> **仅供参考。** 本目录是[英文技术参考资料](../README.md)的简体中文译本，内容更新至 2026 年 12 月 29 日。如与英文版有出入，以英文版为准。数据文件、绘图脚本与更新记录只有英文版。

**打印版：** [edge-ai-quantization-reference-zh-CN.pdf](./edge-ai-quantization-reference-zh-CN.pdf)（A4，适合双面打印，237 页）

## 目录

| 章 | 标题 | 内容 |
|---|---|---|
| 01 | [执行摘要](./sections/01-exec-summary.md) | 量化技术在准确率与效率之间的位置，芯片与工具链的领先者 |
| 02 | [发展历程（2015 年至今）](./sections/02-history.md) | 从 BinaryConnect、XNOR-Net 到 INT8，再到 LLM 量化时代 |
| 03 | [核心量化技术与理论](./sections/03-core-techniques.md) | PTQ 与 QAT、粒度、校准、离群值处理 |
| 04 | [精度格式与数值表示](./sections/04-precision-formats.md) | INT8/4/2、FP8/FP4、块浮点、非均匀量化、二值与三值 |
| 05 | [大语言模型专用量化方法](./sections/05-llm-methods.md) | GPTQ、AWQ、SmoothQuant、QuIP#、GGUF、QLoRA、KV 缓存 |
| 06 | [量化推理的软硬件协同设计](./sections/06-hw-sw-codesign.md) | NPU 与 DSP 矩阵引擎、编译器、稀疏性、内存带宽 |
| 07 | [优势、代价与部署权衡](./sections/07-tradeoffs.md) | 准确率损失、延迟与能耗收益、失效模式 |
| 08 | [苹果路线图](./sections/08-apple.md) | Neural Engine、Core AI、Core ML、MLX、Apple Intelligence |
| 09 | [高通路线图](./sections/09-qualcomm.md) | Hexagon NPU、AIMET、Snapdragon、AI Engine Direct |
| 10 | [联发科路线图](./sections/10-mediatek.md) | Dimensity NPU、NeuroPilot、LiteRT |
| 11 | [其他主要厂商](./sections/11-other-players.md) | 三星、Google、NVIDIA、Intel、AMD、Arm、华为 |
| 12 | [学术研究格局](./sections/12-academia.md) | 主要实验室、里程碑论文、活跃方向 |
| 13 | [初创公司格局](./sections/13-startups.md) | 压缩软件与推理芯片公司，融资与收购 |
| 14 | [未来路线图（未来 3–5 年）](./sections/14-future.md) | 4 位以下量化、多模态与扩散模型、协同设计 |
| 15 | [标准与基准测试](./sections/15-standards-benchmarks.md) | MLPerf、ONNX、OCP MX、基准覆盖范围 |
| 16 | [竞争与研究总数据库](./sections/16-master-database.md) | 114 个条目的汇总表与分析 |
| 17 | [附录：术语表与方法说明](./sections/17-appendix.md) | 中英文术语对照、置信度分级方法 |

## 标记说明

| 标记 | 含义 |
|---|---|
| 🟢 已量产 | 已在出货芯片、应用或广泛使用的模型中大规模部署 |
| 🟡 仅 SDK 可用 | SDK、工具包或研究代码已提供，实际采用有限或未经证实 |
| 🔴 仅研究 | 只见于论文或原型 |
| ⚠️ | 路线图、未发布硬件，或未经独立验证的厂商宣称 |

PDF 中改用方形标记（实心、半实心、空心），以便黑白打印时区分。

## 重新生成 PDF

```bash
npm install markdown-it mermaid playwright @fontsource/noto-serif-sc @fontsource/noto-sans-sc
pip install pymupdf
node assets/scripts/pdf/build_zh_pdf.mjs
```

中文图表由 `CHART_LANG=zh python assets/scripts/NN_*.py` 生成，需要安装 Noto Sans CJK SC 字体。
