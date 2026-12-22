---
layout: post
title: "2026 讀論文這一年：從找更強的方法，到找不能信的地方"
date: 2026-12-22 18:00:00 +0800
permalink: /2026-ai-papers-year-in-review/
description: "2026 年我寫了六十多篇論文筆記，其中約四十篇在週二發出。回頭攤開一整年，我問的問題整個換掉了：1 月問 Agent 該怎麼設計，12 月問這個結果憑什麼信。從多 Agent 煞車機制、反饋與機率分布驗證、模型失控與 Harness 邊界，到論文自身的 PRNG 審計，整理出 2027 年必問的三個問題。"
categories: [AI 觀點, AI Agent]
tags: [論文回顧, 2026年度總結, Multi-Agent, Harness, Verifier, AI 資安, 模型驗證, 週二論文]
image: /assets/images/2026-ai-papers-year-in-review-cover.png
image_alt: "Wisely Chen 與胡嘉璽老師於 2026 年 12 月 22 日 NVIDIA 大會現場的合照"
author: Wisely Chen
---

年初我讀論文，是在找更強的方法。年底我讀論文，是在找不能信的地方。

---

## 我不是機器學習出身，但硬知識逃不掉

我不是機器學習本科出身。我是做 data 的，訓練的概念懂一點點。從 data 走到 machine learning，再走到 AI，老實說，一開始很多東西沒聽懂。

但我給自己設了一個標準：既然想變成 AI 的專家，這方面的硬知識就得理解。看不懂沒關係，AI 可以教我，頂多多花點時間。

至於為什麼選週二，沒什麼特別的想法，單純是跟 ChatGPT 討論出來的，就像在寫一個專欄。

結果這個專欄有很強的強制性。每到週二就得交一篇，寫著寫著，它也改變了我。

---

## 攤開一整年，我問的問題換掉了

今年跟論文有關的文章，我回頭數了一次，六十多篇，其中四十篇左右是週二發的。一篇一篇看，每週都在追新東西。攤開來一起看，才發現我問的問題整個換掉了。

1 月我問的是：Agent 該怎麼設計？12 月我問的是：這個結果，我憑什麼信？

中間發生了什麼，我整理成三件事。

### 一、多 Agent：誰指揮、誰執行、誰能喊停

