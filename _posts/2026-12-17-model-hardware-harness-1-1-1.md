---
layout: post
title: "當推理引擎不再萬用：從 Strata、Basalt 到 Pi-Agent，Model、Hardware、Harness 如何走向 1:1:1？"
date: 2026-12-17 08:10:00 +0800
permalink: /model-hardware-harness-1-1-1/
description: "從鎖死模型形狀的 Strata、鎖死 Blackwell 硬體的 Basalt，到把 Pi-Agent 與 DeepSeek Harness 練進權重的 harness-hub LoRA，拆解 Model、Hardware、Harness 走向 1:1:1 垂直耦合的工程邏輯，以及企業面對生命週期錯配的「介面解耦、節點特化」解法。"
categories: [AI 地端部署, AI Agent]
tags: [Strata, Basalt, Blackwell, NVFP4, Qwen3.8-Flash-Next, Qwen4-35B-A3B, Pi-Agent, DeepSeek Harness, harness-hub, Agent Harness, 地端 LLM, Inference Engine]
image: /assets/images/model-hardware-harness-1-1-1-arch.png
image_alt: "Model × Hardware × Harness 走向 1:1:1 垂直耦合架構圖：對照 Strata、Basalt、harness-hub（Pi vs. DeepSeek dsh）與企業介面解耦落地策略"
author: Wisely Chen
---

**過去兩年我們習慣的 AI 堆疊是「萬用拼裝車」：隨便挑一顆模型、丟進 `llama.cpp` 或 `vLLM` 這種通用推理引擎、跑在任何手邊的 GPU 上，外面再套一層通用的 Agent 框架和幾千字 System Prompt。但這套「N × N × N」的通用架構，正在被極致的抽象稅（Abstraction Tax）拖垮。**

最近開源圈出現三個放在一起看會讓人背脊發涼的訊號：
1. **Strata** 為了單一模型家族（從 `Qwen3.8-Flash-Next` 起家）重寫整套 VRAM / RAM / SSD 三層記憶體引擎，去打通各種消費級硬體。
2. **Basalt**（從 Strata fork 出來）反過來把硬體徹底鎖死在 **NVIDIA Blackwell（`sm_120 / sm_121`）**，只為精選的 10 顆白名單模型逐顆手刻後端，甚至能在編譯期裁成單模型執行檔。
3. **Hugging Face `harness-hub` 與社群 LoRA（如 Pi-Agent v4）** 開始把特定 Agent Harness 的操作習慣直接透過 RL 燒進權重裡，甚至有人直接把 `Qwen4-35B-A3B` 融合 `Pi-Agent LoRA`、量化成 18.22 GiB，再配 **Strata + DFlash2 + CPU P 核綁定**，在 RTX 4060 8GB 筆電上跑出超過 80 tok/s。

這三個案例合在一起，指向同一個正在成型的工程終局：**`Model : Hardware : Harness = 1 : 1 : 1` 的垂直耦合**。

![Model × Hardware × Harness 走向 1:1:1 垂直耦合架構圖](/assets/images/model-hardware-harness-1-1-1-arch.png)

現在我們還在用「推理引擎（Inference Engine）」來對比效能，但往後走，問題會變成兩個更根本的反向設計：
* **未來會不會為了特定 Hardware 去設計 Model？**
* **Model 與 Harness 越來越貼近，後來是為 Harness 設計 Model，還是反過來為 Model 裁減 Harness？**

以下先用 Strata、Basalt、Pi-Agent 與 DeepSeek Harness 的第一手技術細節把現況拆透，最後回到企業現場，談這套 1:1:1 趨勢下最致命的「生命週期錯配」與落地架構取捨。

---

## 一、Strata vs. Basalt：推理引擎正在從「萬用虛擬機」退化成「專屬編譯器」

如果你把 **Strata**（`Niko1221/Strata`）跟它的 fork **Basalt**（`jesdga95/basalt`）放在一起對照，會發現它們其實代表兩條截然相反、但目標一致的「去通用化」路線：

> **Strata 是鎖死 Model，然後看能支援哪些 Hardware；**
> **Basalt 是鎖死 Hardware，然後看能支援哪些 Model。**

