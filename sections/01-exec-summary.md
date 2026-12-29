# 01. Executive Summary

> **Section scope.** A cross-cutting orientation to model quantization for edge
> AI as it stands at the end of December 2026: where quantization sits on the accuracy/efficiency
> frontier, which techniques are production-standard versus research-stage, and
> which players lead in silicon support versus software tooling. Later sections
> expand each thread in depth; this one is the map.

## The one-paragraph version

Quantization — representing a neural network's weights and, optionally, its
activations in low-bit integer or reduced-precision floating-point formats
instead of 16- or 32-bit floats — has moved from an optimization of last resort
to the default deployment path for essentially all edge AI. For convolutional
vision models, 8-bit integer (INT8) inference has been production-standard since
roughly 2018 and is now effectively free in accuracy terms when done with
per-channel scales and a short calibration pass. The frontier has since moved
twice: first to **weight-only 4-bit** quantization, which became the standard way
to fit large language models (LLMs) onto phones, laptops, and single consumer
GPUs between 2022 and 2024; and second toward **sub-4-bit weights and low-bit
floating-point** (FP8, FP4). Sub-4-bit has reached production by one route in
particular — models *trained* to be low-bit. Apple's on-device foundation model has
used [2-bit weights produced by quantization-aware training](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates)
since 2025, and Google shipped [Gemma 4 mobile checkpoints with a mix of 2-bit and
4-bit weights](https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/)
in June 2026. The through-line
of the field in 2026 is **hardware–software co-design**: the accuracy of a
quantized model is now as much a property of the target NPU's supported formats,
its per-group scale handling, and its compiler as it is of the quantization
algorithm itself.

## Where quantization sits on the accuracy/efficiency frontier

The value proposition of quantization is a set of near-linear resource wins
traded against a sub-linear-until-a-cliff accuracy cost. Moving from FP16 to INT8
halves model memory and roughly doubles arithmetic throughput on hardware with
native INT8 matrix units, for a top-line accuracy loss that is typically under
1% for vision CNNs and under 1–2 perplexity-equivalent points for well-calibrated
LLMs. Moving from FP16 to 4-bit weight-only quantization cuts weight memory by
~4× — the dominant win for LLMs, which are memory-bandwidth-bound during
autoregressive decoding — while keeping activations in FP16 to preserve accuracy.
The cost curve stays gentle down to about 4 bits and then steepens sharply: at
2 bits and below, naive quantization collapses model quality, and only
carefully-engineered schemes (incoherence processing, learned codebooks,
mixed-precision outlier handling) keep models usable.

The single most important structural fact for edge deployment is that **the
binding constraint differs by workload**. Vision and audio CNNs on a phone are
usually *compute-bound* and *energy-bound*: the win from quantization is faster,
cooler inference, and INT8 (increasingly INT4 for weights) is the sweet spot.
LLM decoding is *memory-bandwidth-bound*: each generated token requires streaming
the entire weight set from DRAM, so weight-only 4-bit quantization delivers a
near-4× token-rate improvement almost regardless of the compute engine, which is
why 4-bit LLMs dominate on-device generative AI. This asymmetry — compute-bound
vision versus bandwidth-bound generation — explains most of the divergence in how
techniques and silicon have evolved.

![Quantization technique landscape: accuracy retention vs. production adoption](../assets/charts/01_technique_maturity_quadrant.png)

The quadrant above places the field's major techniques by production adoption
(horizontal) and accuracy retention relative to an FP16 baseline (vertical).
Three clusters are visible. In the upper right sit the **production-standard**
techniques — INT8 PTQ and QAT, weight-only INT4 for LLMs, FP8, and NF4-based
QLoRA fine-tuning — high accuracy retention *and* broad adoption. Further left, at somewhat lower accuracy scores, are techniques with **good accuracy but narrower adoption**, typically because they require specialized kernels or hardware (non-uniform formats other than NF4, ternary LLMs). The left side holds the aggressive schemes applied *after* training —
post-training INT2, integer W4A4 and binary networks — which have not cleared the accuracy or
tooling bar for general use. Two-bit weights obtained through quantization-aware
training sit well to the right of them: same bit-width, very different maturity. The
positions are this reference's editorial scores, not measurements.

