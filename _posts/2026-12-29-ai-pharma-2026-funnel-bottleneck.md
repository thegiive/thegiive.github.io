---
layout: post
title: "AI 製藥年度復盤：漏斗的脖子"
date: 2026-12-29 20:00:00 +0800
permalink: /ai-pharma-2026-funnel-bottleneck/
description: "2026 年底 AI 參與的臨床專案超過 173 個，核准上市卻仍是零。從 Insilico rentosertib 登上 Nature Medicine 與 BCG 臨床成功率數據看懂 AI 製藥的真正瓶頸：AI 撐大了上游漏斗開口，但實驗猴、病人招募與 FDA 審查三道關卡仍卡在生物與人的速度。這和企業導入 AI 是同一件事——產出不再是瓶頸，驗證才是。"
categories: [AI 產業分析, AI 觀點]
tags: [週二讀論文, AI製藥, 2026年度復盤, Insilico, Rentosertib, 器官晶片, FDA Elsa, TrialGPT, 驗證瓶頸, 企業AI]
image: /assets/images/ai-pharma-2026-funnel-bottleneck-cover.png
image_alt: "Nature Medicine 論文首頁截圖：A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: a randomized phase 2a trial（Insilico Medicine rentosertib）"
author: Wisely Chen
---

## 倉庫爆倉，門口還沒收到包裹

2026 年的 AI 製藥，像極了雙十一的物流倉庫：出貨量爆了，但你家門口，還沒收到一個包裹。

先講一張真的交出來的成績單。**Insilico Medicine** 的 **rentosertib**（鎖定 TNIK 標靶的小分子抑制劑），是第一顆「標靶是 AI 找的、分子也是 AI 設計的」候選新藥。它的二期 a 臨床試驗（GENESIS-IPF）登上 *Nature Medicine*：特發性肺纖維化（IPF）病人接受高劑量（每日一次 60 mg）治療 12 週後，用力肺活量（FVC）平均增加了 **98.4 mL**，而安慰劑組則下降了 **20.3 mL**。

這是 AI 設計的藥，第一次在人體臨床上交出像樣的數字。2026 年 9 月，它正式進入三期試驗，預計收案 **320 位病人**、追蹤 **52 週**。

但熱血完馬上就有一盆冷水：從論文脈絡與業界追蹤數據來看，AI 發現的藥物在二期臨床試驗的失敗率，其實跟傳統藥物差不多；而且截至 2026 年底，**還沒有任何一顆 AI 藥走完三期、獲准上市**。

這兩件事放在一起，就是 2026 年 AI 製藥的全貌。

---

## 為什麼 AI 最先打進製藥：找藥本來就是 Search Problem

找藥的本質是大海撈針。潛在的類藥分子空間比宇宙的原子數量還多，傳統做法靠化學家的直覺、文獻與經驗，一個一個試。

這剛好是 AI 最擅長的事：在一個極度龐大的搜尋空間裡，做大規模探索、篩選與排序。

- **MIT 的 Antibiotics-AI 團隊**用 AI 篩選了超過 **700 億個分子**，找出或設計出 **9 個**全新的抗生素候選分子。
- **McMaster 大學**的生成式模型設計出新抗生素 **synthecin**，在小鼠模型中成功治好了抗藥性傷口感染。

另一個原因更現實：藥是「科學發現」跟「你的人生」之間，最看得見的一條線。AI 做出多厲害的數學證明，一般人感受不到；但哪天一顆 AI 設計的藥擺上藥局的架子，你立刻就知道 AI 真的改變了什麼。

---

## 到貨時間表：哪些包裹快到了

截至 2026 年底，全球 AI 參與研發的臨床專案已經超過 **173 個**，但真正推進到三期的只有少數幾顆，獲准上市的數量仍是 **零**。按離你有多近來排，目前進度最靠前的名單如下：

| 狀態 | 適應症 | 代表藥物 | 目前進度 |
|---|---|---|---|
| 運送中，最快 | 特發性肺纖維化（IPF） | Insilico **rentosertib** | 三期，2026 年 9 月開始收案 320 人、追蹤 52 週 |
| 運送中，最快 | 重度氣喘 | Generate:Biomedicines **GB-0895** | 兩個三期試驗，約 1,600 人、橫跨 40 多國 |
| 運送中 | PIK3CA 突變乳癌 | Relay **zovegalisib** | 三期，預計 2027 年中完成收案 |
| 剛出貨 | 抗藥性細菌感染 | MIT 九個候選、McMaster **synthecin** | 實驗室與動物實驗階段 |

癌症依然是 AI 製藥最集中的戰場，活躍臨床專案裡大約 **44%** 都在打癌症。但肺纖維化跟重度氣喘之所以跑最快，原因很務實：它們有清楚、客觀、容易量化的臨床終點指標，例如肺活量。

