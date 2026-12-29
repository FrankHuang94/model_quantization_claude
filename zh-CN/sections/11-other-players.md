# 11. 其他主要厂商

> 中文译文，仅供参考；如与英文版有出入，以[英文原文](../../sections/11-other-players.md)为准。

<!-- -->

> **本章范围。** 本章介绍苹果、高通、联发科之外七家主要厂商的边缘 AI 量化技术栈。**三星**：Exynos 神经网络处理器（NPU）；**Google**：Tensor SoC、Edge TPU、LiteRT/TFLite；**NVIDIA**：Jetson、TensorRT；**Intel**：OpenVINO、Neural Compressor、Core Ultra NPU；**AMD**：Ryzen AI、XDNA；**Arm**：Ethos NPU IP、KleidiAI；**华为**：昇腾（Ascend）、HiAI。每一节介绍路线图和工具链，开头有一张能力雷达图，各厂商详解之后是一张跨厂商总表。本章的覆盖面最广，因为在移动 SoC 领先厂商之外，边缘 AI 芯片确实呈多极格局。

## 概览：多极格局

在三家移动 SoC 领先厂商之外，边缘 AI 领域还包括：PC 芯片（Intel、AMD、高通），嵌入式与机器人（NVIDIA Jetson、Arm IP），横跨移动端与数据中心的整合者（Google），垂直整合的智能手机厂商（三星），以及在制裁约束下发展、同样垂直整合的挑战者（华为）。各家的量化路线差别很大：NVIDIA 在工具和格式上领先，Arm 靠 IP 授权模式无处不在，AMD 则独树一帜地押注 Block FP16。但各家最终都收敛到同一套核心方案：以 INT8 为基线，端侧大语言模型（LLM）采用 INT4 仅权重量化，并竞相转向 FP8/FP4 和微缩放格式。本章逐一梳理各家的贡献。

![边缘 AI 厂商能力对比](../assets/charts/11_players_radar.png)

这张雷达图从六个维度打分（0–10 分，仅为示意），预先展示了本章的结论：NVIDIA 在工具、研究和芯片广度上领先，但边缘市场覆盖面较窄；Intel 和 Google 在工具和开放性上领先；Arm 的市场覆盖面最广（其 IP 随处可见），但工具深度得分较低；其余厂商各有自己的细分定位。没有一家厂商在所有维度上都占优，这就是多极格局的现实。

先说明后面七节的读法。每一节都围绕同样三个问题展开：厂商出货什么芯片，提供什么量化工具，有什么独特立场或押注，这样各家可以直接对照。前面几个厂商章节的置信度规则在本章同样适用：已披露的精度支持和开放工具视为可靠；厂商宣称的算力（TOPS）、未发布芯片的能力，以及透明度较低的厂商（三星、华为）的内部细节，都加注相应标记。本章不打算按单一标准给厂商排名，多极格局本来也排不出这样的名次；目的是说明每家厂商对量化生态的实际贡献，让读者能在全局中定位任何一个边缘 AI 部署目标，并了解它究竟提供哪些量化支持。

## 按细分市场划分的厂商格局

在逐家详述之前，下图先把各厂商放到它们领先或参与竞争的细分市场中，多极结构一目了然。

```mermaid
flowchart TD
    ROOT["边缘 AI 芯片与工具厂商"] --> MOB[旗舰手机]
    ROOT --> PC[AI PC]
    ROOT --> EDGE["机器人 / 边缘服务器"]
    ROOT --> TINY["tinyML / 嵌入式"]
    ROOT --> AUTO[汽车]
    ROOT --> TOOL[跨厂商工具]
    MOB --> M1[高通 · 苹果 · 联发科]
    MOB --> M2[三星 · Google · 华为]
    PC --> P1[Intel · AMD · 高通]
    EDGE --> E1[NVIDIA Jetson]
    TINY --> T1[Arm Ethos IP]
    AUTO --> A1[Mobileye · NVIDIA · 高通]
    TOOL --> TT1[NVIDIA TensorRT · Intel OpenVINO]
    TOOL --> TT2[Google LiteRT · 开源技术栈]
    style MOB fill:#e9f2fb
    style PC fill:#fdeceb
    style TOOL fill:#e9f7f4
```

这张图预示了本章的结论：边缘 AI 不是一个市场，而是许多个市场，领先者各不相同，只靠共同的 INT8/INT4 量化基线联系在一起。本章接下来就逐家描绘这种多极现实。

## 三星：Exynos NPU 与 Galaxy AI

