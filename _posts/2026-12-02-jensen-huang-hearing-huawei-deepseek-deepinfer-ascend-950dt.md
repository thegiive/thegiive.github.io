---
layout: post
title: "黃仁勳在國會警告「別重演 5G 讓華為坐大」的同一天，DeepSeek 開源 DeepInfer 交出昇騰 950DT 實戰成績單"
date: 2026-12-02 16:30:00 +0800
permalink: /jensen-huang-hearing-huawei-deepseek-deepinfer-ascend-950dt/
description: "美東時間 2026 年 12 月 1 日，黃仁勳赴美國國會閉門聽證會否認洩密與違規售晶片，並在書面證詞中警告切勿重演 5G 錯誤、替華為創造受保護的本土市場。就在同一天，DeepSeek 正式開源生產級推理框架 DeepInfer，首度端出華為昇騰 950DT 跑 DeepSeek V4.1 Flash 的線上實測與商業數據：單卡每小時營收 17.6 美元，約為 NVIDIA SM100 的 37.1%。本文從一手開源文件與聽證會紀實切入，拆解「37.1%」背後的系統工程真相、收入不等於利潤的財務現實，以及台灣企業架構師該看懂的四個訊號。"
categories: [AI 產業分析, AI 地端部署]
tags: [黃仁勳, NVIDIA, 華為, 昇騰 950DT, Ascend 950DT, DeepSeek, DeepInfer, SM100, Blackwell, 出口管制, 推理架構, KV Cache, 企業架構]
image: /assets/images/jensen-huang-hearing-huawei-deepseek-deepinfer-ascend-950dt-cover.png
image_alt: "輝達（NVIDIA）執行長黃仁勳於 2026 年 12 月 1 日搭乘黑色轎車抵達美國國會山莊，準備出席眾議院外交委員會與中國問題特別委員會閉門聽證會"
author: Wisely Chen
---

美東時間 **2026 年 12 月 1 日**，大西洋兩岸同時發生了兩件表面看來毫不相干、但合在一起讀卻充滿歷史反諷意味的大事。

一邊在華盛頓國會山莊：輝達（NVIDIA）執行長黃仁勳出席眾議院外交委員會與中國問題特別委員會長達七小時的閉門聽證會。除了為個人風波與晶片轉運疑雲滅火，他在會前提交的書面聲明裡，把話講得很直白——**美國絕不能重演 5G 的錯誤，過度嚴苛的出口管制只會替華為（Huawei）等中國企業打造受保護的本土市場，讓對手藉機擴大產能、建立自有技術標準，進而向全球輸出影響力。**

