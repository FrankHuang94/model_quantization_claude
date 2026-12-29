# 16. 竞争与研究总数据库

> 中文译文，仅供参考；如与英文版有出入，以[英文原文](../../sections/16-master-database.md)为准。

<!-- -->

> **本章范围。** 本章汇总本参考资料讨论过的所有实体，包括芯片厂商、IP 供应商、框架与工具、量化方法、数值格式、标准、基准测试、研究实验室和初创公司，经过去重和分类，并标注成熟度与置信度。完整表格（114 个实体）列在分析之后，机器可读版本见 [`/assets/data/master_database.csv`](../../assets/data/master_database.csv)。本章既是全书的索引，也是跨章节的综述：各章细节在此汇成一张可以检索的地图。

## 如何使用本数据库

总数据库是一张去重后的总表，收录本参考资料中所有重要实体，采用统一的字段结构（说明见 [`SCHEMA.md`](../../assets/data/SCHEMA.md)）。每个实体包含以下字段：

- **类别**：顶层分类（芯片厂商、IP 供应商、框架、方法、格式、标准、基准测试、研究实验室、初创公司、模型系统）。
- **技术侧重**：该实体在量化方面的着力点。
- **精度支持**：硬件已发布或支持的精度，或方法、格式所针对的精度。
- **成熟度**：🟢 已量产 / 🟡 仅 SDK 可用 / 🔴 仅研究。
- **关键差异点**：用一句话说明它与同类的区别。
- **来源置信度**：证据依据（官方规格、SDK 文档、论文、新闻报道、推断、推测性），方法见第 17 章。
- **章节索引**：深入讨论该实体的章节。

CSV 是权威版本，可以重新生成；下文的表格是它的渲染视图。数据库有两种用法：一是作为**索引**，查找任意实体及其所在章节；二是作为**对比地图**，按类别、成熟度和精度纵览全局。

## 数据库概览

![总数据库：各类别实体数量](../assets/charts/16_entity_by_category.png)

114 个实体的类别分布如图所示。数量最多的是**方法**（28 个，即第 02–05 章的量化技术）、**初创公司**（23 家，即第 13 章的商业格局）和**框架**（23 个，即第 05–11 章的工具），其次是**研究实验室**（14 个，第 12 章）和**芯片厂商**（10 家，第 08–11 章），模型系统（6 个）、格式、标准、基准测试和 IP 供应商数量较少。2026 年 12 月更新新增 22 个实体，其中 5 个反映的是同一项进展：由训练方自己以低精度发布的模型，它们与 Apple Intelligence 一起归入模型系统类。这一分布既体现了本参考资料的结构，也体现了整个领域的面貌：方法（算法）丰富，商业生态（初创公司和框架）颇具规模，研究力量（实验室）集中，芯片一侧的参与者（芯片厂商）边界清晰。方法和初创公司占多数，说明量化既是技术上很深的领域（方法众多），也是商业上活跃的领域（公司众多）；格式和标准数量较少，则反映出数值格式层与标准化层已经走向整合（第 04、15 章）。

![各芯片厂商精度支持热力图](../assets/charts/16_precision_heatmap.png)

这张热力图把第 08–11 章中各厂商的精度支持细节汇总到一处，覆盖十家厂商（包括本数据库归为 IP 供应商的 Arm，不包括 Mobileye），与第 06 章的热力图使用同一份数据文件。**INT8** 得到普遍支持，**FP16** 接近普遍（Arm 的 microNPU 只支持整数，Google 为部分支持）。**INT4** 支持面很广。十家中有六家列出 **FP8**：高通、苹果、联发科、NVIDIA、Intel 和华为。再往下，各厂商开始分化：高通列出 INT2；联发科有三值模式；苹果发布了 2 位模型，却没有公开硬件细节；NVIDIA 和华为列出 FP4。横线表示厂商未披露支持情况，不能等同于不支持。

## 跨领域分析：成熟度分布

**成熟度分布**是分析整个数据库的重要视角。114 个实体中，78 个为 🟢 已量产，包括芯片厂商（全部已有芯片出货）、框架（均为实际部署的工具）、生产级方法（INT8、4 位仅权重量化）、主要研究实验室（其方法已投入使用）和商业化的初创公司（产品已经部署）。另有 28 个为 🟡 仅 SDK 可用，包括新兴方法（QuIP#、AQLM、SpQR、旋转类方法、HQQ、TurboQuant、BitNet）、PrismML 的三值模型、Core AI，以及处于较早阶段的初创公司。8 个为 🔴 仅研究，包括 LLM-QAT，历史方法（BinaryConnect、XNOR-Net、Deep Compression），IEEE P3109 标准草案，以及尚未大量出货就已失败或重启的初创公司（Rain、Untether、Mythic）。与 7 月版相比，MXFP4 和 OCP MX 标准从 🟡 升为 🟢，BitNet 从 🔴 升为 🟡；低位宽 KV 缓存方法从 🟢 降为 🟡，因为论文中的 2–4 位版本并不是生产系统实际运行的版本。这一分布与领域的结构吻合：庞大的生产核心（成熟方案和已出货的厂商）、正在兴起的中间层（趋于成熟的前沿），以及研究前沿（激进方法和新型硬件）。成熟度标记是数据库最重要的分析维度，因为它记录了本参考资料始终强调的生产与研究之别：哪些现在就能部署，哪些只是验证过、还不能部署。

## 跨领域分析：置信度谱系

**来源置信度**的分布同样能说明问题。依据为**官方规格**和 **SDK 文档**的实体（芯片厂商公开的能力、开放的工具）置信度最高，属于有文档记载的事实。依据为**论文**的实体（方法和研究实验室）在*论断*层面置信度高（经过同行评审），但成熟度不一，一篇论证充分的论文完全可能仍处于仅研究阶段。依据为**新闻报道**的实体（初创公司）置信度较低，因为初创公司的信息变化快，而且往往来自公司自述。依据为**推断**的实体（苹果的内部细节、三星和华为较少披露的细节、Mobileye）明确带有不确定性。置信度与成熟度相互独立：仅研究的方法可以有很高的论文置信度，已量产芯片厂商的内部细节也可能只是推断。要正确解读数据库，必须同时看这两个维度，这些标记体现的正是第 17 章明文规定的求证规范。数据库的价值取决于如实对待证据：它区分已知的（官方规格、SDK 文档）、宣称的（论文、新闻报道）和推导的（推断），而不是把所有内容说得同样确定。

## 把各类别看作一个技术栈