## Production-standard vs. research-stage: the honest maturity map

The most common failure in surveying this field is conflating "demonstrated in a
paper" with "deployable." The table below separates the two explicitly, using the
maturity taxonomy applied throughout this database.

| Technique | Typical bit-width | Maturity | Where it actually ships |
|---|---|---|---|
| Per-channel INT8 PTQ | W8A8 | 🟢 production-shipped | Every mobile NPU, TFLite, TensorRT, Core ML, OpenVINO |
| INT8 QAT | W8A8 | 🟢 production-shipped | Accuracy-critical vision/audio models; standard in vendor SDKs |
| Weight-only INT4 (GPTQ, AWQ) | W4A16 | 🟢 production-shipped | On-device + server LLMs; llama.cpp, vLLM, MLC, TensorRT-LLM |
| NF4 / QLoRA | W4 (fine-tune) | 🟢 production-shipped | De-facto standard for fine-tuning large models on limited VRAM |
| GGUF k-quants (llama.cpp) | 2–8 bit mixed | 🟢 production-shipped | The dominant local-LLM distribution format |
| FP8 (E4M3/E5M2) | W8A8 (float) | 🟢 production-shipped (data center) / 🟡 emerging (edge) | Hopper/Blackwell, flagship 2025 mobile NPUs |
| SmoothQuant (W8A8 activations) | W8A8 | 🟢 production-shipped (servers) | Server LLM serving; less common on edge |
| KV-cache quantization (INT8/FP8) | KV 8-bit | 🟢 production-shipped | Apple's on-device model (8-bit), Gemma 4 (INT8), vLLM (FP8); 3–4-bit caches are 🟡 |
| FP4 / MXFP4 / NVFP4 | W4 or W4A4 (float) | 🟢 production-shipped (data center, Jetson Thor) / 🟡 (phones) | Native checkpoints: gpt-oss (MXFP4), DeepSeek-V4 (FP4 experts) |
| 2-bit weights via QAT | W2 (some W4) | 🟢 production-shipped (first-party) | Apple on-device model (2025→), Gemma 4 E2B/E4B mobile format (2026) |
| W4A4 integer | W4A4 | 🔴 research-only | Papers (Atom, QuaRot, SpinQuant); niche kernels |
| INT2 post-training | 2-bit | 🟡 sdk-limited | QuIP#/AQLM-class methods; visible quality loss on hard tasks |
| Ternary / 1-bit LLMs | {-1,0,1} / ±1 | 🟡 sdk-limited | PrismML Bonsai (open weights, 2026); BitNet b1.58 2B4T; MediaTek NPU 990 runs BitNet in hardware |
| Binary CNNs (weights + activations) | 1-bit | 🔴 research-only | XNOR-Net lineage; accuracy-limited outside tiny models |

The practical takeaway: **8-bit is solved, 4-bit weight-only is solved for LLMs, and
below 4 bits the dividing line is training.** If the model's owner can run
quantization-aware training, 2-bit weights are a shipping option. If all you have is a
finished checkpoint, 4 bits remains the safe floor and 2-bit post-training methods
still cost real capability (Section 05 gives published numbers).

> **Correction.** The July 2026 edition of this reference described everything below
> 4 bits as research-stage. That was already out of date when written: Apple had
> published its 2-bit on-device model in June 2025.

## Silicon support vs. software tooling: who leads where

A recurring theme is that leadership in *silicon precision support* and leadership
in *software tooling* are held by different players, and the gap between a chip's
theoretical format support and a developer's ability to actually exploit it is
where most of the real-world friction lives.

![Edge-AI players: silicon precision support vs. quantization tooling](../assets/charts/01_players_silicon_vs_tooling.png)