順帶一提，2026 年最震撼醫界的新藥其實不是 AI 做的。胰臟癌口服藥 **daraxonrasib（Rasonque）** 今年獲 FDA 核准，在三期試驗中把病人存活期幾乎拉長一倍。這才是「一顆改變人生的藥」長什麼樣子，也是所有 AI 製藥公司接下來要追的標準。

---

## 漏斗：AI 撐大了開口，脖子一點都沒變

新藥研發是一個殘酷的漏斗，每往下一關都在大幅縮水。而過去幾年，AI 改變的幾乎只有最上面那一層的寬度。

根據波士頓顧問集團（BCG）發表於 *Drug Discovery Today* 的臨床成功率分析，AI 發現的分子呈現出一個非常耐人尋味的斷層：

- **一期臨床（看安全性）**：成功率高達 **80%–90%**，明顯優於傳統新藥的歷史平均（約 40%–65%）。這代表 AI 非常會挑「安全、成藥性佳、不容易在人體出毒性」的分子。
- **二期臨床（看有效性）**：成功率直接掉回 **約 40%**，跟製藥業的歷史平均幾乎沒兩樣。

翻譯成白話就是：**AI 找到的藥比較安全，但沒有比較有效。**

整個產業的瓶頸，已經從「找分子」搬到了「驗證療效」。人體生物機制太複雜，動物模型又常常騙人，而這兩段目前都還卡在生物與人類的速度上。

---

## 脖子的三道關卡

上游候選藥爆量，下游的出口卻沒有變寬。從實驗室走到藥局架上，中間卡著三道關卡；每一道都受限於「生物」和「人」的速度，但每一道，AI 也都開始進場幫忙擠。

### 一、研發到臨床：卡在猴子，解法是器官晶片

候選藥要進人體之前，得先過動物安全試驗，而許多生技藥品（特別是單株抗體）非用靈長類不可。AI 把上游候選藥的產量拉上去了，實驗猴的供給卻跟不上：中國供應商報價一隻實驗猴約 **人民幣 18 萬元**（約 **2.7 萬美元**）。全世界最先進的 AI，硬生生被一隻猴子卡住。

更麻煩的是，猴子就算買得到，也不一定準。FDA 自己承認，通過動物試驗的候選藥，歷史上**超過九成**最後拿不到上市核准，很多毒性與療效落差要進到人體才會浮現。「猴子有效、人沒效」這個鴻溝，AI 在電腦裡算再快也補不起來。

正在成形的解法是**器官晶片（organ-on-a-chip）**：在隨身碟大小的晶片上培養人類細胞，模擬微血管血流、甚至肺部呼吸。因為用的是人類細胞，有機會比動物模型更貼近人體反應。FDA 從 2025 年 4 月起推動減少動物試驗的路線圖，也已發布草案，逐步減少甚至免除單株抗體開發中的猴子試驗。

