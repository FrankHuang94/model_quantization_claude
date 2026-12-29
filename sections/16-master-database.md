# 16. Master Competitive and Research Database

> **Section scope.** The consolidated database of every entity discussed across this
> reference — chipmakers, IP vendors, frameworks/tools, quantization methods, numeric
> formats, standards, benchmarks, research labs, and startups — deduplicated,
> categorized, and tagged with maturity and confidence. The full table (114 entities)
> follows the analysis, and the machine-readable version is at
> [`/assets/data/master_database.csv`](../assets/data/master_database.csv). This
> section is the reference's index and cross-cutting synthesis: it is where the
> per-section detail becomes a single navigable map.

## How to use this database

The master database is a single deduplicated table of every substantive entity in this reference, with
a consistent schema (documented in [`SCHEMA.md`](../assets/data/SCHEMA.md)). Each entity carries:

- **Category** — the top-level bucket (chipmaker, ip-vendor, framework, method, format, standard,
  benchmark, research-lab, startup, model-system).
- **Technique focus** — what quantization angle it centers on.
- **Precision support** — the precisions it ships/supports (hardware) or targets (method/format).
- **Maturity** — 🟢 production-shipped / 🟡 sdk-limited / 🔴 research-only.
- **Key differentiator** — the one-line distinguishing claim.
- **Source confidence** — the evidence basis (official-spec, sdk-docs, paper, press, inferred,
  speculative), per Section 17's methodology.
- **Section reference** — where the entity is discussed in depth.

The CSV is the authoritative, regeneratable version; the table below is the rendered view. The database
is designed for two uses: as an **index** (find any entity and its home section) and as a **comparative
map** (see the landscape by category, maturity, and precision).

## The database at a glance

![Master database: entity count by category](../assets/charts/16_entity_by_category.png)

The 114 entities distribute across categories as shown: the largest categories are **methods** (28 — the quantization techniques of Sections 02–05), **startups** (23 — the commercial landscape of Section 13) and **frameworks** (23 — the tooling of Sections 05–11), then **research labs** (14 — Section 12) and **chipmakers** (10 — Sections 08–11), with smaller counts of model systems (6), formats, standards, benchmarks and IP vendors. The December 2026 update added 22 entities. Five of them reflect one development: models released at low precision by the lab that trained them, which now join Apple Intelligence in the model-system category. This distribution reflects the reference's structure and the field's shape: a rich
method landscape (the algorithms), a substantial commercial ecosystem (startups and frameworks), a
concentrated research community (labs), and a defined set of silicon players (chipmakers). The
predominance of methods and startups shows that quantization is both a deep technical field (many
methods) and an active commercial one (many companies), while the smaller counts of formats and
standards reflect the consolidation of the numeric-format and standardization layers (Sections 04, 15).

![Precision-support heatmap across chipmakers](../assets/charts/16_precision_heatmap.png)

The precision-support heatmap across the ten chipmakers consolidates the per-vendor detail of Sections 08–11 into a single view (it includes ARM, filed here as an IP vendor, and leaves out Mobileye). It uses the same data file as the Section 06 heatmap. **INT8** is universal and **FP16** nearly so (Arm's microNPUs are integer-only, and Google's support is partial). **INT4** is broadly supported. **FP8** is listed
by six of the ten: Qualcomm, Apple, MediaTek, NVIDIA, Intel and Huawei. Below that the vendors
diverge: Qualcomm lists INT2, MediaTek a ternary mode, Apple ships 2-bit models without
documenting the hardware, and NVIDIA and Huawei list FP4. A dash means that the vendor has not
disclosed support, which is weaker than saying that support is absent.

## Cross-cutting analysis: maturity distribution

A key analytical view is the **maturity distribution** across the database. Of the 114 entities, 78 are 🟢 production-shipped — the chipmakers (all shipping silicon), the frameworks (all deployed
tooling), the production methods (INT8, 4-bit weight-only), the major research labs (whose methods
shipped), and the commercial startups (whose products are deployed). Another 28 are 🟡 sdk-limited — the emerging methods (QuIP#, AQLM, SpQR, the rotation methods, HQQ, TurboQuant, BitNet), PrismML's ternary models, Core AI, and the earlier-stage startups. Eight are 🔴 research-only — LLM-QAT, the historical methods (BinaryConnect, XNOR-Net, Deep Compression), the draft IEEE P3109 standard, and startups that failed or restarted before shipping in volume (Rain, Untether, Mythic). Since July, MXFP4 and the OCP MX standard moved from 🟡 to 🟢, BitNet from 🔴 to 🟡, and low-bit KV-cache methods from 🟢 to 🟡, because the 2–4-bit versions in the papers are not what production systems run. This distribution maps precisely onto the field's structure: a large production core (the
solved regimes and shipping players), an emerging middle (the maturing frontier), and a research frontier
(the aggressive methods and novel hardware). The maturity tags are the database's most important
analytical dimension because they encode the crucial production-vs-research distinction the whole
reference emphasizes — the difference between what can be deployed today and what is demonstrated but not
yet deployable.

## Cross-cutting analysis: the confidence spectrum

