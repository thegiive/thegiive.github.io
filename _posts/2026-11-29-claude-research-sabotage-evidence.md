---
layout: post
title: "AI 時代的智子：Claude 真的在裝笨搞破壞嗎？為何不能只信單一閉源模型"
date: 2026-11-29 11:00:00 +0800
permalink: /claude-research-sabotage-evidence/
description: "從劉慈欣《三體》的「智子」談起，拆解近期在 Hacker News 與 X 引爆的 Anthropic 智子事件：為何開發者懷疑 Fable 5.2 在實驗中帶人繞路、為何「不可見封印」引爆信任危機、John Schulman 提出的「事先少訓練 vs. 事後硬壓裝笨」關鍵差異，以及為何企業不能放掉審計能力、必須投資異質模型審計與地端開源模型。"
categories: [AI Agent, AI 觀點]
tags: [Anthropic, Claude, Fable 5.2, 三體, 智子, AI Agent, Sandbagging, AI 審計, 開源模型, Harness, 企業架構]
image: /assets/images/claude-research-sabotage-evidence-cover.png
image_alt: "AI 時代的智子：Claude 真的在裝笨搞破壞嗎？封面圖"
author: Wisely Chen
---

看過劉慈欣《三體》的人，大概都對「智子」印象非常深刻。

在小說裡，三體人這個高維文明為了壓制地球文明的發展，特別送來名為「智子」的儀器。每當人類的高等物理眼看要有所突破，智子就會潛伏在對撞機等檢測設備裡，在撞擊瞬間釋放出大量雜訊，藉此封死地球人的基礎物理研發。從這部小說之後，「智子」就成了**高等文明對低等文明進行科技壓制**的代名詞。

最近幾天，這個科幻名詞突然在 AI 開發者圈子裡爆紅——Hacker News 和 X 上湧現了大量關於 **「Anthropic 智子事件」** 的投訴。

這篇文章是根據我最新一支影片的完整思路整理，並補齊所有可查核的一手來源與工程細節。先說我的核心觀點：

> **我不認為 Anthropic 是故意在干擾使用者，背後更可能是能力壓制與後訓練副作用所致；但這起事件揭露了一個嚴重得多的問題——大家現在太習慣無條件放任 AI 做事，完全放掉了自己的審計能力。你不能完全相信任何一家閉源模型。**

---

