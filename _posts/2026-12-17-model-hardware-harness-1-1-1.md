---
layout: post
title: "當泛用性的代價付不起了：硬體、模型、Harness 如何走向 1:1:1 客製綁定？"
date: 2026-12-17 08:10:00 +0800
permalink: /model-hardware-harness-1-1-1/
description: "從上海魔搭大會觀察與開源現場出發：當軟體成本因 AI Coding 趨近於零、硬體算力成為絕對瓶頸，拆解 Basalt、exo、Strata、harness-hub（Pi LoRA）與 Prefix Cache 如何把硬體、模型、Harness 焊成 1:1:1，以及企業隨時重焊的落地策略。"
categories: [AI 地端部署, AI Agent]
tags: [Strata, Basalt, exo, Blackwell, NVFP4, Qwen3.8-Flash-Next, Qwen4-35B-A3B, Pi-Agent, DeepSeek Harness, harness-hub, Prefix Cache, Agent Harness, 地端 LLM]
image: /assets/images/model-hardware-harness-1-1-1-arch.png
image_alt: "Model × Hardware × Harness 走向 1:1:1 垂直耦合架構圖：對照 Strata、Basalt、harness-hub（Pi vs. DeepSeek dsh）與企業介面解耦落地策略"
author: Wisely Chen
---

**往日我們習慣的 AI 工程邏輯是追求「廣泛相容」：同一批硬體跑很多種模型，同一個模型接很多種 Harness。泛用性確實方便，但泛用性是有代價的——代價就是每一層抽象帶來的算力與顯存損耗。在明年「算力荒」這頭灰犀牛越來越明確、而 AI 應用需求卻持續井噴的當下，這筆抽象稅我們已經付不起了。**

這次在上海魔搭大會上，我聽到最深刻的一個工程洞察就是：**當軟體開發成本因為 AI Coding 趨近於零、而硬體算力極度稀缺時，最划算的做法，就是用極度充足的軟體，去榨乾極度昂貴的硬體。**

於是整個生態正在從「通用拼裝」，轉向三層一對一的垂直耦合：**硬體 → 模型 → Harness（1:1:1）**。

![Model × Hardware × Harness 走向 1:1:1 垂直耦合架構圖](/assets/images/model-hardware-harness-1-1-1-arch.png)

以下把這三層各自的瓶頸與最新的開源實證（**Basalt**、**exo**、**Strata**、**`harness-hub` / Pi-Agent** 與 **DeepSeek V4 Flash Prefix Cache**）一次拆透，最後談企業如何面對「重焊成本」與「介面解耦」的落地策略。

---

## 一、第一層，硬體：絕對的硬 Bottleneck，推理引擎開始「長在晶片上」

硬體現在不只是買不到，而是整個系統最硬的瓶頸，所有的效能優化都必須先從這裡下手。

也因為算力短缺，推理引擎開始出現明顯的分岔：過去我們依賴 `vLLM`、`llama.cpp` 這種跨平台通用型引擎，現在越來越多引擎選擇**放棄泛用性、直接依附單一晶片微架構生長**。

