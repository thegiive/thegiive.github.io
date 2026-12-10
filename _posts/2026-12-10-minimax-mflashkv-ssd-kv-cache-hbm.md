---
layout: post
title: "KV Cache 搬家記：MiniMax MFlashKV 告訴我們什麼"
date: 2026-12-10 20:00:00 +0800
permalink: /minimax-mflashkv-ssd-kv-cache-hbm/
description: "X 上瘋傳 MiniMax 開源 MFlashKV 把 KV Cache 成本降了 160 倍、「直接給記憶體廠整麻了」。把計算機和 35 頁論文拿出來算一遍：176 倍只是儲存媒介單價，不是整套推論成本；但背後真正的訊號極為關鍵——Agent 時代，KV Cache 已經從記憶體問題變成儲存問題。本文用廚房比喻講懂原理、拆解四個工程誤區，並對照 NVIDIA BlueField-4 CMX 的 G1–G4 分層，看清 AI 記憶正在走一遍 data tiering 的老路。"
categories: [AI 前沿技術, AI 地端部署]
tags: [MiniMax, MFlashKV, KV Cache, HBM, NVMe SSD, Sparse Attention, MSA2, MiniMax-M4, NVIDIA, BlueField-4, CMX, Vera Rubin, Data Tiering, AI Agent, 推理架構]
image: /assets/images/minimax-mflashkv-ssd-kv-cache-hbm-cover.png
image_alt: "MiniMax《MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving》技術論文首頁與摘要截圖"
author: Wisely Chen
---

## 「降 160 倍」？先把計算機拿出來

這幾天 X 上有篇推文很紅：MiniMax 的 MFlashKV「直接給各大記憶體廠商整麻了」，把 KV Cache 的成本降了 160 倍。十幾萬次觀看，附一張很漂亮的柱狀圖：HBM 每 GB 1,475.61 元，SSD 每 GB 8.38 元。

問題是，拿它自己的圖算一下：`1,475.61 ÷ 8.38 ≈ 176 倍`（降幅 99.4%），根本不是 160 倍——對應 MiniMax 官方英文公告與論文 Figure 1 的美元估價，也是 **HBM \$220／GB vs. DRAM \$10–34／GB vs. SSD \$1.25／GB**，剛好 176 倍。更大的問題在於，就算是 176 倍，那也只是**儲存媒介的每 GB 單價**，跟「整套推論成本降 160 倍」完全是兩回事。