| 維度 | 通用引擎（`llama.cpp` / `vLLM`） | **Strata**（鎖 Model 擴 Hardware） | **Basalt**（鎖 Hardware 刻 Model） |
|---|---|---|---|
| **鎖定維度** | 幾乎不鎖，強調廣泛相容 | **鎖定模型架構形狀**（從 `Qwen3.8-Flash-Next` 起家） | **鎖定硬體微架構**（NVIDIA Blackwell `sm_120 / 121`） |
| **放開維度** | 任意模型 × 任意硬體 | 跨消費級硬體（RTX 20–50、AMD HIP、Intel Arc、Mac、Strix Halo） | 精選 **10 顆白名單模型**（9 套手寫 C++/CUDA 後端） |
| **記憶體與格式策略** | 通用量化與 layer offload | VRAM 熱專家快取 + RAM/CPU 冷專家並行 + SSD 查表；量化包對應 RAM/VRAM 容量 | 原生 **NVFP4 / MXFP8**、STQ-Trellis 混合位元量化、專屬 `.basalt` 單檔容器 |
| **工程代價** | 抽象稅最高，難榨乾極端結構 | 不相容的架構直接不收 | 丟掉 Hopper / Ada / Apple Silicon，非白名單模型直接判 `Unknown` |

### 1. Strata 怎麼鎖定 `Qwen3.8-Flash-Next`？
翻開 Strata 的技術文件（`docs/DETAILS.md`），第一行就直接寫明它是 **"the Qwen engine"**。它之所以能在 12–24 GB VRAM 的消費級電腦上跑動原本需要伺服器級顯存的 `Qwen3.8-Flash-Next`，是因為它直接把 PC 的儲存階層 **1:1 映射到這個模型的數學結構**：
* **48 層 × 512 專家（共 24,576 個 experts，每 token 只啟動 10 個）**：所有專家 pin 在系統 RAM，VRAM 扣掉必算層（Attention、DeltaNet mixers、routers、shared experts、KV cache 熱區、MTP / DFlash2 drafter）後，剩下空間做成動態學習熱點的 **Expert Cache**（每多 1 GB VRAM 約多放 ~700 個熱專家）。GPU 沒命中的冷專家，直接由 CPU 用 AVX-512/AVX2 就地計算，與 GPU 並行重疊。
* **28.8 GB n-gram lookup table（Shard 2）**：直接留在 SSD，每個 token 透過 OS page cache 只讀極少數 rows。
* **連 Profiling 都是為它寫的**：內建 `make_profile.py` 與 `--dump-routing trace.bin`，會根據你日常的 prompt 分布替這 24,576 個專家排優先順序。

後面 Strata 陸續支援的 `Qwen4-35B-A3B`、`Qwen3.6-35B-A3B`、`Hy4-Flash`、`Inkling 2 Mini`，本質上都是共享這套「高稀疏 MoE + 異質記憶體分層 + speculative drafting」結構的延伸，而不是像 `llama.cpp` 那種通用計算圖引擎。

### 2. Basalt 怎麼鎖定 Blackwell 與 10 顆白名單模型？
Basalt 直接從 Strata fork 出來，但砍掉了所有跨平台包袱：
* **硬體硬鎖 Blackwell**：主卡強制要求 NVIDIA Blackwell（x64 獨顯 `sm_120` 或 Arm64 整合式 `sm_121`，如 DGX Spark / RTX Spark），搭配 CUDA 13 與 R580+ 驅動（唯一例外是在 multi-GPU peer mode 下，允許用編譯旗標 `-DPEER_ADA=ON` 或 `-DPEER_AMPERE=ON` 讓舊卡當副卡分擔 experts）。
* **模型按顆手刻、編譯期可裁成 1:1**：Basalt 目前內建 9 套獨立架構模組（`src/models/<arch>`），涵蓋 10 顆主力模型（`Qwen3.8-Flash-Next`、`Qwen4-35B-A3B`、`DeepSeek-V4.1-Flash`、`Qwen3.8-27B`、`Qwen3.6-35B-A3B`、`Hy4-flash`、`Inkling 2 Mini`、`ERNIE-5.5-Flash`、`Gemma 4`、`GLM-5.3-Flash`）。`registry_table.cpp` 直接用 `(層數, 寬度, routed expert 數量)` 當指紋硬比對，對不上就直接拒絕；建置時甚至能下 `-DBASALT_MODELS=qwen4exp`，編出一個**「只認 Blackwell、只跑 Qwen4/Flash-Next」的專屬執行檔**。
* **封裝與加速全綁死**：改用自家 `.basalt` 單檔格式，把權重、tokenizer、chat template 和各模型專屬 drafter（DFlash2、MTP、DFly2、DSpark）打包在一起，直接吃 Blackwell 原生 NVFP4 / MXFP8 指令。

