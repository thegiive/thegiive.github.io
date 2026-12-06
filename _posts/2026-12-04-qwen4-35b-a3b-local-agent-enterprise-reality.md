---
layout: post
title: "Qwen4-35B-A3B 開源實拆：從被酸難產到 4 小時全生態跟進，57B 權重與 RTX 5090 單卡硬核實測"
date: 2026-12-04 20:00:00 +0800
permalink: /qwen4-35b-a3b-local-agent-enterprise-reality/
description: "Qwen 4 終於出來了，率先登場的是 Apache 2.0 開源的 MoE 35B（Qwen4-35B-A3B）：原生多模態、每 token 僅啟用 3B、原生 1M context，短短四小時 Ollama、oMLX、Google LiteRT-LM、LM Studio、Unsloth 與 vLLM 全數跟進。本文整合官方規格、Artificial Analysis 評測、發布 8 小時社群回報，並加入筆者自有 RTX 5090（32GB）四模型同場實測與 1M／256K／128K 深度壓測：揭開單卡開 1M 反而慢 5 倍、128K＋MTP 才是 196–213 tok/s 甜蜜點、關思考愛包 Markdown 但開思考 1 秒翻盤的實戰真相。"
categories: [AI 地端部署, AI 工具實測]
tags: [Qwen4, Qwen4-35B-A3B, RTX 5090, 實測, 開源模型, MoE, N-gram Embedding, Engram, MTP, 1M Context, Artificial Analysis, DeepSWE, FrontierCode, Ollama, oMLX, LiteRT-LM, Unsloth, vLLM, llama.cpp, 企業架構, Agent Harness]
image: /assets/images/qwen4-35b-a3b-local-agent-enterprise-reality-cover-1200.jpg
image_alt: "Qwen4-35B-A3B、Qwen3.8-Flash-Next、Qwen3.8-27B 與 Inkling2 Mini 在 DeepSWE v1.1、Terminal Bench 4.1、FrontierCode-AA 2.0、AA-Briefcase v1.1、AutomationBench-AA 等 12 項基準的跑分比較圖"
author: Wisely Chen
---

**Qwen 4 終於出來了，這一次率先登場的是 MoE 架構的 35B。**

