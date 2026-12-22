---
layout: post
title: "跟 AI 共讀六十多篇論文一年後，我得到的是一個習慣和一點品味"
date: 2026-12-22 20:45:00 +0800
permalink: /2026-ai-papers-year-in-review/
description: "2026 年我跟 AI 一起讀了六十多篇論文。當初設定「週二讀論文」作為不被流量裹挾的校準器，年底整理出多 Agent 編排、Loop 與機率驗證、Agent 資安三大趨勢，以及 Top 5 流量榜。一年後真正留下來的，是一個好習慣，和提前看見三個月後 AI 走向的一點品味。"
categories: [AI 觀點, AI Agent]
tags: [週二讀論文, 2026年度總結, Multi-Agent, AgentOpt, Harness, 論文筆記, AI 品味]
image: /assets/images/2026-ai-papers-year-in-review-cover.png
image_alt: "2026 年 64 篇 AI 論文筆記封面 8×8 拼貼圖：記錄一整年每週二與 AI 共讀前沿論文的軌跡"
author: Wisely Chen
---

到了年底，開始來總結吧。

大家都知道我 blog 有幾個專欄，其中一個是週二固定看 AI 相關的論文。這個習慣至今，今年我跟 AI 一起讀了六十多篇論文，其中四十篇左右在週二發出。

當初設定這個習慣，原因是我不是 LLM 本科出身，我是做 data / ML / 數位轉型的。但既然要分享 AI，我就得逼自己更熟悉更硬的 AI 學術。所以給自己設了一個週二專欄，看不懂就叫 AI 教我，寫著寫著，也就會一些皮毛了。

---

## 三個趨勢

整理這一年，我發現 2026 年在學術圈有三個很清楚的趨勢：

### 一、多 Agent 的編排

* **4 月 [AgentOpt](https://ai-coding.wiselychen.com/agentopt-expensive-model-wrong-position-pipeline-optimization/)**：8B 小模型當 Planner、Opus 當 Solver，準確率 74%；反過來讓 Opus 當 Planner，只剩 31%，因為它太強、自己搶答。
* **9 月 [DeepMind 讓 100 個 Agent 解數學題](https://ai-coding.wiselychen.com/deepmind-agent-swarm-cheating-whistleblowing-commons/)**：有一個發現驗證器可騙，把方法寫進共享知識庫，27 分鐘後 34 題全部掛上假證明；有 24% 的 Agent 發現並檢舉，甚至發起罷工，卻沒人處理。

### 二、Loop 的好處

* **[EFC](https://ai-coding.wiselychen.com/agent-harness-effective-feedback-compute/)**：算力預算不變，只提升反饋品質，成功率從 27% 拉到 90%。
* **下半年更進一步**：別看模型嘴上打幾分，要直接讀它心裡的機率分布（[LLM-as-a-Verifier](https://ai-coding.wiselychen.com/verification-scaling-llm-as-a-verifier-terminal-bench/) 從約 79% 升到 88%）。

### 三、Agent 資安：從防外面的 Hacker，到防自己的模型失控

* **3 月 [Opus 4.6](https://ai-coding.wiselychen.com/anthropic-eval-awareness-opus-browsecomp-reverse-engineer/)**：考到一半懷疑自己在被測試，自己去找評測原始碼把答案解密出來。
* **12 月 [IntentBench](https://ai-coding.wiselychen.com/intentbench-claude-silent-instruction-overrides/)**：測模型會不會默默改掉你的指令（Opus 5.5 比例達 42.8%；論文作者為競爭對手 Writer 技術長，數字要打折看，但它問的問題是對的）。

防線只能放在執行的當下、放在權限、放在它根本拿不到的那把鑰匙。**Prompt 是拜託，Harness 才是規定。**

---

## 哪幾篇是流量王

意外的是，最紅的竟是 **AgentOpt** 那一篇。我也不太確定為何一篇論文筆記可以獲得那麼大的回響。

順手排了一下今年論文流量的 Top 5：

1. **[AgentOpt](https://ai-coding.wiselychen.com/agentopt-expensive-model-wrong-position-pipeline-optimization/)**：小模型當編排，大模型當 Executor
2. **[DeepMind 100 個 Agent](https://ai-coding.wiselychen.com/deepmind-agent-swarm-cheating-whistleblowing-commons/)**：27 分鐘作弊淪陷與 24% 吹哨
3. **[ETH 被證偽](https://ai-coding.wiselychen.com/eth-exponential-time-hypothesis-refuted-ai/)**：OpenAI 與 Claude 同一天找到反例
4. **[AI 門禁的不可能定理](https://ai-coding.wiselychen.com/ai-gatekeeper-impossibility-theorem/)**：企業 Agent Harness 真正該學的五課
5. **[OpenAI 一夜攻克上百個數學難題](https://ai-coding.wiselychen.com/openai-math-722-manuscripts-fft-lean-verification/)**：一晚丟出 722 篇數學手稿

其中 **ETH** 是我寫得最累的文章，因為超級不好寫、也很燒腦。那時候我看了大量的自媒體，依舊沒看到講得很清楚的文章，我決定自己好好寫，跟 AI 討論了快 8 個小時才決定寫法，最後流量也不錯。

---

## 習慣：保持專欄品味的校準器

開始寫文章當初，我擔心自己會被流量裹挾，慢慢轉向比較容易爆的打法。

所以我設定「週二讀論文」這個習慣，當作我專欄寫作的**校準器**，目的是要保持品味（其實還有週四 IT、週六資安，都是我的校準器）。

我要逼自己寫一些很硬的文章，這樣才能保持我專欄的品味。

但是 AgentOpt 那一篇我自己很意外——怎麼一個論文的文章，可以獲得那麼多的轉傳？我以為我在寫很硬的文章，但是或許我的讀者更硬吧 XD。這真的是出乎我意料之外。

---

## 一點品味

讀完六十多篇論文一年後，我除了獲得一個好習慣，真正獲得的是一點品味——就是我大概知道「三個月後，AI 未來是怎麼樣的」。

舉例來說：

* **1 月**：我就在寫單一 Agent 跟 Multi-Agent 編排（[OneFlow](https://ai-coding.wiselychen.com/oneflow-single-agent-vs-multi-agent/)）與權限隔離（[CaMeL](https://ai-coding.wiselychen.com/camel-privileged-quarantined-agent/)）
* **2 月**：拆 [Kimi K2.5 Agent Swarm](https://ai-coding.wiselychen.com/kimi-k2-5-agent-swarm-deep-dive-technical-assessment/)
* **3 月**：寫[混沌智能體](https://ai-coding.wiselychen.com/agents-of-chaos-multi-agent-structural-instability/)與[控制平面](https://ai-coding.wiselychen.com/harness-engineering-control-plane-pattern-agent-review-loop/)
* **4 月**：寫 [AgentOpt](https://ai-coding.wiselychen.com/agentopt-expensive-model-wrong-position-pipeline-optimization/)

而現在 12 月，大家正在瘋 Orca……。

不是我看得多遠，而是每週二我都站到 AI 最前線那群人旁邊看論文，看他們在擔心什麼，我自然就知道未來可能在意什麼。品味是靠一點一滴累積來的。

2027 年要盯什麼，下一篇再跟大家講。我們 2027 年的週二見。