* **NVIDIA Blackwell 專屬化——Basalt（Fork 自 Strata）**：
  [jesdga95/basalt](https://github.com/jesdga95/basalt) 直接放棄 Hopper、Ada 與 Apple Silicon，主卡硬鎖 **NVIDIA Blackwell（`sm_120 / sm_121`）** 與 CUDA 13，直上原生 **NVFP4 / MXFP8** 指令與 STQ-Trellis 混合位元量化（1.50–4.00 bpw）。它內建 9 套獨立手寫後端（涵蓋 `Qwen3.8-Flash-Next`、`Qwen4-35B-A3B`、`DeepSeek-V4.1-Flash` 等 10 顆白名單模型），建置時甚至能用 `-DBASALT_MODELS=qwen4exp` 裁成單模型執行檔。
  有社群開發者在同一張 **RTX 5090** 上跑 `Qwen4-35B-A3B`，僅靠換上針對 Blackwell 單一指令集優化的引擎，對話生成速度就從 **375 tok/s 提升到 538 tok/s，快了 44%**（註：此為社群實測數據，未經筆者獨立複測）。卡沒有換，換的是引擎——同一張卡配上專屬引擎，才算真的把它的算力買回家。

* **Apple Silicon 專屬化——exo**：
  在 Mac 生態也是同樣的邏輯。[exo-explore/exo](https://github.com/exo-explore/exo) 專攻 **Apple Silicon 統一記憶體（UMA）+ MLX + Thunderbolt RDMA（JACCL）**。透過在兩台 **256GB Mac Studio** 串聯架構上做極致特化，在 16 人並發情境下可以跑到 **1000 tok/s** 的總吞吐量，把桌邊型統一記憶體硬體榨出伺服器級的實用價值。

---

## 二、第二層，模型：第二層的軟 Bottleneck，從設計階段就對齊硬體形狀

Foundation Model 練一次動輒千萬美元，練完就定型了，因此**模型尺寸與結構從設計第一天起，就必須算好要塞進哪一種硬體形狀**——例如 `27B` 這個尺寸，往往就是為了讓量化後剛好塞進一張 24GB–32GB 的 RTX 4090 或 5090。

反過來，也有引擎為了把某個「特定硬體拓撲」榨到極限，去鎖定最適合該硬體的單一模型機制。**Strata**（[Niko1221/Strata](https://github.com/Niko1221/Strata)）就是最極端但也最成功的範例：

* **平民硬體拓撲**：鎖定「小 VRAM GPU ＋ 消費級 CPU ＋ 系統 RAM ＋ NVMe SSD」。
* **挑中最適合這個形狀的模型**：`Qwen3.8-Flash-Next`（48 層 × 512 專家 = **24,576 個 experts**，每 token 只啟動 10 個，外加 **28.8 GB n-gram lookup table** 與 MTP / DFlash2 drafter）。
* **1:1 映射排程**：Strata 的技術文件直接稱自己為 *"the Qwen engine"*，它把 **熱專家留在 VRAM**（每 GB 約 700 個）、**所有專家 pin 在系統 RAM 讓 CPU（AVX-512/AVX2）與 GPU 並行計算冷專家**、**28.8 GB n-gram 查表留在 SSD 靠 OS cache 讀取**。

這就是標準的 **「模型 ↔ 硬體 1:1 客製」**：不靠通用計算圖，卻硬是把百億級超大稀疏模型塞進消費級 PC，後來才延伸到結構相近的 `Qwen4-35B-A3B`、`Hy4-Flash` 與 `Inkling 2 Mini`。

---

## 三、第三層，Harness：硬體開源，Harness 節流

Harness 聽起來最不硬核，但對算力帳單的槓桿卻可能最大：**底層引擎把每一步變快 30%–44%，Harness 直接讓你少走 50% 的步數、甚至少算 99% 的前綴。** 這叫「硬體開源，Harness 節流」——兩邊的效果是**相乘**，不是相加。

### 第一招：為了 Harness 特別客製 Model，目標是「少繞路」
很多時候模型像剛報到的新人，很聰明但不熟公司系統（Harness 的工具與呼叫規範），一直叫錯工具再重來，當然狂燒 token。

Hugging Face 主導的 **[harness-hub](https://huggingface.co/harness-hub)** 直接用 RLVR（透過 Harbor 沙盒與 TRL `AsyncGRPOTrainer`）把凍結的 Base Model 放進真實 Agent Harness 裡跑強化學習，練出輕量 LoRA：
* 實測將 **`Qwen3.8-27B`** 放進極簡終端機框架 **Pi**（只有 `read / write / edit / bash` 4 個固定原語、System Prompt < 1K tokens）跑強化學習後：
  * **Terminal-Bench 2.1 通過率從 39% 升到 55%**；
  * **每個任務的中位數輸出 token 從 2.9K 降到 1.5K（幾乎砍半）**。
* 考得更好，寫得還少了一半——這本質上就是用權重對齊省下近一半的推理算力。

為什麼目前社群與 `harness-hub` 練出來的適配模型幾乎都以 **Pi** 為主？拿它跟 DeepSeek 於 2026 年 8 月開源的 **DeepSeek Harness（`@deepseek-ai/dsh`）** 對比就非常清楚：

| 維度 | **Pi (`pi-coding-agent`)** | **DeepSeek Harness (`@deepseek-ai/dsh`)** |
|---|---|---|
| **核心哲學** | **極簡原語（Primitives, not features）** | **萬物皆外掛（Everything is a Plugin）** |
| **工具介面** | 預設固定 **4 個工具**（`read / write / edit / bash`）+ **<1K token** system prompt | 基於 Cordis 框架的多模式平台（`Standard / Code / Minimal / Creator`），含記憶、Web UI、browser-use 與 sub-agent hooks |
| **RL 訓練友善度** | 動作空間極小、介面穩定、rollout 成本低，LoRA 極易收斂且不易過期 | 外掛與模式一換，工具與 prompt 就變動，單一 LoRA 難以涵蓋所有組合 |

甚至社群（如 `Yanyun233` / `YanYunCY`）更進一步做了民間版 1:1:1 融合：`Qwen4-35B-A3B Pi-Agent v4` 直接把 `Pi-Agent LoRA` 融回 BF16 並做 256 專家 imatrix 量化成 **18.22 GiB**，再搭配 **Strata + DFlash2 + CPU P 核綁定**，依發布者公開實測，在 **RTX 4060 8GB 筆電 + 32GB RAM** 跑出 **82.0–89.5 tok/s** 與 96K 長上下文。

### 第二招：調試 Harness Prefix Cache，目標是「少重算」
除了讓模型少繞路，Harness 本身的工程紀律也能直接省掉天量算力。只要 Harness 採取嚴格的「唯追加（append-only）」對話歷史、不隨意在系統提示詞插入變動的時間戳或隨機 ID，KV Prefix Cache 就能一直保持熱度。

* 社群開發者（如 Evan Kim）使用 **Pi** 接 **DeepSeek V4 Flash** 執行超長任務，在總計將近 **10 億個 input tokens（約 9.47 億）** 的呼叫中，達到 **99.93% 的 Cache 命中率**，帳單僅花費 **$2.65 美元**——token 照送，但前面那一大段上下文幾乎完全不用重算。

---

## 四、模型換代怎麼辦？在 AI Coding 時代，「重焊一次」反而最划算

過去企業不敢把硬體、模型、Harness 綁成 1:1:1，最大的顧慮是**生命週期錯配**：硬體折舊 3–5 年、模型 3–6 個月洗牌、Harness 工具鏈每季都在改，過去重寫一次專屬推理引擎或微調管線要工程師半年時間，鎖死風險太高。

但現在遊戲規則已經反轉了：
* **硬體是極度稀缺的「船體」（3–5 年最穩定的錨點）；**
* **在 AI Coding 能力加持下，寫軟體的邊際成本正在崩跌、趨近於零。**

當更聰明的新模型出來，企業只需要在同一批已經買好的硬體上，靠 AI 輔助快速把專屬引擎、LoRA 與 Harness 重新對齊一次、跑完自動化 Benchmark 驗證就上線——**硬體是船體，模型是 Engine，中間連接的鋼筋水泥（Inference Engine、LoRA、Harness）隨時可以重焊。**

### 企業落地時的兩條保護線

即使決定擁抱「硬體錨點 + 軟體重焊」，在企業正式環境裡仍建議守住兩個邊界，避免應用層被底層特化綁死：
1. **對外協議標準化（介面解耦）**：底層無論跑 Basalt、Strata、exo 還是 vLLM，對內網應用一律只暴露標準 OpenAI / Anthropic 相容 API 與標準 MCP 工具契約，讓業務程式碼不需要跟著底層重寫。
2. **多租戶走「1 Base + N LoRA」，主力場景走「算力家電（Appliance）」**：多團隊混用不同工具時，凍結主力底座動態掛載不同 Harness LoRA；針對高頻穩定的核心場景（例如數百名工程師日常用的地端 Coding Agent 節點），再整組打包成可隨時重焊升級的 1:1:1 專屬節點。

---

## 結語

明年的「算力荒」是一頭大家都看得到的灰犀牛。多數人還在想辦法怎麼搶到更多卡，但能買到的卡就這麼多——當軟體極度充足、硬體極度稀缺，真正的差距，會比在**誰能靠「硬體 × 模型 × Harness 1:1:1」從同一張卡裡榨出更多產出**。

---

## 參考來源與查核備註

* **Basalt Inference Engine**：[jesdga95/basalt](https://github.com/jesdga95/basalt)（`README.md`、`docs/about.md`、`docs/platforms.md`、`cmake/models.cmake`、`docs/models/index.md`、`docs/models/qwen4-35b-a3b.md`）；RTX 5090 跑 `Qwen4-35B-A3B` 從 375 tok/s 提升至 538 tok/s 為社群實測案例引述（未獨立複測）
* **exo（Apple Silicon 分散式推理）**：[exo-explore/exo](https://github.com/exo-explore/exo)（MLX + Thunderbolt RDMA / JACCL）；2 × 256GB Mac Studio 16 人並發 1000 tok/s 為作者於上海魔搭大會現場觀察與交流記錄
* **Strata Inference Engine**：[Niko1221/Strata](https://github.com/Niko1221/Strata)（`README.md`、`docs/HOW_IT_WORKS.md`、`docs/MODELS.md`、`docs/DETAILS.md`）
* **Hugging Face Harness Hub**：[huggingface.co/harness-hub](https://huggingface.co/harness-hub) 與 [Harness Adapters at Scale](https://huggingface.co/blog/harness-adapters-at-scale)（含 `Qwen3.8-27B` 在 `pi` 上 Terminal-Bench 2.1 從 39% → 55%、每任務 token 從 2.9K → 1.5K 實測）
* **DeepSeek Harness (`dsh`)**：[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)（`@deepseek-ai/dsh`，2026 年 8 月發布）
* **Pi + DeepSeek V4 Flash Prefix Cache**：開發者實測近 10 億 input tokens 達 99.93% 快取命中率（$2.65 美元）之社群實測紀錄
* **Qwen4-35B-A3B Pi-Agent v4**：`Yanyun233` / `YanYunCY` 公開發布之融合量化報告與 RTX 4060 實測數據（未獨立複測）