这些类别不是平铺的清单，而是一个**技术栈**，这样看才能看清生态的结构。最底层是**芯片厂商**和 **IP 供应商**（执行量化模型的芯片），以及**格式与标准**（芯片所实现的数值类型和互操作规范）。其上是**框架**（把量化模型映射到芯片上的编译器、运行时和工具包）和**方法**（生成量化模型的算法）。**研究实验室**提出方法，并影响芯片设计；**初创公司**从商业上切入技术栈的特定层；**基准测试**衡量整体；**模型系统**（Apple Intelligence、Gemma 4、gpt-oss）则是各层共同支撑的最终产品。底部是芯片与格式，中间是工具与方法，研究和商业贯穿其间，基准测试负责度量，产品位于顶端，114 个实体就这样相互关联。这种分层看法也与第 13 章的 AI 基础设施技术栈视角一致。

```mermaid
flowchart TD
    PROD["模型系统 · 6<br/>Apple Intelligence · Gemma 4 · gpt-oss …"] --> METH
    subgraph MID["方法与工具"]
        METH["方法 · 28<br/>GPTQ · AWQ · QuIP# · BitNet …"]
        FW["框架 · 23<br/>TensorRT · Core ML · LiteRT · llama.cpp …"]
    end
    METH --> FW
    FW --> BASE
    subgraph BASE["芯片、格式与标准"]
        CHIP["芯片厂商 · 10 + Arm IP"]
        FMT["格式与标准<br/>FP8 · MX · ONNX"]
    end
    LABS["研究实验室 · 14"] -. 提出方法，影响芯片 .-> METH
    LABS -.-> CHIP
    STARTUP["初创公司 · 23"] -. 商业切入各层 .-> CHIP
    STARTUP -.-> FW
    BENCH["基准测试 · MLPerf · lm-eval"] -. 衡量整体 .-> FW
    style BASE fill:#e9f7f4
    style MID fill:#e9f2fb
    style PROD fill:#eaf6ee
```

由此可见，数据库的分类并非随意划定，而是反映了生态的分层结构。最有启发的用法是逐层查看：有哪些芯片、哪些格式、哪些工具、哪些方法，谁在研究，谁在商业化，如何度量，最终产出什么。

## 整个数据库的精度支持规律

把 114 个实体的精度支持字段放在一起看，可以得到整个领域的精度全貌。**INT8** 是数据库中最常见的精度，所有芯片厂商和多数框架都支持它（主要的例外是 4 位权重方法），印证了它作为通用基线的地位。其次是 **INT4/W4**，出现在芯片厂商、大语言模型（LLM）量化方法和框架中，是端侧大语言模型的主力精度。**FP16/BF16** 见于各类硬件，用作高精度基线。**4 位以下精度**（W3、W2、1.58 位、二值）集中在方法和研究实验室两类（算法及其提出者），但如今也出现在芯片厂商类别中（高通、联发科、苹果），更能说明问题的是，它还出现在模型系统中（苹果的端侧模型、Gemma 4）。**低位宽浮点精度**（FP8、FP4/MXFP4/NVFP4）见于芯片厂商、推理服务框架和已发布的模型。INT8 普遍、INT4 广泛、4 位以下和低位宽浮点集中在前沿，这一汇总视图用数量印证了全书对精度格局的定性描述：生产精度（INT8、INT4）得到广泛支持；更低的精度（INT2、FP4）在训练和部署由同一机构掌控时已进入生产，在其他场合仍很少见。因此，跨类别阅读精度字段，就能从数据本身看出精度格局的结构。它与各章叙述相符，也是一次有用的交叉核对：数据库的汇总视图与细节视图是一致的。

## 地理与地缘政治分布

按地理位置梳理数据库中的实体（依据第 11–13 章），可以看出生态的全球格局。**芯片厂商**分布在美国（NVIDIA、Intel、AMD、Google、苹果、高通，总部多设于美国）、东亚（台湾的联发科、韩国的三星、中国大陆的华为）和英国（Arm）。**研究实验室**以北美为中心（MIT、Berkeley、UW/CMU、Cornell、Meta、Google、Microsoft），欧洲（IST Austria、ETH Zurich，以及 Qualcomm AI Research 在欧洲的团队）和东亚（KAIST/SNU、清华大学）也有重要贡献。**初创公司**分布在美国（d-Matrix、EnCharge、SiMa.ai、Mythic、Quadric、PrismML、Latent AI、Femtosense、Together、Fireworks）、欧洲（西班牙的 Multiverse，以及 Axelera、Pruna、Embedl）、以色列（Hailo）和亚洲（Kneron、Nota）。这一分布表明，整个生态**以美国为中心，但确实是全球性的**。地缘政治分化（第 11 章）也体现在其中：华为自成体系；中国本土实体收录不足，因为它们在本数据库所依据的西方可获取来源中能见度较低，这一局限将在下文说明。从地理视角可以得出三点：量化是全球共同推进的领域；美国在芯片和研究两方面都领先，但都没有垄断；地缘政治因素（中美部分脱钩）是真实的结构性特征。不过，要还原全局，还须注意数据库偏重西方来源，中国本土生态的收录规模低于其实际体量。地理视角让这一局限更加明显，第 17 章的方法说明也对此作了交代。

## 数据库的统计概要

几项汇总统计可以简要刻画数据库。114 个实体中，68% 为 🟢 已量产，说明这个领域已有庞大的部署核心；其余分属 🟡 仅 SDK 可用（新兴前沿）和 🔴 仅研究（激进前沿和历史上的极端方法）。从置信度看，芯片厂商和框架类实体以官方规格/SDK 文档为主（有文档记载），方法和研究实验室类实体以论文为主（经过同行评审），初创公司类实体以新闻报道为主（公司自述，置信度较低），置信度分布与类别对应。从类别规模看，方法（28）、初创公司（23）和框架（23）占主导，其次是研究实验室（14）和芯片厂商（10），模型系统、格式、标准、基准测试和 IP 供应商都是个位数。这些数字勾勒出的领域技术含量高（方法众多）、商业活跃（初创公司和框架众多）、由研究驱动（实验室众多），并建立在明确的芯片基础之上（十家芯片厂商）。它是一个成熟的多元生态，而不是狭窄的技术小圈子。用数字来概括，边缘 AI 量化拥有庞大的生产核心、活跃的前沿、丰富的方法、可观的商业生态，以及集中却遍布全球的研究群体。它已从部署工程中的一个小分支，成长为 AI 的核心领域，有多方力量参与。

## 数据库的遗漏与局限