這兩套引擎已經證明了一件事：**只要願意放棄「通用性」，光靠把推理引擎跟硬體或模型對齊，就能榨出跨世代的效能紅利。**

---

## 二、最後一條邊閉合了：從 `harness-hub` 到 Pi-Agent v4，Model 與 Harness 開始融為一體

如果說 Strata 和 Basalt 正在把 **Model ↔ Hardware** 焊死，那 2026 年下半年開源社群最猛的變化，就是 **Model ↔ Harness** 這條邊也正式閉環了。

### 1. 不再靠三千字 System Prompt 硬扶，直接把 Harness 練進權重
過去同一顆開源模型放進不同 Coding Agent（Pi、OpenCode、Hermes、Claude Code、Codex），表現會差非常多——不是模型變笨，而是每個 Harness 的工具 schema、錯誤回傳格式、上下文壓縮節奏都不同，模型會花大量 token 在猜工具怎麼叫、甚至陷入空轉。

Hugging Face 主導的 **[harness-hub](https://huggingface.co/harness-hub)** 直接用 RLVR（例如透過 Harbor 沙盒與 TRL `AsyncGRPOTrainer`），把凍結的 Base Model 放進**未修改的真實 Agent Harness** 裡跑強化學習，練出一顆顆輕量的 **Harness Adapter（LoRA）**。根據官方發布資訊，這類 Adapter 能在不改動主權重的前提下，大幅拉高 SWE-bench / Terminal-Bench 通過率，同時把輸出 token 砍掉約 **35–40%**。

翻開 `harness-hub` 目前的公開清單，幾乎所有主流 Harness 都已經有專屬適配版本：
* **Pi (`pi`)**：`Qwen4-35B-A3B-pi-adapted`、`Qwen3.8-27B-pi-adapted`、`Inkling-2-Mini-pi-adapted`、`LFM2.5-24B-A2B-pi`
* **OpenCode (`opencode`)**：`Qwen4-35B-A3B-opencode-adapted`、`Inkling-2-Mini-opencode-adapted`、`LFM3-1.7B-opencode-GGUF`
* **Hermes Agent (`hermes`)**：`Qwen4-35B-A3B-hermes-adapted`、`Qwen3.8-27B-hermes-adapted`、`Inkling-2-Mini-hermes-adapted`
* **Claude Code / Codex / oh-my-pi (`omp`)**：連閉源 Harness 都有開源小模型專門針對它微調（如 `LFM2.5-24B-A2B-claude-code`、`Qwen4-35B-A3B-codex-adapted-xhigh-preview`）
* **DeepSeek Harness (`dsh`)**：甚至出現跨家適配，拿 Qwen 去適配 DeepSeek 官方開源的 Harness（`Qwen4-35B-A3B-dsh-adapted-xhigh-preview`）

### 2. 為什麼社群的 Harness 模型幾乎都以「Pi」為主？對比 DeepSeek Harness (`dsh`)
仔細看清單會發現一個有趣的現象：**Pi（`pi-coding-agent`）的適配模型數量壓倒性地多於其他框架**，連社群獨立微調（如 `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA`、`AtomicChat/Qwen4-35B-A3B-Pi-LoRA`）也幾乎都瞄準 Pi。

拿 **Pi** 跟 DeepSeek 於 2026 年 8 月隨 DeepSeek-V4-Pro 開源的 **DeepSeek Harness（`@deepseek-ai/dsh`）** 一對比，原因就非常清楚了：

| 維度 | **Pi (`pi-coding-agent`)** | **DeepSeek Harness (`@deepseek-ai/dsh`)** |
|---|---|---|
| **核心哲學** | **極簡原語（Primitives, not features）** | **萬物皆外掛（Everything is a Plugin）** |
| **工具介面** | 預設固定 **4 個工具**（`read / write / edit / bash`）+ **<1K token** system prompt | 基於 Cordis 框架的多模式平台（`Standard / Code / Minimal / Creator`），含記憶、Web UI、browser-use 與 sub-agent hooks |
| **RL 訓練友善度** | 動作空間極小、介面穩定、rollout 成本低，LoRA 極易收斂且不易過期 | 外掛與模式一換，工具與 prompt 就變動，單一 LoRA 難以涵蓋所有組合 |
| **對小模型的效應** | 抽掉所有護欄拐杖，開源小模型裸跑易迷路，**掛上 LoRA 後體感落差最大** | 平台層較厚，偏向配合自家 DeepSeek-V4/V4.1 或透過外掛補強 |

這其實揭示了一個很反直覺的工程規律：
> **越厚、功能越多的 Harness，越難跟 Model 一起做 RL 演化；反而是越薄、只剩極簡原語的 Harness（像 Pi），才能最快跟 Model 融合成 1:1。**

### 3. 一個活生生的 1:1:1 現場切片：Qwen4-35B-A3B Pi-Agent v4
最近社群（`Yanyun233` / `YanYunCY`）發布的 **Qwen4-35B-A3B Pi-Agent v4** 分層混合量化 GGUF，幾乎就是「1:1:1 民間原型機」的標準樣本（以下數據為發布者於社群公開之實測報告，尚未經筆者獨立複測）：
* **Harness 層融合**：直接從 BF16 原生融合 `Pi-Agent LoRA`（不再動態掛載，連 LoRA 推論開銷都省掉）。
* **硬體甜點量化**：做全 256 專家 imatrix 校準，壓出 **18.22 GiB（Q4K-Mixed）**，剛好卡進主流消費級筆電（8GB VRAM + 32GB RAM）的 0 讀盤區間，同時保留 GPQA-Diamond (xhigh) 88.38%、HumanEval+ 147/164、BFCL v3 363/400 的表現。
* **專屬引擎黏合**：原生對接 **Strata + DFlash2 + CPU P 核綁定**，在 RTX 4060 筆電（8GB VRAM + 32GB RAM）跑出程式碼 **82.0–89.5 tok/s**、思考 **86.5–88.2 tok/s** 與 96K 長上下文。

你可以看到：**模型權重、量化配方、推理引擎、硬體記憶體邊界、終端機 Harness，五件事已經被打包成同一個交付物。**

---

## 三、往前推演：未來的「雙向反向設計」會怎麼發生？

回到開頭的兩個核心問題。以下屬於基於上述技術事實的**架構推論**：

### 1. 未來會為了特定 Hardware 去設計 Model 嗎？
**已經在發生，而且會從「事後補救」走向「事前共設計（Co-design）」。**
* **記憶體階層反推模型架構**：像 `Qwen3.8-Flash-Next`（超大稀疏 MoE + 外部 lookup table）與 `Qwen4-35B-A3B`（35B 總參 / 3B 啟動），天然契合「小 VRAM + 大 RAM + 快 NVMe」的階層形狀。未來針對特定邊緣晶片、統一記憶體（Apple Silicon / DGX Spark）或專屬推論 ASIC 的頻寬與 SRAM 大小，反推 Linear Attention / DeltaNet 比例與 Expert 粒度，會成為常態。
* **硬體數值精度反推訓練**：Blackwell 原生支援 **NVFP4 / MXFP8** 後，已經出現如 QUASAR-QAT 這類從訓練期就對齊 NVFP4 的模型，不再是練完 BF16 再來忍受量化掉點。

### 2. Model 與 Harness 的未來：誰配合誰？
這不是單選題，而是**雙向收斂**：
* **Harness → Model（為 Harness 練模型）**：商業大廠（OpenAI Codex、Anthropic Claude Code、DeepSeek `dsh`）在 post-training 階段就把自家 Harness 迴圈當訓練場；開源圈則用 `harness-hub` 的 RLVR LoRA 補齊這一段。
* **Model → Harness（為模型瘦身 Harness）**：當模型在 RL 裡自己學會了讀檔、除錯、縮短思考與何時收手，過去為了「防呆」寫的厚重 Agent Framework（多層狀態機、繁複 Plan Mode、過度包裝的微工具）反而會干擾模型並打壞 KV cache。**Harness 會被模型倒逼著瘦身成乾淨的原語層**（Pi 只是第一個引爆點）。

---

## 四、企業架構師的冷水：1:1:1 最致命的陷阱是「生命週期錯配」

講完極客與開源圈的熱血突破，拉回**企業現場**，我們必須對 1:1:1 潑一盆必要的冷水。

極致效能與單位算力成本，必然把技術推向 `1 Model : 1 Hardware : 1 Harness`（就像遊戲主機獨佔最佳化，或 Apple 的 Silicon + OS + App）。但在企業 IT 治理裡，這三層的**生命週期完全錯配**：

* **Hardware 折舊週期**：3–5 年（機房採購、資本支出、驅動與合規驗證）
* **Model 迭代週期**：3–6 個月（新世代模型幾乎每季洗牌）
* **Harness 工具鏈週期**：1–3 個月（團隊換工具、安全策略與工作流持續調整）

如果企業在規劃地端或私有雲 AI 基礎設施時，盲目追求全棧 1:1:1 硬綁死，結果只會是**嚴重的 Lock-in 與升級癱瘓**——卡買了三年不能換，但專屬引擎只支援某幾顆模型，而團隊的 Coding Harness 半年後想換工具，整套系統就得打掉重練。

### 企業真正可落地的解法：「介面解耦，節點特化」

企業不需要在「全通用（慢又貴）」和「全 1:1:1（鎖死）」之間二選一，比較健康的工程分層是把特化關在**可抽換的邊界內**：

1. **對外協議永遠保持標準化（解耦層）**：
   * 無論底層用的是 Strata、Basalt 還是 vLLM，對內網開發團隊一律只暴露標準的 OpenAI / Anthropic 相容 API（Strata 與 Basalt 本身也都提供這兩套端點）與標準 MCP / 工具契約。
2. **多租戶平台走「1 Base Model + N Harness LoRA」**：
   * 如果公司裡同時有團隊用 Pi、OpenCode、Claude Code 或自研內部 Agent，不要為每個團隊各部署一顆完整模型；參考 `harness-hub` 的思路，**底層凍結同一顆主力開源模型，按請求來源動態掛載不同 Harness 的輕量 LoRA**（或評估 multi-harness super-adapter），把硬體利用率撐起來。
3. **只對「高頻主力工作負載」做 1:1:1 專屬節點**：
   * 當企業裡有明確的高頻、穩定、可量化的場景（例如 200 名工程師日常使用的地端 Coding Agent 節點），再針對這個獨立資源池做 **1:1:1 特化**（例如固定 Blackwell 節點 + Basalt NVFP4 + 融合內部規範與指定 Harness 的專屬權重）。
   * 關鍵是把它當成一個**可整組汰換的「算力家電（Appliance）」**來管理，而不是把全公司的應用程式寫死在單一引擎的私有參數上。
4. **優先把內部 Harness 往「薄原語」收斂**：
   * 團隊自建內部 Agent Harness 時，少寫過度耦合特定模型脾氣的肥厚 Prompt 狀態機，盡量收斂成少數確定性高的工具原語（類似 Pi 的設計）。這樣未來無論要換模型，還是要用內部程式碼庫跑 RLVR / LoRA 微調，你的 Harness 才不會變成技術債。

---

## 結語

從 `llama.cpp` 的大一統，到 **Strata** 鎖死模型形狀、**Basalt** 鎖死 Blackwell 硬體，再到 **Pi-Agent** 與 **`harness-hub`** 把 Harness 行為燒進權重，我們正在見證 AI 基礎設施從「通用軟體」走向「軟硬體與工作流共設計」的分水嶺。

對個人開發者來說，1:1:1 意味著一台消費級筆電就能跑出接近雲端旗艦的流暢度；對企業架構師來說，真正的考驗不是追最新的特化引擎，而是**看懂哪一層該標準化解耦、哪一層值得做 1:1:1 垂直壓榨**——把效能吃進口袋，同時把演進的退路留在自己手上。

---

## 參考來源與查核備註

* **Strata Inference Engine**：[Niko1221/Strata](https://github.com/Niko1221/Strata)（`README.md`、`docs/HOW_IT_WORKS.md`、`docs/MODELS.md`、`docs/DETAILS.md`）
* **Basalt Inference Engine**：[jesdga95/basalt](https://github.com/jesdga95/basalt)（`README.md`、`docs/about.md`、`docs/platforms.md`、`cmake/models.cmake`、`docs/models/index.md`、`docs/architecture/adding-a-model.md`）
* **Hugging Face Harness Hub**：[huggingface.co/harness-hub](https://huggingface.co/harness-hub) 與 [Harness Adapters at Scale](https://huggingface.co/blog/harness-adapters-at-scale)
* **DeepSeek Harness (`dsh`)**：[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)（`@deepseek-ai/dsh`，2026 年 8 月發布）
* **社群案例（未獨立複測）**：`Yanyun233` / `YanYunCY` 公開發布之 `Qwen4-35B-A3B Pi-Agent v4` 量化報告與實測數據（基於 `Pi-Agent LoRA` 與 Strata + DFlash2）