這聽起來很像我們在數學界看到的 **Lean**——AI 狂產數學證明，Lean 自動跑形式化驗證（我在 [2026 論文年度回顧](https://ai-coding.wiselychen.com/2026-ai-papers-year-in-review/) 裡提過 OpenAI 一夜丟出 722 篇數學手稿的案例）。但兩者有一個本質差別：**數學的終點在紙上，Lean 驗過就是到貨；醫學的終點在人身上，器官晶片驗過，只是拿到進人體試驗的門票。**

### 二、臨床試驗：缺的是病人，AI 來找病人

很多臨床試驗不是卡在藥沒效，是根本收不滿人。

成人癌症病人參加臨床試驗的比例，長期只有 **5% 到 7%**。偏偏 AI 開發的多半是精準醫療藥物，只針對特定基因突變有效，符合收案條件的病人又更少。對一般病人來說，現在想吃也吃不到，除非剛好被篩進試驗。

AI 在這一段切入的點是**病人配對**。美國國家衛生研究院（NIH）開發的 **TrialGPT**，可以直接讀病人的病歷摘要，自動從 ClinicalTrials.gov 找出符合資格的臨床試驗，並逐條解釋為什麼符合。在使用者研究中，它讓臨床人員的篩選時間縮短了 **42.6%**。

但我們得保持清醒：**AI 能讓「找到病人」變快，卻不能讓病人變多。**

### 三、FDA 審核：審的是人，FDA 用 Elsa 幫忙

一份新藥上市申請送進 FDA，通常要 **6 到 10 個月** 才會做出決定，而負責把關與拍板的是人類審查員。當上游送審的案件暴增、審查員編制卻沒有等比擴張，每個人的工作量只會更重，排隊只會更長。

於是 FDA 自己也開始用 AI 擠這個脖子。2025 年 6 月，FDA 全面上線內部生成式 AI 工具 **Elsa**，協助審查員閱讀大量送審文件、摘要不良反應報告、比對藥品標示，也用來加速臨床試驗計畫書的審查。Elsa 部署在 AWS GovCloud 上，並且明確承諾不拿藥廠送審的資料來訓練模型。

這就是 2026 年最有意思的反轉：**用 AI 去審 AI 產出的東西。** 但別忘了，Elsa 是輔助工具，最後在核准文件上簽名扛責的，還是人。

---

## 零不是判決，是時差

截至年底核准上市數是「零」，並不代表 AI 製藥失敗了。

一顆新藥從一期臨床走到核准上市，正常就需要 **6 到 8 年**。現在線上的這批 AI 藥物大多在 2020 年之後才進臨床，按時間表本來就還沒輪到它們交卷。所以真正該盯的不是 2026 年的核准數，而是 **2027、2028 年**這幾顆三期試驗的開獎結果——到那時候，我們才會知道 AI 到底過不過得了最後一關。

AI 不會把每一顆藥的開發週期從五年壓成一年。它真正縮短的是前段：Insilico 的 rentosertib 從找標靶到進人體大約花了兩年多，傳統流程往往要四到五年。而它真正放大的不是單一藥物的奇蹟速度，而是 **throughput（吞吐量）**——同樣的時間內，被送進漏斗的候選藥多了好幾倍。

那麼，接下來誰會拿走最大的價值？

我的判斷是：**不是繼續把漏斗開口撐更大的人，而是拓寬脖子的人。** 誰能讓臨床前驗證機器化、讓病人配對變快、讓法規審核提速，誰就握有整條產線的定價權。

把鏡頭拉回我平常最常處理的企業現場，這跟企業導入 AI 其實是同一件事。

**產出已經不是瓶頸，驗證才是。** 無論是寫程式、產報告還是找新藥，當產出端用 AI 加速十倍，驗證端（自動化測試、Harness、風控與合規審查）如果不跟著工程化與 AI 加速，人類就會變成整條線最窄的那一段。

---

## 週二讀論文：這篇要讀什麼

這週是 2026 年最後一個週二，這篇「週二讀論文」刻意選了一組一正一反的組合來收尾：

- **主角**：Insilico Medicine **rentosertib 二期 a 臨床試驗論文**（*Nature Medicine*）。一篇論文同時證明了「AI 從零找標靶、設計分子真的在人體看得到正向訊號」，也提醒我們它「還沒過三期這一關」，剛好構成今年 AI 製藥的開頭與結尾。
- **配角**：**BCG 的 AI 藥物臨床成功率分析**（*Drug Discovery Today*）。一期 80%–90%、二期掉回約 40%，這組數字就是整個「漏斗脖子」論點最硬的骨架。

---

## 參考資料（Sources）

*以下為本文引用之公開論文、官方新聞稿與產業報導；本文屬技術與產業分析，不構成任何醫療或投資建議。*

1. [AI-Discovered Drugs in Clinical Trials 2026（IntuitionLabs）](https://intuitionlabs.ai/articles/ai-discovered-drugs-clinical-trials-2026)
2. [AI Drug Discovery Reaches Phase 3](https://for.you.com/posts/ai-drug-discovery-reaches-phase-3-as-protein-design-hit-c607c942)
3. [AI drug discovery companies 2026（ProteinIQ）](https://proteiniq.io/guides/ai-drug-discovery-companies)
4. [Global AI Drug Discovery Landscape](https://aiscience.io/research/ai-drug-discovery-landscape-2026/)
5. [MIT Antibiotics-AI Project](https://hyper.ai/en/stories/a3b1232cacd78875a14409aa357962a5)
6. [McMaster synthecin](https://news.mcmaster.ca/mcmaster-built-ai-model-speeds-up-drug-discovery-designs-new-antibiotic/)
7. [Daraxonrasib（National Geographic）](https://www.nationalgeographic.com/health/article/pancreatic-cancer-kras-drug-daraxonrasib-trial-results)
8. [Fact vs Fiction: AI discoveries](https://www.world-today-news.com/fact-fiction-real-scientific-discoveries-made/)
9. [Costly monkeys halt AI’s drug discovery race（Business Today，2026-12-24）](https://www.businesstoday.in/world/story/costly-monkeys-halt-ais-drug-discovery-race-prices-soar-to-27000-amid-global-shortage-575453-2026-12-24)
10. [FDA Achieves Year 1 Goals in Reducing Animal Testing](https://fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development)
11. [FDA Launches Agency-Wide AI Tool (Elsa)](https://www.fda.gov/news-events/press-announcements/fda-launches-agency-wide-ai-tool-optimize-performance-american-people)
12. [US FDA launches AI tool to reduce time taken for scientific reviews (Reuters)](https://www.aol.com/news/us-fda-launches-ai-tool-214926305.html)
13. [NIH-developed AI algorithm matches potential volunteers to clinical trials](https://www.nih.gov/news-events/news-releases/nih-developed-ai-algorithm-matches-potential-volunteers-clinical-trials)
14. [Matching patients to clinical trials with LLMs (TrialGPT)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11574183)
15. [Clinical Trial Patient Matching (JCO CCI)](https://ascopubs.org/doi/10.1200/CCI-25-00262)