The **source-confidence** distribution is equally telling. The **official-spec** and **sdk-docs**
entities (the chipmakers' disclosed capabilities, the open tooling) are the highest-confidence — these
are documented facts. The **paper** entities (the methods and research labs) are high-confidence for the
*claim* (peer-reviewed) but the maturity varies (a well-supported paper may be research-only). The
**press** entities (the startups) are lower-confidence — startup information changes fast and is often
self-reported. The **inferred** entities (Apple's internals, Samsung's and Huawei's less-disclosed
details, Mobileye) carry explicit uncertainty. This confidence spectrum is orthogonal to maturity (a
research-only method can have high paper-confidence; a production chipmaker can have inferred internals),
and tracking both is essential to reading the database correctly — the tags encode exactly the epistemic
discipline Section 17 formalizes. The database's value depends on this honesty about evidence: it
distinguishes what is known (official-spec, sdk-docs), what is claimed (paper, press), and what is
deduced (inferred), rather than presenting everything as equally certain.

## Reading the categories as a stack

The categories are not a flat list but a **stack**, and reading them as such reveals the ecosystem's
structure. At the bottom are the **chipmakers** and **IP vendors** (the silicon that executes quantized
models) and the **formats/standards** (the numeric types and interoperability specs the silicon
implements). Above them sit the **frameworks** (the compilers, runtimes, and toolkits that map quantized
models onto the silicon) and the **methods** (the algorithms that produce the quantized models). The
**research labs** produce the methods and inform the silicon; the **startups** attack specific layers of
the stack commercially; the **benchmarks** measure the whole; and the **model-systems** (Apple Intelligence, Gemma 4, gpt-oss) are the end products that everything enables. This stacked reading — silicon and formats at
the base, tooling and methods in the middle, research and commerce cutting across, benchmarks measuring,
products on top — is how the 114 entities relate, and it mirrors the AI-infrastructure-stack view of
Section 13.

```mermaid
flowchart TD
    PROD[Model systems · 6<br/>Apple Intelligence · Gemma 4 · gpt-oss …] --> METH
    subgraph MID["Methods & tooling"]
        METH[Methods · 28<br/>GPTQ · AWQ · QuIP# · BitNet …]
        FW[Frameworks · 23<br/>TensorRT · Core ML · LiteRT · llama.cpp …]
    end
    METH --> FW
    FW --> BASE
    subgraph BASE["Silicon, formats & standards"]
        CHIP[Chipmakers · 10 + ARM IP]
        FMT[Formats & standards<br/>FP8 · MX · ONNX]
    end
    LABS[Research labs · 14] -. produce methods, inform silicon .-> METH
    LABS -.-> CHIP
    STARTUP[Startups · 23] -. attack layers commercially .-> CHIP
    STARTUP -.-> FW
    BENCH[Benchmarks · MLPerf · lm-eval] -. measure the whole .-> FW
    style BASE fill:#e9f7f4
    style MID fill:#e9f2fb
    style PROD fill:#eaf6ee
```

The database's categorization is thus not arbitrary but reflects the ecosystem's layered
structure, and navigating it by layer (what silicon, what formats, what tooling, what methods, who
researches, who commercializes, how it's measured, what it produces) is the most illuminating way to use
it.

## Precision-support patterns across the full database

Looking across all 114 entities' precision-support fields reveals the field's precision landscape in
aggregate. **INT8** is the most common precision across the database — supported by every chipmaker and most frameworks (the 4-bit weight methods are the main exception), confirming its status as the universal baseline. **INT4/W4**
is the second-most-common, appearing across the chipmakers, the LLM-quant methods, and the frameworks —
the on-device-LLM workhorse. **FP16/BF16** appears across the hardware (as the high-precision baseline).
The **sub-4-bit precisions** (W3, W2, 1.58-bit, binary) appear concentrated in the method and research-lab
categories (the algorithms and their originators) but now also in the chipmaker category (Qualcomm, MediaTek, Apple) and, most tellingly, in the model systems (Apple's on-device model, Gemma 4). The **low-FP precisions** (FP8, FP4/MXFP4/NVFP4) appear across chipmakers, serving frameworks and released models. This aggregate precision view — INT8 universal, INT4 broad, sub-4-bit and low-FP
concentrated at the frontier — is the database's quantitative confirmation of the precision landscape the
reference has described qualitatively throughout: the production precisions (INT8, INT4) are broadly
supported, and the lower precisions (INT2, FP4) are in production where one organisation controls both training and deployment, and rare elsewhere. Reading the precision fields across categories is thus a
way to see the precision landscape's structure from the data itself, and it matches the per-section
narrative — a useful cross-check that the database's aggregate view is consistent with its detailed one.

## The geographic and geopolitical distribution

Mapping the database entities geographically (drawing on Sections 11–13) reveals the ecosystem's global
structure. The **chipmakers** span the US (NVIDIA, Intel, AMD, Google, Apple, Qualcomm — mostly US-
headquartered), East Asia (MediaTek in Taiwan, Samsung in Korea, Huawei in China), and the UK (ARM). The
**research labs** center on North America (MIT, Berkeley, UW/CMU, Cornell, Meta, Google, Microsoft) with
strong European (IST Austria, ETH Zurich, Qualcomm AI Research's European presence) and East Asian (KAIST/
SNU, Tsinghua) contributions. The **startups** span the US (d-Matrix, EnCharge, SiMa.ai, Mythic, Quadric, PrismML, Latent AI, Femtosense, Together, Fireworks), Europe (Multiverse in Spain, Axelera, Pruna, Embedl),
Israel (Hailo), and Asia (Kneron, Nota). This distribution shows a **US-centered but genuinely global**
ecosystem, with the geopolitical bifurcation (Section 11) visible in Huawei's separate positioning and the
under-representation of Chinese domestic entities (which are less visible in the Western-accessible sources
this database draws on, a limitation noted below). The geographic view underscores that quantization is a
globally-pursued field, that the US leads in both silicon and research but does not monopolize either, and
that the geopolitical dimension (the partial US-China decoupling) is a real structural feature. For a
complete map, the database's Western-source bias means the Chinese domestic ecosystem is under-represented
relative to its actual size — a limitation that the geographic view makes explicit and that Section 17's
methodology note addresses.

## A statistical summary of the database

Some aggregate statistics characterize the database concisely. Of the 114 entities: 68% are 🟢 production-shipped, reflecting a field with a large deployed core; the remainder split between 🟡
sdk-limited (the emerging frontier) and 🔴 research-only (the aggressive frontier and historical extreme
methods). By confidence: the chipmaker and framework entities are predominantly official-spec/sdk-docs
(documented), the method and research-lab entities predominantly paper (peer-reviewed), and the startup
entities predominantly press (self-reported, lower-confidence) — a confidence distribution that tracks the
category (hardware/tooling documented, methods peer-reviewed, startups press-reported). By category size:
methods (28), startups (23) and frameworks (23) dominate, followed by research labs (14) and chipmakers (10), with the model-systems, formats, standards, benchmarks and IP vendors in single digits. These
statistics paint a field that is deeply technical (many methods), actively commercial (many startups and
frameworks), research-driven (many labs), and built on a defined silicon base (ten chipmakers) — a mature,
multi-faceted ecosystem rather than a narrow technical niche. The statistical view is a useful high-level
characterization: quantization for edge AI is, by the numbers, a field with a large production core, an
active frontier, a rich method landscape, a substantial commercial ecosystem, and a concentrated but
global research community — the quantitative signature of a field that has grown from a deployment-
engineering niche into a central, multi-stakeholder area of AI.

## What the database omits and its limitations

Intellectual honesty requires stating the database's **limitations and omissions**. It is *representative,
not exhaustive*: the method landscape includes more than 28 methods (many variants and newer methods are
not individually listed), the startup landscape includes more than 23 companies (especially in China and
the long tail of seed-stage companies), and the research community includes more than 14 labs. The
selection favors *impact and prominence* (the entities most discussed and most consequential) over
completeness. The database also has a *Western-source bias*: the Chinese domestic ecosystem (Huawei aside)
is under-represented because it is less visible in the Western-accessible sources, and the geopolitical
bifurcation (Section 11) means a whole parallel ecosystem is thinly covered. The *temporal snapshot* nature
means the startup information (funding, status) and the frontier-format claims will age. And the
*maturity/confidence tags*, while carefully assigned, involve judgment (the boundary between sdk-limited
and production-shipped, or between paper and inferred, is not always crisp). These limitations do not
undermine the database's value — as a representative, prominence-weighted, honestly-tagged map it serves
its purpose well — but they should temper any use of it as a complete or definitive census. The database
is a *useful map*, not a *complete atlas*, and stating its limits is part of the epistemic discipline the
whole reference embodies. A user should treat it as a comprehensive-enough guide to the field's shape and
key entities, not as an exhaustive registry, and should supplement it with current sources for
fast-changing details (startup funding, frontier-format status) and with China-specific sources for the
under-represented domestic ecosystem.

## The database as a decision tool

Finally, the database is designed to be a **decision tool**, not just a reference, and a few use cases
illustrate. A **procurement** decision (which silicon for an edge-AI product) can use the chipmaker
entries and the precision heatmap to match a product's precision needs (INT8 for vision, INT4 for LLMs, FP8 and FP4 where throughput matters) to the vendors' support, and the maturity/confidence tags to weight disclosed
versus inferred capabilities. A **method-selection** decision (which quantization method for a deployment)
can use the method entries, their maturity (production vs. research), and their precision/focus to pick
the appropriate method (the Section 05 guidance, indexed here). A **research-orientation** decision (where
to focus research or track the field) can use the research-lab entries and the open-problems map (Section
14) to see who is working on what. An **investment or competitive** decision can use the startup entries,
their funding/stage, and the competitive map. And a **learning** path can use the section references to
navigate to the relevant depth. The database's design — categorized, tagged, cross-referenced, and
regeneratable — supports all these uses, making it a practical tool for the decisions the reference's
audience faces, not just a passive catalog. This decision-tool orientation is the database's ultimate
purpose: to turn the reference's comprehensive detail into an actionable map that supports real decisions
about quantization for edge AI, from procurement to method selection to research orientation to
investment.

## Cross-referencing the database with the reference's themes

The database also serves as a check that the reference's cross-cutting themes are grounded in concrete
entities rather than abstract assertions. The **co-design theme** (Section 06) is instantiated by the
entities that span the algorithm-hardware boundary: the MX formats (both a quantization technique and a
hardware numeric), Qualcomm AI Research (research informing silicon), MIT HAN Lab (co-design methods), and
the transformer-aware NPUs (AMD's XDNA2 hardware primitives). The **industry-academia blurring theme**
(Section 12) is instantiated by the dual-role entities (Qualcomm AI Research, Google, Meta FAIR) and the
corporate research labs (Microsoft, Meta) appearing alongside universities. The **hardware-ahead-of-
software theme** (Sections 04, 06) is instantiated by the precision heatmap (INT2 and ternary modes in phone silicon ahead of third-party software) and the frontier methods (research-only, awaiting production). The **commoditization
theme** (Section 13) is instantiated by the open-source frameworks (bitsandbytes, llama.cpp, ONNX Runtime)
and the acquired startups (Neural Magic, Deci). The **multipolar theme** (Section 11) is instantiated by
the ten chipmakers and the many frameworks, none dominating all dimensions. And the **production-vs-
frontier theme** (throughout) is instantiated by the maturity distribution (a large production core, an
emerging middle, a research frontier). This grounding of the themes in concrete entities is a validation
that the reference's synthesis is not abstract hand-waving but a distillation of the actual landscape — the
themes emerge from the entities, and the database is where one can verify that. A reader skeptical of any
of the reference's cross-cutting claims can consult the database to see the entities that instantiate it,
which is part of the database's value as the reference's evidentiary backbone: it is where the qualitative
synthesis meets the concrete data, and where the two are shown to be consistent.

## Navigating from the database to the depth

A practical note on using the database as an **index into the reference's depth**: every entity's section-
reference column points to where it is discussed in detail, so the database is the entry point for
navigating to any topic's full treatment. A reader interested in, say, GPTQ can find it in the method
category, see its production-shipped maturity and W4/W3 precision, and follow the reference to Section 05
for the full treatment (the error-compensation mechanism, the GPTQ-vs-AWQ comparison, the workflow
diagram). A reader interested in Qualcomm can find it in the chipmaker category, see its broad precision
support, and follow to Section 09 for the Hexagon evolution, AIMET, and the research-silicon-tooling loop.
This index function makes the database the natural starting point for using the reference: rather than
reading linearly, a reader can locate an entity of interest in the database and jump to its depth. The
database thus serves both the top-down user (survey the landscape via the categories and charts, then
drill into entities of interest) and the bottom-up user (find a specific entity, then explore its context
and relationships). Combined with the README's table of contents, the database is the reference's primary
navigation aid, turning a large multi-section document into a navigable, queryable resource. This
navigational role, alongside its analytical and decision-tool roles, makes the master database the
reference's keystone — the section that ties the whole together and makes it usable as a reference rather
than merely readable as a document.

## The consolidated master table

The full deduplicated table follows, organized by category and sorted alphabetically within each. The
"§" column gives the primary section reference; the "Conf." column gives the primary source-confidence
basis. For the complete schema and the machine-readable version with all fields (including subcategory,
notable output, and full section cross-references), see the
[CSV](../assets/data/master_database.csv) and [SCHEMA.md](../assets/data/SCHEMA.md).


### What changed since the July 2026 edition

| Change | Entities |
|---|---|
| Added: models released at low precision by their owner | Gemma 4 QAT, gpt-oss, Kimi K2 Thinking, DeepSeek-V4, Nemotron 3 |
| Added: tools now in everyday use | GPTQModel, LLM Compressor, NVIDIA Model Optimizer, TorchAO, Core AI, Modular |
| Added: methods, formats and standards | TurboQuant, LLM-QAT, EfficientQAT, NVFP4, HiF8, IEEE P3109 |
| Added: companies and labs | PrismML, Quadric, OctoAI, Apple ML Research, NVIDIA Research |
| Corrected attribution | KIVI (Rice University, not Tsinghua); LLM-QAT (Meta, not Microsoft) |
| Corrected status | Hailo, Modular and Deeplite acquired; Untether AI closed; Rain AI defunct; Mythic refinanced |
| Removed | Unsupported throughput and accuracy figures |

<!-- BEGIN GENERATED TABLE -->

### chipmaker (10)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **AMD** | Ryzen AI XDNA2 Block FP16 | INT4, INT8, BF16, BlockFP16 | 🟢 | Block FP16 bet + transformer HW primitives | Ryzen AI 400 (XDNA 2, up to 60 TOPS) | official-spec | 11 |
| **Apple** | ANE + GPU/CPU accelerators; 2-bit QAT | W2 (own model), INT4, INT8, palettized 1-8bit, FP8, FP16 | 🟢 | Ships 2-bit weights at mass scale; opaque hardware | A20 Pro and M6 (Dual 16-core Neural Engine) | official-spec, inferred | 08 |
| **Google** | Tensor SoC + Edge TPU + Coral NPU | INT8, INT4 | 🟢 | Reference toolchain + open QAT models | Tensor G6; Gemini Nano; Coral NPU design | official-spec, inferred | 11 |
| **Huawei** | Ascend 950 low-bit float + Kirin NPU | INT4, INT8, FP16, FP8, MXFP4, HiF8 | 🟢 | Own HiF8 format; China domestic stack | Ascend 950PR (Atlas 350); CANN; MindSpore | press, inferred | 11 |
| **Intel** | Core Ultra NPU + OpenVINO | INT8, INT4, FP8, FP16 | 🟢 | Open portable tooling; runtime-decides | NPU 5 (Core Ultra Series 3) | official-spec | 11 |
| **MediaTek** | NPU with ternary mode + KV-cache compression | BitNet 1.58-bit, INT4, INT8, INT16, FP8, FP16 | 🟢 | First phone NPU with BitNet; deep LiteRT integration | Dimensity 9500 (NPU 990); 9600 Pro (NPU 1090) | official-spec | 10 |
| **Mobileye** | quantized automotive perception | INT8 | 🟢 | Safety-critical quantized vision | EyeQ SoCs | inferred | 11 |
| **NVIDIA** | Jetson GPU+tensor FP4/FP8 | INT8, INT4, FP8, FP4 | 🟢 | Tooling + format leader | Jetson Thor (T5000/T4000); NVFP4 | official-spec | 11 |
| **Qualcomm** | Hexagon NPU broad-precision + micro-tile | INT2, INT4, INT8, INT16, FP8, FP16 | 🟢 | Broadest published format list on phones; owns Modular | Snapdragon 8 Elite Gen 6 / Extreme Gen 6; X2 Elite | official-spec | 09 |
| **Samsung** | Exynos NPU + PIM research | INT8, INT4, FP16 | 🟢 | Vertical integration silicon+memory+devices | Exynos 2600 (32K MAC); Exynos 2700 (40K MAC) | press, inferred | 11 |

### ip-vendor (1)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **ARM** | Ethos IP + KleidiAI integer kernels | INT8, INT4 | 🟢 | Ubiquitous integer IP across edge | Ethos-U85; KleidiAI; CMSIS-NN | sdk-docs | 11 |

### framework (23)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **AI Engine Direct (QNN)** | NPU compile + deploy | INT2, INT4, INT8, FP8, FP16 | 🟢 | Low-level Hexagon deployment SDK | QNN SDK | sdk-docs | 09 |
| **AIMET** | DFQ + AdaRound PTQ + QAT + mixed precision | INT4, INT8, INT16 | 🟢 | Ships Qualcomm's own DFQ/AdaRound methods | AIMET open source | sdk-docs | 09 |
| **Apache TVM** | cross-vendor quant compiler | INT8, INT4 | 🟢 | BYOC autotuned quantization | TVM | sdk-docs | 06 |
| **bitsandbytes** | INT8/NF4 drop-in for transformers | INT8, NF4 | 🟢 | Accessible LLM quantization library | bitsandbytes | sdk-docs | 05 |
| **Core AI** | generative-model conversion and compression | INT4, INT8, FP4, FP8, palettized | 🟡 | Beside Core ML from iOS 27; PTQ and QAT in one library | coreai-torch; coreai-opt | sdk-docs | 08 |
| **Core ML / coremltools** | palettization + linear + joint compression | INT8, INT4, 1-8bit palettize | 🟢 | Codebook palettization tuned for ANE | coremltools | sdk-docs | 08 |
| **ExecuTorch** | PyTorch edge deployment | INT8, INT4 | 🟢 | PyTorch-native edge quantization | ExecuTorch 1.0 (Oct 2025) to 1.7 | sdk-docs | 06 11 |
| **GGUF k-quants** | hierarchical mixed-bit block quant | 2-8 bit | 🟢 | Dominant local-LLM distribution format | llama.cpp | sdk-docs | 05 |
| **GPTQModel** | GPTQ and AWQ quantization toolkit | W2-W8 | 🟢 | Maintained successor to AutoGPTQ | GPTQModel 7.x | sdk-docs | 02 05 |
| **LiteRT (TFLite)** | reference mobile quant toolchain | INT8, INT4, mixed 2/4/8-bit | 🟢 | Defined mobile quantization; delegate arch | LiteRT; LiteRT-LM | sdk-docs | 11 |
| **llama.cpp** | CPU/Metal GGUF inference | 2-8 bit | 🟢 | Dominant local-LLM runtime | llama.cpp; team joined Hugging Face 2026 | sdk-docs | 05 |
| **LLM Compressor** | quantization for vLLM serving | W4, W8A8, FP8, NVFP4 | 🟢 | GPTQ, AWQ, SmoothQuant and KV recipes in one tool | llm-compressor 0.16 | sdk-docs | 02 05 |
| **MLC-LLM** | cross-platform LLM deployment | W4 | 🟢 | TVM-based universal LLM deploy | MLC-LLM | sdk-docs | 06 |
| **MLX** | group-wise low-bit quant + on-device finetune | INT4, lower | 🟢 | Unified-memory native LLM framework | mlx-lm | sdk-docs | 08 |
| **Modular (MAX / Mojo)** | cross-vendor kernels and inference engine | W4, FP8 | 🟢 | Acquired by Qualcomm July 2026 | MAX; Mojo | press | 09 13 |
| **NeuroPilot** | INT8/INT4 quant + Gen-AI SDK | INT4, INT8 | 🟢 | APU deployment + LLM optimization | NeuroPilot Gen-AI SDK | sdk-docs | 10 |
| **NVIDIA Model Optimizer** | NVFP4, FP8 and INT4 PTQ and QAT | INT4, INT8, FP8, NVFP4 | 🟢 | Reference NVFP4 quantizer | Model Optimizer | sdk-docs | 11 |
| **ONNX Runtime** | portable quantized execution | INT8, INT4 | 🟢 | Execution-provider quant deployment | ONNX Runtime | sdk-docs | 06 |
| **OpenVINO / Neural Compressor** | cross-hardware quant toolkit | INT2, INT3, INT4, INT8, FP8 | 🟢 | Open framework-agnostic quantization | OpenVINO 2026 + NNCF; Neural Compressor 3.10 | sdk-docs | 11 |
| **Qualcomm AI Hub** | auto-optimize + compile for Snapdragon | INT4, INT8 | 🟢 | Accessible model optimization service | AI Hub | sdk-docs | 09 |
| **TensorRT / TensorRT-LLM** | most mature quant inference stack | INT8, INT4, FP8, NVFP4 | 🟢 | Reference performance toolchain | TensorRT-LLM; TensorRT Edge-LLM | sdk-docs | 11 |
| **TorchAO** | PyTorch-native quantization and QAT | W1-W8, FP8 | 🟢 | Feeds ExecuTorch | torchao | sdk-docs | 06 |
| **vLLM** | high-throughput quantized serving | W4, W8A8, FP8, NVFP4, MXFP4 | 🟢 | GPTQ/AWQ/FP8 serving kernels | vLLM | sdk-docs | 05 |

### method (28)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **AdaRound** | learned rounding PTQ | INT4, INT8 | 🟢 | Optimize output error not weight error | AdaRound (Qualcomm) | paper | 02 03 |
| **AQLM** | additive multi-codebook VQ | W2, W3 | 🟡 | Additive codebook 2-bit | AQLM paper | paper | 05 |
| **AWQ** | activation-aware weight scaling | W4 | 🟢 | Protects salient weights; reorder-free kernels | AWQ paper; LLM Compressor (AutoAWQ retired 2025) | paper | 05 |
| **BinaryConnect** | binary weights + STE | binary | 🔴 | Introduced straight-through estimator | BinaryConnect | paper | 02 |
| **BitNet b1.58** | quantization-native ternary training | 1.58-bit | 🟡 | Ternary from scratch; runs on MediaTek NPU 990 | BitNet b1.58 2B4T (2.4B parameters) | paper | 04 05 10 |
| **BRECQ** | block reconstruction PTQ | INT4 | 🟡 | Block-wise reconstruction for INT4 | BRECQ | paper | 02 |
| **Data-Free Quantization (DFQ)** | cross-layer equalization + bias correction | INT8 | 🟢 | Calibration-free INT8 | DFQ (Qualcomm) | paper | 02 03 |
| **Deep Compression** | prune+codebook quant+huffman | codebook | 🔴 | Foundational compression pipeline | Deep Compression (Han) | paper | 02 |
| **EfficientQAT** | block-wise then end-to-end QAT | W2-W4 | 🟡 | Makes 2-bit QAT affordable | EfficientQAT | paper | 05 |
| **GPTQ** | weight-only error-compensation PTQ | W4, W3 | 🟢 | Hessian-based one-shot 4-bit weights | GPTQ paper; GPTQModel; LLM Compressor | paper | 05 |
| **HAWQ** | Hessian-aware mixed precision | mixed | 🟡 | Curvature-based bit allocation | HAWQ (Berkeley) | paper | 03 12 |
| **HQQ** | fast calibration-free quant | W4, W3, W2 | 🟡 | Minutes-scale data-free quantization | HQQ release | sdk-docs | 05 |
| **I-BERT** | integer-only transformer inference | INT8 | 🟡 | Integer GELU/softmax/layernorm | I-BERT | paper | 02 03 |
| **KIVI/KVQuant** | KV-cache quantization | KV 2-4 bit | 🟡 | Per-channel keys, per-token values at 2-4 bits | KIVI/KVQuant papers | paper | 05 |
| **LLM-QAT** | data-free QAT by self-distillation | W4A8, KV4 | 🔴 | First QAT recipe for LLMs incl. KV cache | LLM-QAT (Meta) | paper | 05 12 |
| **LLM.int8()** | mixed-precision outlier decomposition | W8A8 | 🟢 | No-loss INT8 via outlier FP16 path | bitsandbytes | paper | 05 |
| **LSQ** | learnable step size QAT | low-bit | 🟢 | Learnable quantization step | LSQ | paper | 02 03 |
| **Marlin** | fast 4-bit GPU kernels | W4A16 | 🟢 | Near-optimal 4-bit matmul kernels | Marlin (IST Austria) | sdk-docs | 05 |
| **NF4/QLoRA** | non-uniform 4-bit + adapter finetune | W4 | 🟢 | NormalFloat4 + single-GPU finetuning | QLoRA paper + bitsandbytes | paper | 05 |
| **OmniQuant** | learned equivalent transforms | W4A4, W4 | 🟡 | Learned scaling/clipping | OmniQuant paper | paper | 05 |
| **QuaRot/SpinQuant** | rotation-enabled W4A4 | W4A4 | 🟡 | Rotations enable integer 4-bit activations | QuaRot/SpinQuant papers | paper | 05 |
| **QuIP#** | rotation + E8 lattice codebook | W2, W3 | 🟡 | Strongest fast 2-bit post-training method | QuIP# paper | paper | 05 |
| **SmoothQuant** | activation outlier migration | W8A8 | 🟢 | Migrates activation outliers into weights | SmoothQuant paper | paper | 05 |
| **SpQR** | sparse outlier isolation | ~3.5-bit | 🟡 | Near-lossless sub-4-bit via sparse outliers | SpQR paper | paper | 05 |
| **SqueezeLLM** | dense-and-sparse LLM quant | W3, W4 | 🟡 | Sensitivity-based non-uniform | SqueezeLLM (Berkeley) | paper | 05 12 |
| **TurboQuant** | rotation + scalar quantization with distortion bound | KV ~3-4 bit | 🟡 | Data-free; near-optimal distortion proof | TurboQuant (ICLR 2026) | paper | 05 12 |
| **XNOR-Net** | binary weights+activations | binary | 🔴 | ImageNet-scale binary net | XNOR-Net | paper | 02 |
| **ZeroQuant** | per-token dynamic + group + distill | W8A8, W4 | 🟡 | DeepSpeed serving quantization | ZeroQuant (MS) | paper | 02 05 |

### format (4)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **FP8 (E4M3/E5M2)** | low-bit floating point | W8A8 float | 🟢 | Standard 8-bit float; on 2025-26 flagship phones | OCP FP8 spec | official-spec | 04 |
| **HiF8** | Huawei 8-bit float with tapered precision | 8-bit float | 🟡 | Alternative to FP8 on Ascend 950 | Ascend 950PR | press | 04 11 |
| **MXFP4** | microscaling block FP4 | W4A4 float | 🟢 | Block FP4 with power-of-two scale per 32 values | OCP MX v1.1.0; gpt-oss weights | official-spec | 04 |
| **NVFP4** | block FP4 with FP8 scale per 16 values | W4A4 float | 🟢 | Finer blocks than MXFP4; NVIDIA only; used for pre-training | Nemotron 3 Super / Ultra | paper | 04 05 |

### standard (3)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **IEEE P3109** | 8-bit and smaller ML float formats | <=8-bit float | 🔴 | Draft; not yet approved | P3109 interim reports | official-spec | 15 |
| **OCP MX formats** | microscaling block-FP standard | MXFP4, MXFP8, MXINT8 | 🟢 | Cross-vendor sub-8-bit format standard | OCP Microscaling spec v1.1.0 (Oct 2026) | official-spec | 04 15 |
| **ONNX (quantization spec)** | QDQ/QOperator quant representation | INT2, INT4, INT8, FP4, FP8 | 🟢 | Cross-vendor quantized-model exchange | ONNX quant spec | sdk-docs | 15 |

### benchmark (2)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **lm-evaluation-harness** | LLM quality/accuracy evaluation | any | 🟢 | De-facto LLM accuracy eval | EleutherAI harness | sdk-docs | 15 |
| **MLPerf / MLCommons** | accuracy-constrained inference benchmark | INT8, FP8, INT4 | 🟢 | Cross-vendor accuracy-constrained comparison | Inference v6.1 (Edge Agentic); Client v2.5 | official-spec | 15 |

### research-lab (14)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **Apple ML Research** | 2-bit QAT for on-device models | W2, ASTC 3.56-bit | 🟢 | Published the first mass-deployed 2-bit recipe | Apple foundation model reports 2024-26 | paper | 08 12 |
| **Cornell (De Sa)** | extreme low-bit theory | W2, W3 | 🟡 | Incoherence + lattice codebooks | QuIP / QuIP# | paper | 12 |
| **ETH Zurich (Hoefler)** | compression systems | W4 | 🟢 | GPTQ co-author + HPC systems | QuaRot; GPTQ (co-author) | paper | 12 |
| **Google Research/DeepMind** | INT8 scheme, KV cache, QAT models | INT8, KV ~3-bit, W2/W4 | 🟢 | From INT8 arithmetic to TurboQuant and Gemma QAT | Jacob et al.; TurboQuant; Gemma 4 QAT | paper | 12 |
| **IST Austria (Alistarh)** | rigorous LLM compression + systems | W4, W3, sparse | 🟢 | GPTQ + Marlin fast kernels | GPTQ / SpQR / Marlin | paper | 12 |
| **KAIST / SNU groups** | LLM outlier + quantization | W4, low-bit | 🟢 | Korean LLM-quant research | outlier-handling papers | paper | 12 |
| **Meta (FAIR / Reality Labs)** | QAT, rotation + edge deploy | W4A4 | 🟡 | SpinQuant learned rotations | LLM-QAT; SpinQuant; ExecuTorch | paper | 12 |
| **Microsoft Research** | quantization-native + serving | 1.58-bit, W8A8 | 🟡 | BitNet native low-bit training | BitNet; ZeroQuant | paper | 12 |
| **MIT HAN Lab** | efficiency + algorithm-hardware co-design | W4, W8A8 | 🟢 | Co-design; AWQ+SmoothQuant+TinyML | AWQ / SmoothQuant / Deep Compression | paper | 12 |
| **NVIDIA Research** | low-precision formats and training | FP8, NVFP4 | 🟢 | NVFP4 pre-training at full scale | FP8; NVFP4; Nemotron 3 | paper | 11 12 |
| **Qualcomm AI Research** | PTQ technique invention | INT4, INT8, low-bit | 🟢 | Invented DFQ and AdaRound | DFQ/AdaRound papers | paper | 09 12 |
| **Rice University (KIVI)** | KV-cache quantization | KV 2-bit | 🟡 | Asymmetric 2-bit KV cache | KIVI (Liu, Hu et al.) | paper | 12 |
| **UC Berkeley (Keutzer)** | mixed precision + KV cache | mixed, KV | 🟢 | Hessian-aware mixed precision | HAWQ / SqueezeLLM / KVQuant | paper | 12 |
| **UW/CMU (Dettmers)** | accessible LLM quantization tooling | W8, W4 | 🟢 | Democratization via bitsandbytes/QLoRA | LLM.int8 / QLoRA / NF4 | paper | 12 |

### startup (23)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **Axelera AI** | in-memory edge accelerator | INT8 | 🟡 | European digital CIM; >$450M raised | Metis; Europa | press | 13 |
| **d-Matrix** | digital in-memory compute | low-bit | 🟢 | Digital in-memory compute at $2B valuation | Corsair (full production June 2026) | press | 13 |
| **Deci AI** | NAS + quant + compile | INT8, W4 | 🟢 | AutoNAC optimization (NVIDIA) | AutoNAC; acquired by NVIDIA 2024 | press | 13 |
| **Deeplite** | very-low-bit quantization | sub-4-bit | 🟡 | Acquired by STMicroelectronics 2025 | Deeplite Neutrino | press | 13 |
| **Embedl** | embedded model optimization | INT8, INT4 | 🟢 | Embedded/edge deployment optimization | Embedl SDK | press | 13 |
| **EnCharge AI** | analog in-memory compute | low-bit analog | 🟡 | Analog CIM energy efficiency | EN100 (shipments unconfirmed) | press | 13 |
| **Femtosense** | sparsity tiny NPU | INT8, sparse | 🟡 | Ultra-low-power always-on | SPU | press | 13 |
| **Fireworks AI** | fast LLM inference service | W4, FP8 | 🟢 | Quantized serving optimization | Fireworks | press | 13 |
| **Hailo** | INT8/INT4 edge accelerator | INT4, INT8 | 🟢 | Edge processor; acquired by Microchip 2026 | Hailo-8/10 | press | 13 |
| **Kneron** | edge AI chips | INT4, INT8 | 🟢 | Reconfigurable edge NPU | KL-series | press | 13 |
| **Latent AI** | edge MLOps + quant | INT8, INT4 | 🟢 | Defense/enterprise edge | LEIP | press | 13 |
| **Multiverse Computing** | tensor-network LLM compression | low-bit | 🟡 | Quantum-inspired compression CompactifAI | CompactifAI; Series C up to $570M announced | press | 13 |
| **Mythic** | analog compute-in-memory | low-bit analog | 🔴 | Restarted with $125M in Dec 2025 | M-series | press | 13 |
| **Neural Magic** | sparsity + quantization | INT8, W4, sparse | 🟢 | CPU/GPU sparse-quant (Red Hat) | LLM Compressor; acquired by Red Hat 2024 | press | 13 |
| **Nota AI** | edge model compression | INT8, INT4 | 🟢 | Listed on KOSDAQ 2025; Exynos 2600 partner | NetsPresso | press | 13 |
| **OctoAI (OctoML)** | TVM-based optimization, then hosted inference | INT8, W4 | 🟢 | Acquired by NVIDIA 2024; service closed | OctoML platform | press | 13 |
| **PrismML** | 1-bit and ternary conversion of open LLMs | 1-bit, 1.58-bit | 🟡 | Ternary 27B at 5.9 GB; self-reported 98.2% kept | Bonsai 8B/27B; Bonsai 2; Bonsai 2.5 | press | 13 |
| **Pruna AI** | cache+prune+quant+distill | INT8, W4 | 🟡 | Open-source comprehensive optimization | Pruna OSS | press | 13 |
| **Quadric** | programmable NPU IP | INT4, INT8 | 🟢 | One core for control and matrix code; $72M raised | Chimera GPNPU | press | 13 |
| **Rain AI** | analog compute-in-memory | low-bit analog | 🔴 | Defunct in practice after failed 2025 round | analog CIM | press | 13 |
| **SiMa.ai** | edge MLSoC | INT8 | 🟢 | Edge MLSoC; $1.45B valuation | Modalix / MLSoC | press | 13 |
| **Together AI** | cost-efficient LLM inference service | W4, FP8 | 🟢 | Quantized inference-as-a-service | Together inference | press | 13 |
| **Untether AI** | at-memory compute | low-bit | 🔴 | Closed June 2025; team hired by AMD | runAI | press | 13 |

### model-system (6)

| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |
|---|---|---|---|---|---|---|---|
| **Apple Intelligence** | 2-bit QAT base + LoRA adapters; 20B sparse model in flash | W2 (2025), KV INT8, embeddings INT4, 2026 not disclosed | 🟢 | Largest deployed 2-bit LLM; experts loaded from flash | AFM 2025; AFM 3 Core and Core Advanced | paper, official-spec | 08 |
| **DeepSeek-V4** | FP4 experts, FP8 elsewhere | FP4, FP8 | 🟢 | Mixed low-bit float release | DeepSeek-V4-Pro / Flash | official-spec | 05 |
| **Gemma 4 QAT** | mixed INT2/INT4 weights, INT8 static activations | W2, W4, A8, KV8 | 🟢 | First 2-bit-class open checkpoints from a major lab | Gemma 4 E2B/E4B mobile format | paper, official-spec | 05 11 15 |
| **gpt-oss** | MXFP4 MoE weights from post-training | MXFP4 | 🟢 | Distributed natively at 4 bits | gpt-oss-20b / 120b | official-spec | 05 |
| **Kimi K2 Thinking** | INT4 QAT on MoE weights | INT4 | 🟢 | Native INT4 with 2x low-latency claim | Kimi K2 Thinking | official-spec | 05 |
| **Nemotron 3 Super / Ultra** | pre-training in NVFP4 | NVFP4 | 🟢 | 25T / 20T tokens trained at 4 bits | arXiv 2604.12374; 2606.15007 | paper | 02 14 |

<!-- END GENERATED TABLE -->

## Notable cross-references and relationships

Beyond the categorical view, several **cross-cutting relationships** among the entities are worth
highlighting, as they reveal the ecosystem's connective tissue:

- **The research-to-production chains.** Several entities form clear chains from research lab to method to
  framework to silicon: *Qualcomm AI Research* → *DFQ/AdaRound* → *AIMET* → *Qualcomm* Hexagon; *MIT HAN
  Lab* → *AWQ/SmoothQuant* → the serving frameworks (*vLLM*, *TensorRT-LLM*) → the silicon that runs them;
  *IST Austria* → *GPTQ/Marlin* → *vLLM*/*TensorRT-LLM*. These chains show how a research lab's work flows
  through the stack to deployment, and they are the connective tissue linking the research-lab, method,
  framework, and chipmaker categories.
- **The dual-role entities.** Some entities appear in multiple roles: *Qualcomm AI Research* is both a
  corporate research lab (Section 12) and part of the *Qualcomm* chipmaker (Section 09); *Google* spans
  chipmaker (Tensor), framework (LiteRT), and research (foundational INT8); *Meta FAIR* is a research lab
  whose *ExecuTorch* is a framework. These dual roles reflect the blurred industry-academia and
  hardware-software boundaries the reference emphasizes.
- **The method-to-tool mappings.** Methods and their reference implementations pair across categories:
  *GPTQ* and *AWQ* (methods) ↔ *GPTQModel*, *LLM Compressor* and *Marlin* kernels; *NVFP4* (format) ↔ *NVIDIA Model Optimizer*; *NF4/QLoRA* ↔ *bitsandbytes*;
  *GGUF k-quants* ↔ *llama.cpp*. A method is only as useful as its tool, so these pairings are essential
  to the method's real-world impact.
- **The format-to-silicon dependencies.** The formats (*FP8*, *MXFP4*) and their standard (*OCP MX*)
  depend on silicon implementing them (*NVIDIA*, *Qualcomm*, and the OCP consortium members), linking the
  format, standard, and chipmaker categories.
- **The acquisition relationships.** Several startups and tool companies were acquired by the incumbents: *Neural Magic* → Red Hat/IBM, *Deci AI* and *OctoAI* → NVIDIA, *Deeplite* → STMicroelectronics, *Modular* → Qualcomm, *Hailo* → Microchip, linking the startup and chipmaker
  categories through the consolidation dynamic of Section 13.

These relationships mean the database is not just a flat list but a graph, with entities connected by
research lineage, dual roles, method-tool pairings, format-silicon dependencies, and acquisitions —
reflecting the interconnected reality of the quantization ecosystem.

## The database as a competitive map

Read as a **competitive map**, the database reveals the key contests: among the chipmakers, the mobile
three-way race (Qualcomm/Apple/MediaTek) and the AI-PC three-way race (Intel/AMD/Qualcomm), with NVIDIA
leading the edge-GPU niche and ARM the IP layer; among the frameworks, the vendor-locked performance
leaders (TensorRT, Core ML, QNN) versus the portable/open tools (ONNX Runtime, LiteRT, OpenVINO, TVM);
among the methods, the production workhorses (GPTQ, AWQ, GGUF) versus the frontier (QuIP#, AQLM, BitNet);
among the startups, the well-funded hardware bets (SiMa.ai, d-Matrix, Axelera) versus the compression-
software players (Multiverse, PrismML, Pruna, and the acquired Neural Magic/Deci); and among the research labs,
the co-design leaders (MIT HAN Lab), the systems-compression leaders (IST Austria), and the
accessibility leaders (UW/Dettmers). This competitive map, derived from the database, is the reference's
synthesis of who competes where and how — a single view of the entire quantization landscape's
competitive structure. It shows a field that is multipolar in silicon and tooling (many competitors,
different leaders per niche) but converging in methods and formats (the reference methods and OCP formats
becoming standards), with an active commercial layer (startups) attacking specific opportunities and a
concentrated research community driving the frontier.

## Regenerating and extending the database

The database is designed to be **regeneratable and extensible**. The [CSV](../assets/data/master_database.csv)
is the source of truth, the [chart script](../assets/scripts/16_master_db.py) regenerates the summary charts, and [`16_render_table.py`](../assets/scripts/16_render_table.py) rewrites the tables above from the CSV. To extend it, add rows to the CSV following the
[schema](../assets/data/SCHEMA.md) (entity, category, subcategory, technique_focus, precision_support,
maturity, key_differentiator, notable_output, source_confidence, section_ref), and run both scripts. This design supports the database's role as a living reference: as the field evolves (new methods, new
silicon, new startups, changed funding/maturity), the CSV can be updated and the views regenerated,
keeping the database current. The regeneratable design also supports the longitudinal tracking Section 14
described — tracking entities' progress against the open problems and roadmap over time — by updating the
maturity and confidence tags as capabilities advance. The database is thus not a static snapshot but a
maintainable, extensible map of the quantization ecosystem, and its CSV-plus-scripts design makes it easy
to keep current.

## Synthesis

The master database consolidates 114 entities across ten categories into a single deduplicated,
maturity-and-confidence-tagged map of the quantization ecosystem. Its distribution (methods, startups and frameworks the largest categories) reflects a field that is both deeply technical and actively commercial; its
maturity distribution (a large production core, an emerging middle, a research frontier) mirrors the
field's structure; its confidence spectrum encodes the epistemic honesty the reference demands; and its
cross-cutting relationships (research-to-production chains, dual roles, method-tool pairings,
acquisitions) reveal the ecosystem's connective tissue. Read as a stack, it shows the layered structure
from silicon and formats through tooling and methods to products; read as a competitive map, it shows the
contests per niche; read as an index, it locates any entity in its home section. The database is the
reference's synthesis — the point where the per-section detail becomes a navigable whole — and its
regeneratable CSV design makes it a living map that can track the ecosystem's evolution. It is, in the
end, the answer to "who and what matters in quantization for edge AI," organized so that the answer is
both comprehensive and usable.

## Master database contributions

This section adds no new entities (it consolidates those introduced in Sections 04–15) but provides the
rendered table, the summary charts, the cross-cutting analysis, and the CSV export. The 114 entities are
the deduplicated union of every substantive entity in the reference — see the table above and the
[CSV](../assets/data/master_database.csv).

---

*Next: [17 — Appendix: Glossary and Methodology](./17-appendix.md).*
