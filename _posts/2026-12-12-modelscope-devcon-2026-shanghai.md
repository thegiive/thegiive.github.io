---
layout: post
title: "2026 魔搭社區大會上海現場筆記：開源模型、Inference Engine 與 Harness"
date: 2026-12-12 16:00:00 +0800
permalink: /modelscope-devcon-2026-shanghai/
description: "2026 年 12 月 12 日在上海徐匯西岸藝術中心 N 館參加 2026 魔搭開發者大會（ModelScope DevCon 2026）。現場聚集大量開源模型與本地部署實作、以 Inference Engine 為主場的工程討論，還有許多 Agent Harness 可以面對面交流，對做 AI 工程的人來說非常過癮。記錄三個現場重點與回到企業現場的簡短提醒。"
categories: [AI 觀點, AI 地端部署]
tags: [ModelScope, 魔搭開發者大會, 開源模型, 本地部署, Inference Engine, exo, MLX, Apple Silicon, vLLM, SGLang, Unsloth, ms-swift, Harness, EvalScope, AI Agent, 上海]
image: /assets/images/modelscope-devcon-2026-shanghai-cover.png
image_alt: "Wisely Chen 於 2026 魔搭開發者大會（ModelScope DevCon 2026）上海現場留影"
author: Wisely Chen
---

今天（2026 年 12 月 12 日）人在上海徐匯西岸藝術中心 N 館，參加 **2026 魔搭開發者大會（ModelScope DevCon 2026）**。

逛了一圈下來，最直接的感覺是：**對做 AI 工程的人來說，這裡真的像一座殿堂。**

![ModelScope DevCon 2026 現場技術棧觀察：從開源權重、本地硬體、訓推引擎到 Agent Harness 的四層工程閉環](/assets/images/modelscope-devcon-2026-shanghai-stack.png)

## 1. 中國的各大開源模型輪番上台，加上本地部署成標配

現場看著中國的各大開源模型一個一個上去講他們最近的發展，真的是讓人覺得非常有趣——從 **Qwen（通義千問）**、**MiniMax**、**小米 MiMo** 到 **百度文心**及各類端側小模型；往下走到本地部署區，**Unsloth** 微調省顯存、**RTX Spark** 本地算力實作、**Apple Silicon** 規模化推理與 **GGUF** 量化生態，直接開成動手工作坊讓開發者現場跑。

討論的焦點很實際：單卡或工作站能塞進多大的權重、微調後能不能穩住領域效果、離線環境怎麼快速拉起私有服務。開源權重與本地部署的門檻已經壓得很低，重點正在轉向「有限硬體下怎麼跑得穩」。

## 2. Inference Engine 是真正的主場：特別是花了不少時間聊的 exo

比起單純比模型分數，這次更明顯感覺到 **Inference Engine（推理引擎）** 才是技術討論的絕對主場。

在 AI Infra 論壇與展位，**vLLM**、**SGLang**、**魔搭 ms-swift** 等一線團隊都在現場，工程師圍著問的都是生產環境每天撞到的問題：多輪 Agent 下的 KV Cache 管理、TPOT 延遲、FP8／FP4 量化加速、GPU Kernel 調優，以及新模型開源當天的 **Day 0 適配**。模型權重本身是靜態檔案，推論引擎才是真正決定算力成本與延遲體感的核心。

其中我花最多時間泡在 **exo** 這個以 Mac（Apple Silicon / MLX）為主的分散式推理引擎上，跟他們團隊討論了很多細節。exo 的做法很直接：把多台 Mac 的統一記憶體透過區域網路或 Thunderbolt（包含 RDMA over Thunderbolt）串成一個 P2P 推論叢集，讓單機塞不下的大型開源模型可以直接跨機切分執行。現場 Demo 展示台直接把**兩台 256 GB 的 Mac Studio 串在一起跑千問 Flash Next，開 16 個 session、每個大概都有 60 tokens/s，合計總吞吐可以衝到 1,000 多 tokens/s**，非常驚豔。在現在高階 GPU 出口與供給管制的大環境下，把取得門檻相對低的 Mac 叢集變成可靠的推論算力池，我覺得這會是一個非常明確的未來趨勢。

## 一整天泡在本地推理場子的現場感

對一個整天在玩 AI 模型跟本地部署的人來說，能夠在一整天的 session（大概有 2,000 多個人）裡，看著大家都在認真討論本地部署到底要怎麼推理才比較快，真的是一個很有趣的場景。

開源社群把模型、本地部署與推論引擎的門檻打下來了，接下來回實驗室，再把現場看到的幾個棧拿來實測驗證。

---

### 參考與查核來源
* **2026 魔搭開發者大會（ModelScope DevCon 2026）公開資訊**：2026 年 12 月 12 日於上海徐匯西岸藝術中心 N 館舉辦；會中公佈魔搭社區每日下載請求突破 2.5 億次、服務全球超過 3,500 萬用戶，現場匯聚來自 35 國逾 5,000 名開發者。
* **站內延伸閱讀**：〈[KV Cache 搬家記：MiniMax MFlashKV 告訴我們什麼](/minimax-mflashkv-ssd-kv-cache-hbm/)〉、〈[Qwen4-35B-A3B 開源實拆：57B 權重與 RTX 5090 單卡硬核實測](/qwen4-35b-a3b-local-agent-enterprise-reality/)〉