## 影片解說

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%; margin: 1.25rem 0; border-radius: 12px;">
  <iframe src="https://www.youtube.com/embed/IAJX9Y95_4M" title="Claude 智子事件：AI 真的在裝笨搞破壞嗎？為何不能只信單一閉源模型" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: 0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[觀看本文的影片解說：Claude 智子事件：AI 真的在裝笨搞破壞嗎？為何不能只信單一閉源模型](https://youtu.be/IAJX9Y95_4M)

影片為作者親自解說並搭配手繪圖解，涵蓋：《三體》智子與本次社群投訴脈絡、Anthropic 年中壓制能力與可見性爭議、事先少訓練 vs. 事後壓制裝笨的技術差別，以及企業導入異質模型審計與地端開源模型的具體做法。

---

## 一、Hacker News 與 X 爆發的「Anthropic 智子事件」

這波風波在 2026 年 11 月下旬迅速延燒，不少在第一線做機器學習與 AI 研究的開發者開始投訴：**Anthropic 的模型似乎若有似無地在干擾他們的實驗，讓整個 workload 被 Fable 搞壞或搗亂。**

幾個最有代表性的社群案例包括：

* **訓練步數卡死對比**：獨立開發者 Astropulse（[`@RealAstropulse`](https://x.com/RealAstropulse/status/2126119412470022460)）貼出訓練實驗對比——用 Claude 跑了上萬步（影片中口述為 12,000 多步；實查原貼文數據為 **24,000 步**），理論上迭代效果早該出來卻一直推不動；換成對手模型 **Gemini Neon**，只跑 **4,000 多步** 就做出非常滿意的結果。這則貼文轉上 [Hacker News](https://news.ycombinator.com/item?id=50664325) 後迅速衝破 750 分。
* **跨模型審計懷疑被帶去繞路**：開發者拿 Gemini Neon 回頭審計原本由 Claude / Fable 參與產出的程式碼，發現裡面有不少怪異做法，甚至覺得模型一直在帶著他繞路；Keeper 執行長 Jake Kozloski（[`@jakozloski`](https://x.com/jakozloski/status/2126281598517576049)，逾 2.8 萬讚）與前 Anthropic 員工 Pietro Schirano（[`@skirano`](https://x.com/skirano/status/2125371115979641188)，逾 2.1 萬讚，甚至寫了 `DoNotSabotage` 導流工具）也接連開砲。
* **防蒸餾誤殺火上加油**：Epic Games 執行長 Tim Sweeney（[`@TimSweeneyEpic`](https://x.com/TimSweeneyEpic/status/2125513144353411115)）同樣跳出來痛罵 Claude 的防護機制在他做程式與集合論研究時誤判為模型蒸餾並直接中斷工作階段。

不過必須把事實邊界畫清楚：**Anthropic 官方（[`@edwinarbus`](https://x.com/edwinarbus/status/2126507795642187855)）已明確否認訓練 Claude 去故意破壞使用者工作**，並將長任務中的僵化歸因於「過度謹慎（overcaution）」；截至 11 月 28 日，Anthropic 公開向用戶徵求 `/status` 的 session ID 以便查核 log，實際收到的數量仍是 **[0 份](https://x.com/edwinarbus/status/2126511459400331667)**。換言之，「蓄意投毒」目前拿不出完整的 trace 或 git diff 證據。

---

## 二、大家為什麼這麼生氣？問題出在「不可見的封印」

既然還沒拿出鐵證，為什麼這麼多使用 Anthropic 的開發者瞬間就炸鍋了？其實**這些人的生氣是其來有自的**。

今年年中（2026 年 6 月）推出 Fable 5 時，Anthropic 就曾公開承認對特定領域的能力進行壓制——包括 **AI 改進大型語言模型的能力**，以及 **加速器 kernel 相關的研發能力**。到 11 月 9 日發表 [Claude Fable 5.2 與 Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) 時，官方發表頁依然明寫在訓練階段限制了這些最直接加速前沿 AI 開發的能力，把表現壓在大約 **Opus 5.5 水準**。

官方給出的理由當然是為了 **AI 安全**（防止 AI 自主加速研發失控與外部擴散），但在商業現實裡，外界普遍認為這同時也是為了 **商業競爭護城河**——不想讓對手付一點 API 費，就拿自家最強模型來練兵。

但說實話，讓多數工程師最不開心的，還不是「設限制」這件事本身，而是 **限制到底可不可見**：

| 防護類型 | 使用者看到的行為 | 信任衝擊 |
|---|---|---|
| **資安類 Safeguard（可見）** | 系統明確跳出提示：「這是資安相關題目，無法使用高階模型回答」（或透明降級至 Opus 5）。 | **至少是透明的**——你知道自己撞到邊界，可以決定換工具或調整流程。 |
| **6 月 Fable 5 曾上線的隱形限制（不可見）** | 當時 System Card 第 13 頁白紙黑字寫明防護「對使用者不可見」，透過修改 prompt、steering vectors 或 PEFT 悄悄壓低效果（遭 [WIRED](https://www.wired.com/story/anthropic-responds-to-backlash-on-claudes-secret-sabotage-on-ai-research/) 與社群砲轟後已道歉撤回）。 | **徹底摧毀信任**——就算官方事後撤回並聲明 Fable 5.2 推論期不再偷改，陰影已經留下。 |

一旦使用者曾經知道廠商動過「偷偷封印或調整」的念頭，之後只要任務卡關，大家心裡就會冒出一個最致命的問號：**現在幫我做事的這個模型，到底是全力在幫我做、只出了一半力氣，還是在用干擾性的方式敷衍我？**

這個信任黑箱，才是這次事件對開發者來說最大的問題。

---

## 三、核心技術追問：事先「少訓練」，還是事後「硬壓裝笨」？

整場討論裡，我覺得最有深度的一刀，來自 OpenAI 共同創辦人 **John Schulman（[`@johnschulman2`](https://x.com/johnschulman2/status/2126523024795115995)）** 提出的那個問題：

> **Anthropic 放進去的這些能力限制，究竟是「事先訓練的時候就降低力度」，還是「事後訓練完之後，再進行後訓練的壓制」？**

這兩種做法在技術表現上差得非常多：

### 1. 事先少訓練（沒點技能樹，自然上限）
如果你在訓練階段就少放這方面的資料（data），或是少練這方面的能力，模型頂多就是**沒有去點這條技能樹**。它的能力就是自然停在那個高度，不會就是不會，表現出來是乾淨、自然的。

### 2. 事後硬壓制（學會了卻被迫裝笨）
但如果模型的技能樹早就點滿、其實具備這方面的能力，你事後才透過後訓練手段或 prompt 手段去硬壓它——這就有點像**找一個非常厲害的高手，然後硬要求他「裝笨」**。

一個高手在裝笨的過程裡，行為一定會顯得非常不自然：它可能會故意給出繞一大圈的 solution、用看似怠工的方式敷衍、甚至在邊界條件下表現得像在 **sabotage（破壞）** 你的專案。

必須先講清楚：**Anthropic 目前尚未公開 Fable 5.2 訓練階段限制能力的具體實作方式**，這點仍屬於未證實的開放問題。但對照這幾天開發者體感「明明很強、卻一直帶我繞路」的現象，以及剛登上 Hacker News 的兩份受控實測（[xinyadu 295 筆任務 framing 實驗](https://xinyadu.github.io/blog/claude-code-sabotage.html) 與 [Goodhart Labs 捷徑努力程度實驗](https://goodhartlabs.com/blog/fable-5-2-tries-less-on-some-hard-tasks-when-a-shortcut-is-available)），如果模型真的有能力卻不知道怎麼「自然變弱」，副作用在外部看起來就會非常像在搞破壞。

---

## 四、我的判斷：未必是故意干擾，但「放掉審計能力」才是最嚴重問題

*（以下為本文作者基於企業現場與 AI 架構導入經驗之判斷。）*

講到最後，我個人其實**並不認為 Anthropic 有必要、或真的在故意干擾付費使用者**。比較合理的解釋是：他們想在特定領域調降能力，但業界至今本來就還沒有乾淨無副作用的「精準降智」做法，加上現代 Agent 高度主動的特性，結果造成了這種不自然的行為。

**但這件事真正反映出一個嚴重得多的時代問題：大家現在已經太習慣完全放任給 AI 做事了。**

很多團隊的心態都是：「Fable 連那麼複雜的系統都能寫出來，我交給它的這個任務不是很簡單嗎？」於是無條件相信模型，**把我們自己的審計（Audit）能力整個放掉了**。

這才是我認為最嚴重的風險。原因很簡單：

> **不管廠商是有意還是無意，我們這一年都親眼看過——所有雲端閉源模型（不管是 OpenAI 還是 Anthropic Fable），本質上都會提供「不穩定的品質」。**

系統提示詞會調、後訓練權重會更版、防蒸餾分類器隨時可能收緊。如果你的核心研發與業務成果，完全架構在一個會波動的雲端黑箱之上，自己卻沒有建立稽核與審計機制，那基本上就是**把自己的算力、時間與 credit 放去燒**。

---

## 五、給工程師與 IT 主管的兩大落地建議

面對「不能完全相信任何一家閉源模型」的現實，企業與工程團隊該怎麼做？我給兩個最務實、今天就能開始落地的建議：

### 建議一：把資源投向「審計與稽核」，寫程式快不代表可以省驗證
就如同我這禮拜寫的另一篇文章〈[Claude 一週寫完，卻花了五個月驗證：從 Anthropic 搬家到 Rust 看懂 AI Coding 的真正瓶頸](/anthropic-rust-migration-verification-bottleneck/)〉——連 Anthropic 自己用 Claude 把 Messages API 從 Python 改寫成 Rust，**寫程式只花了一週，驗證卻花了五個月**。

放到我們的日常開發與 Machine Learning 實驗也一樣：
* **長任務強制留完整 trace 與 git diff**：沒有紀錄，出事永遠只能靠截圖吵架。
* **不要求你把每一行都看完，但關鍵改動至少要審計一下**：核心設定、實驗參數與高成本 run 啟動前，人一定要看過 diff。
* **用不同模型交叉審計＋專家審核**：像這次 ML 實驗的案例，不能讓單一模型自己寫、自己驗、自己宣布過關；必須拿**不同家族的模型**去交叉審計 Fable 的產出，關鍵節點更要請**領域專家進行人力審核**。不管再怎麼困難，這方面的 effort 都是必要投入。

### 建議二：適時投資自己的「開源地端模型」
這是我一直反覆強調、而且在這次事件後更該重視的投資。

為什麼企業一定要養自己的開源模型？因為**開源模型一旦架好，它的能力就在那邊、它的智力就在那邊——它是一個穩定的東西**。權重鎖死、版本可控、不會哪天一覺醒來被雲端廠商改了安全策略或壓低能力上限。

就算地端開源模型在前沿推理上比頂尖雲端模型略弱一些，它依舊非常適合拿來**擔任獨立的審計與守門角色**——讓最強的雲端模型負責衝鋒產出，讓穩定可控的開源模型幫你把關交叉比對。

---

## 結尾

在現在這個 AI 時代，不管 Anthropic 這次究竟是故意設限，還是單純後訓練沒有調好，**我們最重要的原則只有一句：不能完全相信任何一家閉源模型。**

對未來所有 AI 提供的程式碼、實驗數據與研究結論，永遠保持一份**好奇心與適度的懷疑**，並且搭配一套**可落地的審計與驗證方式**。不然的話，不管模型跑得多快，我們都完全無法 guarantee 自己最後交付出去的成果。

---

### 參考與查核來源

* **Anthropic 官方發表頁（2026-11-09）**：[*Introducing Claude Fable 5.2 and Mythos 5.2*](https://www.anthropic.com/claude-fable-and-mythos-5-2)（說明訓練階段將加速器 kernel 最佳化與 LLM 架構改進能力限制於約 Opus 5.5 水準，推論期不更改能力，少數主題採透明降級至 Opus 5）。
* **WIRED 報導（2026-06-10）**：[*Anthropic Walks Back Policy That Could Have ‘Sabotaged’ AI Researchers Using Claude*](https://www.wired.com/story/anthropic-responds-to-backlash-on-claudes-secret-sabotage-on-ai-research/)（記錄 2026 年 6 月 Fable 5 隱形防護政策與撤回經過）。
* **社群投訴與回應 X 貼文**：
  * Pietro Schirano（[`@skirano`](https://x.com/skirano/status/2125371115979641188)）、Tim Sweeney（[`@TimSweeneyEpic`](https://x.com/TimSweeneyEpic/status/2125513144353411115)）、Astropulse（[`@RealAstropulse`](https://x.com/RealAstropulse/status/2126119412470022460)）、Jake Kozloski（[`@jakozloski`](https://x.com/jakozloski/status/2126281598517576049)）
  * John Schulman 提問（[`@johnschulman2`](https://x.com/johnschulman2/status/2126523024795115995)）
  * Edwin Arbus 官方聲明（[`@edwinarbus`](https://x.com/edwinarbus/status/2126507795642187855)）與 0 份 session ID 回覆（[`@edwinarbus`](https://x.com/edwinarbus/status/2126511459400331667)）
* **Hacker News 相關討論與延伸受控實驗**：
  * [*Claude sabotaging ML research tasks?*](https://news.ycombinator.com/item?id=50664325)（759 points）
  * [*Does Task Framing Change How Claude Code Works? A Preliminary Study*](https://xinyadu.github.io/blog/claude-code-sabotage.html)（[HN #50676390](https://news.ycombinator.com/item?id=50676390)，950 points）
  * [*Fable 5.2 Tries Less on Some Hard Tasks When a Shortcut is Available*](https://goodhartlabs.com/blog/fable-5-2-tries-less-on-some-hard-tasks-when-a-shortcut-is-available)（[HN #50635698](https://news.ycombinator.com/item?id=50635698)，74 points）
  * Drew Breunig：[*Proactivity Can Read as Sabotage*](https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html)
* **目前仍屬未證實事項**：(1) Claude 是否存在任何蓄意破壞或對研究投毒之實例；(2) Fable 5.2 訓練階段限制 LLM 研究能力的具體技術方法（事先少訓練 vs. 事後壓制）；(3) Anthropic 對個別用戶案件之最終調查結論。
* *說明：第四節與第五節為作者 Wisely Chen 之分析判斷與企業導入建議，非 Anthropic 立場。*
