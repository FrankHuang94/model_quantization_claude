# 08. Apple Roadmap

> **Section scope.** Apple's quantization and on-device-AI stack: the Neural Engine
> (ANE) evolution from the A11 to the A20 Pro and M6, the Core ML and Core AI quantization
> tooling (palettization, linear/block-wise quantization, joint compression), the MLX
> framework, and the on-device LLM strategy embodied in Apple Intelligence.
> **Confidence note:** Apple discloses less about its silicon internals than most
> vendors — TOPS figures are vendor-claimed and not independently verified, and the
> ANE's exact supported numeric formats are largely inferred from Core ML Tools
> documentation rather than published datasheets. Claims below are flagged
> accordingly.
>
> **Corrections (December 2026).** The July 2026 edition listed throughput of ~40 TOPS for
> the A19 and ~45 for the M5. Apple never published those numbers and they have been
> removed. It also said there was no evidence of 2-bit use, when Apple had documented its
> 2-bit on-device model in June 2025.

## Apple's distinguishing strategy: own the whole stack

Apple is unique among the players in this database in controlling the entire stack from
silicon to shipping application: it designs the Neural Engine, the Core ML compiler and
runtime, the MLX framework, the operating system, and the on-device models (Apple
Intelligence) that run on all of it. This vertical integration is the defining fact of
Apple's quantization story. Where Qualcomm or MediaTek must expose their NPU through an
SDK to third-party developers who bring their own models, Apple co-designs its
quantization tooling with the specific models it ships, and can tune the ANE, the
compiler, and the model together. The consequence is a quantization stack optimized for
Apple's own use cases (on-device foundation models, image processing, computational
photography) and exposed to developers through Core ML at a higher level of abstraction
than the low-level NPU SDKs of competitors — Apple hides the ANE's internals and asks
developers to trust the compiler to map their quantized Core ML model onto the best
available compute unit (ANE, GPU, or CPU).

This strategy has a cost in transparency: Apple publishes little about the ANE's
microarchitecture, its exact supported precisions, or verified performance, which is why
this section carries more confidence flags than the others. What is observable is the
tooling (Core ML Tools is open source and well-documented), the shipping behavior (what
Apple Intelligence actually does on-device), and the vendor-claimed specifications.

## The Neural Engine evolution

The Apple Neural Engine debuted in the **A11 Bionic** (2017) with two cores and a
vendor-claimed 0.6 TOPS, initially used for Face ID and photography features. It has grown
across every generation since, reaching 16 cores with the A14/M1 (2020) and rising in throughput through the A17 Pro and M4. The A20 Pro and M6 (2026) have two 16-core engines, which Apple calls the Dual 16-core Neural Engine. Until then only the two-die Ultra chips for the Mac had 32 cores.

![Apple Neural Engine throughput as published by Apple, 2017–2024](../assets/charts/08_apple_ane_timeline.png)