有必要如实说明数据库的**局限与遗漏**。它*有代表性，但并不穷尽*：量化方法不止 28 种（许多变体和较新的方法没有单列），初创公司不止 23 家（在中国以及大量种子轮公司中尤其如此），研究实验室也不止 14 个。选取时看重*影响力和知名度*（讨论最多、影响最大的实体），而不是完整性。数据库还*偏重西方来源*：除华为外，中国本土生态在西方可获取的来源中能见度较低，因此收录不足；加上地缘政治分化（第 11 章），一整个平行生态只得到很少的覆盖。数据库是*某一时点的快照*，初创公司的信息（融资、状态）和有关前沿格式的说法都会过时。*成熟度和置信度标记*虽经仔细核定，仍含有判断成分，例如仅 SDK 可用与已量产之间、论文与推断之间，界限并不总是分明。这些局限并不损害数据库的价值，作为一张有代表性、按知名度取舍、如实标注的地图，它很好地完成了任务；但不宜把它当作完整或权威的普查结果。它是*有用的地图*，不是*完整的图集*，说明其局限也是全书求证规范的一部分。读者应把它当作了解领域面貌和主要实体的指南，它足够全面，但并非详尽的名录；对变化较快的细节（初创公司融资、前沿格式的状态），应查阅最新来源；对收录不足的中国本土生态，应补充专门的中国来源。

## 把数据库用作决策工具

数据库的定位不只是参考资料，还是**决策工具**，下面举几个用例。做**采购**决策时（边缘 AI 产品选用哪种芯片），可以借助芯片厂商条目和精度热力图，把产品的精度需求（视觉用 INT8，大语言模型用 INT4，看重吞吐量时用 FP8 和 FP4）与各厂商的支持情况对应起来，并用成熟度和置信度标记，为已披露的能力与推断的能力赋予不同权重。做**方法选择**决策时（某项部署采用哪种量化方法），可以根据方法条目的成熟度（生产还是研究）、精度和技术侧重挑选合适的方法，即第 05 章给出的指引在此有了索引。确定**研究方向**时（把研究重点放在哪里，或如何跟踪领域动态），可以借助研究实验室条目和未解决问题地图（第 14 章），了解谁在做什么。做**投资或竞争**决策时，可以使用初创公司条目、其融资情况与所处阶段，以及竞争地图。如果目的是**学习**，可以顺着章节索引找到相应的深入内容。数据库经过分类、标注和交叉引用，并且可以重新生成，因而能支持上述各种用途。对本参考资料的读者来说，它是解决实际决策问题的工具，而不只是供查阅的目录。这正是数据库的最终目的：把全书的详尽细节变成一张可以据以行动的地图，从采购、方法选择、研究方向到投资，支持边缘 AI 量化方面的实际决策。

## 用数据库印证全书主题

数据库还可以用来检验：全书的跨章节主题是否以具体实体为依据，而非抽象论断。**协同设计主题**（第 06 章）体现在横跨算法与硬件边界的实体上：MX 格式（既是量化技术，又是硬件数值格式）、Qualcomm AI Research（研究影响芯片）、MIT HAN Lab（协同设计方法），以及针对 Transformer 优化的神经网络处理器（NPU），如 AMD XDNA2 的硬件原语。**产学融合主题**（第 12 章）体现在具有双重角色的实体上（Qualcomm AI Research、Google、Meta FAIR），也体现在与高校并列的企业研究实验室上（Microsoft、Meta）。**硬件领先于软件主题**（第 04、06 章）体现在精度热力图上（手机芯片的 INT2 和三值模式领先于第三方软件），也体现在前沿方法上（仍处于仅研究阶段，有待投入生产）。**商品化主题**（第 13 章）体现在开源框架（bitsandbytes、llama.cpp、ONNX Runtime）和被收购的初创公司（Neural Magic、Deci）上。**多极格局主题**（第 11 章）体现在十家芯片厂商和众多框架上，没有哪一家在所有维度上都占优。贯穿全书的**生产与前沿主题**体现在成熟度分布上（庞大的生产核心、正在兴起的中间层、研究前沿）。各主题都能落到具体实体上，说明全书的综述并非空谈，而是从实际格局中提炼而来：主题出自实体，数据库就是核实之处。读者如果对本参考资料的任何跨章节论断存疑，都可以到数据库中查看体现该论断的实体。数据库因此也是全书的证据支柱：定性综述在这里与具体数据对照，并证明二者一致。

## 从数据库进入各章细节

数据库还可以用作**进入全书细节的索引**：每个实体的章节索引列都指向详细讨论它的位置，因此数据库是查找任何主题完整论述的入口。例如，对 GPTQ 感兴趣的读者可以在方法类别中找到它，看到它已量产、精度为 W4/W3，再按索引到第 05 章阅读完整论述（误差补偿机制、GPTQ 与 AWQ 的对比、工作流程图）。对高通感兴趣的读者可以在芯片厂商类别中找到它，看到它支持的精度很广，再到第 09 章了解 Hexagon 的演进、AIMET，以及研究、芯片与工具之间的循环。有了这一索引功能，数据库就是使用本参考资料的自然起点：读者不必从头读到尾，可以先在数据库中找到感兴趣的实体，再跳到相应的详细内容。它既适合自上而下的读者（先通过类别和图表纵览全局，再深入感兴趣的实体），也适合自下而上的读者（先找到具体实体，再了解其背景和关联）。数据库与 README 的目录一起，构成本参考资料的主要导航手段，让一份篇幅很长、章节众多的文档变得便于浏览和查询。除了分析和决策，总数据库还承担导航作用，因而是全书的关键一章：它把各部分连为一体，使之真正可以当作参考资料使用，而不只是一份可读的文档。

## 合并后的总表

下面是去重后的完整总表，按类别编排，类别内按字母顺序排列。“章”列给出主要章节，“置信度”列给出主要的来源依据。完整的字段说明，以及包含全部字段（子类别、代表产出和完整章节交叉引用）的机器可读版本，见 [CSV](../../assets/data/master_database.csv) 和 [SCHEMA.md](../../assets/data/SCHEMA.md)。


### 与 2026 年 7 月版相比的变化

| 变化 | 实体 |
|---|---|
| 新增：由模型方自己以低精度发布的模型 | Gemma 4 QAT、gpt-oss、Kimi K2 Thinking、DeepSeek-V4、Nemotron 3 |
| 新增：如今日常使用的工具 | GPTQModel、LLM Compressor、NVIDIA Model Optimizer、TorchAO、Core AI、Modular |
| 新增：方法、格式与标准 | TurboQuant、LLM-QAT、EfficientQAT、NVFP4、HiF8、IEEE P3109 |
| 新增：公司与实验室 | PrismML、Quadric、OctoAI、Apple ML Research、NVIDIA Research |
| 更正归属 | KIVI（出自 Rice University，而非清华大学）；LLM-QAT（出自 Meta，而非 Microsoft） |
| 更正状态 | Hailo、Modular 和 Deeplite 被收购；Untether AI 关闭；Rain AI 名存实亡；Mythic 重新获得融资 |
| 删除 | 缺乏依据的吞吐量和准确率数字 |