標題黨歸標題黨，這件事本身是真的，而且很重要。MiniMax 在 2026 年 12 月 5 日把 [`MiniMax-AI/MFlashKV`](https://github.com/MiniMax-AI/MFlashKV) 開源到 GitHub，MIT 授權，附帶 35 頁技術論文 [`MFlashKV-MiniMax.pdf`](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)。真正重要的訊號跟「160 倍」無關，而在它背後指出的轉折：**Agent 時代，KV Cache 已經從記憶體問題，變成儲存問題。**

---

## 原理：SSD 是倉庫，HBM 是工作台

MFlashKV 並沒有把 HBM 拿掉，它做的是把 HBM 降級成一張小工作台。

想像一間廚房。以前的做法是把所有食材都堆在料理台上（HBM），台面又小又貴，堆滿了就只能少接幾桌客人。MFlashKV 的做法是：食材全放後面的大倉庫（分散式 NVMe SSD 池），料理台上只擺接下來兩道菜要用的東西（加上全歷史壓縮索引與熱快取），用完就換下一批。

關鍵在**「提前」**。3 兆（3T）參數級的 MiniMax-M4 採用 MSA2 sparse attention，並經過繼續訓練，讓模型**提前兩層**就算出接下來要讀哪些 KV block（同時用 4× Softmax Pool ＋ FP4 把索引壓縮 14.2 倍常駐 HBM）。GPU 在算中間那 1.5 層的時候，SSD 同步把資料搬上來；等算到目標層，資料已經在台面上了。讀 SSD 的時間，就這樣被藏進計算時間裡。

為了搬得夠快，模型主幹把每 16 個 token 的 FP8 KV 精準打包成 **4 KiB**（剛好對應一整個 SSD 實體頁，消除小區塊讀取放大），底層還自己寫了 Linux 核心模組（`mflashkv_target.ko`），讓加速器（NVIDIA GPU 透過 DOCA GPUNetIO／RoCEv2，或華為昇騰 950 AIV 透過 UDMA）直接驅動 NVMe queue、以 4 KiB block 非同步搬資料，繞過 Linux 標準 block device 與遠端 CPU 轉發，CPU 只負責初始化和錯誤恢復。

![MiniMax MFlashKV 1.5 層計算重疊與 GPU 直驅 NVMe SSD 協同架構圖](/assets/images/minimax-mflashkv-ssd-kv-cache-hbm-arch.png)

在 429 個真實 DeepSWE Coding Agent 會話（平均 114.4K tokens、4 節點 32 顆 SSD）的重播實測裡，數字很漂亮：

* **768 個 session 同時跑**：SSD 方案和全 HBM 方案的中位延遲（TPOT）都是 **14.2 ms／token**，吞吐量 **38.5K vs. 38.8K tokens/s**（達全 HBM 99.3%），幾乎沒差。
* **拉到 1,152 個 session**：全 HBM 方案塞不下，被迫逐出重算塞爆 Prefill，吞吐量直接崩到 **2.1K tokens/s**；MFlashKV 反而靠更大批大小衝上 **47.6K tokens/s**，一路拉到 **1,920 個 session** 還能撐出 **53.8K tokens/s**（磁碟讀取停頓只剩 **0.2%**）。
* **對比另一套 SSD 投機預取方案 Janus**：輸出吞吐快 **1.5–1.8 倍**，中位延遲降低 **48–52%**。

![MiniMax MFlashKV 儲存介質單價與 768 至 1,920 路並發實測數據圖](/assets/images/minimax-mflashkv-ssd-kv-cache-hbm-data.png)

注意這三點數字的真正意思：**它沒有讓單次生成變快，它讓同一張卡撐得更久、撐更多人。省下來的是容量，跟算力速度是兩碼子事。**

---

## 誤區：不是每個模型都搬得動

看到這種新聞，工程師第一個反應通常是「那我手上的模型也來搬一下」。先別急，這招的前提非常硬。

* **誤區一：Dense 模型也能用。** 不行。Dense attention 每生成一個 token，都要把整份 KV Cache 完整讀一遍。幾十萬 token 的 context，每一步都從 SSD 全讀，PCIe 與磁碟頻寬直接爆掉，GPU 只能乾等。只有 sparse attention 每次只讀一小撮 block，而且能提前知道是哪幾塊，SSD 才跟得上。
* **誤區二：MoE 模型就是 sparse，所以可以。** 也不對。MoE 稀疏的是 FFN 裡的 expert，省的是計算和啟用權重；attention 本身大多還是 dense。關鍵從來不在模型叫不叫 MoE，而在 attention 是不是 block-sparse、能不能提前鎖定讀取清單。
* **誤區三：只要是 sparse attention 都能直接套。** 還是不行。MFlashKV 是照 MiniMax-M4 的 MSA2 量身打造的，「提前兩層」是透過繼續訓練寫進模型架構的時間窗口。論文 Table 4 直接給出鐵證：拿未經重訓的權重硬套 2 層前瞻＋4× Softmax Pool，RULER-32K 多鍵檢索準確率會從 **81.8% 直接摔到 32.8%**（必須再吃約 420B tokens 繼續訓練才恢復）。別家若是每一層當下才挑 token 的 sparse attention，沒有重訓改造根本搬不動。
* **誤區四：開源倉庫裝上去就能跑。** 遠沒這麼輕鬆。第一，GitHub 開源的是底層 4 KiB 傳輸引擎（CUDA 本機／RoCEv2 與昇騰 950 AIV 同主機 UDMA 範例）和裸盤模組，上層 Cache Planner 與服務調度層並沒有一起開源；第二，`mflashkv_target.ko` 要獨佔一整顆離線 NVMe（unmount、關 swap、從 Linux 原生 `nvme` 驅動拔下來，直接裸寫區塊）；第三，KV Cache 寫回全開 `FUA` 強制落盤，高並發下企業級 SSD 的耐寫壽命（DWPD／TBW）和更換成本，全都要算進 TCO。

一句話總結：**這絕非一個 `pip install` 外掛，而是一整組 `model × system` 的 co-design。** MiniMax 做得出來，是因為模型架構與底層儲存系統是同一批人聯手設計的。

---

## 趨勢：KV Cache 正在走一遍 Data Tiering 的老路

MiniMax 絕非孤例。NVIDIA 在 2026 年 CES 就發表了由 **BlueField-4 DPU** 驅動的 **Inference Context Memory Storage**（現在正式命名為 **NVIDIA CMX**），在 Vera Rubin 平台裡硬生生切出一層專門放 KV Cache 的共享 context tier，底層一樣是 NVMe SSD。

NVIDIA 直接把 AI 工廠的記憶體與儲存畫成 **G1 到 G4** 分層：G1 是 GPU HBM、G2 是主機 DRAM、G3 是本機 SSD、中間再卡一層乙太網路共享的 **G3.5（CMX）**，最底層 G4 才是傳統耐久企業儲存。NVIDIA 的說法很直白：在 Agent 系統裡，KV Cache 實際上就是模型的長期工作記憶；而且這份記憶屬於可重算的衍生資料，真正需要的是**便宜、省電、低延遲**，而不是傳統企業資料庫那種高昂的多副本永久保存。

一個做頂尖硬體，一個做前沿模型，兩邊走到同一個結論。做過 data platform 的人看到這裡應該會會心一笑：**這不就是 hot／warm／cold data tiering 嗎？** 十年前我們把結構化資料從記憶體分層到 SSD、HDD、object storage；現在換 AI Agent 的「記憶」原封不動走同一條路。

為什麼偏偏是現在？因為 Agent 的工作型態徹底變了。一個 Coding Agent 動輒累積幾十萬 token（論文實測 DeepSWE 單會話中位就佔 **5.48 GB**），而且大部分時間其實在**等**：等工具回傳、等測試跑完、等人類 review。等待的那幾秒到幾十分鐘裡，KV Cache 就這樣乾佔著全世界最貴的記憶體——MiniMax 估算，雙節點服務單元裡暫停中的 Agent 會話就能累積到 **9.4–21.9 TB**，把單機 4 TB DRAM 插滿還差好幾倍。

所以別再問「HBM 會不會被取代」了，這題問錯了。模型權重、壓縮索引和最熱的工作集依然住在 HBM（實測裡每張 GPU 照樣配滿 90% HBM），記憶體廠沒有被整麻；真正該問的是：**當 Agent 的記憶比它的大腦還大，你的企業架構有沒有幫這份記憶留好一個倉庫？**

---

### 參考與查核來源
* **MiniMax 開源倉庫與 35 頁論文原文（MIT）**：[`MiniMax-AI/MFlashKV`](https://github.com/MiniMax-AI/MFlashKV) · [`docs/MFlashKV-MiniMax.pdf`](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)（本文已直接核對 `README.md`、`DESIGN.md` 與論文 Figure 1–18、Table 1–6）
* **NVIDIA BlueField-4 / CMX 官方文件**：[Introducing NVIDIA BlueField-4-Powered Inference Context Memory Storage Platform（NVIDIA Developer Blog）](https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/) · [NVIDIA CMX Context Memory Storage Platform](https://www.nvidia.com/en-us/data-center/ai-storage/cmx/)
* **社群討論起點**：MiniMax 官方 X 英文公告（HBM \$220／DRAM \$10–34／SSD \$1.25 per GB、768 路 14.2 ms 重播）與 X 帳號歸藏（`@op7418`）2026/12/08 貼文
* **站內延伸閱讀**：〈[黃仁勳在國會警告「別重演 5G 讓華為坐大」的同一天，DeepSeek 開源 DeepInfer 交出昇騰 950DT 實戰成績單](/jensen-huang-hearing-huawei-deepseek-deepinfer-ascend-950dt/)〉、〈[Qwen4-35B-A3B 開源實拆：57B 權重與 RTX 5090 單卡硬核實測](/qwen4-35b-a3b-local-agent-enterprise-reality/)〉