- **Silicon-led:** Qualcomm's Hexagon NPU is the breadth leader among mobile SoCs
  — the Snapdragon 8 Elite Gen 5 (2025) and both Gen 6 parts (Sept 2026) list
INT2/INT4/INT8/INT16 and FP8/FP16 — but its tooling (AIMET, AI Engine Direct/QNN) has a
  steeper learning curve than the desktop ecosystems. Apple's Neural Engine and
  MediaTek's NPU are similarly silicon-strong.
- **Tooling-led:** NVIDIA is the outlier that leads on *both* axes — TensorRT /
  TensorRT-LLM plus a mature CUDA quantization stack — but its edge footprint
  (Jetson) is a smaller market than mobile. Intel (OpenVINO, Neural Compressor)
  and Google (LiteRT/TFLite, the reference mobile quantization toolchain) lead on
  software approachability relative to their silicon volume.
- **Balanced:** Apple pairs a strong Neural Engine with Core ML tools and the MLX
  framework, and has the unusual advantage of controlling the whole stack from
  silicon to the shipping on-device models (Apple Intelligence).

This matters because a developer targeting "the edge" is really targeting a
specific NPU's *supported format × granularity × compiler* combination. A model
quantized to a scheme the target NPU cannot execute natively will silently fall
back to a slower path or be rejected by the compiler. Section 06 treats this
co-design problem directly, and Sections 08–11 give per-vendor detail.

## The end-to-end quantization pipeline

Every deployment, regardless of technique, follows the same four-stage arc:
**train → quantize → compile → deploy**. The decisions at each stage constrain the
others — the target NPU's supported formats determine which quantization schemes
are worth applying, and the choice of PTQ versus QAT determines whether the
training stage is even revisited.

```mermaid
flowchart LR
    subgraph TRAIN["1 · Train"]
        A[FP32/BF16 model] --> B{Accuracy-critical<br/>or aggressive bits?}
    end
    subgraph QUANT["2 · Quantize"]
        B -- No / INT8 --> C[Post-training<br/>quantization PTQ]
        B -- Yes / low-bit --> D[Quantization-aware<br/>training QAT]
        C --> E[Calibration set<br/>collect activation ranges]
        E --> F[Assign scales/zero-points<br/>per-tensor / channel / group]
        D --> F
        F --> G[Outlier handling<br/>SmoothQuant / mixed precision]
    end
    subgraph COMPILE["3 · Compile"]
        G --> H[Graph lowering &<br/>operator fusion]
        H --> I[Map to NPU ISA<br/>INT4/INT8/FP8 kernels]
        I --> J{Format supported<br/>by target NPU?}
        J -- No --> K[Fallback / re-quantize]
        K --> F
        J -- Yes --> L[Serialized engine<br/>TFLite / Core ML / QNN / TensorRT]
    end
    subgraph DEPLOY["4 · Deploy"]
        L --> M[On-device runtime]
        M --> N[Validate accuracy &<br/>latency on target]
        N -- Regression --> B
        N -- OK --> O[Ship]
    end
```

The feedback edges are the important part: real quantization work is iterative.
A format the compiler cannot map, or an accuracy regression discovered on-device,
sends the engineer back to re-quantize (change granularity, add per-group scales,
protect outlier channels) or, in the worst case, back to training for QAT.
Section 03 details the technique choices inside the "Quantize" box; Section 06
details what happens inside "Compile."

## Cross-cutting maturity summary: techniques × players

The following matrix condenses the state of play — which precision formats are
genuinely production-shipped versus SDK-available-but-limited across the major
edge silicon vendors. It is a summary; per-vendor nuance and confidence flags are
in Sections 08–11.