<!-- BEGIN GENERATED TABLE -->

### 芯片厂商（chipmaker，10）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **AMD** | Ryzen AI XDNA2 的 Block FP16 | INT4, INT8, BF16, BlockFP16 | 🟢 | 押注 Block FP16，并提供 Transformer 硬件原语 | Ryzen AI 400（XDNA 2，最高 60 TOPS） | 官方规格 | 11 |
| **Apple** | ANE 与 GPU/CPU 加速器；2 位量化感知训练（QAT） | W2（自有模型）, INT4, INT8, palettized 1-8bit, FP8, FP16 | 🟢 | 大规模发布 2 位权重；硬件细节不透明 | A20 Pro 和 M6（Dual 16-core Neural Engine） | 官方规格、推断 | 08 |
| **Google** | Tensor SoC、Edge TPU 与 Coral NPU | INT8, INT4 | 🟢 | 参考工具链与开放的 QAT 模型 | Tensor G6；Gemini Nano；Coral NPU 设计 | 官方规格、推断 | 11 |
| **Huawei** | 昇腾（Ascend）950 低位宽浮点与麒麟（Kirin）NPU | INT4, INT8, FP16, FP8, MXFP4, HiF8 | 🟢 | 自有 HiF8 格式；中国本土技术栈 | Ascend 950PR（Atlas 350）；CANN；MindSpore | 新闻报道、推断 | 11 |
| **Intel** | Core Ultra NPU 与 OpenVINO | INT8, INT4, FP8, FP16 | 🟢 | 工具开放、可移植；执行路径由运行时决定 | NPU 5（Core Ultra Series 3） | 官方规格 | 11 |
| **MediaTek** | 带三值模式的 NPU 与 KV 缓存压缩 | BitNet 1.58-bit, INT4, INT8, INT16, FP8, FP16 | 🟢 | 首款支持 BitNet 的手机 NPU；与 LiteRT 深度集成 | Dimensity 9500（NPU 990）；9600 Pro（NPU 1090） | 官方规格 | 10 |
| **Mobileye** | 量化的车载感知 | INT8 | 🟢 | 安全关键型量化视觉 | EyeQ SoC | 推断 | 11 |
| **NVIDIA** | Jetson GPU 与张量核心的 FP4/FP8 | INT8, INT4, FP8, FP4 | 🟢 | 工具与格式的引领者 | Jetson Thor（T5000/T4000）；NVFP4 | 官方规格 | 11 |
| **Qualcomm** | Hexagon NPU 多精度支持与微切片 | INT2, INT4, INT8, INT16, FP8, FP16 | 🟢 | 手机端公开的格式清单最全；拥有 Modular | Snapdragon 8 Elite Gen 6 / Extreme Gen 6；X2 Elite | 官方规格 | 09 |
| **Samsung** | Exynos NPU 与存内处理（PIM）研究 | INT8, INT4, FP16 | 🟢 | 芯片、内存与终端垂直整合 | Exynos 2600（32K MAC）；Exynos 2700（40K MAC） | 新闻报道、推断 | 11 |

### IP 供应商（ip-vendor，1）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **ARM** | Ethos IP 与 KleidiAI 整数计算核函数（kernel） | INT8, INT4 | 🟢 | 遍布边缘端的整数 IP | Ethos-U85；KleidiAI；CMSIS-NN | SDK 文档 | 11 |

### 框架（framework，23）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **AI Engine Direct (QNN)** | NPU 编译与部署 | INT2, INT4, INT8, FP8, FP16 | 🟢 | Hexagon 底层部署 SDK | QNN SDK | SDK 文档 | 09 |
| **AIMET** | 基于 DFQ 和 AdaRound 的训练后量化（PTQ）、QAT 与混合精度 | INT4, INT8, INT16 | 🟢 | 内置高通自研的 DFQ/AdaRound 方法 | AIMET 开源版 | SDK 文档 | 09 |
| **Apache TVM** | 跨厂商量化编译器 | INT8, INT4 | 🟢 | 基于 BYOC、自动调优的量化 | TVM | SDK 文档 | 06 |
| **bitsandbytes** | 为 transformers 库提供即插即用的 INT8/NF4 | INT8, NF4 | 🟢 | 易上手的大语言模型量化库 | bitsandbytes | SDK 文档 | 05 |
| **Core AI** | 生成式模型的转换与压缩 | INT4, INT8, FP4, FP8, palettized | 🟡 | 自 iOS 27 起与 Core ML 并存；PTQ 与 QAT 集于一库 | coreai-torch；coreai-opt | SDK 文档 | 08 |
| **Core ML / coremltools** | 调色板量化（palettization）、线性量化与联合压缩 | INT8, INT4, 1-8bit palettize | 🟢 | 针对 ANE 调优的码本调色板量化 | coremltools | SDK 文档 | 08 |
| **ExecuTorch** | PyTorch 边缘部署 | INT8, INT4 | 🟢 | PyTorch 原生边缘量化 | ExecuTorch 1.0（2025 年 10 月）至 1.7 | SDK 文档 | 06 11 |
| **GGUF k-quants** | 分层混合位宽分块量化 | 2-8 bit | 🟢 | 本地大语言模型的主流分发格式 | llama.cpp | SDK 文档 | 05 |
| **GPTQModel** | GPTQ 与 AWQ 量化工具包 | W2-W8 | 🟢 | AutoGPTQ 的后继项目，持续维护 | GPTQModel 7.x | SDK 文档 | 02 05 |
| **LiteRT (TFLite)** | 移动端量化的参考工具链 | INT8, INT4, mixed 2/4/8-bit | 🟢 | 奠定移动端量化的做法；委托（delegate）架构 | LiteRT；LiteRT-LM | SDK 文档 | 11 |
| **llama.cpp** | CPU/Metal 上的 GGUF 推理 | 2-8 bit | 🟢 | 本地大语言模型的主流运行时 | llama.cpp；团队 2026 年加入 Hugging Face | SDK 文档 | 05 |
| **LLM Compressor** | 面向 vLLM 推理服务的量化 | W4, W8A8, FP8, NVFP4 | 🟢 | 一个工具涵盖 GPTQ、AWQ、SmoothQuant 与 KV 方案 | llm-compressor 0.16 | SDK 文档 | 02 05 |
| **MLC-LLM** | 跨平台大语言模型部署 | W4 | 🟢 | 基于 TVM 的通用大语言模型部署 | MLC-LLM | SDK 文档 | 06 |
| **MLX** | 分组低位宽量化与端侧微调 | INT4, lower | 🟢 | 统一内存原生的大语言模型框架 | mlx-lm | SDK 文档 | 08 |
| **Modular (MAX / Mojo)** | 跨厂商核函数与推理引擎 | W4, FP8 | 🟢 | 2026 年 7 月被高通收购 | MAX；Mojo | 新闻报道 | 09 13 |
| **NeuroPilot** | INT8/INT4 量化与生成式 AI SDK | INT4, INT8 | 🟢 | APU 部署与大语言模型优化 | NeuroPilot Gen-AI SDK | SDK 文档 | 10 |
| **NVIDIA Model Optimizer** | NVFP4、FP8 与 INT4 的 PTQ 和 QAT | INT4, INT8, FP8, NVFP4 | 🟢 | NVFP4 参考量化工具 | Model Optimizer | SDK 文档 | 11 |
| **ONNX Runtime** | 可移植的量化执行 | INT8, INT4 | 🟢 | 通过执行提供程序部署量化模型 | ONNX Runtime | SDK 文档 | 06 |
| **OpenVINO / Neural Compressor** | 跨硬件量化工具包 | INT2, INT3, INT4, INT8, FP8 | 🟢 | 开放且不绑定框架的量化 | OpenVINO 2026 与 NNCF；Neural Compressor 3.10 | SDK 文档 | 11 |
| **Qualcomm AI Hub** | 面向骁龙（Snapdragon）的自动优化与编译 | INT4, INT8 | 🟢 | 易用的模型优化服务 | AI Hub | SDK 文档 | 09 |
| **TensorRT / TensorRT-LLM** | 最成熟的量化推理栈 | INT8, INT4, FP8, NVFP4 | 🟢 | 性能参考工具链 | TensorRT-LLM；TensorRT Edge-LLM | SDK 文档 | 11 |
| **TorchAO** | PyTorch 原生量化与 QAT | W1-W8, FP8 | 🟢 | 为 ExecuTorch 提供量化模型 | torchao | SDK 文档 | 06 |
| **vLLM** | 高吞吐量化推理服务 | W4, W8A8, FP8, NVFP4, MXFP4 | 🟢 | GPTQ/AWQ/FP8 推理服务核函数 | vLLM | SDK 文档 | 05 |