The chart stops at 2024 because Apple stopped publishing TOPS after the M4 (38). Since then
it has given only ratios: the A20 Pro's engine offers
[double the AI processing power of the A19 Pro's](https://apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/), and the M6's
[up to twice the peak compute of the M5's](https://www.apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute/). Even the earlier numbers need care. The
A17 Pro's jump to 35 coincided with the industry's move from quoting FP16 to quoting INT8
rates, so part of it is probably a change of unit ⚠️.

The *architecturally* significant changes are not visible in a TOPS number anyway. In 2025
the A19 Pro and M5 put **Neural Accelerators inside each GPU core**, bringing matrix-multiply
acceleration to the GPU, where most on-device LLM work (via MLX) actually runs. In 2026 the
A20 Pro added Neural Accelerators to all six CPU cores as well, so all three compute units now
have dedicated matrix hardware. Press coverage of Apple's launch also reports
[FP8 support in the new Neural Engine and doubled FP8 rates in the GPU accelerators](https://www.techspot.com/news/113799-apple-2nm-a20-pro-can-sustain-twice-performance.html),
the first time Apple has talked publicly about a specific low-precision float format in its
phone silicon.

![Apple on-device quantization capability roadmap](../assets/charts/08_apple_roadmap.png)

The capability roadmap above tracks when each of Apple's on-device quantization capabilities landed —
INT8 quantization from the start, weight palettization from the iOS 15 era, then the cluster of
generative-AI-enabling capabilities (per-grouped-channel palettization, INT4 block-wise quantization,
the stateful KV cache) arriving together in iOS 18 / macOS Sequoia (2024) alongside Apple Intelligence,
GPU Neural Accelerators and the 2-bit model in 2025, and Core AI, Neural Engine FP8 and the flash-resident 20B model in 2026. The clustering of the LLM-enabling capabilities in 2024 is
the clearest signal of when Apple's stack converged on on-device generative AI.

| ANE / chip generation | Year | NE cores | Vendor TOPS ⚠️ | Precision (inferred) | Notes |
|---|---|---|---|---|---|
| A11 | 2017 | 2 | 0.6 | ~FP16/INT8 | First ANE; Face ID, photos |
| A12 | 2018 | 8 | 5 | INT8/FP16 | 8-core NE |
| A13 | 2019 | 8 | 6 | INT8/FP16 | Faster NE |
| A14 / M1 | 2020 | 16 | 11 | INT8/FP16 | 16-core; M1 brings ANE to Mac |
| A15 | 2021 | 16 | 15.8 | INT8/FP16 | — |
| A16 | 2022 | 16 | 17 | INT8/FP16 | — |
| A17 Pro / M3 | 2023 | 16 | 35 / 18 | INT8/FP16 | The two figures use different precisions ⚠️ |
| A18 / M4 | 2024 | 16 | 35 / 38 | INT8/FP16 (INT4 via Core ML) | Shipped with the Apple Intelligence launch |
| A19 Pro / M5 | 2025 | 16 | not published | INT8/FP16; GPU accelerators | Neural Accelerator in each GPU core |
| A20 Pro / M6 | 2026 | 32 (2 × 16) | not published ("2×") | FP8 added (A20 Pro) | 2 nm; A20 Pro also has CPU accelerators |

Legend: ⚠️ vendor-claimed / inferred. Apart from the FP8 statement, Apple does not publish
the ANE's numeric formats, so the precision column is inferred from Core ML Tools
capabilities and shipping behavior, not datasheets.

Memory moved too. The M6 has up to 170 GB/s against 153 GB/s for the M5; the M5 Pro and Max
reach 307 and 614 GB/s, and the M5 Ultra 1.2 TB/s. Apple gives a 50% increase for the A20 Pro
over the A19 Pro without an absolute figure. For LLM decode these matter more than the
engine's compute (Section 06).

## Core ML quantization tooling

Apple's quantization capabilities are exposed through **Core ML Tools (coremltools)**, the
open-source library that converts and optimizes models for Apple silicon. Its compression
capabilities have grown substantially, and understanding them is the practical core of
Apple's quantization story. There are three families of weight compression, which can be
combined:

- **Linear quantization** — standard affine integer quantization (Section 03), supporting
  8-bit and, since iOS 18 / macOS Sequoia (2024), **4-bit block-wise** weight quantization.
  Block-wise (per-group) INT4 is the mechanism that makes 4-bit LLM weights viable, and
  Apple's documentation notes it works especially well for models running on the **GPU**
  (via MLX or Core ML's GPU path).
- **Palettization (weight clustering)** — Apple's distinctive approach, in which weights are
  clustered (k-means) into a small codebook (lookup table) of centroids, and each weight is
  stored as an index into the table. Palettization supports 1- to 8-bit (the index width),
  and since iOS 18 a **per-grouped-channel** mode normalizes weights per output-channel
  group before palettizing, improving accuracy. Palettization is the non-uniform,
  codebook-style quantization of Section 04, and Apple's guidance is that it typically works
  **best on the Neural Engine** for runtime-memory and latency gains — a notable point,
  suggesting the ANE is optimized for lookup-table-style weight decode rather than (or in
  addition to) uniform integer.
- **Pruning / sparsity** — Core ML supports weight sparsity, which composes with the above
  for **joint compression** (e.g. palettized + sparse).

The palettization-vs-linear-quantization split maps onto Apple's compute units: **INT4
block-wise linear quantization for the GPU, palettization for the ANE** is the rough
guidance, reflecting that the two engines have different native strengths. This is a
concrete instance of the co-design theme — the quantization scheme is chosen to match the
target compute unit within Apple's own silicon. Core ML Tools also supports **activation
quantization** and **calibration-based (data-informed) and training-time (QAT-style)**
compression workflows, and — important for LLMs — a **stateful KV cache** (since 2024) that
lets Core ML reuse the attention cache across decoding steps rather than recomputing or
recopying it.

## Core AI: the 2026 framework

At WWDC in June 2026 Apple introduced **Core AI**, a second model framework that sits beside
Core ML and is aimed at generative models on iOS 27 and macOS 27. Its Python tools separate
conversion (`coreai-torch`) from compression (`coreai-opt`). Apple's
[session on the tools](https://developer.apple.com/videos/play/wwdc2026/325/) describes the compression options:

- weight quantization to INT4, INT8, **FP4 and FP8**;
- k-means palettization, which Apple describes as well suited to power efficiency on iOS;
- post-training compression, calibration-based compression and quantization-aware training
  in one library;
- a debugger that compares a compressed model with its original, operation by operation.

| | Core ML | Core AI | MLX |
|---|---|---|---|
| Introduced | 2017 | 2026 | 2023 |
| Main target | Embedded model features | Generative models in apps | Research, fine-tuning, local LLMs |
| Where it runs | ANE, GPU, CPU; system decides | ANE, GPU, CPU | GPU, CPU |
| Weight formats | INT4/INT8, 1–8-bit palettes, sparse | INT4/INT8/FP4/FP8, palettes | 2–8-bit group-wise, MXFP4 models |
| Minimum system | Existing releases | iOS 27 / macOS 27 | Apple silicon Mac; iOS via Swift |
| Maturity | 🟢 | 🟡 first release | 🟢 |

Two cautions. FP4 and FP8 here are *storage* formats for weights; Apple does not say which
compute units do arithmetic in them. And Core ML is not deprecated: Apple presents Core AI as
an addition, and existing Core ML models keep working.

## MLX: the on-device LLM framework

**MLX** (introduced 2023) is Apple's open-source array framework for machine learning on
Apple silicon, designed from the ground up for the unified-memory architecture (where CPU,
GPU, and ANE share memory, avoiding copies). MLX has become the preferred path for running
and *fine-tuning* LLMs on Apple hardware, with native support for low-bit quantization
(4-bit and lower weight quantization, group-wise) and a growing ecosystem (`mlx-lm` for
language models). MLX matters to the quantization story for several reasons: it exposes
quantization directly to developers at the framework level (more flexibly than Core ML's
compile-and-run model), it runs primarily on the **GPU** (and, with the M5, the GPU's new
Neural Accelerators), and it supports on-device *training* and fine-tuning, enabling the
QLoRA-style on-device personalization of Section 05. Apple's own research (e.g. exploring
LLMs with MLX on the M5) demonstrates 4-bit quantized models (Qwen, GPT-OSS-class) and MoE
models running on-device via MLX, signaling that MLX + GPU is Apple's high-performance on-device LLM path. Apple's
[M5 study](https://machinelearning.apple.com/research/exploring-llms-mlx-m5) ran gpt-oss-20b in
its native MXFP4 format and brought time-to-first-token for a dense 14B model at 4 bits under 10 seconds; it also notes that generation speed after the first
token is limited by memory bandwidth, not compute.

## Apple Intelligence: quantization in a shipping product

**Apple Intelligence** (announced 2024) is the clearest window into Apple's applied
quantization, because it is a mass-deployed on-device LLM system. Its architecture uses an
on-device foundation model of roughly **3 billion parameters**, quantized for on-device
execution, paired with a larger server model (running on **Private Cloud Compute**) for
harder tasks. Apple has disclosed how the weights were compressed in two of the three generations so far:

| Generation | On-device model | Weight compression | Other details |
|---|---|---|---|
| [2024](https://machinelearning.apple.com/research/introducing-apple-foundation-models) | ~3B dense | Mixed 2-bit and 4-bit palettes, 3.7 bits per weight on average | Accuracy-recovery LoRA adapters |
| [2025](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates) | ~3B dense | **2 bits per weight, quantization-aware training** | 4-bit embeddings, 8-bit KV cache |
| [2026, AFM 3 Core](https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models) | 3B dense | QAT; bit-width not disclosed | Announced with Google's collaboration |
| [2026, AFM 3 Core Advanced](https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models) | 20B sparse, 1–4B active | QAT; bit-width not disclosed | Weights stay in flash; experts chosen per prompt |

The 2025 step is the important one for this reference. Going from 3.7 to 2 bits, Apple reported
a 4.6% regression on MGSM and a 1.5% improvement on MMLU against the uncompressed model ⚠️
(Apple's own evaluation). The *server* model of that generation used a different scheme, a
3.56-bit format built on ASTC texture compression so that the GPU's texture hardware could
decode it. The July edition had attributed a similar figure to the phone model.

The model is specialised with **task-specific LoRA adapters** loaded on demand: the base quantized model is frozen, and
small adapters specialize it for individual features (summarization, writing tools, etc.),
which is exactly the quantized-base-plus-adapters pattern of Section 05 deployed at scale.
This design is a template for on-device generative AI: a small, heavily-quantized foundation
model kept resident in memory, specialized by swappable adapters, with a cloud fallback for
capability beyond the on-device model's reach. The quantization is what makes the ~3B model fit and run within a phone's memory and power
budget; without it, the on-device tier would not exist.

### A 20-billion-parameter model on a phone

AFM 3 Core Advanced changes the memory arithmetic. The full 20B-parameter model lives in NAND
flash, and for each prompt a router selects the experts to load into RAM, so only 1–4 billion
parameters are resident. Apple credits its earlier work on instruction-following pruning.
[Independent measurements](https://www.julien.org/blog/industry-perspectives/2026-10-25_exploring-apples-on-device-model-twenty-billion-parameters-in-flash/)
found a 4.95 GB model file and about 2.0 GiB resident during use, against roughly 15 GiB for a
comparable open mixture-of-experts model at 4 bits ⚠️ (one analyst, one device). Dividing the
file size by 20 billion parameters gives about 2 bits per parameter, which is consistent with
the 2025 scheme, but that is our arithmetic and not an Apple statement.

The same report notes that third-party developers can no longer attach their own trained
adapters in the OS 27 release. The adapter design described here is therefore Apple-internal
again.

## The Apple deployment pipeline

The three paths — Core ML (for embedded model features, ANE-optimized), Core AI (for generative models in apps from iOS 27) and MLX (for high-performance on-device LLMs, GPU-optimized) — are shown below.

```mermaid
flowchart TD
    A[Trained model<br/>PyTorch / JAX] --> B{Deployment path}
    B -- Embedded feature<br/>ANE-optimized --> C[coremltools convert]
    C --> D[Compress: palettization<br/>1-8 bit / per-grouped-channel<br/>or INT4 block linear]
    D --> E[Core ML model .mlpackage]
    E --> F[Core ML runtime<br/>schedules across ANE / GPU / CPU]
    B -- Generative model in an app<br/>iOS 27+ --> N[coreai-opt<br/>INT4 / FP8 / palettes / QAT]
    N --> O[Core AI runtime]
    O --> J
    B -- On-device LLM /<br/>fine-tuning, GPU --> G[MLX / mlx-lm]
    G --> H[4-bit group-wise quant<br/>+ stateful KV cache]
    H --> I[Runs on GPU<br/>+ M5 Neural Accelerators]
    F --> J[On-device inference]
    I --> J
    J --> K{Beyond on-device<br/>capability?}
    K -- yes --> L[Private Cloud Compute<br/>larger server model]
    K -- no --> M[On-device result]
```

## Precision support: what is known and inferred

Apple's non-disclosure makes a precise precision-support table impossible, but the tooling
and shipping behavior support the following inferences (all appropriately flagged):

| Capability | Status | Confidence basis |
|---|---|---|
| INT8 weight+activation (Core ML) | 🟢 production | Core ML Tools docs, long-shipping |
| Weight palettization 1–8 bit | 🟢 production | Core ML Tools docs |
| Per-grouped-channel palettization | 🟢 production (iOS 18+) | Core ML Tools docs |
| INT4 block-wise weight quant | 🟢 production (iOS 18+) | Core ML Tools docs; GPU-favored |
| Stateful KV-cache quantization | 🟢 production (2024+) | Core ML Tools / research |
| MLX 4-bit group-wise quant | 🟢 production | MLX open source |
| FP8 on ANE/GPU | 🟢 A20 Pro | Reported from Apple's launch event; no developer documentation of ANE FP8 found ⚠️ |
| INT4/INT8/FP4/FP8 weight compression (Core AI) | 🟢 production (iOS 27+) | WWDC26 session 325 |
| 2-bit weights in Apple's own model | 🟢 production (2025+) | Apple ML Research, 2025 |
| 2-bit weights for third-party models | 🟡 via palettization or MLX | Tooling accepts it; quality is up to the developer |
| ANE exact numeric formats | ⚠️ undisclosed | Inferred from tooling only |

In short, Apple supports INT8, 4-bit weights and KV-cache quantization through good public
tooling, and it ships 2-bit weights itself. How the hardware executes any of this (exact ANE
datapaths, how palettes are decoded, which units compute in FP8) remains undisclosed, and any
claim about it is inference, not fact. This opacity is a genuine limitation for
developers who need to reason about performance, and it is a deliberate strategic choice —
Apple asks developers to target the abstraction (Core ML) and trust the compiler.

## Strengths, gaps, and outlook

**Strengths.** Apple's whole-stack control yields a tightly co-designed quantization
experience: Core ML Tools is mature and well-documented, palettization is a distinctive and
effective non-uniform approach well-matched to the ANE, MLX is a strong on-device LLM and
fine-tuning path, and Apple Intelligence proves the stack works at mass scale. The
unified-memory architecture is a real advantage for on-device LLMs (no CPU-GPU-ANE copies),
and Apple ships the models, so its quantization is validated end-to-end in products used by
hundreds of millions.

**Gaps.** The transparency deficit is the main one — developers cannot fully reason about
ANE precision support or verify performance claims. Apple does not publish a list of supported number formats the way Qualcomm does, even though
its own model goes lower than almost anything shipping on Android. Third-party developers get
the tools but not Apple's training pipeline, so matching that 2-bit result is out of reach for
most of them. And the ANE-vs-GPU split (palettization for ANE, INT4 linear for GPU, MLX on GPU)
adds complexity — the best path depends on the model and compute unit.

**Outlook (speculative ⚠️).** With matrix hardware now in the CPU, GPU and ANE, the open
question is which one Core AI will prefer for generative models. Larger sparse models served
from flash are the clearest architectural direction, because they relieve the RAM limit that
quantization alone was fighting. PrismML's chief executive told CNBC that Apple was evaluating
the startup's 1-bit technology; Apple has not confirmed it. Apple's roadmap is unusually
opaque, so forward claims carry low confidence. The
strategic direction is clear even if the technical specifics are not: Apple is committed to
on-device AI, quantization is central to it, and the whole-stack co-design is Apple's
durable advantage.

## The ANE architecture and its quantization implications

Although Apple does not publish the ANE's microarchitecture, enough is known from research
(including independent reverse-engineering work and Apple's own developer guidance) to
characterize its quantization-relevant properties. The ANE is a matrix-multiply accelerator
optimized for the convolution and (increasingly) transformer operations of Apple's
workloads, designed above all for **energy efficiency** — it exists to run neural workloads
at a fraction of the power the GPU would use, which is why Apple routes on-device features to
it. Its design favors specific data layouts and operation shapes, and models must be
structured to match (Apple's research on "Deploying Transformers on the Apple Neural Engine"
details how to restructure attention to run efficiently on the ANE, using a specific
principle of splitting operations to match the ANE's preferred tensor shapes). The
quantization implication is that the ANE's efficiency is maximized when the model uses the
compression schemes the ANE decodes cheaply — which Apple's guidance indicates is
**palettization** (lookup-table decode) rather than, or alongside, uniform integer. This is
an unusually strong signal that Apple's silicon is co-designed with a *non-uniform*
(codebook) quantization approach, distinguishing it from the integer-centric NPUs of the
Android ecosystem, and it reflects the Deep-Compression/codebook lineage of Section 04
embedded in hardware.

The ANE also imposes constraints developers must respect: it handles some operations
natively and falls back to GPU/CPU for others (Section 06's heterogeneous-execution
reality), it prefers static shapes, and its performance is sensitive to the model structure.
Apple's **Core ML performance tools** (and the internal "Talaria" tooling Apple has described
for analyzing on-device model latency and power) help developers understand where a model
runs and why, but the fundamental opacity remains — developers optimize by measurement and
by following Apple's guidance rather than by reasoning from a published spec. For
quantization specifically, this means the practical workflow is to try the recommended
schemes (palettization for ANE, INT4 linear for GPU), measure on-device, and iterate — the
co-design loop, conducted through a somewhat opaque interface.

## The ANE generation history in detail

Each ANE generation added capability aligned with Apple's evolving on-device ambitions. The
**A11 (2017)** ANE was narrow — two cores, dedicated to Face ID and photography — and did not
expose to third-party developers initially. The **A12 (2018)** opened the ANE to Core ML
developers and jumped to eight cores, making on-device inference broadly available. The
**A14/M1 (2020)** reached sixteen cores and, crucially, brought the ANE to the Mac,
unifying the compute story across Apple's product lines. The **A17 Pro (2023)** was rated at ~35 TOPS, about twice its predecessor (partly a change of unit, as noted above), arriving just as on-device generative AI became a strategic
priority, and its successors (A18/M4, 2024) shipped as Apple Intelligence launched, which also ran on the A17 Pro and earlier M-series chips —
the generation where the ANE's throughput and the Core ML quantization tooling (INT4
block-wise, per-grouped-channel palettization, stateful KV cache, all landing in
iOS 18/macOS Sequoia) came together to make a ~3B on-device LLM viable. The **M5 (2025)**
marked a strategic addition on the *GPU* side — Neural Accelerators within each GPU core —
reflecting that high-performance on-device LLM work (via MLX) runs on the GPU, so Apple
brought matrix acceleration there rather than only scaling the ANE. The **A20 Pro and M6 (2026)** doubled the core count of the standard ANE for the first time since 2020, with two 16-core engines, and moved to a 2 nm process. Reading the generation history, the ANE evolved from a fixed-function photography accelerator into a general on-device neural engine, and the 2023–2025 period is when Apple's silicon, tooling, and
models converged on on-device generative AI — with quantization (INT4, palettization, KV
cache) as the enabling layer at every step.

## Core ML Tools: the optimization workflow in depth

Core ML Tools' compression capabilities deserve a fuller treatment because they are the
practical interface most developers use. The library organizes compression into a workflow:
a model is converted to Core ML format, then optimized via one or more of quantization,
palettization, and pruning, with a choice of *how much data and training* to invest:

- **Post-training (data-free) compression** — apply palettization or quantization directly to
  the trained weights, no data required. Fastest, lowest accuracy at aggressive settings.
- **Calibration-based (data-informed) compression** — use a small calibration dataset to set
  activation ranges and inform the compression (e.g. choosing palettization centroids or
  quantization scales that minimize error on real data). Better accuracy.
- **Training-time compression (fine-tuning)** — insert the compression into a fine-tuning
  loop (QAT-style, Section 03), letting the weights adapt to the quantization/palettization.
  Best accuracy at aggressive bit-widths, highest cost.

This mirrors the PTQ-to-QAT escalation ladder of Section 03, exposed through a unified API.
Core ML Tools also supports **joint compression** — combining, for example, per-grouped-
channel palettization with sparsity, or quantization with pruning — to stack compression
gains, and it handles **activation quantization** (not just weights) for models where the
compute (not just memory) benefits. For LLMs specifically, the **stateful model** support
(2024) is important: it lets the KV cache persist across Core ML predictions as model state,
avoiding the recomputation and copying that would otherwise make on-device autoregressive
decoding slow. The combination — INT4 or palettized weights, activation quantization where
useful, and a stateful quantized KV cache — is Apple's on-device LLM recipe, and it is
expressible entirely within Core ML Tools, which is why the library is the practical center
of Apple's quantization story.

## MLX in depth

MLX deserves fuller treatment as the increasingly-dominant on-device LLM path. Designed for
Apple silicon's unified memory, MLX avoids the host-device data transfers that frameworks
ported from the discrete-GPU world incur, which matters enormously for LLM inference where
data movement dominates. MLX exposes quantization directly: `mlx.core` supports **group-wise
weight quantization** to 4-bit (and other bit-widths), and the `mlx-lm` package provides
ready quantization and inference of popular LLM architectures, plus **LoRA/QLoRA fine-tuning**
on-device. The framework's design philosophy — lazy computation, composable function
transformations, unified memory — makes it ergonomic for research and for building on-device
LLM applications, and Apple's own machine-learning research group publishes MLX-based work
(including the M5 LLM exploration demonstrating 4-bit Qwen and MoE models on-device). The
strategic reading is that MLX is Apple's answer to llama.cpp and PyTorch for Apple silicon:
a native, unified-memory-optimized framework where quantization is a first-class capability,
targeting the GPU (and M5's GPU Neural Accelerators) for performance. For developers building
on-device LLM features that exceed what Core ML's embedded-model path handles well, MLX is
the high-performance, flexible option, and its growth is a significant part of Apple's
on-device quantization trajectory.

## Apple Intelligence architecture in depth

Apple Intelligence is worth dissecting further as the reference example of production
on-device quantization. Apple has disclosed that the system uses an on-device foundation
model of roughly 3 billion parameters and a larger server-based model, with an orchestration
layer routing requests to the appropriate tier. The on-device model is quantized aggressively — an average of 3.7 bits per weight in 2024 and
2 bits in 2025, with embeddings held at 4 bits and the KV cache at 8 — to fit and run within a
phone's memory and power envelope. The distinctive architectural choice is the
**adapter** approach: rather than shipping many specialized models, Apple ships one quantized
base model and a library of small **LoRA adapters**, each specializing the base for a specific
feature (writing tools, summarization, etc.), loaded on demand. This is the quantized-base-
plus-adapters pattern of Section 05 at production scale, and it is memory-efficient (one
resident base, tiny swappable adapters) and update-friendly (adapters can be updated
independently of the base). The **Private Cloud Compute** tier handles requests beyond the
on-device model's capability, with a privacy architecture designed so that even Apple cannot
access the data — a design that makes the on-device tier's capability (and thus its
quantization) strategically important, because maximizing what runs on-device minimizes cloud
dependence. In 2025 Apple also opened access to the on-device foundation model to third-party
developers via a framework, extending the quantized on-device model as a platform capability.
Apple Intelligence is, in short, a large-scale validation of the on-device-quantization thesis:
a heavily-quantized small foundation model, specialized by adapters, is capable enough to power
a mass-market AI feature set, and quantization is what makes it fit.

## Apple's research contributions

Apple's machine-learning research group has made public contributions relevant to quantization
and efficient on-device inference, which both advance the field and signal Apple's priorities.
Beyond the ANE-optimized-transformer work mentioned above, Apple has published on efficient
on-device LLM inference (including the Llama-on-Core-ML work demonstrating INT4 + stateful KV
cache), on the MLX framework and its use for on-device LLMs, and on model-compression and
efficient-architecture techniques. Apple's research tends to be applied — oriented toward what
runs well on Apple silicon — rather than pursuing the aggressive-bit-width frontier that
academic groups chase, consistent with its whole-stack, ship-it product focus. Its largest contribution to quantization is a demonstration more than an algorithm: that
2-bit weights, trained in, are good enough for a mass-market assistant on real silicon. The
[2025 technical report](https://arxiv.org/abs/2507.13575) documents the recipe in outline,
though not in enough detail to reproduce it.

## The unified-memory advantage

A structural advantage worth isolating is Apple's **unified memory architecture (UMA)**, in
which the CPU, GPU, and ANE share a single pool of high-bandwidth memory. For quantized LLM
inference this is significant because it eliminates the copies that a discrete-GPU system pays
when moving data between host and device memory — the model, the KV cache, and the activations
live in one place accessible to all compute units. Combined with quantization (which shrinks
the model to fit comfortably in the shared pool) and the M-series' substantial memory
bandwidth (170 GB/s on the M6, up to 614 GB/s on the M5 Max), UMA makes Apple silicon a strong
on-device LLM platform: a 4-bit quantized model fits in unified memory, streams at the
bandwidth the memory-bound decode needs, and is accessible to GPU (via MLX), ANE (via Core ML),
and CPU without copies. This is part of why Apple silicon has become a favored platform for
local LLM experimentation (via MLX, llama.cpp's Metal backend, Ollama, and others), and it is
an advantage the discrete-accelerator competitors structurally lack. The interaction of UMA and
quantization is a clean example of hardware and compression co-designing to enable a use case
neither achieves alone.

## Palettization versus linear quantization: the technical tradeoff

Because palettization is Apple's distinctive quantization approach, understanding when it
beats linear (uniform integer) quantization is practically useful. **Palettization**
(codebook/lookup-table, Section 04's non-uniform family) stores a small table of centroid
values and represents each weight by an index; an `n`-bit palettization has `2ⁿ` centroids.
Its advantages: it can place centroids optimally for the weight distribution (better
accuracy-per-bit than uniform for the bell-shaped weights), and — importantly for Apple — the
decode is a table lookup that the ANE handles efficiently. Its disadvantages: the lookup adds
a step, and at higher bit-widths the codebook grows. **Linear quantization** (uniform affine)
has cheaper decode (scale-and-shift) and maps well to the GPU's integer/float units. Apple's
guidance — palettization for the ANE, INT4 block-wise linear for the GPU — reflects that the
two compute units have different decode efficiencies. The choice also depends on the model:
palettization's per-grouped-channel mode (normalizing per output-channel group before
clustering) narrows the accuracy gap to linear per-group quantization, and for very
aggressive compression the codebook approach (like AQLM/QuIP# of Section 05) can retain more
accuracy per bit. In practice, Apple developers targeting the ANE for a memory-and-latency-
sensitive feature reach for palettization, while those running LLMs on the GPU via MLX or
Core ML's GPU path use INT4 linear per-group — and the two can even be mixed across a model.
This dual approach is a distinctive feature of Apple's stack that reflects its heterogeneous
compute units and its codebook-friendly ANE.

## Developer experience: quantizing a model for Apple silicon

The practical developer workflow illustrates Apple's abstraction-first philosophy. A developer
with a PyTorch model converts it with `coremltools`, choosing a compression configuration
(e.g. 4-bit per-grouped-channel palettization, or INT4 block-wise linear quantization),
optionally providing calibration data or a fine-tuning loop for higher accuracy. The output
is a Core ML model that the runtime schedules across ANE, GPU, and CPU automatically — the
developer does not (and largely cannot) explicitly target the ANE; they express the model and
its compression, and the compiler and runtime decide placement. Performance analysis is done
by measurement (Core ML performance reports, Instruments, and the on-device profiling Apple
provides) rather than by reasoning from a spec. For LLMs, the developer might instead use
`mlx-lm`, quantizing to 4-bit group-wise and running on the GPU, with more explicit control.
The experience is higher-level than the Android NPU SDKs (QNN, NeuroPilot) — Apple trades the
low-level control those offer for a simpler abstraction and the promise that the compiler
knows the silicon best. For most developers this is a productivity win; for those needing to
squeeze maximum performance or reason precisely about the hardware, the opacity is a
limitation. The net is a developer experience optimized for Apple's own priorities —
shipping reliable on-device features quickly — rather than for maximal low-level tunability.

## Apple versus the Android SoC approach

Contrasting Apple with the Android SoC vendors (Qualcomm, MediaTek, Samsung, Sections 09–11)
sharpens both. The differences are structural:

| Dimension | Apple | Android SoC vendors (Qualcomm/MediaTek) |
|---|---|---|
| Stack control | Whole stack (silicon → OS → models) | Silicon + SDK; OEMs and app devs bring models |
| Developer interface | High-level (Core ML), compiler-decides placement | Lower-level NPU SDKs (QNN, NeuroPilot) + high-level (LiteRT) |
| Quantization style | Palettization (codebook) + linear; ANE-tuned | Integer-centric (INT4/INT8/INT2), explicit |
| Disclosure | Opaque (ANE internals undisclosed) | More disclosed (published format support) |
| Aggressive formats | 2-bit in its own model; FP8 stated for A20 Pro | INT2 and FP8 (Qualcomm); BitNet and FP8 (MediaTek) |
| On-device model | Ships own (3B dense, 20B sparse) | OEM/third-party models, Gemini Nano |
| Memory architecture | Unified (UMA) advantage | Typically shared but less uniformly optimized |

The comparison reveals two philosophies: Apple's **integrated, opaque, ship-the-model**
approach optimizes for a controlled end-to-end experience and leans on codebook quantization
matched to its ANE, while the Android vendors' **open-SDK, disclosed-format, bring-your-model**
approach optimizes for a broad developer and OEM ecosystem and leans on integer quantization
with explicit format support. Neither is strictly better; they reflect different business
models (Apple sells integrated devices; Qualcomm/MediaTek sell silicon to OEMs). For
quantization specifically, Apple's approach means developers work at a higher abstraction and
trust the compiler, while Android developers have more control and a documented format list to target. The
irony is that the opaque vendor is the one that has shipped a 2-bit model to a mass audience.

## Beyond LLMs: quantization in vision and computational photography

It is worth remembering that the ANE's original and still-dominant workload is not LLMs but
**vision and computational photography** — the ANE was created for Face ID and photo
processing, and it runs the many neural models behind Apple's camera pipeline (semantic
segmentation, deep fusion, portrait effects, subject isolation), on-device speech (dictation,
Siri), and accessibility features. These vision and audio models are quantized (typically
INT8, increasingly with palettization) and run on the ANE for energy efficiency, executing
continuously or on-demand within tight power budgets. This large, mature, quantized-vision
workload is the foundation on which Apple's on-device-AI capability was built, and it is why
Apple's quantization tooling and ANE were mature before the LLM era arrived — the
computational-photography use case drove years of investment in efficient quantized on-device
inference. The LLM use case (Apple Intelligence) is the newer, more visible layer, but the
quantized-vision substrate is larger by inference volume and equally dependent on the same
Core ML quantization stack. A complete picture of Apple's quantization footprint includes the
billions of daily quantized vision and audio inferences behind the camera and Siri, not just
the on-device LLM.

## Case study: a quantized LLM on an iPhone

To make Apple's stack concrete, consider deploying a ~3B or ~7B LLM on an iPhone, per Apple's
own demonstrated recipe. The model is quantized to INT4 (block-wise linear, group size ~32–128,
with the embedding and output layers kept higher precision), reducing a 7B model from ~14 GB
to ~3.5–4 GB so it fits in the phone's unified memory. A **stateful KV cache** is used so the
attention cache persists across decoding steps as Core ML model state, avoiding recomputation.
The model runs on the GPU (for the compute-heavy path) or is structured for the ANE where the
ANE's efficiency helps, with the runtime scheduling placement. Decode is memory-bound, so the
4-bit weights (a quarter the FP16 traffic) deliver the interactive token rate, and the
unified memory means no copies between compute units. The result is a capable LLM running
entirely on-device, privately, at interactive speed — a third-party equivalent of the Apple Intelligence on-device tier, which itself goes further with 2-bit weights. The case illustrates every
element of Apple's quantization story: INT4 weight quantization for the memory win, KV-cache
quantization/statefulness for context, unified memory for copy-free execution, and the Core
ML/MLX tooling that ties it together. It also illustrates the constraint — the model must fit
the memory budget at the chosen bit-width, which for a phone caps the practical on-device
model size, which is why Apple's dense on-device model has stayed at ~3B, why its 20B model has to keep most of its weights in flash, and why Private Cloud Compute handles what exceeds the on-device envelope.

## On-device personalization and the adapter strategy

Apple's adapter-based architecture points toward a personalization capability that
quantization uniquely enables. Because the base model is quantized and frozen, and behavior
is specialized through small LoRA adapters, the architecture is naturally suited to
**on-device personalization**: adapters can, in principle, be trained or refined on a user's
own data locally (using MLX's on-device fine-tuning), producing a model specialized to the
individual without that data ever leaving the device. This is the on-device-personalization
thesis of Section 05 realized on Apple's stack, and it aligns tightly with Apple's privacy
positioning — a model that adapts to the user while keeping data local is a differentiated
capability that Apple's whole-stack control and quantization-enabled small resident model make
feasible. Whether and how far Apple pushes user-specific on-device adapter training is a
forward question (⚠️ speculative), but the architecture is built for it, and quantization is
the enabler: only because the base model is compressed to fit in memory is there room to also
train and store personal adapters on-device. The adapter approach also solves a deployment
problem — updating one small adapter is far cheaper than reshipping a multi-gigabyte model —
which matters for a platform that must update features across a huge installed base.

## Why on-device AI is strategic for Apple

Apple's heavy investment in quantization and on-device AI is not incidental; it serves several
strategic priorities that explain the whole-stack commitment. **Privacy** is central to
Apple's brand, and on-device inference (enabled by quantization fitting models on the device)
keeps user data local, a genuine differentiator that Private Cloud Compute extends even to the
cloud tier. **Latency and offline capability** — on-device models respond instantly and work
without connectivity, a better user experience for many features. **Cost** — running inference
on the user's device rather than Apple's servers shifts the compute cost to hardware the user
already paid for, avoiding the per-query server cost that cloud-AI competitors bear at scale.
And **differentiation** — Apple's silicon and integration let it offer on-device capabilities
competitors relying on cloud AI cannot match. Quantization is the technical linchpin of all
four: it is what makes capable models fit on the device, and thus what makes the privacy,
latency, cost, and differentiation benefits achievable. This strategic alignment is why Apple's
quantization investment is deep and sustained rather than opportunistic, and why the whole-stack
co-design — silicon, tooling, models — is worth the enormous engineering cost to Apple. For the
competitive landscape, it means Apple is committed to pushing on-device quantization forward as
a matter of strategy, not just engineering convenience.

## Limitations and criticisms

A balanced account notes the genuine limitations of Apple's approach. The **opacity** is the
most-cited: developers and analysts cannot verify Apple's performance claims, cannot reason
precisely about ANE precision support, and must optimize by measurement — a real friction and
a barrier to the kind of open benchmarking that clarifies the Android silicon landscape. The
**abstraction** cuts both ways: convenient for typical developers, constraining for those who
need low-level control (some turn to MLX or llama.cpp precisely to escape Core ML's
compiler-decides-placement model). Apple's **format documentation lags** the Android flagships: the 2026 foundation-model post
says only that quantization-aware training compressed the models "substantially", without a
bit-width, which is less than Apple disclosed in 2025. The
**palettization-vs-linear split** and the ANE-vs-GPU placement complexity add real decision
burden. And Apple Intelligence's **on-device model capability**, bounded by what fits in phone
memory even at aggressive quantization, is limited relative to frontier cloud models — the on-device tier handles many tasks but
leans on the server tier for hard ones, so
quantization enables but also bounds the on-device experience. These are not fatal criticisms —
Apple's stack demonstrably works at scale — but they are the honest other side of the
whole-stack, opaque, ship-the-model strategy, and they matter for anyone evaluating Apple's
platform against the more open, more disclosed alternatives.

## A note on verification and reading Apple's numbers

Because this section leans more than others on inferred and vendor-claimed information, a
methodological note is warranted. Apple's TOPS figures should be read with the skepticism
Section 04 prescribed for all vendor throughput claims — they are peak numbers at unspecified
precision and utilization, not comparable across vendors, and Apple does not publish the
measurement methodology. The ANE's precision support is inferred from Core ML Tools
capabilities (which describe what the *tooling* can produce) and from shipping behavior (what
Apple Intelligence demonstrably does), not from a datasheet, so statements like "the ANE
supports INT4" really mean "Core ML can compress to INT4 and target the ANE, and it runs" —
which is what matters practically but is not the same as a documented hardware datapath. Where
this section states a precision or a scheme as production, it is grounded in the open-source
Core ML Tools documentation or Apple's own published research; where it speculates about undisclosed internals (ANE datapaths, the 2026 models' bit-width, future roadmap), it is flagged. This epistemic care is not pedantry: Apple's opacity means the
confident-sounding numbers circulating in coverage of its chips are frequently vendor claims
repeated without verification, and a technical reference must distinguish what is documented
(the tooling, the shipping behavior) from what is asserted (the TOPS, the internals). The
practical guidance for anyone evaluating Apple silicon for quantized deployment is to trust
the tooling documentation and on-device measurement over the spec-sheet TOPS, and to validate
performance and accuracy on the actual target device — the same discipline Section 06 and
Section 07 prescribed, applied with extra force where the vendor discloses least.

## Master database contributions

This section contributes the following entities to the master database (Section 16): Apple (chipmaker, ANE), Core ML / coremltools (framework), Core AI (framework), MLX (framework), and Apple Intelligence (on-device model system) — see the consolidated table in Section 16.

In summary, Apple's quantization story is one of quiet, deep, whole-stack integration: a
Neural Engine that evolved from a photography accelerator into a general on-device neural
engine, a Core ML tooling stack whose distinctive palettization sits alongside conventional
linear and block-wise quantization, an MLX framework that has become the high-performance
on-device LLM path on the unified-memory architecture, and a shipping product — Apple
Intelligence — that validates the entire approach at the scale of hundreds of millions of
devices with 2-bit foundation-model weights obtained by quantization-aware training. The defining
characteristics are the codebook-friendly ANE (a hardware bet on non-uniform quantization
unusual among mobile SoCs), the unified-memory advantage for copy-free quantized inference,
and the strategic commitment to on-device AI for privacy, latency, cost, and differentiation
reasons — with the persistent caveat that Apple's opacity means much of the technical detail
is inferred rather than documented, and every performance claim deserves the skepticism a
non-disclosing vendor invites.

---

*Next: [09 — Qualcomm Roadmap](./09-qualcomm.md).*