| Vendor / stack | INT8 | INT4 (weight) | INT2 | FP8 | FP4 | Primary tooling | Tooling maturity |
|---|---|---|---|---|---|---|---|
| Qualcomm Hexagon | 🟢 | 🟢 | 🟡 | 🟢 (2025+ flagships) | 🔴 | AIMET, QNN / AI Engine Direct, Modular (acquired 2026) | High |
| Apple (ANE + GPU) | 🟢 | 🟢 | 🟢 (first-party model) | 🟢 (A20 Pro) | 🟡 (weight format) | Core AI, Core ML Tools, MLX | High |
| MediaTek NPU | 🟢 | 🟢 | 🟡 (BitNet 1.58-bit) | 🟢 (since 9400+) | 🔴 | NeuroPilot, LiteRT | Medium |
| Samsung Exynos NPU | 🟢 | 🟡 | 🔴 | 🔴 | 🔴 | ENN SDK | Medium |
| Google Tensor / Edge TPU | 🟢 | 🟢 | 🟡 (Gemma 4 mobile format) | 🔴 | 🔴 | LiteRT / LiteRT-LM | High |
| NVIDIA Jetson | 🟢 | 🟢 | 🔴 | 🟢 | 🟢 (Jetson Thor) | TensorRT Edge-LLM, Model Optimizer | Very high |
| Intel (NPU/GPU) | 🟢 | 🟢 | 🔴 | 🟢 (NPU 5) | 🔴 | OpenVINO, Neural Compressor | Very high |
| AMD Ryzen AI | 🟢 | 🟢 | 🔴 | 🔴 | 🔴 | Ryzen AI SW, Quark | Medium |
| ARM Ethos NPU IP | 🟢 | 🟡 | 🔴 | 🔴 | 🔴 | Vela compiler, ExecuTorch | Medium |

Legend: 🟢 production-shipped · 🟡 sdk-limited / emerging · 🔴 not supported / research-only.
🔴 means "not disclosed by the vendor", which is weaker than "impossible". Read first-generation support with care: vendor format claims frequently precede robust software support by one or more product cycles.

## What "leads" actually means in 2026

Four developments define the current moment:

1. **4-bit weight-only quantization is the new INT8.** Just as INT8 became the
   assumed baseline for vision by 2018, W4A16 (4-bit weights, 16-bit activations)
   has become the assumed baseline for on-device LLMs. GPTQ and AWQ are the two
   reference algorithms; GGUF/llama.cpp is the dominant distribution format for
   local models; and every serious mobile NPU now advertises INT4 support.