### 方法（method，28）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **AdaRound** | 可学习舍入的 PTQ | INT4, INT8 | 🟢 | 优化输出误差，而非权重误差 | AdaRound（高通） | 论文 | 02 03 |
| **AQLM** | 加性多码本矢量量化 | W2, W3 | 🟡 | 用加性码本实现 2 位 | AQLM 论文 | 论文 | 05 |
| **AWQ** | 激活值感知的权重缩放 | W4 | 🟢 | 保护显著权重；核函数无需重排 | AWQ 论文；LLM Compressor（AutoAWQ 2025 年停止维护） | 论文 | 05 |
| **BinaryConnect** | 二值权重与直通估计器（STE） | binary | 🔴 | 首次引入 STE | BinaryConnect | 论文 | 02 |
| **BitNet b1.58** | 量化原生三值训练 | 1.58-bit | 🟡 | 从头训练三值模型；可在联发科 NPU 990 上运行 | BitNet b1.58 2B4T（24 亿参数） | 论文 | 04 05 10 |
| **BRECQ** | 分块重建 PTQ | INT4 | 🟡 | 以逐块重建实现 INT4 | BRECQ | 论文 | 02 |
| **Data-Free Quantization (DFQ)** | 跨层均衡与偏差校正 | INT8 | 🟢 | 免校准 INT8 | DFQ（高通） | 论文 | 02 03 |
| **Deep Compression** | 剪枝、码本量化与 Huffman 编码 | codebook | 🔴 | 奠基性的压缩流水线 | Deep Compression（Han） | 论文 | 02 |
| **EfficientQAT** | 先逐块、后端到端的 QAT | W2-W4 | 🟡 | 让 2 位 QAT 的成本可以承受 | EfficientQAT | 论文 | 05 |
| **GPTQ** | 带误差补偿的仅权重 PTQ | W4, W3 | 🟢 | 基于 Hessian 矩阵的一次性 4 位权重量化 | GPTQ 论文；GPTQModel；LLM Compressor | 论文 | 05 |
| **HAWQ** | Hessian 感知的混合精度 | mixed | 🟡 | 依据曲率分配位宽 | HAWQ（Berkeley） | 论文 | 03 12 |
| **HQQ** | 免校准的快速量化 | W4, W3, W2 | 🟡 | 数分钟完成的无数据量化 | HQQ 发布版本 | SDK 文档 | 05 |
| **I-BERT** | 纯整数 Transformer 推理 | INT8 | 🟡 | 整数版 GELU/softmax/layernorm | I-BERT | 论文 | 02 03 |
| **KIVI/KVQuant** | KV 缓存量化 | KV 2-4 bit | 🟡 | 2–4 位下键逐通道、值逐 token 量化 | KIVI/KVQuant 论文 | 论文 | 05 |
| **LLM-QAT** | 借助自蒸馏的无数据 QAT | W4A8, KV4 | 🔴 | 首个面向大语言模型的 QAT 方案，涵盖 KV 缓存 | LLM-QAT（Meta） | 论文 | 05 12 |
| **LLM.int8()** | 离群值分解的混合精度 | W8A8 | 🟢 | 离群值走 FP16 路径，实现无损 INT8 | bitsandbytes | 论文 | 05 |
| **LSQ** | 步长可学习的 QAT | low-bit | 🟢 | 可学习的量化步长 | LSQ | 论文 | 02 03 |
| **Marlin** | 快速 4 位 GPU 核函数 | W4A16 | 🟢 | 接近最优的 4 位矩阵乘法核函数 | Marlin（IST Austria） | SDK 文档 | 05 |
| **NF4/QLoRA** | 非均匀 4 位量化与适配器微调 | W4 | 🟢 | NormalFloat4 与单 GPU 微调 | QLoRA 论文与 bitsandbytes | 论文 | 05 |
| **OmniQuant** | 可学习的等价变换 | W4A4, W4 | 🟡 | 可学习的缩放与截断 | OmniQuant 论文 | 论文 | 05 |
| **QuaRot/SpinQuant** | 借助旋转实现 W4A4 | W4A4 | 🟡 | 旋转使整数 4 位激活值成为可能 | QuaRot/SpinQuant 论文 | 论文 | 05 |
| **QuIP#** | 旋转与 E8 格码本 | W2, W3 | 🟡 | 快速 2 位训练后方法中效果最好 | QuIP# 论文 | 论文 | 05 |
| **SmoothQuant** | 激活值离群值迁移 | W8A8 | 🟢 | 把激活值中的离群值迁移到权重 | SmoothQuant 论文 | 论文 | 05 |
| **SpQR** | 离群值稀疏隔离 | ~3.5-bit | 🟡 | 以稀疏离群值实现近乎无损的 4 位以下量化 | SpQR 论文 | 论文 | 05 |
| **SqueezeLLM** | 稠密加稀疏的大语言模型量化 | W3, W4 | 🟡 | 基于敏感度的非均匀量化 | SqueezeLLM（Berkeley） | 论文 | 05 12 |
| **TurboQuant** | 旋转加标量量化，失真有界 | KV ~3-4 bit | 🟡 | 无需数据；失真接近最优，有证明 | TurboQuant（ICLR 2026） | 论文 | 05 12 |
| **XNOR-Net** | 权重与激活值均二值化 | binary | 🔴 | ImageNet 规模的二值网络 | XNOR-Net | 论文 | 02 |
| **ZeroQuant** | 逐 token 动态量化、分组与蒸馏 | W8A8, W4 | 🟡 | DeepSpeed 推理服务量化 | ZeroQuant（Microsoft） | 论文 | 02 05 |

