# Changelog

## 2026-12-29

A review of the July 2026 edition against vendor documents, papers and press reports. It
corrected errors, added developments through December 2026, and added a Simplified Chinese
translation with a print PDF.

### Errors corrected

The July edition was described as web-verified. Much of it was not, and these statements were
wrong or unsupported.

| Section | July 2026 edition | Correction |
|---|---|---|
| 01, 02, 04–08, 14 | Everything below 4 bits is research-stage | 2-bit weights have shipped in Apple's on-device model since 2025, produced by quantization-aware training. The limit applies to post-training quantization. |
| 08 | A19 ≈ 40 TOPS, M5 ≈ 45 TOPS | Apple published no such figures. Removed. |
| 08 | On-device model at 3.5–4 bits; no evidence of 2-bit use | 3.7 bits on average in 2024; 2 bits in 2025. A 3.56-bit figure belongs to Apple's server model. |
| 05 | "Accuracy retention" percentages for 15 methods, and a chart of them | Values were made up. Replaced with published perplexity and ARC results. |
| 15 | Chart of on-device speeds | Values were placeholders (labelled as such). Replaced with Google's published Gemma 4 E2B measurements. |
| 09 | About 80 TOPS for Snapdragon 8 Elite Gen 5 | Not in Qualcomm's product brief; a third-party figure. |
| 09 | Stable Diffusion demonstration in under a second in 2023 | The first demonstration took under 15 seconds; sub-second claims came with later silicon. |
| 10 | FP8 introduced with Dimensity 9500; speculative decoding with 9400 | MediaTek lists both for the 9400+. |
| 10 | No format below 4 bits disclosed | Dimensity 9500 (NPU 990) processes BitNet 1.58-bit models. |
| 12, 16 | KIVI from Tsinghua or Cornell | Led from Rice University. |
| 12, 16 | LLM-QAT from Microsoft Research | From Meta. |
| 02, 05 | AutoGPTQ and AutoAWQ as current tools | AutoAWQ was retired in May 2025; AutoGPTQ has had no release since March 2024. |
| 13 | OctoML "pivoted" | Acquired by NVIDIA in September 2024. |
| 13 | Latent AI backed by Steve Case; Deeplite at seed stage with $12M | Latent AI's Series A was co-led by Future Ventures and Blackhorn. Deeplite was acquired by STMicroelectronics in 2025. |
| 13 | Untether AI's technology went to AMD; Rain AI and Mythic as ongoing ventures | AMD hired Untether's team only. Rain AI is defunct in practice. Mythic collapsed in 2022 and raised $125M in December 2025. |
| 04 | BF16 dynamic range of about 38 orders of magnitude | About 78, from smallest subnormal to maximum. Other formats on the chart were also recalculated. |
| 02 data | Deep Compression dated 2017 | 2015–16. |
| 03 | Sign error in the worked quantization example; zero-point missing from a formula | Corrected. |
| 04 | GGUF scale overhead described as "far less" than 0.5 bits per weight | It is about 0.5, against 1.0 for the FP16 alternative. |
| 06 | A 4-bit weight saves "a quarter" of data-movement energy against 16-bit | About three quarters. |
| 07 | Choose the *lowest* bit-width that fits | The highest that fits, as the rest of the section says. |
| 11 | Kirin 970 credited with Huawei's DaVinci NPU | Its NPU used Cambricon IP; DaVinci reached phones in 2019. |
| 11 | "ARM does not make chips" | Out of date: Arm announced its own data-center CPU in March 2026. |
| 01, 02, 05, 11, 16 | Different maturity ratings for the same item in different sections | Aligned. |
| 06 | Roofline chart placed the vision workload below the ridge point yet at peak throughput | Moved into the compute-bound region. |
| 16 | One Mermaid diagram | Had a syntax error and never rendered on GitHub. Fixed. |
| README | Script name `01_pipeline_maturity.py`; every chart backed by a CSV | The script is `01_exec_summary.py`; several charts had values written in the code. They now read CSV files. |

### Added

- 2026 silicon: Snapdragon 8 Elite Gen 6 and Extreme Gen 6, Snapdragon X2, Apple A20 Pro and
  M6, Dimensity 9600 Pro, Exynos 2600 and 2700, Tensor G6, Jetson Thor, Intel NPU 5, Ryzen AI
  400, Ascend 950.
- Models quantized by their owners: Apple Foundation Models 2025 and 2026, Gemma 4 QAT, gpt-oss,
  Kimi K2 Thinking, DeepSeek-V4, Nemotron 3.
- Core AI, Modular's acquisition by Qualcomm, TurboQuant, NVFP4, OCP MX 1.1.0, PrismML.
- MLPerf Inference v6.1 (Edge Agentic) and MLPerf Client v2.5.
- 22 entities in the master database, and a script that renders its tables.
- Source links on new and corrected claims.

### Changed

- Two charts with double y-axes were split or simplified.
- The precision heatmaps in Sections 06 and 16 now share one data file and separate "not
  disclosed" from "not supported".

### Known limits

- Passages without a source link have not all been rechecked.
- Most performance figures are vendor claims; independent results for 2-bit and ternary models
  are scarce.
- Not confirmed at the time of writing: the final size of Multiverse's Series C, shipments of
  EnCharge's EN100, and availability of Huawei's Ascend 950DT.

## 2026-07-23

First edition: 17 sections, 33 charts, 92 database entities.