過去這幾週，社群對 Qwen 4 的吐槽幾乎沒停過：從今年 3 月核心團隊異動後的進度疑雲、11 月中旬旗艦 `Qwen4-Max Preview` 上線被中文圈開酸「[最嚇人的竟然是這已經是旗艦版](https://x.com/YxzRainy/status/2120381816930713866)」、「[Anthropic 反蒸餾取得重大突破](https://x.com/laopai1990/status/2120496875141054870)」，到英文圈瘋傳的「[Qwen 4 廢話爆料體](https://x.com/Layton_Gott/status/2118936719596699825)」（內部人士透露它會在發布日當天發布、消息來源指出 4 比 3.8 大）。加上上一代 Qwen3.8 跳過了小 MoE，連發布前三天都還有開發者在 X 上篤定 [35B-A3B 根本被砍了](https://x.com/JaredRonis/status/2127913256820047873)。

結果台北時間 **2026 年 12 月 4 日上午 10:06**，阿里 Qwen 團隊直接甩出 **Apache 2.0** 開源的 **[`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B)**。早上十點那會兒 Ollama、vLLM 跟官方 API 都還在 404，不到四個小時，從 Ollama、oMLX、LM Studio、Unsloth、vLLM 到 **Google 端側團隊的 LiteRT-LM** 全部親自下場跟進。

這份規格表幾乎踩中了企業地端部署最想要的全部關鍵字：原生多模態（文字、圖片、影片）、總參數 35B 的混合專家（MoE）主幹、每 token 只啟用 **3B** 參數、原生 **1M（1,048,576）tokens** 上下文，量化後 18GB 記憶體就能在單機跑起來，還在 [Artificial Analysis](https://artificialanalysis.ai/models/qwen4-35b-a3b) 拿下 40B–150B 開源第一。

不過，規格表跟跑分榜看再多，不如直接搬上自己的機台跑一輪。今天下午筆者直接把 `Qwen4-35B-A3B` 拉進自建的 **RTX 5090（32GB 顯存）** 測試環境，跟手邊三個現役主力部署（**QUASAR Qwen3.8-27B**、**Strata Qwen3.8-Flash-Next**、**NInfer DSpine Huihui Qwen3.8-27B**）同場對決，再把 Qwen4 的 **1M、256K、128K＋MTP** 全部壓測一遍。

把官方規格、Artificial Analysis 評測、發布 8 小時社群回報跟筆者的 5090 實測攤開對照，有四個企業導入前一定要先看懂的真相：

1. **名字叫 35B，實際權重帳本是 57B**：外掛 20B N-gram 查表與 2B MTP；光 `UD-Q4_K_XL` 主模型加 MTP 與視覺模組就佔 **36.46 GiB**，已經超過單張 5090 的 32GB 顯存，全靠 Engram 映射與記憶體編排落地。
2. **單張 5090 千萬別無腦開 1M 或 256K**：實測 1M 雖然真能塞進 1,048,000 tokens 沒 OOM，但 prefill 要等 **12 分 43 秒**；只要把上限調回 **`128K + MTP`**，不需額外卸載運算權重，中文長篇生成直接暴衝 **67%～72%（196–213 tok/s）**。
3. **關思考愛包 Markdown、算帳會翻車，但開思考 1 秒內翻盤**：在七題企業負載測試裡，Qwen4 關思考首輪嚴格合格率落後於 27B 與 Flash-Next；但一開思考，邏輯與商業計算分別只要 **0.95 秒／1.35 秒**就全對，比其他三款都快，搭配 JSON Mode 就能直接鎖死格式。
4. **每題成本便宜 6 倍，卻因高推理「超級話多」在 AA 跑出 14.3 分鐘**：單步吐字很快，不設 Thinking Budget 會直接拖垮同步互動與單卡併發。

以下從架構、跑分、筆者 5090 實測到 6 大生態路線，一次把帳算清楚。

---

## 影片解說

[觀看本文的影片解說（1 分鐘精華短片）：Qwen4-35B-A3B 開源實拆：其實是 57B？RTX 5090 單卡實測 128K＋MTP 飆破 200 tok/s！ #Shorts](https://www.youtube.com/watch?v=UVFSWgpgL7Y)

影片依據本文整理，涵蓋：57B 權重與單卡 32GB 門檻、RTX 5090 實測 1M 延遲陷阱 vs. 128K＋MTP 飆破 200 tok/s、關思考／開思考翻盤、高推理話多警訊、原生多模態實測，以及日常選型判斷。

---

## 一、「35B-A3B」背後其實是 57B：多出來的 22B 與「8 GiB 扛百萬上下文」的秘密

不少人第一眼看 Artificial Analysis 的規格欄都會愣一下：官方明明命名為 `Qwen4-35B-A3B`，為什麼評測平台標註的總參數卻是 **57B**？

這兩組數字都沒寫錯，差別只在於有沒有把「非傳統 Transformer 主幹」的輔助層算進去。把整個 Hugging Face checkpoint（BF16 約 114GB）拆開來看，參數帳本長這樣：

```text
Qwen4-35B-A3B 完整 Checkpoint（約 57B 總參數）
├── 1. MoE 主幹網路（~35B 總參數｜每 Token 僅啟用 ~3B）
│      └── 混合注意力：每 4 層有 3 層 Gated DeltaNet 線性注意力 ＋ 1 層 Qwen Sparse Attention (QSA)
│      └── 撐起原生 1,048,576 (1M) Context 與原生多模態（文／圖／影）
│      └── 搭配 vLLM 原生 NVFP4 KV Cache，1M 上下文僅佔約 8 GiB 顯存
├── 2. N-gram Embedding 查表層（~20B｜又稱 Per-Layer N-gram / Engram）
│      └── 掛載於淺層的 1,000 萬級 bigram / trigram 查表
│      └── 把大量靜態知識與詞彙記憶搬離核心矩陣乘法，可卸載至 RAM／SSD
└── 3. Multi-Token Prediction 模組（~2B｜原生 MTP）
       └── 內建多 Token 預測頭，直接支援 llama.cpp / oMLX / SGLang 投機解碼加速
```

看懂這張結構圖，你就看懂 2026 下半年開源小模型衝高分的真正路線：**把算力壓到極度稀疏（3B active），把知識記憶外掛成查表（20B N-gram），把長上下文 KV Cache 交給線性注意力＋NVFP4 壓縮，再把解碼加速寫進原生架構（2B MTP）。**

也因為這份 57B 的真實體積，以筆者實際部署在 5090 的 `UD-Q4_K_XL` 為例：主模型分片合計 **33.751 GiB**、MTP 模組（Q8\_0）**1.869 GiB**、視覺 projector（BF16）**0.841 GiB**，還沒算 KV Cache 就已經來到 **36.46 GiB**，超過單張 32GB 顯卡容量。所以企業做機房規劃時，千萬不能再拿舊款 35B 模型去估顯存與主機 RAM。

---

## 二、官方跑分與發布 8 小時社群速報：修 bug 強、寫可合併新碼有上限

先看官方與 Artificial Analysis 獨立評測（均為思考模式，越高越好）的跨模型對照：

| 比較維度 | **[Qwen4-35B-A3B（xhigh）](https://artificialanalysis.ai/models/qwen4-35b-a3b)** | **[Qwen3.8-Flash-Next](https://artificialanalysis.ai/models/qwen3-8-flash-next)** | **[Qwen3.8-27B（xhigh）](https://artificialanalysis.ai/models/qwen3-8-27b)** |
|---|---|---|---|
| **架構型態** | 混合 MoE（GDN＋QSA＋N-gram） | 超稀疏 MoE（GDN＋QSA＋N-gram） | 稠密 VLM（Dense） |
| **總參數／啟用參數** | 35B 主幹（全包約 **57B**）／**3B** | 125B 主幹（＋51B N-gram）／**6B** | 27B／**27B** |
| **原生上下文** | **1,048,576（1M）** | 262,144（256K） | 256K |
| **授權條款** | **Apache 2.0** | Open-weights | Apache 2.0 |
| **綜合 Intelligence Index** | **25** *(40B–150B 開源第一，中位數 9)* | **28** | **20** |
| **軟體工程 FrontierCode-AA 2.0** | 16.1% | **27.1%** | 14.9% |
| **程式與終端 Terminal-Bench 4.1** | 21.2% | **24.2%** | 5.6% |
| **知識工作 AA-Briefcase v1.1（Elo）** | 1486 | **1566** | 1391 |
| **SaaS 流程 AutomationBench-AA** | **57.9%** | 55.9% | 48.2% |
| **官方 DeepSWE v1.1（修 bug）** | **61.8** | 58.7 | 42.2 |
| **AA 單題平均評測成本** | **US\$0.55** *(xhigh)* | — | **US\$3.53** |

> **口徑提醒**：上表 Artificial Analysis 分數均屬於官方／原模型部署的思考模式成績，不能直接等同本機 `IQ3_S`、`NVFP4` 或 `UD-Q4_K_XL` 量化版的實測能力；`Qwen3.8-27B` 的分數也不能直接套用給下文 NInfer 所使用的 Huihui 衍生權重。

把細項攤開，三者的強弱光譜非常清晰：**Flash-Next 在軟體工程（27.1%）、終端操作（24.2%）與知識工作（1566 Elo）全面領先**；**Qwen4-35B-A3B 則在跨應用 SaaS 流程自動化（AutomationBench-AA 57.9%，小勝 Flash-Next 2 個百分點）與 DeepSWE 修 bug（61.8）佔優**，並把單題成本壓低約 6 倍。

發布後 8 小時內，X 社群在各路硬體上的初步實測也陸續出爐：
* **速度一致好評**：RTX 5090（`llama.cpp` / `UD-Q4_K_XL`）prefill ~13.2K、decode **~216 tok/s**（[@gosrum](https://x.com/gosrum/status/2128734705805893725)）；Q4 high reasoning **173 tok/s**（對比 Inkling 2 Mini 的 107，[@analogalok](https://x.com/analogalok/status/2128738127779099054)）；RTX 4090（Q4 / 64K）**91–95 tok/s**（[@intheworldofai](https://x.com/intheworldofai/status/2128722531976909095)）；Apple M5 Pro 64GB（oMLX Q6 MTP）**~77 tok/s**（[@bengtatsu](https://x.com/bengtatsu/status/2128783650691137932)），M5 開啟原生 MTP 再提速 **+22%**（[@Akeboshi_emeru](https://x.com/Akeboshi_emeru/status/2128682000068260282)）；機房單張 B300（vLLM FP8）官方實測 **514 tok/s**。
* **品質分歧很誠實**：在單次發票工具呼叫測試裡，Qwen4 以 26 秒 0 錯勝過 Qwen3.8-27B 的 67 秒錯 1 題（[@zekeatra](https://x.com/zekeatra/status/2128792858648051924)）；但也有開發者跑自家基準指出 dense 27B 比較扎實、日常對話 27B 較穩（[@golbin](https://x.com/golbin/status/2128786360907812897)）；而對比 Flash-Next，FrontierCode 落後 11 分也讓部分工程師直言「[為了寫 code 不值得換](https://x.com/JxyHelper/status/2128674858003570958)」。

---

## 三、筆者 RTX 5090 單卡硬核實測：四模型同場對決，以及 1M／256K／128K 的殘酷真相

社群貼文多半只測單一指標，為了驗證 Qwen4-35B-A3B 在真實企業工作負載下到底能不能取代我原本跑在 **RTX 5090（32GB 顯存、Intel Core Ultra 7 265K、62.1 GiB RAM）** 上的主力模型，我在 **2026 年 12 月 4 日** 跑了一套完整的本機同場比較（全 local-only、無雲端 fallback、單請求、temperature 0、seed 42、停掉其他大型模型與 Whisper）。

### 1. 四模型七題企業負載對決（16K、關閉思考首輪＋開思考補測）

這七題涵蓋企業日常最常碰到的情境：**繁中維護公告三行改寫、四人邏輯推理、多段折扣與含稅商業計算、Python 區間合併（88 個固定與隨機測試案例）、JSON 結構化擷取、8.7K tokens 長文查找（含偽指令干擾）、以及單張庫存圖表圖片理解**。

所有模型都在暖機並排除文字提示快取後記錄端到端總耗時，同時區分「嚴格格式＋內容合格數（7 題）」與「客觀內容答對數（6 題，不因包了 Markdown 扣分）」：

| 實測指標（RTX 5090 單卡，16K） | **Qwen4-35B-A3B**<br>*(UD-Q4\_K\_XL / llama.cpp)* | **QUASAR Qwen3.8-27B**<br>*(NVFP4 / vLLM)* | **Strata Flash-Next**<br>*(IQ3\_S / MTP spec 4)* | **NInfer DSpine 27B**<br>*(Huihui NVFP4 / DSpine K11)* |
|---|---|---|---|---|
| **嚴格格式＋內容合格數（關思考首輪）** | **1／7** | **4／7** | **6／7** | **6／7** |
| **六題客觀內容答對數（關思考首輪）** | **4／6** | **5／6** | **5／6** | **5／6** |
| **Python 執行測試案例** | 88／88 | 88／88 | 88／88 | 88／88 |
| **七題暖機無快取總耗時** | **4.242 秒** | 19.379 秒 | 8.010 秒 | **1.677 秒** |
| **邏輯題開思考補測（全對）** | **0.950 秒** | 11.461 秒 | 3.518 秒 | 1.093 秒 |
| **商業計算開思考補測（全對）** | **1.352 秒** | 19.635 秒 | 4.488 秒 | 2.369 秒 |
| **JSON 模式擷取補測（全對）** | **0.386 秒** | 4.213 秒 | 1.464 秒 | 0.231 秒 |
| **部署顯存快照** | 約 24.5 GiB | 約 26.5 GiB | 約 28.9 GiB | 約 30.7 GiB |

這張表直接打臉了「看總分盲買」的做法，也挖出三個非常具體的工程細節：

* **別被 Qwen4 首輪的 `1/7` 嚇到，但也別假裝它沒毛病**：Qwen4 關思考時，Python（88/88）、JSON 擷取、8.7K 長文查找跟圖片理解其實**內容全部答對**；它掉的 3 題純粹是因為沒開 JSON Mode 時很愛幫你包一層 Markdown，外加中文改寫沒乖乖分三行。真正能力失手的是關思考狀態下的**邏輯題與商業計算**（總額算成 54,621，正解 47,624）。
* **一開思考與 JSON Mode，Qwen4 瞬間變成最快解題王**：補測開啟思考後，Qwen4 邏輯題只花 **0.950 秒**、商業計算只花 **1.352 秒**就六個數值全對，完成時間比 QUASAR 27B（11.46 秒／19.64 秒）、Strata Flash-Next（3.52 秒／4.49 秒）甚至 NInfer 27B（1.09 秒／2.37 秒）都短；切進 JSON 模式做結構化擷取也只要 **0.386 秒**就純 JSON 全過。
* **誠實邊界**：這只是七題小樣本與兩題開思考補測，代表上述工作負載下的部署取捨，並不足以宣稱「Qwen4 全面等同或超越 Qwen3.8-27B」，也不能直接改寫成七題 7/7。

### 2. 單張 5090 壓測 1M、256K、128K＋MTP：為什麼我強烈建議鎖在 128K？

接下來我開啟原生 `draft-mtp`（Q8\_0，最多 3 個 draft tokens，q8\_0 KV，Flash Attention），針對單張 5090 實測了 **1M 與 256K 容量上限**，以及 **256K vs. 128K 在相同中文業務紀錄（1K／4K／16K／32K，固定輸出 512 tokens、零快取、三輪中位數）**的真實速度：

**A. 容量實測（重複填充文字＋回傳 `CAPACITY_OK`，零快取、零 OOM）：**

| 設定 | 實際輸入 tokens | Prefill 速度 | 首字時間（TTFT） | 顯存峰值（取樣） |
|---|---|---|---|---|
| **1M＋MTP** | **1,048,000** | **1,374.4 tok/s** | **762.68 秒（約 12 分 43 秒）** | 約 29.6 GiB（剩 1,756 MiB） |
| **1M＋MTP** | 16,384 | 1,118.5 tok/s | 14.66 秒 | 約 29.6 GiB |
| **256K＋MTP** | **262,000** | **5,487.3 tok/s** | **47.79 秒** | 約 29.9 GiB（剩 1,530 MiB） |
| **256K＋MTP** | 16,384 | 5,841.2 tok/s | 2.81 秒 | 約 29.9 GiB |

1M 確實能跑完一百萬 tokens 不 OOM，但代價極為殘酷：**因為單張 5090 塞不下這麼大的 KV 與暫存，auto-fit 被迫把更多權重卸載到 CPU，連只塞 16K 輸入都要花 14.6 秒，比 256K 設定慢了 5.2 倍。**

**B. 256K vs. 128K 同輸入長篇生成（固定 512 tokens、三輪中位數）：**

| 相同中文業務輸入 | 首字時間（256K → **128K**） | Prefill 速度（256K → **128K**） | 長篇生成速度（256K → **128K**） | 512 tokens 總耗時（256K → **128K**） |
|---|---|---|---|---|
| **約 1K** | 0.448s → **0.252s** | 2,584 → **5,134 tok/s** | 127.9 → **213.3 tok/s** | 4.459s → **2.647s** |
| **約 4K** | 1.248s → **0.556s** | 3,406 → **8,121 tok/s** | 118.2 → **199.8 tok/s** | 5.641s → **3.102s** |
| **約 16K** | 4.654s → **1.932s** | 3,564 → **8,735 tok/s** | 115.0 → **195.5 tok/s** | 9.081s → **4.546s** |
| **約 32K** | 9.368s → **3.977s** | 3,504 → **8,390 tok/s** | 115.5 → **198.1 tok/s** | 13.833s → **6.557s** |

這組數字非常震撼：**同一套模型、量化與硬體，只把啟動參數的最大 context 從 256K 降到 128K，因為不再需要把運算權重額外卸到 CPU，生成速度直接暴衝 67%～72%（站穩 196～213 tok/s），prefill 直接翻 2 倍到 2.45 倍！**

### 3. 補測對決 NInfer 27B 128K：戳破「短答案 800 tok/s」迷思

前面 16K 七題測試裡，NInfer DSpine 27B 總耗時只有 1.677 秒（短答案引擎回報高達 509～807 tok/s），看起來神擋殺神。所以我特地把 NInfer 也拉上 128K，用同一批中文業務紀錄跑固定 512-token 長篇輸出對決：

* **NInfer 128K＋DSpine**：成功通過 130,007-token 容量題（首字 25.87 秒、無 OOM），1K／4K／16K／32K 的首字與 prefill 確實比 Qwen4 更快（1K 首字 0.080 秒 vs. 0.252 秒）。
* **但長篇生成直接現出原形**：固定輸出 512 tokens 時，NInfer 速度落回 **166.2～177.7 tok/s**，**反而慢於 Qwen4 128K＋MTP 的 195.5～213.3 tok/s**；而且 NInfer 128K 顯存峰值衝到 **30.77 GiB（最低僅剩 602 MiB 餘裕）**，幾乎沒有其他 GPU 程序的同駐空間。

**跑完這整輪 5090 實測，我自己最後留在 5090 機台上常駐運作的主力配置，正是 `Qwen4-35B-A3B 128K + MTP`（預設關閉思考，需要邏輯／算帳時由請求指定開思考，結構化輸出走 JSON Mode）。**

### 4. 凌晨實測更新（2026-12-05 02:00）：Strata 火速支援 Qwen4-35B，Q4 vs. Q8 同卡對決

文章發布沒幾個小時，本來筆者還寫著希望未來能看到 Qwen4 接上 **Strata** 跑 Q8；沒想到剛準備睡覺，Strata 作者 Niko 被網友敲碗後直接連夜推出新版支援 **Qwen4-35B-A3B**。於是凌晨兩點又把 **Strata＋Qwen4 35B（Q4 vs. Q8）** 搬上同一張 RTX 5090 實測（設定同為 `128K＋MTP`、關閉思考）：

| 實測指標（RTX 5090，Strata 128K＋MTP，關思考） | **Qwen4 Q4** | **Qwen4 Q8** | 差距與結論 |
|---|---|---|---|
| **長篇生成速度** | **341～371 tokens/s** | 281～288 tokens/s | **Q4 快約 20%～30%**（直接衝上 350+ tok/s） |
| **GPU 顯存佔用** | **25.4 GiB** | 30.9 GiB | Q4 留有約 6.6 GiB 餘裕；Q8 幾乎貼頂 |
| **256K 容量測試** | — | **通過** | 實際輸入 262,000 tokens 後約 **31.17 秒**開始回應 |

這組深夜實測直接驗證了前文說的「第一天原生 `llama.cpp` 只是起點，專屬引擎外掛一跟上立刻跳檔」：透過 Strata 跑 Q4，生成速度直接從原生 `llama.cpp` 的 196–213 tok/s 跳到 **341～371 tok/s**；至於日常 32GB 單卡部署，**Q4 在速度（快 20%～30%）與顯存餘裕（25.4 GiB vs. 30.9 GiB）都明顯比 Q8 更適合目前日常使用**。

---

## 四、為何單卡 213 tok/s，在 Artificial Analysis 卻一題跑 14.3 分鐘？

把筆者的單卡實測（196–213 tok/s）跟 Artificial Analysis 的評測（平均一題 **14.3 分鐘**）擺在一起看，這顆模型的脾氣就完全透明了：**它吐字飛快，慢是因為最高推理強度（Xhigh）下超級話多。**

* **QwenCloud 官方 API 定價**（無免費額度，但直接打穿地板）：
  * **國際區**：輸入 **US\$0.06**／輸出 **US\$0.36**（每百萬 tokens，Batch 再打 5 折）。
  * **中國區**：輸入 **US\$0.057**／輸出 **US\$0.339**（每百萬 tokens），**快取命中僅 US\$0.003**；輸入單價約只有旗艦 `Qwen4-Max` 的 **1/25**。
  * **加分項**：原生支援 **Anthropic API 介面**，並內建聯網搜尋與 PDF 解析。
  * **第三方排雷**：截稿當下 **OpenRouter 仍只有 Qwen4-Max、尚未上架 35B-A3B**，Fireworks、Together 等第三方推論商也暫未官宣。
* **Artificial Analysis 的成本與話多帳本**：
  * Xhigh 推理模式下，跑完一題平均只要 **US\$0.55**，比 Qwen3.8-27B 的 **US\$3.53** 便宜大約 **6 倍**。
  * 代價是整套評測吐出約 **1.75 億（175M）tokens**（同級中位數僅 95.9M，幾乎兩倍），把平均單題耗時硬生生拉到 **14.3 分鐘**（同級中位數 5.3 分鐘）。

這也再次印證我 5090 實測後的配置邏輯：**千萬不要全域無上限開思考。** 預設關閉思考享受 0.25 秒首字與 200 tok/s 速度，只在真正需要複雜推理或背景 Agent 任務時按需開思考並鎖定 `reasoning_budget_tokens`，才是兼顧速度與智商的正確用法。

---

## 五、發布 4 小時全生態殺瘋了：按設備對號入座的 6 種落地路線

這次 Qwen4-35B-A3B 最誇張的地方，是發布不到四小時整個開源與大廠生態就全面到位。直接按你的硬體環境對號入座：

| 設備與情境 | 推薦方案 | 關鍵規格與上手重點 |
|---|---|---|
| **開發者一鍵接 Coding Agent** | **[Ollama](https://ollama.com/library/qwen4)** | 預設 36–37GB（支援視覺＋1M context）。內建 Agent 啟動指令免手配環境變數：`ollama run qwen4`、`ollama launch claude --model qwen4`、`ollama launch openclaw --model qwen4`（也可替換為 `opencode` 或 `hermes`） |
| **Apple Silicon Mac（原生滿血）** | **oMLX v0.8.5（`mlx-community`）** | 補齊視覺＋MTP 加速＋SSD 卸載。開 SSD 卸載後 **3-bit（`oQ3e-mtp`）常駐僅 18.1GB**、**4-bit（`oQ4e-mtp`）常駐 22.4GB** |
| **36GB Mac／跨平台單檔免折騰** | **Google LiteRT-LM（`litert-community`）** | Google 端側團隊打包單一 `.litertlm` 檔，支援 Metal、TensorRT-RTX 與純 CPU（32GB RAM 起），官宣 **36GB Mac 跑滿 1M context 不觸發 swap**，並相容 Google Antigravity SDK |
| **圖形介面／消費級單卡本機** | **LM Studio / [Unsloth GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)** | LM Studio 官方同步上架 4/6/8-bit GGUF；Unsloth 提供動態 GGUF（3-bit 約 18GB RAM）與自動 Engram 卸載 |
| **企業機房／高併發伺服器** | **vLLM / SGLang（RadixArk）** | vLLM 官方 recipe 靠原生 **NVFP4 KV Cache** 把 1M context 壓到 **8 GiB 顯存**，單張 B300 FP8 實測 514 tok/s，首發支援 AMD MI350X/355X 與平頭哥真武 PPU；SGLang 可搭配 RadixArk 46.9GB NVFP4 版 |
| **沒有大記憶體／先跑 PoC** | **QwenCloud 官方 API** | 國際區 \$0.06／\$0.36（Batch 5 折）、快取命中 \$0.003，原生支援 Anthropic API 介面 |

---

## 六、企業 AI 架構師落地評估：五項選型推薦與 Day-1 四條 Harness 護欄

把 Artificial Analysis 思考模式評測與筆者 RTX 5090 單卡實測合在一起看，如果你要在這四套部署裡做選擇，直接照下面這 **五項推薦** 對號入座最快：

1. **Coding 較佳 → Strata／Qwen3.8-Flash-Next（開思考）**
   AA 軟體工程 FrontierCode-AA 2.0（**27.1%**）與終端操作 Terminal-Bench 4.1（**24.2%**）都是最高分，硬派開發與寫新架構仍以它為首選。
2. **Agent 較好 → 分兩路選**
   **知識工作、文件產出與 Coding Agent** 選 **Strata／Flash-Next**（AA-Briefcase 1566 Elo 領先）；**CRM 與跨應用 SaaS 流程自動化** 暫選 **Qwen4 開思考**（AutomationBench-AA **57.9%** 領先 Flash-Next 2 個百分點，差距不大但速度與顯存優勢明顯）。
3. **速度快 → 短回答選 NInfer，長篇生成選 Qwen4＋MTP**
   追求極致短回答與首字延遲選 **NInfer DSpine 27B**（1K 首字 0.080 秒）；若是長篇生成，在本機關思考的 512-token 長回答測試中，**Qwen4 128K＋MTP（196～213 tok/s）** 明顯快過 **NInfer（166～178 tok/s）**。
4. **綜合聰明 → Strata／Flash-Next（開思考）**
   以 AA 綜合 Intelligence Index（**28 分** vs. Qwen4 的 25 分、27B 的 20 分）為主要依據。
5. **無腦衝、日常預設 → Qwen4＋128K＋MTP＋開思考**
   在單卡速度、能力品質與顯存餘裕之間取得最均衡的折衷；如果你願意多等幾秒、品質優先，就直接切 **Strata／Flash-Next**。

> **再次提醒**：以上 AA 分數屬於原模型部署成績，無法直接等同本機 `IQ3_S`／`NVFP4`／`UD-Q4_K_XL` 量化版的實測分數；`Qwen3.8-27B` 的 AA 分數亦不可直接套用給 NInfer 的 Huihui 衍生權重。

| 應用場景 | 建議態度 | 核心理由 |
|---|---|---|
| **CI/CD 背景修 bug、CRM／跨應用 SaaS 流程 Agent** | **高度推薦** | DeepSWE 61.8＋AutomationBench-AA 57.9%＋1M context＋Apache 2.0；非同步排程不怕長思考，既有測試與流程規則可直接驗證 |
| **地端超長文件／多模態批次檢核（合約、財報、截圖）** | **高度推薦** | 原生 1M context＋原生多模態＋8 GiB NVFP4 KV Cache，不需切碎 RAG 就能整份吞 |
| **內網開發者本機私有化助手（接 Claude Code / OpenClaw）** | **強烈推薦** | Ollama 一行指令接好 Agent、5090 開 `128K + MTP` 穩跑 196–213 tok/s、Mac 18–24GB 記憶體可跑，敏感程式碼完全不出內網 |
| **結構化抽取與低延遲即時互動** | **推薦（須加護欄）** | 預設關思考（0.25s 首字）＋強制開啟 **JSON Mode** 避開 Markdown 包裝問題；邏輯與算帳改由請求按需開思考 |
| **高難度綠地開發、無人審查自動 Merge** | **改選 Flash-Next** | Qwen4 的 FrontierCode-AA 2.0 僅 16.1%，明顯落後 Flash-Next 的 27.1% |

### Day-1 導入實務：四條必加的 Agent Harness 護欄

1. **單卡鎖定 128K 甜蜜點，分清 20B N-gram 擺放位置**：32GB 單卡（如 5090）別無腦開 1M 或 256K，避免 auto-fit 把運算權重擠到 CPU 拖慢 5 倍；多人併發機台優先把 20B N-gram 表釘在高速 RAM，個人筆電才開 SSD offload。
2. **原生 MTP 投機解碼開好開滿**：模型內建 2B MTP 模組（`llama.cpp` 開 `--spec-type draft-mtp`，M5 實測 +22%，5090 128K 穩跑 196–213 tok/s），直接對沖話多帶來的總耗時。
3. **「預設關思考＋按需開思考＋JSON Mode」三件套寫進 Harness**：這是我 5090 實測最有感的保命符——一般查詢與摘要關思考換 0.25 秒首字；進邏輯、商業計算或背景修 bug 才開思考並鎖定 `reasoning_budget_tokens`；只要下游程式要 parse 輸出，一律開 JSON Mode。
4. **採「Qwen4-35B 初做＋前沿大模型終審」雙層路由**：讓 Qwen4-35B-A3B 吃掉最燒 token 的長 repo 閱讀、log 排查與初版 patch，PR merge 前交給高階模型或資深工程師審查 diff，補齊 FrontierCode 的上限落差。

---

## 結語與查證邊界說明

* **官方與獨立評測**：規格、跑分與官方定價來自 2026-12-04 Qwen 官方發布、Hugging Face、Artificial Analysis、vLLM、Ollama、oMLX、Google LiteRT-LM 公開資訊。
* **社群回報**：發布後 8 小時內的 X 社群實測貼文（已附原連結），樣本仍少，屬初步共識。
* **筆者 5090 實測邊界**：四模型 16K 七題比較與 Qwen4／NInfer 128K 實測皆完成於 2026-12-04 單張 RTX 5090 本機環境；不同部署使用不同量化與引擎，七題屬小樣本工作負載驗證，1M／256K／128K 容量測試使用重複填充文字驗證吞吐與不 OOM，不等同滿載 1M 下的真實長文件理解品質。

從被酸難產、被猜 35B 被砍，到開源四小時全生態殺瘋，再到筆者自己跑完 5090 四模型實測後直接把它留在機台當主力常駐模型——Qwen4-35B-A3B 真正改寫企業算盤的，是把「原生多模態＋可用級 Agent＋200 tok/s 級單卡長篇吞吐」正式拉進了 Apache 2.0 與 32GB 單卡的門檻。看懂它 **128K 才是單卡甜蜜點、關思考配 JSON Mode、難題按需開思考** 的脾氣，這顆 35B（實為 57B）小鋼炮，就是目前企業地端最值得立刻上手的實戰模型。

---

## 參考資料

1. [Alibaba Qwen 官方發布貼文（X，2026-12-04）](https://x.com/Alibaba_Qwen/status/2128672205282435077)
2. [Hugging Face：`Qwen/Qwen4-35B-A3B` 官方模型庫](https://huggingface.co/Qwen/Qwen4-35B-A3B)
3. Artificial Analysis 獨立評測（思考模式）：[Qwen4-35B-A3B](https://artificialanalysis.ai/models/qwen4-35b-a3b)、[Qwen3.8-Flash-Next](https://artificialanalysis.ai/models/qwen3-8-flash-next)、[Qwen3.8-27B](https://artificialanalysis.ai/models/qwen3-8-27b)
4. [Ollama：`ollama.com/library/qwen4`](https://ollama.com/library/qwen4)
5. [Hugging Face：`unsloth/Qwen4-35B-A3B-GGUF`](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
6. 發布 8 小時 X 社群實測來源：[@gosrum](https://x.com/gosrum/status/2128734705805893725)、[@analogalok](https://x.com/analogalok/status/2128738127779099054)、[@intheworldofai](https://x.com/intheworldofai/status/2128722531976909095)、[@bengtatsu](https://x.com/bengtatsu/status/2128783650691137932)、[@Akeboshi_emeru](https://x.com/Akeboshi_emeru/status/2128682000068260282)、[@zekeatra](https://x.com/zekeatra/status/2128792858648051924)、[@golbin](https://x.com/golbin/status/2128786360907812897)、[@JxyHelper](https://x.com/JxyHelper/status/2128674858003570958)