### 格式（format，4）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **FP8 (E4M3/E5M2)** | 低位宽浮点 | W8A8 float | 🟢 | 标准 8 位浮点；已用于 2025–2026 年旗舰手机 | OCP FP8 规范 | 官方规格 | 04 |
| **HiF8** | 华为的锥形精度 8 位浮点 | 8-bit float | 🟡 | Ascend 950 上 FP8 的替代格式 | Ascend 950PR | 新闻报道 | 04 11 |
| **MXFP4** | 微缩放块浮点 FP4 | W4A4 float | 🟢 | 每 32 个值共用一个 2 的幂缩放因子的块浮点 FP4 | OCP MX v1.1.0；gpt-oss 权重 | 官方规格 | 04 |
| **NVFP4** | 每 16 个值共用一个 FP8 缩放因子的块浮点 FP4 | W4A4 float | 🟢 | 块比 MXFP4 更小；仅限 NVIDIA；已用于预训练 | Nemotron 3 Super / Ultra | 论文 | 04 05 |

### 标准（standard，3）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **IEEE P3109** | 8 位及更小的机器学习浮点格式 | <=8-bit float | 🔴 | 草案，尚未批准 | P3109 中期报告 | 官方规格 | 15 |
| **OCP MX formats** | 微缩放块浮点标准 | MXFP4, MXFP8, MXINT8 | 🟢 | 跨厂商的 8 位以下格式标准 | OCP Microscaling 规范 v1.1.0（2026 年 10 月） | 官方规格 | 04 15 |
| **ONNX (quantization spec)** | QDQ/QOperator 量化表示 | INT2, INT4, INT8, FP4, FP8 | 🟢 | 跨厂商交换量化模型 | ONNX 量化规范 | SDK 文档 | 15 |

### 基准测试（benchmark，2）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **lm-evaluation-harness** | 大语言模型质量与准确率评估 | any | 🟢 | 大语言模型准确率评估的事实标准 | EleutherAI harness | SDK 文档 | 15 |
| **MLPerf / MLCommons** | 有准确率约束的推理基准测试 | INT8, FP8, INT4 | 🟢 | 在准确率约束下跨厂商比较 | Inference v6.1（Edge Agentic）；Client v2.5 | 官方规格 | 15 |

### 研究实验室（research-lab，14）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **Apple ML Research** | 端侧模型的 2 位 QAT | W2, ASTC 3.56-bit | 🟢 | 公布首个大规模部署的 2 位方案 | 2024–2026 年苹果基础模型报告 | 论文 | 08 12 |
| **Cornell (De Sa)** | 极低位宽理论 | W2, W3 | 🟡 | 非相干性与格码本 | QuIP / QuIP# | 论文 | 12 |
| **ETH Zurich (Hoefler)** | 压缩系统 | W4 | 🟢 | GPTQ 合著方；高性能计算系统 | QuaRot；GPTQ（合著） | 论文 | 12 |
| **Google Research/DeepMind** | INT8 方案、KV 缓存、QAT 模型 | INT8, KV ~3-bit, W2/W4 | 🟢 | 从 INT8 算术到 TurboQuant 和 Gemma QAT | Jacob et al.；TurboQuant；Gemma 4 QAT | 论文 | 12 |
| **IST Austria (Alistarh)** | 严谨的大语言模型压缩与系统 | W4, W3, sparse | 🟢 | GPTQ 与 Marlin 快速核函数 | GPTQ / SpQR / Marlin | 论文 | 12 |
| **KAIST / SNU groups** | 大语言模型离群值与量化 | W4, low-bit | 🟢 | 韩国的大语言模型量化研究 | 离群值处理论文 | 论文 | 12 |
| **Meta (FAIR / Reality Labs)** | QAT、旋转与边缘部署 | W4A4 | 🟡 | SpinQuant 的可学习旋转 | LLM-QAT；SpinQuant；ExecuTorch | 论文 | 12 |
| **Microsoft Research** | 量化原生与推理服务 | 1.58-bit, W8A8 | 🟡 | BitNet 原生低位宽训练 | BitNet；ZeroQuant | 论文 | 12 |
| **MIT HAN Lab** | 效率与算法硬件协同设计 | W4, W8A8 | 🟢 | 协同设计；AWQ、SmoothQuant 与 TinyML | AWQ / SmoothQuant / Deep Compression | 论文 | 12 |
| **NVIDIA Research** | 低精度格式与训练 | FP8, NVFP4 | 🟢 | 完整规模的 NVFP4 预训练 | FP8；NVFP4；Nemotron 3 | 论文 | 11 12 |
| **Qualcomm AI Research** | PTQ 技术发明 | INT4, INT8, low-bit | 🟢 | 发明 DFQ 和 AdaRound | DFQ/AdaRound 论文 | 论文 | 09 12 |
| **Rice University (KIVI)** | KV 缓存量化 | KV 2-bit | 🟡 | 非对称 2 位 KV 缓存 | KIVI（Liu、Hu 等） | 论文 | 12 |
| **UC Berkeley (Keutzer)** | 混合精度与 KV 缓存 | mixed, KV | 🟢 | Hessian 感知的混合精度 | HAWQ / SqueezeLLM / KVQuant | 论文 | 12 |
| **UW/CMU (Dettmers)** | 易用的大语言模型量化工具 | W8, W4 | 🟢 | 借助 bitsandbytes/QLoRA 降低使用门槛 | LLM.int8 / QLoRA / NF4 | 论文 | 12 |