**芯片。** 三星的特殊之处在于它既是芯片厂商（Exynos SoC，集成 NPU），又是终端厂商（Galaxy 手机）。它的手机按地区和机型，分别采用自家 Exynos 或高通骁龙（Snapdragon）芯片。**Exynos NPU** 历经多代演进，支持 INT8 和 FP16，并越来越多地用 INT4 存放端侧 LLM 权重 ⚠️（三星的披露不如高通详细）。**Exynos 2600**（2025 年 12 月）是首款 2 纳米移动 SoC，其 NPU 有 32K 个 MAC 单元；三星宣称它的生成式 AI 性能比上一代提升 113% ⚠️。[**Exynos 2700**](https://semiconductor.samsung.com/processor/mobile-processor/exynos-2700/) 于 2026 年 12 月 22 日发布，MAC 单元增至 40K 个，宣称 NPU 性能最高提升 33%，能效最高提升 50% ⚠️。三星没有公布这两款芯片的 TOPS，也没有公布支持的格式列表。第三方给出的 Exynos 2600 算力从 59 到 92 TOPS 不等，差距之大足以说明这些数字不宜采用。三星晶圆代工（Samsung Foundry）也制造芯片，因而具备制程技术积累；存储业务（三星是领先的 DRAM/HBM 厂商）则让它在内存带宽这一量化的关键环节上有切身利益（第 06 章）。

**工具链。** 三星提供 **ENN（Exynos Neural Network）SDK**，用于把量化模型部署到 Exynos NPU，支持 INT8/INT4 量化和常规的转换加编译流程。这套工具能胜任工作，但与高通的 AIMET 相比，公开文档较少，研究支撑也较弱。三星做量化主要是为自家设备服务，而不是吸引广泛的第三方开发者生态。

**端侧 AI。** 三星的 **Galaxy AI**（2024 年起）为 Galaxy 手机带来端侧生成式 AI 功能（实时翻译、写作辅助、照片编辑），在 NPU 上运行量化模型（NPU 来自 Exynos 还是 Snapdragon，视设备而定）。值得注意的是，其中部分功能由三星与 Google（Gemini Nano）、高通和韩国压缩技术公司 Nota AI 合作完成，所以 Galaxy AI 混合了三星自有的和合作伙伴的模型与芯片。依赖合作伙伴是三星的一贯特点：它是重要的设备和芯片厂商，但端侧 AI 技术栈对 Google 和高通量化生态的依赖，不亚于对自身生态的依赖。

**评估。** 凭借设备出货量以及芯片和存储实力，三星是一家重要厂商，但在*量化本身*上的领先程度有限：NPU 和 ENN SDK 已披露的能力与生态都落后于高通和联发科，端侧生成式 AI 也在很大程度上依赖合作伙伴（Google、高通）。优势在于垂直整合（芯片、设备、存储、代工）和出货规模；不足在于量化工具的深度和信息披露。成熟度：Exynos 上的 INT8 为 🟢，INT4（三星未逐项列出）、较新的格式和 ENN 工具的覆盖面为 🟡。

## Google：Tensor SoC、Edge TPU 与 LiteRT（参考工具链）

Google 在量化领域的覆盖面异常广，因为它同时涉足芯片、移动端的参考量化工具链和已经出货的端侧模型。

**Edge TPU 与 Coral。** Google 的 **Edge TPU**（2018 年起）是以 INT8 为核心的推理加速器，用于 Coral 开发板和嵌入式产品。它有意押注 INT8，将其视为高效的边缘数值格式，不追求格式种类，只求把 INT8 的效率做到最好。这款产品虽然小众却颇有影响，专用边缘推理芯片由此普及开来。

**Tensor SoC。** Google 的 **Tensor** SoC（用于 Pixel 手机，从 G1 到 G6）集成 NPU（并融入 Google 源自 TPU 的 AI 技术）来运行端侧 AI，Pixel 的端侧功能和 **Gemini Nano**（Google 的端侧 LLM）都由它支撑。Google 把 Tensor 芯片与自家模型和 Android AI 技术栈放在一起协同设计。Pixel 11（2026 年 8 月）搭载的 **Tensor G6**，TPU 算力比 G5 提升 50%。Google 称，用最新版 Gemini Nano 执行端侧任务，[速度最高可达 3.5 倍，能耗最多降至 1/3.5](https://blog.google/products-and-platforms/devices/pixel/google-pixel-11-pro-xl/) ⚠️（Google 内部数据；未公布 TOPS 或格式列表）。精度支持以 INT8 为主，LLM 权重用 INT4。

**Coral NPU。** Google 最新的边缘芯片不是一款产品，而是一份设计。[Coral NPU](https://developers.googleblog.com/en/introducing-coral-npu-a-full-stack-platform-for-edge-ai/) 是基于 RISC-V 的开源神经网络核心，面向常开设备，2025 年 10 月以 Apache 2.0 许可证发布。Synaptics 率先将其用于出货产品，即 SL2610 处理器。

**Gemma 4 量化感知训练（QAT）。** 2026 年 6 月，Google 发布了 [Gemma 4 的量化感知训练检查点](https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/)：一类是面向桌面端的普通 Q4_0 文件，另一类采用专为手机设计的格式。手机格式在训练阶段就固定激活值的缩放因子，对权重做逐通道量化，并在负责 token 生成的层使用 2 位权重，负责推理能力的层则保留较高位宽。[技术报告](https://arxiv.org/pdf/2607.02770)给出了内存数据：

| 模型 | 16 位 | 移动格式或 Q4_0 QAT | 缩减倍数 |
|---|---|---|---|
| Gemma 4 E2B（文本） | 4.6 GB | 0.8 GB（移动格式，INT2/INT4） | 5.8× |
| Gemma 4 E4B（文本） | 9.0 GB | 2.3 GB（移动格式，INT2/INT4） | 3.9× |
| Gemma 4 12B | 24 GB | 7.65 GB（Q4_0） | 3.1× |
| Gemma 4 31B | 64 GB | 19.2 GB（Q4_0） | 3.3× |

这是大型实验室最早公开的一批 4 位以下模型权重，此前有 Microsoft 的 24 亿参数模型 BitNet b1.58 2B4T；面向手机的则是首次。

**LiteRT / TFLite：参考工具链。** Google 对量化影响最深远的贡献是 **LiteRT（原 TensorFlow Lite）**。这是移动端量化与推理的参考工具链，几乎每个移动开发者都用过。TFLite 的 INT8 训练后量化（PTQ）和 QAT（基于 Jacob 等人的方案，见第 02 章）*确立*了移动端量化的做法；它的转换器、量化 API 和委托（delegate）架构（把计算交给厂商 NPU）都是基础设施。LiteRT 正向端侧 LLM 演进（LiteRT-LM、Gemma 模型，以及第 10 章讨论的 NeuroPilot 与厂商加速器集成），由此成为端侧量化推理的跨厂商运行时。Google 还提供 **AI Edge** 工具和 **MediaPipe** 框架。掌握移动端量化与部署的参考工具链，是 Google 最突出的量化资产，影响力超过它的芯片。

**评估。** Google 跻身一流量化厂商，靠的是*软件*（LiteRT 是移动端的参考工具链）和*研究*（Google Research 对量化的贡献，包括奠基性的 INT8 方案和持续开展的高效机器学习研究）；芯片（Tensor、Edge TPU）扎实，但算不上市场领先。这种以 INT8 为核心、由工具和研究引领的路线，与比拼格式种类的做法截然不同。成熟度：LiteRT 的 INT8/INT4 工具、Edge TPU 的 INT8 和 Gemma 4 移动格式为 🟢，Tensor 未披露的格式支持和 Coral NPU 为 🟡。

## NVIDIA：Jetson 与 TensorRT（工具领先者）

NVIDIA 是个特例，几乎在量化的每个维度上都领先，不过它的*边缘*业务（Jetson）远没有数据中心那样的主导地位。

**芯片。** NVIDIA 的 **Jetson** 平台把 GPU 加张量核心（tensor core）的架构带到边缘（机器人、自主机器、边缘服务器）。Blackwell 一代的 **Jetson Thor** 是唯一有文档明确支持 **FP4** 运算的边缘模组。它的[数据手册](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/thor/docs/jetson-thor-series-modules-datasheet_ds-11945-001.pdf)罕见地精确，逐格式列出了稠密和稀疏算力：

| 模组 | FP4 稠密 / 稀疏 | FP8 稠密 / 稀疏 | 内存 | 带宽 |
|---|---|---|---|---|
| Jetson T5000 | 1,035 / 2,070 TFLOPS | 517 / 1,035 TFLOPS | 128 GB | 273 GB/s |
| Jetson T4000 | 600 / 1,200 TFLOPS | 300 / 600 TFLOPS | 64 GB | 273 GB/s |

宣传中最醒目的“2,070 TFLOPS”是稀疏 FP4 的数字；与多数竞品可比的稠密 FP8 只有它的四分之一。张量核心还支持 2:4 结构化稀疏（第 06 章），可与量化叠加。在功耗预算允许的场合，Jetson 是高性能的边缘选项。

**工具链：领先者。** NVIDIA 的 **TensorRT** 和 **TensorRT-LLM** 是现有最成熟的量化与推理工具链，支持 INT8（含熵校准，见第 02 章）、INT4 仅权重量化（GPTQ/AWQ）、FP8、FP4 和混合精度，并配有高度优化的计算核函数（kernel）。再加上更广的 CUDA 生态、**Model Optimizer**（NVIDIA 的量化工具包）以及与所有训练框架的集成，NVIDIA 的量化工具成为性能上的参照标准。**TensorRT Edge-LLM** 把它扩展到 Jetson 和 Drive，NVIDIA 在首轮 [MLPerf Edge Agentic](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/) 测试中提交的 NVFP4 模型就由它运行（第 15 章）。NVIDIA 还推动了 FP8 和 FP4/微缩放格式（第 04 章）；凭借 Hopper、Blackwell 两代架构和对 OCP 标准的参与，它在*格式*上同样领先。

**评估。** NVIDIA 在芯片精度种类（Blackwell 支持 FP4）、工具成熟度（TensorRT 是业界标杆）、研究和格式（FP8/FP4）上都领先。相对的弱点是*边缘市场覆盖面*：Jetson 的市场小于移动 SoC，而 NVIDIA 的主导地位在数据中心，与本数据库关注的移动和消费级边缘相邻却不相同。就边缘而言，在机器人、嵌入式和边缘服务器这个细分市场中，NVIDIA 的性能和工具都居首位。成熟度：所支持的格式全部为 🟢。

## Intel：OpenVINO、Neural Compressor 与 Core Ultra NPU

Intel 是 x86/PC 和边缘领域的量化工具领先者，软件实力强，芯片也在进步。

**芯片。** Intel 的 **Core Ultra** 处理器集成 NPU，算力提升很快：第一代 Meteor Lake 约 11 TOPS，到 **NPU 5（Core Ultra Series 3 / Panther Lake，2026 年 1 月）已达 50 TOPS** ⚠️，满足 Copilot+ PC 的门槛。NPU 5 是 Intel 首款原生支持 **FP8** 的 NPU。该 NPU 支持 INT8 和 INT4，由 OpenVINO 运行时根据模型和发热状态，在 CPU、集成 GPU 和 NPU 之间分配负载。Intel 还有数据中心加速器 **Gaudi** 和 Arc GPU，但在边缘和 PC 上，量化的主角是 Core Ultra NPU。

**工具链：领先者之一。** Intel 的 **OpenVINO** 是最成熟的跨硬件推理工具包之一，通过 **Neural Network Compression Framework（NNCF）** 提供强大的量化支持（INT8、INT4、FP8）；NNCF 在 2026 年新增了 [2 位和 3 位权重压缩](https://docs.openvino.ai/2026/about-openvino/release-notes-openvino.html)，并在 NPU 上支持混合专家（MoE）模型。Intel 的 **Neural Compressor** 则是使用广泛、不绑定框架的量化库（支持 PTQ、QAT、混合精度和主流 LLM 方法）。Intel 的量化工具以*开放*和*可移植*见长：OpenVINO 面向 Intel 的 CPU、GPU 和 NPU，Neural Compressor 可跨框架使用，这让 Intel 在工具和开放性上都处于领先。

**评估。** Intel 在量化工具的成熟度和开放性上领先（OpenVINO 和 Neural Compressor 都是跨硬件的参考工具），面向 AI PC 市场的 NPU 芯片也在快速进步（NPU 5 达 50 TOPS）。它押注由运行时在 CPU、GPU 和 NPU 之间自动选择，开发者无需关心，这是一种独特的协同设计立场。成熟度：INT8/INT4 工具、Core Ultra NPU 和 NPU 5 上的 FP8 为 🟢，2–3 位模式为 🟡。下一代 NPU 预计随 Nova Lake 推出，目前只有泄露消息 🔴⚠️。

## AMD：Ryzen AI、XDNA 与对 Block FP16 的押注

AMD 的边缘 AI 量化有两个重点：一是 **Ryzen AI** NPU（基于收购 Xilinx 得来的 **XDNA** 架构），二是独特的数值格式选择。

**芯片。** AMD 的 **XDNA 2** NPU（用于 Strix Point / Ryzen AI 300，2024 年起）提供 50 TOPS（INT8），CES 2026 上发布的 Ryzen AI 400 系列最高 60 TOPS ⚠️。截至 2026 年 12 月，AMD 尚未公布后继架构。XDNA 2 的一大特点是支持 **Block FP16**，这是 AMD 为端侧模型押注的一种块浮点格式（第 04 章），精度高于 INT8，同时保持效率。XDNA 2 设有专用加速单元，包括 INT4、INT8 和 BF16 MAC 阵列，还提供 **softmax、层归一化（layer norm）和 KV 缓存流式传输**的硬件原语。这是针对 Transformer 特点的设计，恰好对应第 03 章和第 05 章讨论的范围敏感非线性问题和 KV 缓存问题。AMD 曾演示采用 Block FP16 的 Stable Diffusion 3 模型，称其为首个在 NPU 上运行的此类模型，以展示在 NPU 上使用较高精度的路线。

**工具链。** AMD 提供 **Ryzen AI Software** 软件栈和 **Quark** 量化工具包（支持 INT8/INT4 和主流方法），GPU 则有更广的 **ROCm** 生态。AMD 的工具不如 NVIDIA 和 Intel 成熟，但在持续改进；XDNA 架构中面向 Transformer 的硬件原语，则是与量化直接相关的真正优势。

**评估。** AMD 的独特贡献有两点：一是**押注 Block FP16**，即用块浮点实现较高精度的端侧推理，而不是一味压低整数位宽；二是面向 Transformer 的 NPU 硬件（原生支持 softmax、层归一化和 KV 缓存）。它的工具仍落后于领先者。成熟度：XDNA 2 上的 INT8/INT4/BF16 为 🟢，工具生态的覆盖面为 🟡。

## Arm：Ethos NPU IP、KleidiAI 与无处不在的覆盖

Arm 在这些厂商中的独特之处，在于它主要是 **IP 授权商**，而非芯片厂商。全球很大一部分边缘设备采用它的设计，因此它的触及面极广，在量化格局中扮演着独特角色。

**IP。** Arm 授权 **Ethos** NPU IP，由芯片厂商集成到自己的 SoC 中：Ethos-U microNPU 面向微控制器级的 tinyML，Ethos-N NPU 面向能力更强的边缘设备。Ethos **以 INT8 和 INT4 为核心**（不支持 FP16），针对功耗受限设备上的高效量化推理做了优化。这是有意押注整数量化，适合从 tinyML 到中端的边缘场景。Arm 的 **Cortex-M** CPU（配合 **CMSIS-NN**）在微控制器上运行量化（INT8）模型，是 tinyML 的基础。Arm 的 CPU 核心也越来越多地加入 AI 加速指令（向量扩展 SVE，以及更新的可伸缩矩阵扩展 SME）。

**工具链。** Arm 提供用于 Ethos-U 的 **Vela** 编译器，更重要的是还提供 **KleidiAI**。这是一个经过优化的 AI 微核函数（micro-kernel）库，其中包括量化矩阵乘法核函数，可集成到框架（LiteRT、ExecuTorch、llama.cpp）中，加速 Arm CPU 上的量化推理。Arm 希望借助 KleidiAI，让量化推理在庞大的 Arm 生态中普遍跑得快，而不必由每个开发者手工优化。Arm 还参与开发 **ExecuTorch**（PyTorch 的边缘运行时），该项目于 2025 年 10 月发布 [1.0 版](https://pypi.org/project/executorch/)，2026 年 12 月更新到 1.7 版。截至 2026 年底，Ethos-U85 仍是 Arm 最新的 NPU，我们没有查到已公布的后继产品。

**评估。** Arm 的贡献在于*无处不在的覆盖和整数量化的基础*：INT8/INT4 Ethos IP 与 CMSIS-NN、KleidiAI 核函数支撑着种类极其繁多的设备上的量化推理，在其 IP 占主导的 tinyML 和中端边缘尤其如此。它的量化立场很明确：以整数为核心，效率优先。成熟度：INT8 Ethos 和 CMSIS-NN 为 🟢，Ethos 上的 INT4、较新的矩阵扩展和 KleidiAI 的覆盖面为 🟡。

## 华为：Ascend、HiAI 与 DaVinci NPU

华为是垂直整合的挑战者，芯片实力不俗，但受美国制裁约束，生态也因此呈现出特殊形态。

**芯片。** 华为的 **Ascend** AI 处理器（数据中心和边缘）与**麒麟（Kirin）** 移动 SoC 都采用 **DaVinci** NPU 架构，支持 INT8、INT4 和 FP16 ⚠️。华为涉足移动 NPU 很早：Kirin 970（2017 年）的 NPU 是最早的一批，采用[寒武纪（Cambricon）授权的 IP](https://www.anandtech.com/show/12815)；从 Kirin 810（2019 年）起，手机芯片改用 DaVinci。Ascend 是华为从数据中心到边缘的 AI 芯片系列，在出口管制之下，定位为中国市场上替代 NVIDIA 的国产方案。华为也是唯一公开低精度路线图的中国厂商。在[华为全联接大会 2025](https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech) 上，它宣布 **Ascend 950** 系列将支持 FP8、MXFP8、MXFP4 和自研的 **HiF8** 格式。首款产品 950PR 于 2026 年 3 月随 [Atlas 350 加速卡](https://www.tomshardware.com/pc-components/gpus/huawei-unveils-new-atlas-350-ai-accelerator-with-1-56-pflops-of-fp4-compute-and-up-to-112gb-of-hbm-claims-2-8x-more-performance-than-nvidias-h20)推出，宣称 FP4 算力 1.56 PFLOPS、内存 112 GB、带宽 1.4 TB/s ⚠️，略低于路线图中的数字。侧重内存的 950DT 原计划 2026 年第四季度推出，我们未能确认它是否已经出货。

**工具链。** 华为提供移动端的 **HiAI** SDK，以及用于 Ascend 的 **CANN**（Compute Architecture for Neural Networks）工具包和 **MindSpore** 框架，均支持量化（INT8/INT4）。这套工具在华为生态内足够胜任，但全球采用度较低，部分原因是制裁既限制了华为接入西方生态，也限制了西方接入华为生态。

**评估。** 华为具备扎实的芯片和量化能力：Kirin 芯片在移动 NPU 上起步很早，Ascend 是一款有分量的 AI 加速器，华为还自行开展量化研究。但它的生态**因地缘政治而割裂**：在中国国内市场和 MindSpore/Ascend 生态中实力强，在全球则受到限制。与其他移动厂商一样，它在移动端的量化路线以整数（INT8/INT4）为主，数据中心的 Ascend 系列则已转向低精度浮点。成熟度：在自身生态内，INT8/INT4 为 🟢，但需注意制裁限制了它的全球采用和信息披露。由于西方可获取的文档有限，具体细节的置信度较低（⚠️）。

## 深入分析：三星的双轨策略

三星的量化情况比较复杂：它既是对外供货的芯片厂商，又是终端厂商，而且很务实，愿意使用竞争对手的芯片。旗舰 Galaxy 手机历来按地区和机型，分别采用自家 Exynos SoC 和高通 Snapdragon。这种两头下注的做法意味着，三星的端侧 AI 功能在 Exynos 和 Snapdragon 两种 NPU 上*都*必须能运行，促使它采用跨厂商的量化方案，也让它更靠近 Google 的 LiteRT 和 Gemini Nano（二者在两种 NPU 上都能运行）。Exynos NPU 本身能力不弱：三星从 Exynos 9820 时期起就集成 NPU，近几代支持用 INT8/INT4 运行端侧 LLM。但三星很少披露这款 NPU 的具体精度支持和量化内部细节，透明度介于高通的详尽披露和苹果的不透明之间。三星的**存储业务**是一个容易忽略却很重要的角度。作为全球最大的 DRAM 和高带宽内存厂商之一，三星在内存带宽这一量化的关键环节上有切身利益（第 06 章的 Roofline 模型），它的存储创新（LPDDR5X/6 和存内处理（PIM）研究）也与量化要解决的数据搬运瓶颈直接相关。三星发表过面向 AI 的 PIM 研究；如第 06 章所述，PIM 与量化互补，针对的是同一个能耗瓶颈。三星晶圆代工的制程技术同样重要，因为 NPU 的能效取决于制程。**Galaxy AI** 于 2024 年推出，是三星端侧 AI 的统一品牌，提供实时翻译、生成式照片编辑、写作辅助和语音转写功能。它混合了三星自有模型、Google 的 Gemini Nano（在端侧运行）和云服务，其中端侧部分经过量化，在手机的 NPU（Exynos 或 Snapdragon）上运行。这种高度依赖合作伙伴的做法正是三星的特点：它在量化上的领先程度不及高通，甚至不及联发科，要借助 Google 和高通的生态；但巨大的设备出货量，加上芯片、存储、代工的整合，使它在产业结构中举足轻重。它的量化*选择*（Exynos 支持哪些格式、搭载哪些合作伙伴的模型）会影响数量庞大的在用设备。客观地说，三星是规模和整合上的巨头，量化专用工具和信息披露则落后于领先者，只能靠规模，以及愿意集成合作伙伴现有最佳技术的态度来弥补。

## 深入分析：Google 在量化上的三层布局

Google 在量化上的布局值得展开，因为它分布在三个不同层面，每一层都有分量。在**芯片**层，Edge TPU 和 Tensor SoC 代表两种不同的押注。Edge TPU 是专注 INT8、针对效率优化的推理 ASIC，它帮助证明了专用边缘推理的思路可行，如今仍通过 Coral 用于嵌入式和物联网产品。Tensor SoC（用于 Pixel 手机）集成移动 NPU，与 Google 自家模型和 Android AI 技术栈协同设计。Tensor 的设计重点一直是端侧功能和 Gemini Nano，而不是跑分领先；Google 对 Tensor NPU 内部细节的披露，也少于高通对 Hexagon 的披露。在**软件**层，Google 的贡献可以说是整个移动量化领域最重要的：**TensorFlow Lite / LiteRT** 确立了移动端量化的做法。TFLite 转换器的 INT8 PTQ 和 QAT 流程基于 Jacob 等人的整数运算方案（该方案本身也出自 Google，见第 02 章），是整个移动生态从中学习的参考实现；委托架构通过 QNN、NeuroPilot、Core ML 等把量化子图交给厂商 NPU，跨厂商的量化部署正是靠这一机制才得以实现。TFLite 更名为 LiteRT，并扩展到端侧 LLM（LiteRT-LM 运行量化的 Gemma 模型，并具备第 10 章所述的深度 NPU 集成），使 Google 的运行时有望成为端侧量化推理的跨厂商标准。在**模型与研究**层，Google Research 和 DeepMind 贡献了奠基性的量化工作（最初的 INT8 方案，以及持续开展的高效机器学习和量化感知训练研究），并推出量化的端侧模型：**Gemini Nano**（Gemini 家族的端侧版本）以量化形式在 Pixel 上运行，也通过合作在其他 Android 设备上运行；开放的 **Gemma** 模型以量化形式发布，是 LiteRT/NeuroPilot 技术栈的参考端侧 LLM。芯片有实力，手握参考工具链，又有已出货的量化模型和研究，这三层布局使 Google 成为一流的量化厂商。它的影响力主要来自*软件和模型*，而不是芯片上的主导地位，这一点有别于以芯片见长的移动 SoC 厂商。Google 的战略优势在于：无论底层用的是谁的芯片，它都能通过 LiteRT 和 Gemma/Gemini Nano 定义整个 Android 生态的端侧量化 AI 体验。这种软件和模型上的领先是对硬件厂商的补充，而不是与它们正面竞争。

## 深入分析：NVIDIA 的边缘布局与格式领导力

NVIDIA 的量化优势以数据中心为中心，但也延伸到边缘，并影响着整个领域的走向。**Jetson** 平台把 NVIDIA 的 GPU 加张量核心架构带到机器人、自主机器、工业视觉和边缘服务器。与手机相比，这个边缘细分市场功耗更高、性能也更高，功耗预算允许使用全套量化手段。Jetson Thor 支持 INT8、INT4、FP8 和 FP4，外加 2:4 结构化稀疏（较早的 Orin 只到 INT8 和 FP16），为边缘开发者提供了目前最全的低精度格式选择，执行时用的正是主导数据中心推理的 **TensorRT** 技术栈。业界普遍认为，TensorRT 和 **TensorRT-LLM** 是现有最成熟、性能最高的量化与推理工具链：它们实现了带有精细校准的 INT8、INT4 仅权重量化（GPTQ/AWQ）、FP8、FP4 和混合精度，并配有优化核函数（建立在 Marlin 一脉和 NVIDIA 自研核函数之上），可获得接近理论值的加速。NVIDIA 的 **Model Optimizer**（原名 AMMO）是专门的量化工具包；由于 CUDA 生态广泛，各种量化方法都会率先在 NVIDIA 平台上实现和优化。工具之外，NVIDIA 还是**格式领导者**：Hopper 架构让 FP8 进入量产；Blackwell 架构让 FP4/NVFP4/MXFP4 进入量产，并演示了 FP4 *训练*（第 04 章）；它参与 OCP 标准工作，推动着全行业正在趋同的微缩放格式方向。这种格式领导力意味着，8 位以下前沿的节奏实际上由 NVIDIA 掌握，移动厂商随后跟进。但并非每种格式都是如此：FP8 在 Hopper 推出后三年内就进入手机，而至今还没有手机厂商跟随 Blackwell 采用 FP4。NVIDIA 在边缘的弱点纯粹在于*市场范围*：Jetson 服务于机器人、嵌入式和边缘服务器，而不是大众消费级移动市场，所以它的边缘业务规模既比不上自身的数据中心业务，也比不上移动 SoC 厂商的手机出货量。但在每一个*能力*维度上，包括芯片格式种类、工具成熟度、核函数性能、研究和格式领导力，NVIDIA 都处于或接近最高水平。它是衡量其他量化技术栈的参照，许多最终进入消费级边缘的格式创新也源自它。

## 深入分析：Intel 的“运行时决定”理念

Intel 的量化路线有一个清晰的理念：开发者不必在 CPU、集成 GPU 和 NPU 之间做选择，应由运行时根据模型和发热状态自动选出最优路径。这一理念体现在 **OpenVINO** 上。这套成熟的跨硬件推理工具包用一个运行时屏蔽了 Intel 芯片的异构细节（带 AVX-512/AMX 的 CPU、集成 Arc GPU 和 Core Ultra NPU），把量化负载分配给当前最合适的引擎。OpenVINO 通过 **Neural Network Compression Framework（NNCF）** 提供量化支持，涵盖 INT8、INT4（LLM 仅权重量化）和新兴的 FP8，并提供 PTQ 和 QAT 流程。此外，Intel 的 **Neural Compressor** 是不绑定框架的量化库，在 Intel 硬件之外也使用广泛。它支持主流 LLM 量化方法（GPTQ、AWQ、SmoothQuant 等），并与 PyTorch、TensorFlow 和 ONNX 集成，是*开放*量化工具包中的标杆之一。为抓住 AI PC 机会，**Core Ultra NPU** 芯片的算力大幅提升：第一代 Meteor Lake NPU 约 11 TOPS，NPU 5（Core Ultra Series 3 / Panther Lake，2026 年）约 50 TOPS，几代之内达到近 5 倍，反映出 Copilot+ PC 市场的竞争压力。Intel 还有数据中心加速器 **Gaudi**（来自收购 Habana）和 Arc 独立 GPU，但在边缘和 PC 上，它的量化靠的是 Core Ultra NPU 加 OpenVINO。Intel 的优势，一是工具成熟且开放，OpenVINO 和 Neural Compressor 都是跨硬件的参考工具，许多开发者在非 Intel 芯片上也使用；二是 NPU 进步很快。“运行时决定”是一种独特而务实的协同设计立场，契合第 06 章所述的异构现实：量化模型在哪里效率最高就在哪里运行，不需要开发者事事操心。AI PC 的 NPU 竞赛（对手是 AMD 和高通）促使 Intel 在芯片和量化工具上都投入巨大，而开放、可移植的工具让它的影响力超出自家硬件。

## 深入分析：AMD 以 Block FP16 实现差异化

AMD 在量化上最值得关注的贡献是押注 **Block FP16**。它在格式设计空间中占据一个独特位置（第 04 章），值得详细讨论。在端侧模型上，业界大多往低位*整数*精度走（INT4/INT8），AMD 的 XDNA 2 NPU 则主打 **16 位块浮点**：精度高于 INT8，同时保留大部分效率，定位是在重视质量的端侧模型（图像生成、较高保真度推理）上取得最佳平衡。AMD 为此演示了采用 Block FP16 的 Stable Diffusion 3 模型，宣传其为首个在 NPU 上运行的 Block FP16 模型，理由是较高精度能改善图像质量，块格式则让内存占用和吞吐量保持竞争力。这与低位整数竞赛的立场确实不同：AMD 赌的是，对某些端侧负载而言，精度较高的块浮点格式优于激进的整数量化，用一部分压缩率换取质量和简便（不需要对校准敏感的低位整数量化）。XDNA 2 NPU（承袭 Xilinx 的 FPGA 技术，数据通路设计灵活）支持 INT4、INT8 和 BF16 MAC 阵列，并特别提供 **softmax、层归一化和 KV 缓存流式传输的硬件原语**，在芯片上直接应对范围敏感非线性问题（第 03 章）和 KV 缓存的内存问题（第 05 章）。这种面向 Transformer 的设计，反映出 AMD 关注端侧 LLM 推理的真实瓶颈。AMD 的工具，即 **Ryzen AI Software** 软件栈和 **Quark** 量化工具包，不如 NVIDIA 和 Intel 成熟，但已经可用且在改进；更广的 **ROCm** 生态则服务于它的 GPU。总体来看，AMD 是一个有实力的挑战者：格式押注独特（Block FP16），NPU 硬件面向 Transformer，工具在改进但仍落后，正在 AI PC NPU 市场上与 Intel 和高通激烈竞争。Block FP16 路线值得关注，因为它与低位整数的共识形成对照。如果在质量敏感的端侧负载上，较高精度的块浮点证明更合适，AMD 的押注就会显得有先见之明；如果业界“低位整数加微缩放”的方向胜出，AMD 很可能跟进，XDNA 架构的灵活性也允许它这样做。

## 深入分析：Arm 无处不在的整数基础

作为 IP 授权商，Arm 在量化格局中渗透极广，却往往不为人注意。大量边缘设备以它的设计为基础，因此值得展开。Arm 的主业是授权，不是造芯片（首款自有芯片是 2026 年 3 月发布的 [AGI CPU](https://newsroom.arm.com/news/arm-agi-cpu-launch)，面向数据中心）。它授权 CPU 核心（Cortex-A、Cortex-M）、GPU 设计（Mali）和 NPU IP（Ethos），由芯片厂商（包括联发科、三星和许多较小的厂商）集成到自己的 SoC 中。因此，Arm 与量化有关的设计选择会传导到全球很大一部分边缘设备。**Ethos** NPU 系列坚定地以整数为核心：**Ethos-U** microNPU（Ethos-U55、U65、U85）面向微控制器级 tinyML，使用 INT8，并越来越多地使用 INT4，与 Cortex-M CPU 搭配，在微瓦到毫瓦级功耗预算内完成常开传感、关键词识别和简单视觉任务；**Ethos-N** NPU 面向能力更强的边缘设备。Arm 有意让 Ethos 只支持整数（不支持 FP16），体现了从 tinyML 到中端场景效率优先的取向：对这些功耗受限的设备来说，整数量化不是可选项，而是基础。Arm 的 **Cortex-M** CPU 运行 **CMSIS-NN**（Arm 优化的神经网络核函数库），是大量 tinyML 应用的底座。Arm 的 CPU 核心也越来越多地加入 AI 加速指令（可伸缩向量扩展 SVE，以及更新的可伸缩矩阵扩展 SME，后者直接在 CPU 上加速量化推理的矩阵乘法）。Arm 的工具包括 **Vela** 编译器（把量化网络映射到 Ethos-U），以及更重要的 **KleidiAI**，即一个手工优化的 AI 微核函数库（含 INT4/INT8 量化矩阵乘法核函数）。Arm 把它集成到主流框架（LiteRT、ExecuTorch、llama.cpp、MediaPipe）中，让量化推理在各处的 Arm CPU 上都跑得快，而不必由每个开发者重新优化。KleidiAI 具有战略意义，因为它借助开发者已在使用的框架，把随处可见的 Arm CPU 变成合格的量化推理引擎。几乎每部手机、每台边缘设备都有 Arm 核心，Arm 要确保端侧量化 AI 在这些核心上运行良好。Arm 的总体贡献是*边缘整数量化的基础*：它的 INT8/INT4 IP 和核函数支撑着从 tinyML 到中端的量化推理。Arm 不追求格式种类，也不出货自己的边缘芯片，但凭借无处不在的覆盖，它以整数为核心的量化立场成了事实上的基础，整个边缘生态都建立在它之上。

## 深入分析：华为受限但有实力的技术栈

华为的量化技术有实力，但走向在很大程度上由地缘政治决定，要如实讲述就必须两方面都谈。技术上，华为是移动 NPU 的早期领先者：Kirin 970（2017 年）的 NPU 采用寒武纪 IP，是首批专用移动神经网络加速器之一，与苹果首代 Neural Engine 同期。此后华为自行研发 **DaVinci** 架构，用于 Kirin 移动 SoC 和 **Ascend** AI 加速器（覆盖边缘到数据中心）。DaVinci NPU 支持 INT8、INT4 和 FP16。华为自行开展量化研究，并通过 **HiAI** 移动 SDK、**CANN**（Compute Architecture for Neural Networks）工具包和 **MindSpore** 深度学习框架（华为对标 PyTorch/TensorFlow 的方案）提供量化工具。美国出口管制限制中国获得 NVIDIA 最强的芯片，Ascend 因此在中国定位为 AI 训练和推理的 NVIDIA 国产替代方案，是中国本土 AI 硬件生态中具有战略意义的一环；要让模型适配可用的芯片，量化也相应重要。**地缘政治造成的割裂**是决定性的约束：美国制裁限制华为使用先进代工制程（影响芯片竞争力）和接入西方软件生态，同时也限制西方采用华为的工具。结果是，这套量化技术栈有实力，在中国国内生态（MindSpore/Ascend/CANN）中地位稳固，却与其他厂商共用的全球 PyTorch/ONNX/LiteRT 生态基本分离。在量化格局中，华为代表一条部分脱钩的平行路线：它在自己的生态内开发和部署端侧与数据中心的量化 AI，手机上用整数格式，数据中心用 FP8、MXFP4 和 HiF8；但受地缘政治形势所限，它的全球影响力有限，西方能获取的能力文档也有限。因此，关于华为当前具体能力的置信度低于其他厂商（⚠️）。华为的情况也提醒我们，量化格局与整个半导体行业一样，正日益受到地缘政治脱钩的影响，这一趋势关系到标准化（第 15 章）和未来走向（第 14 章）。

## AI PC 的 NPU 之战及其对量化的影响

有一个横跨多家厂商的动向值得单独讨论，即 Intel、AMD 和高通之间的 **AI PC NPU 竞争**（苹果则是垂直整合的另一选择），由 Microsoft 的 Copilot+ PC 规范（NPU 算力 40 TOPS 以上）催化而来。这场三方竞赛推动 NPU 算力快速提升：Intel 从 11 TOPS 到 50 TOPS，AMD 达到 60 TOPS，高通凭 Snapdragon X2 从 45 TOPS 到 80–85 TOPS。对本数据库而言，更重要的是它带动了对*量化工具*的大力投入，有了这些工具，NPU 才能真正用起来。Copilot+ 功能（端侧语言模型、图像生成、实时字幕）在 NPU 上运行的是**量化**模型，所以 NPU 之战也是量化工具之战：Intel 的 OpenVINO、AMD 的 Ryzen AI SW/Quark，以及高通的 AIMET/QNN/AI Hub，都在比拼谁能让自家 NPU 上的端侧量化推理更容易、更快。竞争推动三家改进量化支持（LLM 用 INT4 仅权重量化，视觉用 INT8，FP8 正在兴起）和工具，整个生态随之受益；AI PC 也由此成为手机之外端侧量化推理的又一主要场景。对量化的意义在于，PC 的内存和功耗预算都比手机大，可以运行更大的端侧量化模型（4 位下 7–13B 级）。因此在内存需求大的负载上，AI PC 是比手机更强的端侧 AI 平台，而 NPU 之战会让发挥这一优势所需的工具快速成熟。这是端侧量化 AI 前沿从手机向 PC 的重要扩展，三家厂商正在争夺领先。

## tinyML 层级：极端边缘的量化

最后，还有一个涉及上述多家厂商的层级值得一提：**tinyML**，即极低功耗的极端边缘（微控制器、常开传感器、可穿戴设备），量化在这里最关乎存亡。Arm（Ethos-U、Cortex-M、CMSIS-NN）提供占主导的 IP，但这一层级也包括许多较小厂商的专用芯片，以及 tinyML 软件生态（TensorFlow Lite for Microcontrollers、ExecuTorch 和厂商工具）。在这里，模型必须装进 KB 到 MB 级的片上 SRAM，并在微瓦到毫瓦级的功耗预算内运行。因此，量化到 INT8（并越来越多地用 INT4，最简单的任务甚至用二值或三值）不是一种优化，而是模型得以存在的前提。在权衡空间中（第 07 章），这一角对准确率较为宽容，对能耗极其敏感。tinyML 应用（关键词识别、唤醒词、异常检测、简单手势和活动识别、预测性维护）依靠电池或能量采集供电，持续运行量化模型，量化还常与大幅度的模型架构优化和剪枝配合使用。第 02 章和第 04 章介绍的二值/三值和 4 位以下研究，最适合在这一层级落地量产：任务足够简单，能承受准确率损失；能耗预算紧张，极端量化也就值得。Arm 以整数为核心的 IP 在这里占主导，但参与的厂商确实很多。与 LLM 竞赛相比，它处在量化前沿的另一极：为简单任务追求极致效率，而不是设法装下大模型。tinyML 层级和 LLM 层级合起来，框定了边缘量化的全部范围：从 1 位唤醒词检测器到 4 位的数十亿参数语言模型，用的都是同一套核心量化原理，只是在准确率与效率的权衡上取点不同。

## 跨厂商总对比表

以下是七家厂商的汇总（另列出第 08–10 章的领先厂商作为参照）：

| 厂商 | NPU / 芯片 | 精度支持 | 主要工具 | 工具成熟度 | 目标市场 | 独特立场 |
|---|---|---|---|---|---|---|
| 苹果 | Neural Engine + GPU/CPU 加速器 | 2 位（自有模型）、INT4、INT8、调色板量化（palettization）、FP8、FP16 | Core AI、Core ML、MLX | 高 | 自有设备 | 全栈；2 位 QAT |
| 高通 | Hexagon | INT2–16、FP8、FP16 | AIMET、QNN、AI Hub、Modular | 高 | 移动 + PC/汽车/XR | 广度 + 研究 |
| 联发科 | NPU 990 / 1090 | BitNet、INT4–16、FP8、FP16 | NeuroPilot、LiteRT | 中 | 移动（价位覆盖广） | 集成 LiteRT |
| 三星 | Exynos NPU | INT8、INT4、FP16 | ENN SDK | 中 | 自有设备 + Exynos | 垂直整合 |
| Google | Tensor、Edge TPU、Coral NPU | 以 INT8 为核心、INT4；Gemma 4 用 2 位 | LiteRT（参考工具链）、AI Edge | 高 | 移动 + 嵌入式 | 参考工具链和开放 QAT 模型 |
| NVIDIA | Jetson Thor（GPU + 张量核心） | INT8、INT4、FP8、FP4 | TensorRT / Edge-LLM | 很高 | 机器人/边缘服务器 | 工具 + 格式领先 |
| Intel | Core Ultra NPU 5 | INT8、INT4、FP8、FP16 | OpenVINO、Neural Compressor | 很高 | AI PC、边缘 | 开放、可移植的工具 |
| AMD | Ryzen AI（XDNA 2） | INT4、INT8、BF16、Block FP16 | Ryzen AI SW、Quark | 中 | AI PC | 押注 Block FP16 |
| Arm | Ethos IP、Cortex-M | INT8、INT4 | Vela、KleidiAI、CMSIS-NN | 中 | tinyML 到中端（IP） | 无处不在的整数 IP |
| 华为 | Ascend、Kirin（DaVinci） | INT8、INT4、FP16；Ascend 950 增加 FP8、MXFP4、HiF8 | HiAI、CANN、MindSpore | 中 | 中国 + 边缘 | 垂直整合 |

![AI PC / 边缘 NPU 峰值 TOPS](../assets/charts/11_aipc_npu_tops.png)

这张 AI PC NPU TOPS 柱状图（厂商宣称值，阅读时应保持第 04 章所说的怀疑态度）显示了 PC 市场 NPU 算力的快速提升：Intel 为 50 TOPS，AMD 最高 60 TOPS，高通 Snapdragon X2 为 80–85 TOPS，全部超过 Copilot+ 的 40 TOPS 门槛。但要记住，TOPS 作为跨厂商指标几乎没有用处；对真实的端侧负载而言，*量化工具和内存带宽*比峰值数字更重要。

## 汽车边缘 AI：跨厂商的战场

汽车是日益重要的边缘 AI 量化战场，涉及多家厂商，值得单独讨论。车内 AI 包括感知（为 ADAS 和自动驾驶处理摄像头、雷达、激光雷达数据）、座舱监测（驾驶员注意力、乘员检测），以及越来越多的生成式座舱助手，全部在端侧运行，并受功耗、散热、延迟和*安全*的严格约束。算力和功耗预算决定了量化不可或缺，但安全关键属性（第 07 章）又让它格外棘手：量化后的感知模型不能在罕见但关键的目标上退化（即公平性与罕见样本问题），车规级验证也远比消费级严格。参与竞争的厂商包括 **NVIDIA**（Drive 平台，高端自动驾驶的性能领先者，拥有完整的 TensorRT 量化技术栈）、**高通**（Snapdragon Ride）、**联发科**（与 NVIDIA 合作）、**Intel/Mobileye**（Mobileye 的 EyeQ 芯片运行深度量化的感知网络，在车用视觉模型量化上积累深厚）和其他多家厂商。其中 Mobileye 高度依赖量化，尤其值得注意：它的 EyeQ SoC 以低精度运行感知网络，并达到车规级可靠性，背后是在安全关键型视觉量化上的多年积累。汽车量化的难处很特别：边缘的严格约束使量化成为必需，安全要求又使激进量化充满风险，厂商只能采用保守且经过详尽验证的方案（通常是 INT8 加 QAT，而不是激进的 8 位以下）。随着汽车加入生成式座舱 AI，第 05 章的端侧 LLM 量化技术也会进入汽车，并接受同样严格的安全验证。因此，汽车是一个高风险场景，量化权衡在这里处理得很保守；在这个市场上，NVIDIA 靠工具领先，Mobileye 和高通靠汽车专长，彼此竞争。

## 横跨各厂商的开源量化工具

还有一个普遍现实需要强调：大量实际的量化工作是在*开源、厂商中立*的工具中完成的。这些工具横跨上述所有厂商，这个共享层的重要性不亚于任何一家厂商的技术栈。Hugging Face 生态（transformers，以及集成 bitsandbytes、GPTQ、AWQ、HQQ 等的量化后端）、llama.cpp/GGUF、ONNX Runtime、Apache TVM 和 PyTorch 量化流程（包括面向边缘的 ExecuTorch），才是多数开发者实际用来量化模型的工具。它们通过后端、委托和执行提供程序支持*多家*厂商的硬件。Intel 的 Neural Compressor 和 OpenVINO、Arm 的 KleidiAI 也值得一提：它们出自厂商，却在各种硬件上都有用。有了这个开源共享层，量化*方法*（第 05 章）基本与厂商无关，用 GPTQ 或 AWQ 量化的模型原则上可以面向多家厂商的芯片；而*部署*到具体 NPU 时，就要由厂商专用工具（QNN、Core ML、NeuroPilot、TensorRT、OpenVINO）接手。因此，许多开发者的实际流程是：先用厂商中立的开源工具量化（或下载预量化模型），再通过厂商运行时，或通过带有相应后端的可移植运行时（ONNX Runtime、LiteRT），部署到目标硬件。量化方法中立，部署则因厂商而异。正因为有这种分层，*交换*格式和量化算子语义的标准化（第 15 章）才如此重要；也正因如此，没有哪家厂商的工具能涵盖量化的全貌：厂商专用层都建立在开源共享层这个共同基础之上。在多极格局中，这个共享层起到统一作用，部分抵消了厂商专用技术栈造成的碎片化。

## 地缘政治与量化生态的割裂

与整个半导体行业一样，量化格局日益受地缘政治影响。这关系到生态的结构，需要明确讨论。美国对华先进芯片和制造设备出口管制造成了部分**割裂**：华为（Ascend、MindSpore、CANN）和其他中国厂商正在建设本土 AI 软硬件生态，与西方的 PyTorch/ONNX/NVIDIA 生态部分脱钩。量化在其中的作用更加突出，既帮助模型适配制裁之下国内能用的、不那么先进的芯片，也帮助模型适配正在开发的 NVIDIA 国产替代加速器。这种割裂对量化有几方面影响。第一，形成了平行的工具生态（MindSpore/CANN 与 PyTorch/ONNX），两边的量化方法和标准可能逐渐分化，使标准化局面更加复杂（第 15 章）。第二，量化在中国的战略重要性上升，成为在受制裁约束的硬件上最大限度发挥 AI 能力的手段。第三，量化格局不再是单一的全球生态，而是日益分成两个部分分离的生态：西方生态（本数据库大部分内容的关注对象）和平行发展的中国本土生态，两者交流有限。要看到全貌，就必须关注中国本土生态，包括华为 Ascend、其他国产 AI 芯片，以及在这些芯片上构建的模型。它在量化领域举足轻重且不断壮大，只是在本数据库主要依据的西方可获取文献中不那么显眼。地缘政治是一股结构性力量，影响着量化研究与部署在何处发生，而且很可能继续增强，使格局不仅在技术上，也在地缘政治上更加多极。

## 代工、制程与物理基础

上述所有厂商背后都有一个共同因素：**代工与制程**。它决定 NPU 能效，进而决定量化的实际价值。NPU 能效取决于制造工艺（制程越小，每次运算的能耗越低），能否使用先进制程（台积电（TSMC）和三星最先进的工艺）关系到竞争力。苹果、高通、联发科、NVIDIA、AMD 和 Google（通过 TSMC）都能使用先进制程，NPU 能效因此较高；三星有自己的代工厂；华为使用先进制程受制裁限制，芯片竞争力受到影响。制程与量化相互作用：量化减少了搬运和计算的位数，由此省下的能耗会与更好制程省下的能耗叠加，两者针对的都是制约边缘 AI 的能耗预算。物理基础还决定内存带宽（Roofline 模型中真正起约束作用的因素，见第 06 章）：内存技术（LPDDR5X、LPDDR6，以及部分设计采用的封装内内存）及其集成方式影响量化权重的流式读取速度，而对内存受限的 LLM 解码来说，性能正取决于此。因此，三星、SK 海力士（SK Hynix）和美光（Micron）这些存储厂商，以及 SoC 厂商的内存集成选择，都关系到量化的价值。在以量化为主的分析中，物理基础这一层容易忽视，但量化收益正是在它之上实现的：更好的制程和更快的内存会放大量化的好处，而各厂商获得它们的机会并不均等，部分原因就在于地缘政治。

## 谁领先哪个市场：细分概览

把厂商分析归入细分市场，多极格局就更清楚了。**旗舰手机**市场的领先者是高通、苹果和联发科（第 08–10 章），三星和 Google（Tensor）作为整合型终端厂商，兼用自家和合作伙伴的芯片。**AI PC** 市场是 Intel、AMD 和高通之争（苹果的 Mac 则是整合型的另一选择），各家 NPU 算力都推到 50–85 TOPS，并在量化工具上竞争。在**机器人、嵌入式和边缘服务器**市场，NVIDIA（Jetson）凭全套量化技术栈在性能上领先，基于 Arm 的方案和其他方案占据低功耗细分市场。**tinyML/微控制器**市场由 Arm 的 IP（Ethos、Cortex-M、CMSIS-NN、KleidiAI）主导，芯片生态则由多家厂商构成。在**汽车**市场，NVIDIA、高通、Mobileye/Intel 等在安全约束下竞争。在**中国国内市场**，华为（Ascend/Kirin）和其他本土厂商引领一个部分脱钩的生态。在**跨厂商工具**方面，NVIDIA（TensorRT）、Intel（OpenVINO/Neural Compressor）、Google（LiteRT）和开源生态（Hugging Face、llama.cpp、ONNX Runtime）提供横跨各种硬件的方法和运行时。由此可以看出为何没有一家厂商能全面主导：边缘 AI 市场其实是许多个市场，约束各不相同（功耗、安全、成本、性能），领先者也各不相同，只靠共同的量化基线（INT8、INT4 仅权重量化）联系在一起。多极格局不是走向整合的过渡状态，它反映的是边缘 AI 需求本身的多样，从微瓦级传感器到汽车感知再到 AI PC 都有。量化则是服务所有这些市场的共同技术，按各细分市场的约束做相应调整。

## 新兴与周边厂商

在十家主要厂商之外，还有一些新兴和周边的参与者值得简要介绍（初创公司详见第 13 章）。**基于 RISC-V** 的 AI 加速器正在兴起，提供开放指令集的选择；已有多家厂商以 RISC-V 核心构建 NPU，对开源硬件生态和中国本土生态可能具有重要意义。**云服务商**的自研推理芯片（AWS Inferentia、Google 用于云端的 TPU、Microsoft 的 Maia）以数据中心为主，但它们采用的格式和方法会影响量化生态。**专业 AI 加速器公司**（部分见第 13 章）开发定制芯片，量化立场各具特色（原生低位宽、存内计算、块浮点）。**传统嵌入式/DSP 厂商**（Texas Instruments、NXP、Renesas 等）在微控制器和应用处理器中集成 NPU，面向工业和汽车边缘，运行 INT8 量化模型。算上这些长尾厂商，以及 RISC-V 和云端芯片的发展，量化格局比十家主要厂商所展现的还要广阔，并且随着新进入者开发 AI 芯片而不断扩大。它们的共同点是都靠量化让 AI 满足功耗、成本和内存约束。从最大的厂商到最小众的加速器，整个多极边缘 AI 格局都以量化为通用的使能技术。无论指令集、细分市场或地缘政治阵营如何，边缘 AI 芯片离开量化就无法发挥能力。因此本章的每一家厂商，以及今后的每一个新进入者，都必须有自己的量化方案；本数据库也因此把量化视为连接整个边缘 AI 硬件格局的纽带。

## 存内处理：共同的前沿

上述厂商中有几家（存储厂商三星和 SK Hynix），连同多项研究工作，正在探索**存内处理（PIM）**，它与量化有重要交集（承接第 06 章关于存内计算的讨论）。PIM 把计算放到存储阵列内部或旁边，针对的是在边缘 AI 功耗中占主导的数据搬运能耗（第 06 章所说的能耗不对称）。三星已展示 HBM-PIM 和 LPDDR-PIM 产品，用于加速 AI 中内存受限的矩阵乘法。这种方法与量化天然契合：一方面，PIM 的存内计算本身精度有限（模拟计算或近存计算的准确度受限），适合与低位宽量化搭配；另一方面，PIM 的核心价值是避免搬运权重，与量化减少每个权重的字节数互为补充。具体到内存受限的 LLM 解码，PIM 解决的正是量化所针对的瓶颈（从内存搬运权重），因此 PIM 与激进的权重量化可以叠加，有望大幅降低端侧生成的能耗和延迟。PIM 目前大体仍处于研究和早期产品阶段（🟡→🔴），尚未成为主流，还面临集成复杂度、编程模型和模拟精度限制等难题。但它是几家主要厂商（尤其是存储厂商三星和 SK Hynix）都在投入的共同前沿，与量化针对同一个数据搬运问题，只是 PIM 从硬件层面入手，量化从数值表示层面入手。如果 PIM 走向成熟，超低精度量化就不只是有益，而会成为必需（存内计算的物理基础本来就是低精度的），量化与存储技术的协同设计也会更加紧密。存储厂商参与其中具有战略意义：推动量化前沿的不只有 SoC/NPU 厂商，还有存储行业，后者从存储与计算边界的另一侧发力。

## 开发者面对的跨厂商现实

开发者常常要同时面向多家厂商的硬件，一个应用可能既要在 iPhone 上运行，又要在采用 Snapdragon 和联发科芯片的 Android 手机以及 AI PC 上运行。对他们来说，多极格局是一个实际难题，也决定了量化在实践中的做法。现实是，一个量化模型如果不逐家适配，很少能在所有目标上都达到最佳部署效果。交换格式碎片化（第 06 章）、原生精度支持各异、运行时由厂商专用，这些因素意味着要覆盖整个市场只有两条路：要么面向可移植运行时（LiteRT、ONNX Runtime），由它屏蔽厂商差异，代价是损失一些性能；要么为每家厂商分别维护量化版本和部署路径。许多开发者出于务实考虑，为了覆盖面选择可移植运行时（LiteRT 配合厂商委托或加速器可广泛覆盖 Android 设备，ONNX Runtime 配合执行提供程序可覆盖许多目标）。他们也清楚，要在每台设备上获得最高性能就得做厂商专用调优，但不可能负担得起对每个目标都这样做。预量化模型生态有所帮助：对 LLM 来说，下载 GGUF 或厂商优化过的模型（来自 Qualcomm AI Hub，或 LiteRT 版 Gemma 模型），就能省去量化工作。但跨厂商的现实没有改变：碎片化格局让必须覆盖多种硬件的开发者付出实实在在的额外成本。标准化工作（第 15 章）和可移植运行时因此很有价值，有了它们，无力为十套不同量化技术栈分别优化的开发者才能应对多极格局。给跨厂商开发者的实用建议是：以可移植运行时和标准量化方案（INT8、INT4 仅权重量化）作为公约数，接受单设备性能不如厂商专用优化，把厂商专用调优留给价值最高的目标。这是对多极现实的务实适应，用峰值性能换取覆盖面。

## Mobileye：专注汽车视觉量化的厂商

Mobileye（与 Intel 有关联的公司）是一家高度依赖量化的专业厂商，多数综述都忽略了它，值得单独简要介绍。Mobileye 设计 **EyeQ** 系列汽车视觉 SoC，为全球很大一部分汽车提供 ADAS 和自动驾驶感知能力。它的业务从根本上依赖于在车内以低功耗、低成本运行复杂的感知神经网络，这就意味着推理必须深度量化。Mobileye 为达到车规级可靠性而量化视觉网络，已有数十年积累。它在自研 EyeQ 芯片上以 INT8（在安全允许时用更低位宽）运行这些网络，并完成汽车行业要求的安全验证。这是量化领域中独特而未受足够重视的一角：消费类厂商竞相追逐激进格式的前沿，Mobileye 优先考虑的则是在汽车行业的规模上实现*可靠、经过验证、成本合理*的量化视觉。在这里，量化如果导致罕见目标识别失败，就可能危及安全（第 07 章的公平性与罕见样本问题，在此后果最为严重）。Mobileye 在专用芯片上采用保守且经过详尽验证的量化，这种做法是安全关键型量化部署的范例。从搭载 EyeQ 芯片的车辆数量看，它也是全球规模最大的量化视觉推理部署之一。把 Mobileye 纳入本章，图景才算完整：量化格局远不止消费级 LLM 和手机竞赛，还延伸到安全关键型汽车感知，那里的规范和优先级不同，对量化的依赖却同样彻底。Mobileye 也提醒我们，一些要求最高、风险最大的量化推理部署并不在引人注目的消费级 AI 领域，而是在汽车感知领域，运行在定制芯片上，那里的约束条件使消费类厂商惯用的激进量化并不合适。

## 综述：多极化的量化格局

纵观全部十家厂商（本章七家加上苹果、高通、联发科），可以看出几个规律。**INT8 已经普及，INT4 仅权重量化也接近普及**：每家有分量的厂商都支持这两种量产基线。**工具上的领先地位集中**在 NVIDIA（TensorRT）、Intel（OpenVINO/Neural Compressor）和 Google（LiteRT）手中，它们提供的是参考工具链；移动 SoC 厂商（高通、苹果、联发科）则在已出货的移动芯片上领先。**格式前沿（FP8、FP4/MX）由 NVIDIA 引领**，移动厂商跟进。**独特的押注**让各家有所区别：苹果的调色板量化、AMD 的 Block FP16、Arm 无处不在的整数 IP、Google 的参考工具链、NVIDIA 的格式领导力。最后，**这确实是一个多极格局**：没有一家厂商在所有维度上领先；AI PC 市场是三方 NPU 竞争（Intel、AMD、高通），移动市场是三强争逐（高通、联发科、苹果），嵌入式和 tinyML 领域则以 Arm IP 为基础。对任何构建量化边缘 AI 的人来说，实际后果是目标平台碎片化，只靠共同的 INT8/INT4 基线统一。这正是第 15 章的标准化工作（ONNX、MX 格式、MLIR）重要的原因；芯片和工具如此多样，第 06 章的协同设计准则（在实际目标硬件上验证）也因此不可或缺。

还有两点观察。第一，**芯片领先者与工具领先者之间有明确分工**：移动 SoC 厂商（高通、苹果、联发科、三星、Google Tensor、华为）在消费级芯片出货量上领先，工具和格式领先者（NVIDIA、Intel、Google LiteRT）则在决定量化做法的软件和格式上领先，两个群体只有部分重叠。NVIDIA 少见地在两方面都领先（在其与数据中心相邻的领域内）；Google 也不寻常，工具（LiteRT）领先，芯片却表现平平。这种分工意味着，提升量化技术水平既需要芯片厂商的硬件，也需要工具厂商的软件：格式领先者把前沿往前推，出货量大的厂商随后大规模部署。第二，**各家的实现仍然多极，格式却在趋同**：OCP 微缩放格式由这些厂商几乎全体共同支持（第 04 章），是难得的跨厂商共识。由此看来，芯片和工具虽将继续多极并存，数值格式却可能走向统一，从而降低碎片化带来的成本。对面临跨厂商现实的开发者来说，这是最有希望的信号。读者可以记住几条长期有效的结论：INT8/INT4 是每家厂商都支持的通用基线；工具领先地位和芯片出货规模掌握在不同厂商手中；格式前沿由 NVIDIA 和 OCP 联盟引领；格局的多样性是长期特征，反映了边缘 AI 确实多样的需求，从 tinyML 传感器、汽车感知、AI PC 到旗舰手机，都由按各细分市场约束调整过的量化来满足。

## 对总数据库的贡献

本章向总数据库（第 16 章）贡献十余个条目：三星、Google（及 LiteRT、Edge TPU、Gemini Nano）、NVIDIA（及 TensorRT、Jetson）、Intel（及 OpenVINO、Neural Compressor）、AMD（及 Ryzen AI、Quark）、Arm（及 Ethos、KleidiAI）、华为（及 Ascend、HiAI、CANN），以及上文提到的周边专业厂商（汽车视觉领域的 Mobileye）。它们与第 08–10 章的苹果、高通、联发科条目一起，构成总数据库中芯片厂商和框架部分的主干，涵盖从 tinyML IP、AI PC NPU 到边缘 GPU 的各类边缘 AI 芯片及其量化工具，也支撑着跨厂商分析，第 16 章会把这部分分析汇总成一张去重后的总表。完整的汇总条目见第 16 章，均附成熟度和置信度标记，并在本数据库各章之间做了去重和交叉引用。

---

*下一章：[12 — 学术研究格局](./12-academia.md)*