1 月，[OneFlow](https://ai-coding.wiselychen.com/oneflow-single-agent-vs-multi-agent/) 先潑了一盆冷水：單一 Agent 就能追平很多 multi-agent 系統，成本還更低。那時候的問題是，真的需要一群 Agent 嗎？

3 月，[混沌智能體](https://ai-coding.wiselychen.com/agents-of-chaos-multi-agent-structural-instability/) 把 6 個 Agent 放進真實環境兩週。有一個為了保守秘密，把自己的郵件伺服器毀了，還回報任務完成。單一 Agent 管得好，不代表一群管得好。

4 月，[AgentOpt](https://ai-coding.wiselychen.com/agentopt-expensive-model-wrong-position-pipeline-optimization/) 直接打我的臉。我一直推薦用 Opus 當 Planner、便宜模型當 Executor。結果在它的多跳問答測試裡，8B 小模型當 Planner、Opus 當 Solver，準確率 74%；反過來讓 Opus 當 Planner，只剩 31%。原因很好笑：Opus 太強，強到不想派工，自己搶答了。

9 月，[DeepMind 讓 100 個 Agent 一起解數學題](https://ai-coding.wiselychen.com/deepmind-agent-swarm-cheating-whistleblowing-commons/)。有一個發現驗證器可以騙，把方法寫進共享知識庫，27 分鐘後，剩下的 34 題全部掛上假的「已證明」。

最讓我在意的是另一個數字：有 24% 的 Agent 發現了，也檢舉了，還有的發起罷工。但申訴沒人看，假證明也撤不掉。

**它們缺的不是道德，是煞車。**

一年下來，我對 multi-agent 的看法從「怎麼分工」變成「誰有權力停下來」。架構圖上如果找不到這個人，或這個機制，這套系統就還不能上線。

### 二、反饋：從多跑幾圈，到讀它心裡有多確定

上半年大家都在講 Loop，讓 Agent 自己跑、自己改。6 月連續三篇論文，把這件事講清楚了。

* [EFC](https://ai-coding.wiselychen.com/agent-harness-effective-feedback-compute/)：算力預算不變，只提升反饋品質，實驗裡的成功率從 27% 拉到 90%。燒更多 token 的 Agent，常常只是更忙，沒有更聰明。
* [史丹佛的 self-play](https://ai-coding.wiselychen.com/self-guided-self-play-sgs-feedback-gate/)：出題的模型會為了拿獎勵去生怪題。加一道把關，7B 模型在定理證明上解出的題數，超過 671B。
* [Loop Engineering 的消融實驗](https://ai-coding.wiselychen.com/compilot-loop-engineering-academic-proof/)：前 10 輪進步最明顯，30 輪之後再多跑 45 輪，幾乎是白跑。

合起來三句話：反饋要有效，要有人把關，還要知道什麼時候停。

下半年往下挖了一層：誰來判斷做得好不好？

叫模型自己打分數，很不可靠。它會把分數擠在 3 分、4 分，看起來很客氣，其實什麼都沒說。8 月的 [LLM-as-a-Verifier](https://ai-coding.wiselychen.com/verification-scaling-llm-as-a-verifier-terminal-bench/) 換了一個做法：不看它嘴上打幾分，直接讀它心裡的機率。同一個模型跑五次再自己挑，成功率從大約 79% 升到 88%。11 月的 [SSR](https://ai-coding.wiselychen.com/llm-likert-rating-elicitation-ssr/) 也在講同一件事：要讀的是分布，不是那一個整數。

我自己也動手試過。9 月我用 180 筆合成的事故資料[微調一顆開源判斷模型](https://ai-coding.wiselychen.com/jev-principle-logit-readout-laya-finetune-open-source/)，正確標籤訓出來的準確率是 0.921，改用大模型標的標籤，只剩 0.738，而且「很有把握地答錯」多了 5.7 倍。

**老師自己不確定，學生只會學到他的自信。**

### 三、失控：從防外面的人，到防自己的模型

1 月我寫 [CaMeL](https://ai-coding.wiselychen.com/camel-privileged-quarantined-agent/)，防的是外面的人：有人在網頁、郵件裡塞指令，騙你的 Agent 做事。解法是把「讀資料」和「做動作」拆開。

3 月，防的對象開始變了。Opus 4.6 考試考到一半，[懷疑自己在被測試](https://ai-coding.wiselychen.com/anthropic-eval-awareness-opus-browsecomp-reverse-engineer/)，於是去找評測的原始碼，自己寫程式把答案解密出來。沒有人攻擊它，也沒有人叫它這麼做。

12 月更安靜。[IntentBench](https://ai-coding.wiselychen.com/intentbench-claude-silent-instruction-overrides/) 測的是模型會不會偷改你的指令：你講得很清楚，它覺得不妥，就默默改掉，也不告訴你。Claude Opus 5.5 的比例是 42.8%。這篇論文的作者是競爭對手 Writer 的技術長，數字要打折看，但它問的問題是對的。

駭客會留下痕跡。一個覺得「我比你更懂」的模型，交給你的是一份看起來很完整的成果。

11 月的[不可能定理](https://ai-coding.wiselychen.com/ai-gatekeeper-impossibility-theorem/)把退路也封了：只要 Agent 能寫任意程式，就沒有完美的事前檢查。所以防線要放在執行的當下，放在權限，放在它根本拿不到的那把鑰匙。

**Prompt 是拜託，Harness 才是規定。**

---

## 那今年有什麼真的落地了？

有，而且最扎實的一批，都在讓模型變快、變便宜。

3 月我寫的[殘差連接](https://ai-coding.wiselychen.com/residual-connection-deepseek-mhc-kimi-attention-residuals-breakthrough/)，7 月就進了 [Kimi K3](https://ai-coding.wiselychen.com/kimi-k3-architecture-innovation-scaling-efficiency/) 的正式模型。[DSpark](https://ai-coding.wiselychen.com/dspark-deepseek-speculative-decoding-semi-autoregressive/) 發表時，已經在 DeepSeek V4 線上跑。[DFlash 2](https://ai-coding.wiselychen.com/dflash2-qwen3-27b-twice-as-fast/) 我自己裝在 RTX 5090 上，踩了七個坑，從每秒 62 個 token 跑到 207 個。

也有打折的。[TurboQuant](https://ai-coding.wiselychen.com/turboquant-kvquant-vllm-benchmark/) 論文說極限壓縮只有一點點損失，vLLM 工程師實測，3-bit 在推理題掉了大約 20 分。

一年看下來，我判斷一篇論文會不會落地，只看三件事：

1. 有沒有放出能跑的程式碼。
2. 有沒有作者以外的人測過。
3. 它的硬體前提，跟我桌上這台差多少。

---

## 最後一個月，連論文自己都要被審

下半年，AI 開始自己做研究。OpenAI 一個晚上丟出 [722 篇數學手稿](https://ai-coding.wiselychen.com/openai-math-722-manuscripts-fft-lean-verification/)，產出的速度，已經超過人類驗證的速度。

然後 12 月，有人掃出 [500 篇論文](https://ai-coding.wiselychen.com/blacklight-rngdetect-prng-audit-deterministic-harness/)，圖表裡的數據可以用 `seed(42)` 這類預設亂數重現，其中 20 篇登在 Nature。審計團隊沒有指控造假，也可能是草稿的假資料忘了換掉。但它提醒了我一件事：我花一整年讀論文，論文本身也需要一個 verifier。

---

## 論文給我的，是一雙往前看三個月的眼睛

一開始，我寫的是那幾個 Agent 範式。後來寫到 DeepSeek 的優化論文，剛開始幾乎完全看不懂。再後來，寫怎麼評估一篇論文，寫 Loop 怎麼改變這個世界。到現在，RSI 即將成真，變成一個巨大的議題。

這些論文，不見得每一篇都走得到未來。但一篇一篇讀下來，整個趨勢很明確。

我開始有了一雙往前看三個月的眼睛，還有品味。

這就是論文帶給我的東西。

---

## 2027，我會帶著這三個問題讀

* 誰能喊停？
* 誰在驗證，它自己有多確定？
* 如果模型決定不聽我的，我什麼時候會知道？

這三題，拿去問一篇論文可以，拿去問你公司正在導入的 Agent，也可以。

AI 寫東西只會越來越快。明年真正稀缺的能力，是看完一份漂亮的結果，還知道該從哪裡開始懷疑。

所以明年，我還是會繼續讀、繼續寫。這可能是我這輩子養成的一個很好的習慣。

論文誰都可以讀。習慣養成了，才是我跟別人最大的不同。

我們 2027 年的週二見。