### 初创公司（startup，23）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **Axelera AI** | 存内计算边缘加速器 | INT8 | 🟡 | 欧洲的数字存内计算；已融资超过 4.5 亿美元（$450M） | Metis；Europa | 新闻报道 | 13 |
| **d-Matrix** | 数字存内计算 | low-bit | 🟢 | 数字存内计算，估值 20 亿美元（$2B） | Corsair（2026 年 6 月全面量产） | 新闻报道 | 13 |
| **Deci AI** | 神经架构搜索、量化与编译 | INT8, W4 | 🟢 | AutoNAC 优化（NVIDIA） | AutoNAC；2024 年被 NVIDIA 收购 | 新闻报道 | 13 |
| **Deeplite** | 极低位宽量化 | sub-4-bit | 🟡 | 2025 年被 STMicroelectronics 收购 | Deeplite Neutrino | 新闻报道 | 13 |
| **Embedl** | 嵌入式模型优化 | INT8, INT4 | 🟢 | 嵌入式与边缘部署优化 | Embedl SDK | 新闻报道 | 13 |
| **EnCharge AI** | 模拟存内计算 | low-bit analog | 🟡 | 模拟存内计算的高能效 | EN100（出货情况未证实） | 新闻报道 | 13 |
| **Femtosense** | 利用稀疏性的微型 NPU | INT8, sparse | 🟡 | 超低功耗常开运行 | SPU | 新闻报道 | 13 |
| **Fireworks AI** | 快速大语言模型推理服务 | W4, FP8 | 🟢 | 量化推理服务优化 | Fireworks | 新闻报道 | 13 |
| **Hailo** | INT8/INT4 边缘加速器 | INT4, INT8 | 🟢 | 边缘处理器；2026 年被 Microchip 收购 | Hailo-8/10 | 新闻报道 | 13 |
| **Kneron** | 边缘 AI 芯片 | INT4, INT8 | 🟢 | 可重构边缘 NPU | KL 系列 | 新闻报道 | 13 |
| **Latent AI** | 边缘 MLOps 与量化 | INT8, INT4 | 🟢 | 面向国防和企业的边缘应用 | LEIP | 新闻报道 | 13 |
| **Multiverse Computing** | 基于张量网络的大语言模型压缩 | low-bit | 🟡 | 受量子计算启发的压缩技术 CompactifAI | CompactifAI；宣布 C 轮融资至多 5.7 亿美元（$570M） | 新闻报道 | 13 |
| **Mythic** | 模拟存内计算 | low-bit analog | 🔴 | 2025 年 12 月获 1.25 亿美元（$125M）后重启 | M 系列 | 新闻报道 | 13 |
| **Neural Magic** | 稀疏性与量化 | INT8, W4, sparse | 🟢 | CPU/GPU 稀疏加量化（Red Hat） | LLM Compressor；2024 年被 Red Hat 收购 | 新闻报道 | 13 |
| **Nota AI** | 边缘模型压缩 | INT8, INT4 | 🟢 | 2025 年在 KOSDAQ 上市；Exynos 2600 合作伙伴 | NetsPresso | 新闻报道 | 13 |
| **OctoAI (OctoML)** | 先做基于 TVM 的优化，后做托管推理 | INT8, W4 | 🟢 | 2024 年被 NVIDIA 收购；服务已关闭 | OctoML 平台 | 新闻报道 | 13 |
| **PrismML** | 把开放大语言模型转换为 1 位和三值 | 1-bit, 1.58-bit | 🟡 | 27B 三值模型仅 5.9 GB；自称保留 98.2% | Bonsai 8B/27B；Bonsai 2；Bonsai 2.5 | 新闻报道 | 13 |
| **Pruna AI** | 缓存、剪枝、量化与蒸馏 | INT8, W4 | 🟡 | 开源的综合优化 | Pruna OSS | 新闻报道 | 13 |
| **Quadric** | 可编程 NPU IP | INT4, INT8 | 🟢 | 控制代码与矩阵代码共用一个核；已融资 7200 万美元（$72M） | Chimera GPNPU | 新闻报道 | 13 |
| **Rain AI** | 模拟存内计算 | low-bit analog | 🔴 | 2025 年融资失败后名存实亡 | 模拟存内计算 | 新闻报道 | 13 |
| **SiMa.ai** | 边缘 MLSoC | INT8 | 🟢 | 边缘 MLSoC；估值 14.5 亿美元（$1.45B） | Modalix / MLSoC | 新闻报道 | 13 |
| **Together AI** | 高性价比大语言模型推理服务 | W4, FP8 | 🟢 | 量化推理即服务 | Together inference | 新闻报道 | 13 |
| **Untether AI** | 近存（at-memory）计算 | low-bit | 🔴 | 2025 年 6 月关闭；团队由 AMD 聘用 | runAI | 新闻报道 | 13 |

### 模型系统（model-system，6）

| 实体 | 侧重 | 精度 | 成熟度 | 差异点 | 代表产出 | 置信度 | 章 |
|---|---|---|---|---|---|---|---|
| **Apple Intelligence** | 2 位 QAT 基础模型加 LoRA 适配器；200 亿参数稀疏模型存于闪存 | W2 (2025), KV INT8, embeddings INT4；2026 年版未披露 | 🟢 | 部署规模最大的 2 位大语言模型；专家从闪存加载 | AFM 2025；AFM 3 Core 和 Core Advanced | 论文、官方规格 | 08 |
| **DeepSeek-V4** | 专家用 FP4，其余用 FP8 | FP4, FP8 | 🟢 | 以混合低位宽浮点发布 | DeepSeek-V4-Pro / Flash | 官方规格 | 05 |
| **Gemma 4 QAT** | INT2/INT4 混合权重，INT8 静态激活值 | W2, W4, A8, KV8 | 🟢 | 首个由大型实验室开放的 2 位级检查点 | Gemma 4 E2B/E4B 移动端格式 | 论文、官方规格 | 05 11 15 |
| **gpt-oss** | 在后训练阶段采用 MXFP4 的混合专家（MoE）权重 | MXFP4 | 🟢 | 直接以 4 位原生分发 | gpt-oss-20b / 120b | 官方规格 | 05 |
| **Kimi K2 Thinking** | MoE 权重的 INT4 QAT | INT4 | 🟢 | 原生 INT4，宣称低延迟模式速度达到 2 倍 | Kimi K2 Thinking | 官方规格 | 05 |
| **Nemotron 3 Super / Ultra** | 以 NVFP4 预训练 | NVFP4 | 🟢 | 分别以 4 位训练 25 万亿 / 20 万亿 token | arXiv 2604.12374；2606.15007 | 论文 | 02 14 |

<!-- END GENERATED TABLE -->