另一邊在 GitHub 上：幾乎就在同一時間，**DeepSeek 正式開源生產級推理框架 [`deepseek-ai/DeepInfer`](https://github.com/deepseek-ai/DeepInfer)**（Apache 2.0 授權），直接支援 **NVIDIA SM100（Blackwell 世代）與華為昇騰 950DT（Ascend 950DT）雙硬體平台**，並首度公開昇騰 950DT 在真實線上商業流量中運行 **DeepSeek V4.1 Flash** 的實測數據與單卡營收。

先把核心結論寫在最前面：

> **單卡算力上，昇騰 950DT 仍明顯落後 NVIDIA SM100（未命中快取的 Prefill 吞吐約 33.5%、Decode 約 41.5%、單卡每小時營收 17.6 美元約為 SM100 的 37.1%）。但真正的戰略訊號不是「誰單卡比較強」，而是華為＋DeepSeek 已經把國產算力從「能跑 Demo」推進到「單叢集日吞吐 155 兆（155T）Tokens 的生產級商業服務」，而且 DeepSeek 還把跨硬體的生產級推理棧直接開源了。黃仁勳在國會警告的「受保護市場養出平行生態系」，不是未來式，已經是現在進行式。**

---

## 一、黃仁勳國會聽證會：否認洩密之外，真正對華府喊話的是「華為威脅」

先釐清 [RFI 法廣](https://www.rfi.fr/tw/%E7%BE%8E%E6%B4%B2/20261201-%E9%BB%83%E4%BB%81%E5%8B%B3%E5%9C%A8%E7%BE%8E%E5%9C%8B%E5%9C%8B%E6%9C%83%E5%90%A6%E8%AA%8D%E6%B3%84%E5%AF%86-%E7%A8%B1%E8%8B%B1%E5%81%89%E9%81%94%E6%9C%AA%E9%81%95%E8%A6%8F%E5%94%AE%E8%8A%AF%E7%89%87) 與各大外媒報導中，這場 12 月 1 日閉門聽證會的兩條主線：

### 1. 防守線：否認洩密，強調未違規售晶片
這次聽證會由美國聯邦眾議院外交事務委員會（主席 Brian Mast）與中國問題特別委員會共同主導，焦點鎖定兩件事：一是黃仁勳先前因婚外情風波牽涉新加坡 Megaspeed 前高層黃樂（Alice Huang）所引發的國安疑慮；二是輝達高階 AI 晶片是否透過印尼、馬來西亞、泰國、巴西、新加坡等第三國資料中心轉供中國企業。

黃仁勳在開場陳述中明確表態：
* **否認洩密**：坦承私人生活犯錯，但堅決否認曾向對方透露任何輝達或他項的「敏感或機密」資訊，強調當時並不知道對方與中國情報部門有關，也未曾接獲美國政府的相關防禦性簡報。
* **否認違規**：輝達嚴格遵守所有出口管制法規，從未將受管制晶片出售給已知正在或將會轉運中國的客戶。

### 2. 進攻線：點名華為，警告「別重演 5G 覆轍」
在防守個人與公司合規的同時，黃仁勳在提交給國會的 5 頁書面證詞裡，再次把矛頭指向美國現行出口管制的反效果：
* 他直接以 **5G 通訊建設**為前車之鑑，警告美國切勿重蹈覆轍、將全球 AI 基礎設施的領導權拱手讓給中國（*"not make the same mistake we made with 5G and cede AI infrastructure leadership to China"*）。
* 他明確點出**華為（Huawei）**的威脅：過度限制美國科技企業參與海外與中國市場，等於替華為等中國本土廠商創造了一個**不受美企競爭干擾、受到政策保護的龐大內需市場**，反而加速他們擴大產能、打磨自家軟硬體技術與產業標準，最終擴大中國在全球的科技影響力。

耐人尋味的是，就在同一天，輝達財務長柯蕾絲（Colette Kress）在一場投資人會議上淡定表示：「美國進一步收緊出口管制，不會拖慢輝達的成長，因為我們還有很多其他客戶需要晶片，可以迅速調整銷售安排。」

把 CEO 跟 CFO 同一天的話擺在一起看，就能看懂輝達真正焦慮的是什麼：
* **短期財報根本不缺單**（CFO 講的是實話，全球算力依舊供不應求）；
* **長期真正致命的是生態系分流**（CEO 擔心的是一旦中國在封鎖牆內把「國產晶片＋開源大模型＋生產級推理框架」整條棧跑順，未來這套平價替代方案會反向往中東、東南亞、拉美等非美市場擴散）。

---

## 二、同一天的現場證據：DeepSeek 開源 DeepInfer，直接端出昇騰 950DT 實戰成績單

黃仁勳在華府講完這段警告的同一天，DeepSeek 就在 GitHub 上發布了 [`deepseek-ai/DeepInfer`](https://github.com/deepseek-ai/DeepInfer) 與配套的協定編解碼元件 [`deepseek-ai/deepseek-recipe`](https://github.com/deepseek-ai/deepseek-recipe)。

如果你只看新聞轉述，可能會看到「某未具名競品每小時收入 47.5 美元，外界推測是 B200／GB200」。但我們直接去翻了 `DeepInfer` 官方倉庫的 [`README.md`](https://github.com/deepseek-ai/DeepInfer/blob/main/README.md) 與 [`doc/inference_deployment_qa.md`](https://github.com/deepseek-ai/DeepInfer/blob/main/doc/inference_deployment_qa.md)，DeepSeek 在一手技術文件裡其實寫得非常透明——**對照組就是 NVIDIA SM100（即 Blackwell 架構 B200／GB200 系列）**。

我們把一手文件與公開基準數據整理成對照表（運行模型皆為 **DeepSeek V4.1 Flash**，線上實測環境平均輸入長度約 **98K–98.44K Tokens** 的超長文本場景）：

| 指標維度 | 華為昇騰 950DT（950DT-PC16 UBL128） | NVIDIA SM100（Blackwell 世代） | 比值／實務解讀 |
|---|---|---|---|
| **單叢集線上日吞吐（官方揭露）** | — | — | DeepInfer 驅動的單一叢集已承載 **155 兆（155T）Tokens／日** |
| **首字延遲 TTFT（98K 輸入）** | **P50：277 ms ／ P90：459 ms** | — | 超長上下文仍壓在半秒內，已達線上互動 SLA 水準 |
| **單流輸出速度（Decode）** | **137.9～138 Tokens/s** | — | 體感流暢度已超過多數商用 API 的預設輸出速度 |
| **Prefill 吞吐（每卡，不含快取命中）** | **26.03K Tokens/s** | **約 77.74K Tokens/s** | 約為 SM100 的 **33.5%**（純算力差距最真實的縮影） |
| **Prefill 吞吐（每卡，含快取命中）** | **929.6K Tokens/s** | — | 靠 KV Cache 命中，有效吞吐拉高 **35.7 倍** |
| **Decode 吞吐（每卡）** | **7.409K Tokens/s** | **約 17.84K Tokens/s** | 約為 SM100 的 **41.5%** |
| **基準測試部署拓樸（官方 README）** | Prefill 8 NPU ／ Decode 64 NPU | Prefill 4 GPU ／ Decode 64 GPU | 昇騰 Prefill 階段需多一倍卡數配平 |
| **單卡每小時營收（閒時價、Prefill 80% 負載）** | **約 117.9 人民幣（US\$17.6）** | **約 318.1 人民幣（US\$47.5）** | 約為 SM100 的 **37.1%** |

看到這張表，網路上立刻分成兩派極端解讀：
* 唱衰派說：「才 NVIDIA 的 37.1%，還差遠了！」
* 吹捧派說：「單卡一小時賺 117.9 塊人民幣，國產晶片大獲全勝！」

站在企業 AI 架構師的角度，**這兩種解讀都看錯了重點。**

---

## 三、看懂「37.1%」與「929.6K」背後的工程真相：算力不夠，系統來補

如果你細讀 DeepInfer 的架構設計，會發現一件事：**昇騰 950DT 能在 98K 長文本場景跑出 277 ms P50 首字延遲、138 Tokens/s 單流速度與 929.6K 含快取 Prefill 吞吐，靠的根本不是單卡硬剛 SM100，而是極致的「系統工程＋儲存架構」把單卡差距硬生生補回來。**

從 `DeepInfer` 官方文件可以拆出四個核心工程手段：

```text
[API 協定層] deepseek-recipe（官方對齊的 Token 編解碼，確保第三方部署行為與官方一致）
       ↓
[調度與分離層] EPD 分離架構（Vision Encoder 1卡 / Prefill 8卡 / Decode 64–128卡 Wide-EP）
       ↓
[超長快取儲存層] 3FS 分散式儲存 ＋ 72 小時以上 KV Cache 保留（每卡配約 14.4 TB 邏輯空間）
       ↓                                   ↳ 快取命中時 Prefill 從 26.03K 暴衝到 929.6K（35.7x）
[跨硬體算子與執行層] DEEPINFER_ACCELERATOR = nvidia (CUDA 13.2) | ascend (CANN 9.3, aarch64)
       ↳ 昇騰專屬優化：Fused Attention、Mega Gate、Mega-MHC、FP8 einsum、
         Native DeepSelect、UDMA 專家負載平衡（EPLB）、Hugepages KV Cache 分配
```

這裡面有三個實務上極其關鍵的技術細節，是評估這份成績單時絕對不能漏看的：

### 1. 「收入」不等於「利潤」，而且高度依賴快取命中率
業界第一時間就點出關鍵：**117.9 人民幣／卡／小時（US\$17.6）是「營收（Revenue）」，不是淨利。** 實際能不能賺錢，取決於四個還沒攤在檯面上的變數：
* **硬體取得／租賃成本與折舊**：如果昇騰 950DT 整機採購或租賃成本低於 SM100 的 37%，那單位投資報酬率（ROI）反而可能反超；反之若受良率與供貨限制導致單機不便宜，利潤就會被壓縮。
* **整機功耗與機房散熱成本**：為了追上同等總吞吐，昇騰需要近 2.5～3 倍的卡數與機櫃空間，電費與冷卻成本必須算進 TCO。
* **快取命中率的「35 倍懸崖」**：昇騰 950DT 含快取 Prefill 是 **929.6K Tokens/s**，但不含快取立刻掉回 **26.03K Tokens/s**。DeepSeek 為了撐住高命中率，背後砸了重本建置 **3FS 分散式儲存叢集**（建議每台儲存節點配 20 顆 30.73 TB SSD、每顆運算卡對應約 **14.4 TB** 邏輯儲存空間，把 KV Cache 保留超過 **72 小時**）。如果你的企業應用是一次性短請求、快取命中率低，這組亮眼數字會直接打回原形。

### 2. DeepInfer 開源了引擎，但沒開源「最難的系統膠水」
DeepSeek 在 `README.md` 與 Q&A 裡非常誠實地列出了**本次並未開源**的三個核心元件（因為與內部基礎設施高度耦合）：
1. **KV Cache 儲存與管理系統**（包含 3FS 整合與 72 小時長保留淘汰機制）；
2. **完整的 VE／Prefill／Decode 分離調度編排**（引擎底層多數已實作，但完整線上調度面未開源）；
3. **跨副本負載均衡器**（Prefill LB、Decode LB、VE LB 等）。

此外，文件也誠實揭露了兩項**現階段限制**：
* 為了發揮 Wide-EP 的解碼效益，**最小高效部署單位是 64 卡 Prefill ＋ 64 卡 Decode（共 128 卡）**，這是一套為超大規模雲端服務設計的重型架構，不是給中小團隊單機 8 卡拿來直接複製貼上的。
* 在 **Engram 模組**的部署上，NVIDIA GPU 支援把詞表放在主機記憶體透過 RDMA 非同步讀取，但 **Ascend NPU 目前尚未支援 CPU offload**，資料必須全留在 NPU 記憶體內。

### 3. 真正的殺手鐧：把「跨硬體推理抽象層」變成了 Apache 2.0 公共財
就算扣掉上述未開源的叢集膠水，`DeepInfer` 的生態意義依然巨大。

過去中國開發團隊要從 CUDA 遷移到華為昇騰 CANN，最大的惡夢不是硬體本身，而是**算子、通訊、記憶體管理與排程全部要重寫，而且沒人驗證過大規模上線會不會炸**。現在 DeepSeek 直接把 `DEEPINFER_ACCELERATOR=ascend` 寫進 Apache 2.0 主幹，連同融合注意力、Mega Gate、FP8 einsum、UDMA EPLB、批次不變推理（Batch-invariant inference）與確定性採樣（Deterministic sampling）一併開源。

這等於幫整個昇騰生態系做了一次**「最高規格的生產級參考實作」**。其他二三線模型廠與雲端算力商，不再需要從零踩坑，直接站在 DeepSeek 的算子與架構肩膀上就能接上 950DT。

---

## 四、事實邊界：哪些已證實、哪些仍是市場傳聞或待觀察？

在美中科技戰的題目上，誇大與情緒性解讀特別多。整理這波新聞時，我們必須把**一手已查核事實**與**尚未驗證的市場傳聞**畫清楚：

| 事項 | 查核狀態 | 說明與來源依據 |
|---|---|---|
| 黃仁勳 12/1 出席眾院閉門聽證會，否認洩密與違規售晶片，並在書面證詞警告別重演 5G 錯誤、替華為創造受保護市場 | **已查核** | 見 [RFI 報導](https://www.rfi.fr/tw/%E7%BE%8E%E6%B4%B2/20261201-%E9%BB%83%E4%BB%81%E5%8B%B3%E5%9C%A8%E7%BE%8E%E5%9C%8B%E5%9C%8B%E6%9C%83%E5%90%A6%E8%AA%8D%E6%B3%84%E5%AF%86-%E7%A8%B1%E8%8B%B1%E5%81%89%E9%81%94%E6%9C%AA%E9%81%95%E8%A6%8F%E5%94%AE%E8%8A%AF%E7%89%87) 與多家外媒引述其 5 頁書面證詞。 |
| DeepSeek 開源 `DeepInfer`（Apache 2.0）支援 SM100 與昇騰 950DT，並公布 US\$17.6 vs US\$47.5 單卡時營收與 155T Tokens/日規模 | **已查核（一手文件）** | 見 GitHub [`deepseek-ai/DeepInfer`](https://github.com/deepseek-ai/DeepInfer) `README.md` 與 `doc/inference_deployment_qa.md`。 |
| 昇騰 950DT 跑 DeepSeek V4.1 Flash 的 98K 輸入、P50 277ms／P90 459ms、138 Tokens/s、26.03K／929.6K Prefill 與 7.409K Decode 數據 | **已查核（官方揭露＋媒體轉載）** | 見 DeepSeek 技術揭露與鉅亨網、快科技、IT之家等一致數據。 |
| DeepSeek 擬採購約 16 萬顆昇騰 950DT 晶片，並計畫在昇騰超節點上從頭訓練下一代 **DeepSeek V5** | **市場傳聞／未經官方證實** | 源自 2026 年 11 月彭博（Bloomberg）與科技媒體引述知情人士消息；DeepSeek 官方尚未證實具體採購數量與 V5 訓練硬體清單。 |
| 昇騰 950DT 實際量產供貨節奏、整機報價、實際淨利率 | **待觀察（未公開）** | 外部尚無經審計的產能與毛利數據；「推理已跑通」不等於「大規模前沿模型從頭訓練已完全脫離 NVIDIA」。 |

特別要提醒最後一點：**推理（Inference）跟從頭預訓練（Pre-training from scratch）是兩個完全不同難度的戰場。**

DeepInfer 證明的是昇騰 950DT 在**大規模商業推理**上已經過了可用性與經濟性門檻；至於萬卡級別、連續數週不能中斷的大模型預訓練（例如傳聞中的 DeepSeek V5），通訊穩定度、良率、故障恢復與軟體成熟度的考驗嚴苛十倍，這部分在看到官方技術報告之前，都應該列為「待觀察」，不要提前宣布勝負。

---

## 五、給台灣工程師與企業 AI 架構師的四個務實啟示

台灣企業因為客戶結構、合規與供應鏈現實，短期內幾乎不可能直接採購華為昇騰晶片來跑地端 AI。但這不代表你可以直接略過 DeepInfer 這份報告——**恰恰相反，這是 2026 年底含金量最高的企業級推理架構教材之一。**

如果把地緣政治濾鏡拿掉，有四件事值得每個正在建置企業 AI 系統的架構師直接抄作業：

### 1. 推理經濟學已經從「拼單卡 FLOPS」變成「拼 KV Cache 命中率與系統設計」
看懂昇騰 950DT 的 `26.03K` vs `929.6K`（**35.7 倍差距**）就夠了。對企業現場的長文本 Agent、程式碼庫分析、內部知識庫（RAG）與多輪客服來說，**重複前綴（Prefix Caching）與跨輪次 KV Cache 複用**，帶來的成本下降幅度遠超過你苦等下一代顯卡的硬體紅利。與其只會問「要買幾張 B200 還是 H200」，不如先檢視你的推理層有沒有把 KV Cache 命中率、Prefill／Decode 分離與系統提示詞（System Prompt）前綴對齊做好。

### 2. 把「硬體與模型抽象層」提前做進企業架構
DeepSeek 建構 DeepInfer 的第一條設計原則就是：**Support accelerators from multiple vendors（支援多供應商加速器）**；同時配了一套 `deepseek-recipe` 把 API 協定與底層模型序列嚴格對齊。對企業來說，這就是最標準的**解耦紀律**——在應用層與推理引擎之間架好統一的 **LLM Proxy／Gateway**，讓後端無論切換成 NVIDIA 雲端、地端 GPU、甚至未來的非 NVIDIA 推論晶片（AMD、客製化 ASIC），上層的企業 Agent 與業務系統都不用重寫。

### 3. 評測任何算力或 API 報價，永遠別只看「單卡峰值營收」
把業界對 117.9 人民幣／小時的質疑，直接變成你自己的採購驗收清單：下次有雲端商或硬體商拿著漂亮的 benchmark 來簡報時，立刻反問三個問題——**這組數字是在多少快取命中率下測出來的？P90／P99 尾延遲是多少？把電力、機櫃、儲存叢集與閒時利用率算進去，每百萬 Token 的真實 TCO 是多少？**

### 4. 認清「雙軌生態」已成定局，做好長期合規隔離
黃仁勳在國會說的話、美國商務部 11 月收緊海外算力租賃新規、以及 DeepSeek 把昇騰推理棧開源，這三件事合在一起只指向同一個未來：**美系（NVIDIA＋美系開放／封閉模型）與中系（華為昇騰＋DeepSeek／Qwen 開源生態）的軟硬體分流已經不可逆。** 台灣企業（特別是接美系跨國客戶訂單的半導體、電子代工與 SaaS 團隊）在設計地端與混合雲 AI 架構時，從算力來源、模型權重到推理框架，都必須保留清楚的合規邊界與切換彈性。

---

## 結語

12 月 1 日這一天，華盛頓的聽證會裡還在激烈辯論「出口管制會不會逼出一個更強的華為」；同一時間的 GitHub 上，DeepSeek 用一套開源的 Apache 2.0 生產級推理框架與單日 155 兆 Tokens 的線上實戰數據，給出了最冷靜、也最硬核的工程註腳。

昇騰 950DT 單卡還只有 NVIDIA SM100 的 37.1%，離「全面超越」還很遠；但它已經跨越了最危險的那條線——**「夠用、能規模化、而且有開源生態幫忙降門檻」**。接下來這一年，值得盯緊的不再只是華府又端出幾條新法案，而是昇騰 950DT 的真實量產供貨速度，以及 DeepSeek 下一代主力模型在訓練端究竟會交出什麼答案。

---

## 參考資料與一手來源

1. **RFI 法國國際廣播電台（2026-12-01）**：[黃仁勳在美國國會否認泄密 稱英偉達未違規售芯片](https://www.rfi.fr/tw/%E7%BE%8E%E6%B4%B2/20261201-%E9%BB%83%E4%BB%81%E5%8B%B3%E5%9C%A8%E7%BE%8E%E5%9C%8B%E5%9C%8B%E6%9C%83%E5%90%A6%E8%AA%8D%E6%B3%84%E5%AF%86-%E7%A8%B1%E8%8B%B1%E5%81%89%E9%81%94%E6%9C%AA%E9%81%95%E8%A6%8F%E5%94%AE%E8%8A%AF%E7%89%87)
2. **DeepSeek 官方 GitHub 倉庫（2026-12-01）**：[`deepseek-ai/DeepInfer`](https://github.com/deepseek-ai/DeepInfer) 與 [`doc/inference_deployment_qa.md`](https://github.com/deepseek-ai/DeepInfer/blob/main/doc/inference_deployment_qa.md)
3. **鉅亨網（2026-12）**：[DeepSeek 開源 DeepInfer 並公布昇騰 950DT 實測與商業數據](https://m.cnyes.com/news/id/6677931)
4. **IT 之家／快科技（2026-12）**：[DeepInfer 支援昇騰 950DT 實測細節](https://www.ithome.com/1/035/314.htm)、[昇騰 950DT 單卡時營收與吞吐量剖析](https://news.mydrivers.com/1/1170/1170193.htm)
5. **科技新報 TechNews（2026-11-04，市場傳聞背景）**：[DeepSeek 傳擬以華為昇騰 950DT 超節點訓練新一代模型](https://technews.tw/2026/11/04/deepseek-will-train-its-upcoming-v5-model-from-scratch-on-huaweis-ascend-950dt-based-atlas-superpods/)