2. **The format war has moved to sub-8-bit floating point.** FP8 is production in the data center and on 2025–26 flagship phones (Snapdragon,
   Dimensity, A20 Pro). FP4 has moved from "hardware ahead of software" to working
   deployments: OpenAI's gpt-oss and DeepSeek-V4 are *distributed* in 4-bit floating
   point, NVIDIA pre-trained [Nemotron 3 Super](https://arxiv.org/abs/2604.12374) in
   NVFP4, and its Jetson Thor entry in the first
   [MLPerf Edge Agentic](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)
   round ran an NVFP4 model. No phone vendor lists FP4 compute yet.
3. **Co-design, not algorithms, is the bottleneck.** The marginal accuracy gains
   from new quantization *algorithms* have shrunk; the marginal gains from better
   *compilers, per-group scale hardware, and quantization-native architectures*
   have grown. The most consequential recent work — microscaling formats,
   rotation/incoherence methods, KV-cache quantization, and BitNet-style
   quantization-native training — all blur the line between "algorithm" and
   "hardware format."
4. **Quantization moved to the model's owner.** The best low-bit models of 2025–26 were
   quantized by the lab that trained them, not by the community afterwards: Apple
   (2-bit), Google Gemma 4 (2/4-bit), OpenAI gpt-oss (MXFP4), Moonshot Kimi K2 Thinking
   (INT4) and DeepSeek-V4 (FP4). Post-training quantization is still the everyday tool
   for everyone else, but it no longer marks the frontier.

## Why quantization became unavoidable at the edge

The economic and physical drivers behind quantization's rise are worth stating
plainly, because they explain why the field has momentum rather than being a
passing optimization fad. Four forces compound:

- **The memory wall.** DRAM bandwidth and capacity have improved far more slowly
  than arithmetic throughput. On a modern mobile SoC, moving a byte from DRAM
  costs one to two orders of magnitude more energy than a multiply-accumulate.
  Quantization is, first and foremost, a *data-movement* optimization: fewer bits
  per weight means fewer bytes crossing the memory bus, which is the dominant cost
  for both energy and latency in memory-bound workloads like LLM decoding.
- **Model growth outpacing device memory.** On-device model sizes have grown from
  tens of megabytes (early mobile vision) to multi-billion-parameter LLMs. A 7-
  to 8-billion-parameter model in FP16 needs ~14–16 GB just for weights — more
  than the total RAM of most phones. At 4 bits it fits in ~4 GB, which is the
  difference between "runs on a flagship phone" and "does not run at all." This
  single fact is why 4-bit weight quantization is not optional for on-device LLMs.
- **Thermal and battery envelopes.** Edge devices are power- and thermally
  constrained in ways servers are not. Lower-precision arithmetic dissipates less
  energy per operation and per byte moved, directly extending the duration a
  device can sustain inference before throttling. Section 07 quantifies the
  energy-efficiency gains by precision level.
- **Dedicated NPU silicon.** Every major SoC vendor now ships a dedicated neural
  accelerator whose peak throughput is quoted at INT8 or lower. That hardware is
  *designed around* quantized execution; running FP32 on it is either impossible
  or wasteful. The silicon has, in effect, voted for quantization.

## Reading the confidence and maturity flags

Because this is a reference intended to be *used* — for procurement decisions,
research orientation, and engineering planning — the distinction between what is
shipping and what is merely announced is load-bearing. Two independent axes are
tracked on every substantive claim:

| Axis | Values | What it answers |
|---|---|---|
| **Maturity** | 🟢 production-shipped / 🟡 sdk-limited / 🔴 research-only | *Can I deploy this today at scale?* |
| **Confidence** | official-spec / sdk-docs / paper / press / inferred / speculative | *How solid is the evidence for the claim?* |

These are orthogonal. A technique can be research-only but backed by a strong peer-
reviewed paper (high confidence, low maturity — e.g. QuIP#), while a hardware
format can be production-shipped but supported only by a vendor press claim with
no independent benchmark (high maturity, medium confidence — e.g. many first-
generation INT2 claims for phone NPUs). Conflating the two is the single most common error
in vendor-comparison writing, and this database keeps them separate throughout.

## How the rest of this database is organized

Sections 02–07 build the technical foundation: history (02), core techniques and
theory (03), precision formats and numerics (04), LLM-specific methods (05),
hardware–software co-design (06), and the tradeoff analysis (07). Sections 08–11
are the vendor roadmaps: Apple, Qualcomm, MediaTek, and the other major players
(Samsung, Google, NVIDIA, Intel, AMD, ARM, Huawei). Sections 12–13 cover the
research and startup ecosystems. Sections 14–15 look forward (future roadmap;
standards and benchmarks). Section 16 consolidates every entity discussed into a single competitive database with an exportable CSV, and
Section 17 provides the glossary and the confidence-level methodology that governs
every claim in this document.

A note on epistemics, expanded in Section 17: this database distinguishes
**official-spec** claims (datasheets, papers) from **sdk-docs** and **inferred**
claims, and flags every **speculative** roadmap statement. Vendor performance
numbers ("N TOPS", "X% faster") are reported as vendor claims and flagged where no
independent benchmark corroborates them — TOPS figures in particular are near-
useless for cross-vendor comparison because they conflate precision, utilization,
and measurement methodology. Where a comparison table cannot be responsibly
filled — because a category is genuinely sparse or the public data does not exist
— that is stated explicitly rather than papered over.

---

*Next: [02 — Development History (2015–present)](./02-history.md) traces how the
field arrived here, from BinaryConnect and XNOR-Net through the INT8 standardization
era to the LLM-quantization explosion.*