## 值得注意的交叉引用与关联

除了按类别查看，实体之间还有几类**跨类别关联**值得注意，它们把整个生态连接起来：

- **从研究到生产的链条。** 一些实体构成了从研究实验室到方法、框架再到芯片的清晰链条：*Qualcomm AI Research* → *DFQ/AdaRound* → *AIMET* → *高通* Hexagon；*MIT HAN Lab* → *AWQ/SmoothQuant* → 推理服务框架（*vLLM*、*TensorRT-LLM*）→ 运行这些框架的芯片；*IST Austria* → *GPTQ/Marlin* → *vLLM*/*TensorRT-LLM*。这些链条展示了研究实验室的成果如何沿技术栈走向部署，也把研究实验室、方法、框架和芯片厂商几个类别连接起来。
- **具有双重角色的实体。** 有些实体身兼数职：*Qualcomm AI Research* 既是企业研究实验室（第 12 章），又是芯片厂商*高通*的一部分（第 09 章）；*Google* 横跨芯片厂商（Tensor）、框架（LiteRT）和研究（奠基性的 INT8 工作）；*Meta FAIR* 是研究实验室，而同属 Meta 的 *ExecuTorch* 是框架。这些双重角色反映了本参考资料强调的两处模糊边界：产业与学术之间，硬件与软件之间。
- **方法与工具的对应。** 方法及其参考实现跨类别配对：*GPTQ* 和 *AWQ*（方法）↔ *GPTQModel*、*LLM Compressor* 和 *Marlin* 核函数；*NVFP4*（格式）↔ *NVIDIA Model Optimizer*；*NF4/QLoRA* ↔ *bitsandbytes*；*GGUF k-quants* ↔ *llama.cpp*。方法好不好用，取决于承载它的工具，因此这些配对对方法的实际影响至关重要。
- **格式对芯片的依赖。** 格式（*FP8*、*MXFP4*）及其标准（*OCP MX*）有赖于芯片（*NVIDIA*、*高通*和 OCP 联盟成员）来实现，格式、标准和芯片厂商三个类别由此相连。
- **收购关系。** 数家初创公司已被现有大厂收购：*Neural Magic* → Red Hat/IBM，*Deci AI* 和 *OctoAI* → NVIDIA，*Deeplite* → STMicroelectronics，*Modular* → 高通，*Hailo* → Microchip。第 13 章所述的整合态势，把初创公司与芯片厂商两个类别连在一起。

由于这些关联，数据库不只是一份平铺的清单，还是一张图：实体之间由研究传承、双重角色、方法与工具配对、格式对芯片的依赖以及收购关系相连，反映出量化生态本来就彼此交织。

## 把数据库看作竞争地图

作为**竞争地图**来读，数据库呈现出几场关键竞争。芯片厂商方面，移动端是高通、苹果、联发科三方角逐，AI PC 是 Intel、AMD、高通三方角逐，NVIDIA 在边缘 GPU 这一细分市场领先，Arm 在 IP 层领先。框架方面，一边是绑定厂商的性能领先者（TensorRT、Core ML、QNN），一边是可移植的开放工具（ONNX Runtime、LiteRT、OpenVINO、TVM）。方法方面，一边是生产中的主力方案（GPTQ、AWQ、GGUF），一边是前沿方法（QuIP#、AQLM、BitNet）。初创公司方面，一边是资金充裕、押注硬件的公司（SiMa.ai、d-Matrix、Axelera），一边是做压缩软件的公司（Multiverse、PrismML、Pruna，以及已被收购的 Neural Magic 和 Deci）。研究实验室方面，有协同设计的领先者（MIT HAN Lab）、系统与压缩的领先者（IST Austria），以及降低使用门槛的领先者（UW/Dettmers）。这张由数据库导出的竞争地图，回答了谁在哪里竞争、如何竞争，把整个量化领域的竞争结构汇于一图。它表明，这个领域在芯片和工具上是多极的（竞争者众多，各细分市场的领先者不同），在方法和格式上则趋于一致（参考方法和 OCP 格式正在成为标准）；活跃的商业层（初创公司）瞄准特定机会，集中的研究群体推动前沿。

## 重新生成与扩展数据库

数据库的设计目标是**可重新生成、可扩展**。[CSV](../../assets/data/master_database.csv) 是唯一的数据源；[图表脚本](../../assets/scripts/16_master_db.py)重新生成汇总图表，[`16_render_table.py`](../../assets/scripts/16_render_table.py) 根据 CSV 重写上文的各张表格。要扩展数据库，可按照[字段结构](../../assets/data/SCHEMA.md)（entity、category、subcategory、technique_focus、precision_support、maturity、key_differentiator、notable_output、source_confidence、section_ref）向 CSV 添加行，再运行这两个脚本。有了这一设计，数据库就能随领域一起更新：出现新方法、新芯片、新初创公司，或融资情况、成熟度发生变化时，只需更新 CSV 并重新生成视图，内容便能保持最新。可重新生成的设计还支持第 14 章所说的长期跟踪，即随着能力推进更新成熟度和置信度标记，对照未解决问题和路线图持续跟踪各实体的进展。因此，数据库不是静态快照，而是一张可维护、可扩展的量化生态地图，CSV 加脚本的设计使它易于保持最新。

## 综述

总数据库把十个类别的 114 个实体合并为一张去重的量化生态地图，并标注成熟度与置信度。它的分布（方法、初创公司和框架是最大的类别）反映出这个领域既有技术深度，又有商业活力；成熟度分布（庞大的生产核心、正在兴起的中间层、研究前沿）与领域结构一致；置信度谱系体现了本参考资料所要求的求证诚实；跨类别关联（从研究到生产的链条、双重角色、方法与工具配对、收购）则显示出生态如何彼此连接。当作技术栈来读，它展示从芯片与格式，经工具与方法，直到产品的分层结构；当作竞争地图来读，它展示各细分市场的竞争；当作索引来读，它能定位任意实体所在的章节。数据库是本参考资料的汇总之处，各章细节在此连成可以检索的整体；以 CSV 为基础、可重新生成的设计，又使它成为一张能跟踪生态演变的活地图。归根结底，它回答的是“在边缘 AI 量化领域，哪些参与者和哪些事物重要”，并以既全面又便于使用的方式组织答案。

## 对总数据库的贡献

本章不新增实体（只汇总第 04–15 章引入的实体），但提供渲染后的表格、汇总图表、跨领域分析和 CSV 导出文件。114 个实体是本参考资料中所有重要实体去重后的并集，见上文表格和 [CSV](../../assets/data/master_database.csv)。

---

*下一章：[17 — 附录：术语表与方法说明](./17-appendix.md)*
