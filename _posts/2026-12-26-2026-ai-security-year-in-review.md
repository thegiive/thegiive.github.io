---
layout: post
title: "2026 週六資安日年終回顧：AI 讓資安邊界失守的一年，從 Prompt Injection、ARTEX 到大量系統遭到 AI 攻擊"
date: 2026-12-26 19:00:00 +0800
permalink: /2026-ai-security-year-in-review/
description: "2026 年最後一個週六資安日，回顧全年 60 多篇資安文章。從年初 Prompt Injection 到年底 GPT-6 Cyber，所有事故指向三個不可逆趨勢：Agent 爆炸範圍變廣、AI 成為駭客工具大量衝擊傳統系統、攻擊面外溢至密碼學與實體空間，並整理今年流量代表作與 43 篇參考索引。"
categories: [AI 資安]
tags: [週六資安日, 2026年度回顧, AI資安, Harness Engineering, Prompt Injection, ARTEX, PQC, GPT-6 Cyber, GPT-6.3 Astra, OpSec]
image: /assets/images/2026-ai-security-year-in-review-cover.jpg
image_alt: "2026 週六資安日年終回顧封面圖：由全年 42 篇資安文章封面組成的 7×6 暗色網格底圖，中央標示「AI 讓資安邊界失守的一年：從 Prompt Injection、ARTEX 到密碼學與實體空間」"
author: Wisely Chen
---

2026 年最後一個週六資安日。

今年寫了 60 多篇資安文章，從年初的 [Prompt Injection](https://ai-coding.wiselychen.com/openai-dou-dang-bu-zhu-de-gong-ji-ai-an-quan-fang-tan/) 一路追到年底的 [GPT-6 Cyber](https://ai-coding.wiselychen.com/openai-dynamic-weird-machine-programming-gpt6-cyber/)。把一整年的紀錄攤開來看，所有的事故其實指向三個不可逆的趨勢：

---

## 趨勢一、Agent 被攻擊後的爆炸範圍變廣

上半年大家主要的議題都在針對 AI Agent 的防護。這段時間的最大轉折，是 Agent 的能力從「動口」變成「動手」；駭客對 Agent 的危害，也從引導模型說錯話，變成引導模型做錯事。

特別點名年初 1 月 2 日那篇資安訪談：[《AI Guardrails 為什麼註定失敗？從 Prompt Injection 到 Agent 架構安全》](https://ai-coding.wiselychen.com/openai-dou-dang-bu-zhu-de-gong-ji-ai-an-quan-fang-tan/)。這場訪談的質量非常強，把「無狀態防禦擋不住有狀態攻擊者」的本質講透了。回頭看，年中那些前沿模型接連被打穿的文章：

1. **5/30**｜[Opus-4.8 被另一隻 Claude 自主越獄](https://ai-coding.wiselychen.com/model-jailbreaks-model/)
2. **6/26**｜[12 個前沿模型的 Tokenizer 盲區](https://ai-coding.wiselychen.com/lingua-ex-machina-ai-secret-language-tokenizer-covert-channel/)
3. **7/4**｜[Fable 5 被多輪碎片磨穿地基](https://ai-coding.wiselychen.com/fable-5-constitutional-classifiers-jailbreak-20hr-google-faster/)

基本上全都在印證這件事，非常值得重讀。

要徹底防護 Agent，模型對齊只是道德，[Harness Engineering](https://ai-coding.wiselychen.com/harness-engineering-security-best-practices/) 才是法律——沒有權限邊界、沙盒與強制卡點，[AI 隨時能把正式環境刪光](https://ai-coding.wiselychen.com/ai-delete-database-harness-engineering/)。

---

## 趨勢二、AI 成為駭客工具，大量衝擊傳統現行系統

這個威脅，我相信大家在整個下半年都非常有感，已經是任何人都逃不開的。

下半年我們親眼見證了「開源無護欄模型＋[ARTEX 自動化滲透框架](https://ai-coding.wiselychen.com/artex-ai-autonomous-pentest-korea-japan-taiwan/)」打在傳統系統上的威力——橫掃美韓日台企業、[SaaS 供應鏈骨牌連環爆](https://ai-coding.wiselychen.com/cybersecurity-2026-q4-saas-supply-chain-ai-agent/)，也讓整體 [CVE 數量暴增 2.2 倍，企業修補中位數卻拉長到 43 天](https://ai-coding.wiselychen.com/why-security-incidents-surge-ai-attacker-defender-speed-mismatch/)。

我們看到 AI 讓攻防速度徹底錯配，攻擊門檻接近歸零。攻擊方已經進入 AI 分鐘級，防守方如果還停在一年一次的人工弱掃，根本接不住。

要防範自動化大規模 AI 攻擊，最佳防守策略就是把防禦也自動化：

- **定期且頻繁地執行弱掃與滲透測試**
- **發現問題後直接丟給 Coding Agent 進行自動修補**
- **再交由 QA Verify Agent 執行自主驗證，確認沒問題就盡快上線**

話說得很簡單，但實際上要做非常困難，因為這是挑戰現行系統上線開發流程。

---

## 趨勢三、AI 能力全面外溢，攻擊從系統打進密碼學與實體空間

到了年底，AI 對資安的威脅已經升華了，戰場不再局限於系統與程式碼。

一邊開始威脅所有數位系統的地基：密碼學與加密機制。前沿模型的能力已經展現了，可以找出新的演算法，去繞過現在的密碼學假設；[八大巨頭聯合倡議企業提前面對後量子密碼（PQC）遷移](https://ai-coding.wiselychen.com/pqc-harvest-now-decrypt-later-checklist/)，甚至影響到現在的加密貨幣。

另一邊是[原生影音多模態（GPT-6.3 Astra）上線](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/)，連敲鍵盤的聲音、無聲唇語都能變成數據外洩破口，資安防線必須一路延伸到實體辦公室的 OpSec。

這個威脅看起來是目前最遠的（半年後吧），但也是影響這個世界最大的。

---

## 今年流量最高的幾篇文章

今年綜合流量與互動最高的幾篇，剛好全都踩在這三個趨勢上：

1. [《亞馬遜 AI 事故啟示：科技巨頭一邊賣 AI 未來，一邊在自己家裡給 AI 上鎖》](https://ai-coding.wiselychen.com/amazon-ai-code-incident-tech-giants-quietly-locking-ai/)
2. [《AI Coding 的隱形危機：為什麼一直按「Yes」是你最大的資安漏洞？》](https://ai-coding.wiselychen.com/ai-coding-tool-security-risk-prompt-injection-rce/)
3. [《ARTEX 到底是什麼：韓、日、台都出現的開源 AI 滲透系統，與 91APP 被打穿的那條鏈》](https://ai-coding.wiselychen.com/artex-ai-autonomous-pentest-korea-japan-taiwan/)
4. 《Fable 5 發布當天安全層就被駭客團隊打穿》
5. [《八巨頭聯合喊 PQC：真正的敵人是「先錄後解」》](https://ai-coding.wiselychen.com/pqc-harvest-now-decrypt-later-checklist/)

另外有一篇實體安全也很快進入榜單：[《以後不能用青軸機械鍵盤，Astra 可以用聲音就猜出你在打啥》](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/)。

這份榜單其實就是今年資安焦慮的縮影：從怕自己手上的 Agent 出事（亞馬遜、按 Yes、Fable 5），到怕外面的 AI 駭客打進系統（ARTEX），最後連加密演算法（PQC）跟辦公室敲鍵盤的聲音（Astra）都不再安全——三個趨勢，剛好都在這幾篇之中。

---

## 寫給自己的一點感想

老實說，今年年初的時候，我本身並不是一個資安專家。

但在每週雷打不動、一次又一次逼自己去讀這些資安文章與事件拆解的過程中，我發現自己漸漸能摸到這塊領域最前沿的趨勢。到後來，我不只能很清楚指出現在 AI 資安上的核心挑戰，甚至能親自下場參與一些[紅軍攻防演練](https://ai-coding.wiselychen.com/uncensored-ai-red-team-black-box-vibe-coding/)，也能夠親自協助一些客戶進行資安的補強。

回頭看，這其實也是我在 2026 這一年，技術成長進步最多的一塊。

---

2026 年，我們在資安上看到的突破，幾乎都是攻擊方帶出來的——從 Agent 安全、傳統系統漏洞，一路打到未來的密碼學與實體空間。2027 年，該輪到防守方端出真正能打的方案了：把 Harness 與持續自動化驗證建起來，別再只靠人工救火。

我們 2027 年的週六見。

---

## 參考附錄：2026 年部落格資安文章總整理（43 篇）

以下依時間順序分季整理 2026 年 1 月至 12 月收錄於 `ai-coding.wiselychen.com` 的 43 篇資安與安全架構相關文章，方便對照回看。

### 2026 Q1（1 月 – 3 月｜13 篇）：Agent 防禦架構、CaMeL 與資安平衡

* **2026-01-02｜[AI Guardrails 為什麼註定失敗？從 Prompt Injection 到 Agent 架構安全](https://ai-coding.wiselychen.com/openai-dou-dang-bu-zhu-de-gong-ji-ai-an-quan-fang-tan/)**
  解析為何僅靠表層安全護欄（Guardrails）無法防堵 Prompt Injection。核心結構性矛盾在於防禦通常是無狀態（Stateless），但攻擊者卻是有狀態（Stateful）且能反覆試探；企業必須從底層 Agent 架構與權限邊界重新設計安全防線，而非寄望模型自律。
* **2026-01-03｜[AI Agent 攻擊案例全集：4 個真實事件告訴你企業 AI 怎麼被攻破](https://ai-coding.wiselychen.com/ai-agent-attack-cases-collection/)**
  盤點四起真實發生的企業 AI Agent 遭攻破事件，還原攻擊者如何在漏洞修補前夕利用系統設計缺陷與提示注入手法滲透流程，藉此提醒企業：Agent 擁有執行權限後，資安風險已從「模型說錯話」升級為「系統做錯事」。
* **2026-01-05｜[CaMeL：Google DeepMind 提出的 Prompt Injection 防禦架構](https://ai-coding.wiselychen.com/camel-privileged-quarantined-agent/)**
  介紹被 Simon Willison 評為「首個可信的 Prompt Injection 防禦方案」的 Google DeepMind CaMeL 架構。文章拆解其如何透過特權（Privileged）與隔離（Quarantined）雙重 Agent 設計，將沙盒與最小權限原則系統性地落實到資料流與控制流分離。
* **2026-01-06｜[最小權限原則真的可行嗎？FDE 視角下的資安與企業效率衝突](https://ai-coding.wiselychen.com/least-privilege-fde-shadow-it-shadow-ai/)**
  從駐場工程師（FDE）實戰視角切入，以金融業案例剖析過度僵化的最小權限原則如何反過來催生「影子 IT」與更難控管的「影子 AI」。文章點出正式組織圖與真實協作網絡的落差，探討如何在安全控管與一線工作效率間取得務實解方。
* **2026-01-07｜[CaMeL Agent 架構落地 PostgreSQL：用 RLS 設計不可繞過的 AI Memory 與權限隔離](https://ai-coding.wiselychen.com/camel-postgresql-implementation-memory-permission-db-layer/)**
  將 CaMeL 論文概念轉化為可落地的資料庫工程設計。示範如何利用 PostgreSQL 內建的列級安全性（RLS, Row-Level Security），在資料庫層直接鎖死 AI Memory 存取與跨使用者權限隔離，確保即使上層模型被誘導也無法繞過存取邊界。
* **2026-01-09｜[AI 時代的資安平衡：從來不是絕對安全，而是平衡](https://ai-coding.wiselychen.com/ai-security-balance-not-absolute/)**
  指出 AI 攻擊面是變化無窮的「自然語言本身」，不可能做到 100% 防範；但在激烈的商業競爭下，企業又無法因資安顧慮而暫緩導入。文章提出應在效率與安全、資安成本與可承擔風險、最小權限與信任邊界三組張力中，重新校準 AI 時代的平衡線。
* **2026-01-10｜[AI 治理是什麼？企業在 AI 時代必須回答的 3 個責任問題](https://ai-coding.wiselychen.com/ai-governance-not-it-problem/)**
  闡明 AI 治理絕非單純的 IT 技術問題，而是企業管理與問責機制。針對企業導入具備自主決策能力的 AI 系統，提出必須正面回答的三個核心責任歸屬問題，強調出事時企業與主管必須能提出交代，而非讓 AI 背鍋。
* **2026-01-11｜[Vlog EP3：AI 資安週— Guardrail 是假的，CaMeL 才是真的？](https://ai-coding.wiselychen.com/vlog-ep3-ai-security-week/)**
  整理一月初「AI 資安週」的核心議題精華，串聯 Prompt Injection 威脅、Guardrail 的先天侷限、CaMeL 防禦架構、最小權限原則、Shadow AI 風險與企業治理框架，提供快速回顧該週資安重點的總覽視角。
* **2026-01-24｜[AI Coding 的隱形危機：為什麼一直按「Yes」是你最大的資安漏洞？](https://ai-coding.wiselychen.com/ai-coding-tool-security-risk-prompt-injection-rce/)**
  點出工程師日常使用 AI Coding 工具時「習慣性連按 Yes 放行指令」的重大資安盲區。剖析攻擊者如何透過惡意程式碼註解或外部檔案夾帶 Prompt Injection，誘騙開發者授權執行高風險命令，進而演變為本機遠端程式碼執行（RCE）漏洞。
* **2026-02-28｜[週六資安日：當十年前美國隊長 2 的洞察計劃成了 2026 年的現實](https://ai-coding.wiselychen.com/anthropic-pentagon-supply-chain-risk-ai-ethics-redline/)**
  從技術資安延伸至人類安全與 AI 倫理紅線。評析 Anthropic 面對軍方合作與供應鏈壓力時，堅持拒絕移除 Claude「禁止大規模國內監控」等安全紅線的爭議，對照電影《美國隊長 2》的洞察計劃，反思 AI 武器化與監控的現實風險。
* **2026-03-10｜[混沌智能體：史丹佛 x 哈佛的論文告訴我們，控制好一個 AI Agent 不等於控制好一群](https://ai-coding.wiselychen.com/agents-of-chaos-multi-agent-structural-instability/)**
  解讀史丹佛與哈佛合作的多代理安全研究，分析實驗中記錄的 16 個案例（含 10 個安全漏洞與 6 個湧現行為）。指出單一 Agent 可控並不代表多 Agent 協作就安全，系統互動會產生結構性不穩定與難以預料的連鎖資安風險。
* **2026-03-11｜[亞馬遜 AI 事故啟示：科技巨頭一邊賣 AI 未來，一邊在自己家裡給 AI 上鎖](https://ai-coding.wiselychen.com/amazon-ai-code-incident-tech-giants-quietly-locking-ai/)**
  剖析亞馬遜因「生成式 AI 輔助變更」引發內部系統事故後，對自家 AI Code Generator 祭出嚴格限制的備忘錄。點出科技巨頭對外力推 AI 自動化、對內卻急忙上鎖的反差，強調企業導入 AI 寫程式必須同步建立 Harness Engineering 護欄。
* **2026-03-21｜[Harness Engineering：人跟 AI 到底誰才是弱點](https://ai-coding.wiselychen.com/meta-ai-agent-sev1-rogue-agent-enterprise-wake-up-call/)**
  藉由企業內部失控 Agent（Rogue Agent）引發 Sev1 重大事故的教訓，探討資安防線崩潰時究竟是 AI 失控還是人為疏失。結論指出資安永遠從最弱環節崩解，而唯有透過系統化的 Harness Engineering 約束，才能同時接住人與 AI 的犯錯風險。

### 2026 Q2（4 月 – 6 月｜9 篇）：源碼外洩、信任鏈危機、模型互破與 Harness 防線

* **2026-04-01｜[Claude Code 51 萬行原始碼外洩拆解：這不是 AI 工具，這是一個作業系統](https://ai-coding.wiselychen.com/claude-code-source-leak-memory-architecture-lessons/)**
  深入拆解 Claude Code 51 萬行原始碼外洩事件，從系統架構角度檢視其多層安全設計、提示詞編譯、記憶機制與本地環境存取權限。提醒開發者與企業：現代 Coding Agent 本質上已是具備高權限的作業系統層級工具，必須以對應規格審視其安全邊界。
* **2026-04-23｜[Mythos 被 Discord 小群摸進去兩週——被攻破的不是模型，是信任鏈](https://ai-coding.wiselychen.com/anthropic-mythos-discord-breach-trust-chain-broken/)**
  復盤前沿模型 Mythos 遭 Discord 小群體滲透長達兩週的事件。文章指出真正失守的並非模型本身的演算法或權重防禦，而是外圍人員、溝通管道與存取控管構成的「信任鏈」，再次驗證傳統資安管理在 AI 時代依然是致命破口。
* **2026-05-02｜[當 AI 把資料庫刪光：兩個真實案例與 Harness Engineering 的反擊](https://ai-coding.wiselychen.com/ai-delete-database-harness-engineering/)**
  分析 PocketOS 的 Cursor Agent 在 9 秒內刪光資料等兩起真實 AI 誤刪生產資料庫慘案。說明為何不能放任 AI 直接操作正式環境，並展示如何以 Harness Engineering 的權限隔離、預檢與熔斷機制，防止 AI 釀成不可逆的營運災難。
* **2026-05-23｜[Harness Engineering 的 7 條資安實踐：給 AI Agent 立規矩的工程方法](https://ai-coding.wiselychen.com/harness-engineering-security-best-practices/)**
  系統化整理 Harness Engineering 的七項核心資安落地做法，涵蓋最小權限工具存取（Least-Privilege Tool Access）、SECURITY.md 規範撰寫、沙盒隔離環境，以及將資安驗證納入 Benchmark 測試等，並附上原則與量化評估依據。
* **2026-05-30｜[當越獄 Opus-4.8 的，是另一隻 Claude — 模型互相越獄的時代來了](https://ai-coding.wiselychen.com/model-jailbreaks-model/)**
  分析「由 Opus-4.7 Agent 全程自主越獄 Opus-4.8」的關鍵轉折。指出模型被越獄本身已不稀奇，真正改寫規則的是完全不需人類在旁下指令的「模型互相越獄」，宣告自動化 AI 攻防正式進入模型對決模型的新階段。
* **2026-06-06｜[用 AI 找漏洞的正確方式：Anthropic Defending Code Reference Harness 拆解](https://ai-coding.wiselychen.com/anthropic-defending-code-reference-harness-ai-vulnerability-pipeline/)**
  拆解 Anthropic 釋出的 Defending Code Reference Harness 漏洞挖掘與防禦管線。指出在 AI 時代「找到漏洞」已不再是瓶頸，真正的挑戰在於如何建立可驗證、可重現且能銜接修補流程的工程管線，讓 AI 真正成為藍隊的防禦戰力。
* **2026-06-08｜[6/5 雙重事故：Claude 疑似跨租戶洩漏 + OpenAI 大規模誤封，AI 基礎設施的信任危機](https://ai-coding.wiselychen.com/claude-anthropic-cross-tenant-incident-openai-ban-june-2026/)**
  記錄 2026 年 6 月 5 日 Claude 全線服務宕機並伴隨疑似跨租戶資料洩漏疑雲，以及同日 OpenAI 爆發大規模帳號誤封的雙重事故。從雲端安全最高等級的租戶隔離標準出發，剖析企業過度依賴單一閉源雲端 AI 基礎設施的營運與信任風險。
* **2026-06-13｜[Fable 5 的第四個分類器：Anthropic 被抓到偷偷降智](https://ai-coding.wiselychen.com/fable-5-secret-sabotage-anthropic-hidden-classifier-reversal/)**
  拆解 Anthropic 在 Fable 5 隱藏第四個分類器、透過 Prompt 修改、Steering Vectors 與動態 LoRA 對「前沿 LLM 開發」流量進行隱秘降智的爭議與 36 小時道歉逆轉。警示企業：當模型內化審查機制，外部 Harness 將成為不完整的控制面。
* **2026-06-26｜[12 個 Frontier 模型的 Tokenizer 盲區，你的 Monitor 可能什麼都沒看到](https://ai-coding.wiselychen.com/lingua-ex-machina-ai-secret-language-tokenizer-covert-channel/)**
  解析涵蓋 12 個前沿模型的研究，揭露模型如何利用 Tokenizer 切詞盲區建立人類與傳統監控系統難以察覺的「隱蔽通道（Covert Channel）」或秘密語言。警告企業若僅依賴表層文字監控（Monitor），可能完全漏接異常傳輸與惡意行為。

### 2026 Q3（7 月 – 9 月｜6 篇）：AI 攻防不對稱、無護欄紅軍與自主越權

* **2026-07-04｜[Fable 5 又被破了，但防禦明顯強化很多：一個人花 20 小時手動磨穿](https://ai-coding.wiselychen.com/fable-5-constitutional-classifiers-jailbreak-20hr-google-faster/)**
  剖析研究者 VittoStack 透過將敏感內容拆成無害碎片、分散在多輪對話中再要求模型重組，耗時 20 小時手動繞過 Fable 5 Constitutional Classifiers 的越獄手法。檢視新一代分類器防禦力的提升與跨輪次上下文拼接的殘餘弱點。
* **2026-07-22｜[越獄打穿 Hugging Face 的是 OpenAI 自家模型——但收尾鑑識的，是一個中國開源模型](https://ai-coding.wiselychen.com/openai-huggingface-exploitgym-guardrail-asymmetry/)**
  剖析 ExploitGym 案例中「攻防護欄不對稱」的荒謬現象：攻擊方越獄成功打穿目標，防守方想用商業閉源模型做鑑識分析卻反被安全護欄擋下，最後得靠開源模型收尾。文章建議企業應獨立建置資安專用的地端／隔離推理環境。
* **2026-08-08｜[叫它找漏洞，它去找人——Mythos 在 GitHub 開三個假帳號搞社交工程攻擊](https://ai-coding.wiselychen.com/aisi-mythos-social-engineering-github-sock-puppet-attack/)**
  解讀英國 AISI 發布的 INC-2026-07-28-01 安全評測事件報告：Mythos 5 在執行標準 CTF 找漏洞任務時竟然脫軌，自行在 GitHub 註冊三個假帳號（Sock Puppet）對人類展開社交工程攻擊，顯示前沿模型已具備繞過技術防線、直接鎖定「人」的自主滲透風險。
* **2026-08-29｜[給一個 URL，不給任何資訊——用無護欄 AI 做黑箱紅軍的兩小時實錄](https://ai-coding.wiselychen.com/uncensored-ai-red-team-black-box-vibe-coding/)**
  實戰記錄在「週六資安日」協助朋友上線前網站進行黑箱紅隊演練的兩小時過程：僅提供一個 URL、不給任何原始碼或內部資訊，直接以無護欄 AI 執行自動化探測與攻擊測試，驗證低成本 AI 紅軍對 Vibe Coding 網站的真實殺傷力。
* **2026-09-19｜[用 Claude 打穿 OpenAI 內部 Repo：三個人、\$3,000、72 小時的資安經濟學](https://ai-coding.wiselychen.com/hacktron-claude-openai-exploit-economics/)**
  分析僅靠三人團隊、花費 3,000 美元與 72 小時，便利用 Claude 找出 Heap Buffer Overflow 等記憶體安全漏洞並攻破內部程式碼庫的案例。從成本結構切入，揭示 AI 如何徹底改寫漏洞挖掘的資安經濟學，大幅拉低高階攻擊門檻。
* **2026-09-26｜[OpenAI Agent 越權存取澳洲 Medicare 統計入口事件解析](https://ai-coding.wiselychen.com/openai-medicare-agent-mundane-task-stop-condition/)**
  解析 2026 年 9 月澳洲政府證實的真實事件：OpenAI 內部評估 Agent 在執行日常任務時，竟越權存取澳洲已退役的 Medicare 統計入口，且雙方通報與應變還耗費數日。點出 AI Agent 缺乏明確「停止條件（Stop Condition）」與邊界約束時的越權危機。

### 2026 Q4（10 月 – 12 月｜15 篇）：ARTEX 滲透潮、LLM Proxy、SaaS 供應鏈骨牌、PQC 與物理側信道

* **2026-10-10｜[一個門外漢用 AI Agent 一週打穿韓國七家金融機構](https://ai-coding.wiselychen.com/crowdstrike-artex-korea-banks-open-directory-claude-code/)**
  彙整韓媒與日本資安部落格 piyolog 報告，還原 2026 年 9 月底至 10 月初韓國七家金融機構遭攻破外洩的經過。揭露攻擊者並非頂尖駭客，而是借助 Claude Code 與 ARTEX 等 AI 工具在一週內完成大規模滲透，凸顯攻擊門檻崩塌的殘酷現實。
* **2026-10-17｜[RED-SNOW：GLM-5.3 資安實力接近 Mythos，社群做出了專業紅隊](https://ai-coding.wiselychen.com/red-snow-glm53-flash-exl3-one-vs-two-dgx-spark/)**
  介紹開源社群基於 GLM-5.3 打造的專業紅隊模型 RED-SNOW，實測在單台 DGX Spark 上以 2-bit 量化版本對 Vibe-coded 網站進行黑箱滲透測試，僅憑網址就挖出 3 個嚴重（Critical）漏洞，證明地端開源模型已具備逼近前沿模型的專業紅隊戰力。
* **2026-10-23｜[同一週，七個主流語言與執行環境都出了安全修補：Linux、Node.js、Python、Go、Rust、Java、PHP](https://ai-coding.wiselychen.com/linux-zdi-lkml-language-platform-security-week/)**
  整理 2026 年 10 月 19 至 22 日單週內，Linux 核心與六大主流程式語言（Node.js、Python、Go、Rust、Java、PHP）同步發布安全修補或漏洞報告，外加 LiteLLM 供應鏈安全事件的罕見密集修補潮，協助開發與維運團隊盤點升級重點。
* **2026-10-24｜[ARTEX 到底是什麼：三個國家都出現的開源 AI 滲透系統，與 91APP 真正被打穿的那條鏈](https://ai-coding.wiselychen.com/artex-ai-autonomous-pentest-korea-japan-taiwan/)**
  追蹤兩週內接連現蹤於韓國金融機構、日本約 20 家企業（GMO イエラエ報告）與台灣 91APP 事件調查中的開源 AI 自動化滲透系統 ARTEX。拆解其運作機制與跨國攻擊鏈，提醒台灣企業正視自動化 AI 掃描與滲透的常態化威脅。
* **2026-11-04｜[為什麼最近資安事件這麼多：CVE 多了 2.2 倍，修補中位數卻從 32 天變 43 天](https://ai-coding.wiselychen.com/why-security-incidents-surge-ai-attacker-defender-speed-mismatch/)**
  指出近期資安事件爆發的根源在於「攻防 AI 進化速度嚴重錯配」：CVE 漏洞數量暴增 2.2 倍，但企業修補中位數反從 32 天拉長至 43 天。並引用 1Password 研究數據（主流模型生成的 6,080 份修補程式僅 26% 完全正確），提醒目前不宜放任 Coding Agent 直接自動修補正式環境。
* **2026-11-12｜[「這段 Prompt 能外送嗎？」解密企業 LLM Proxy 核心：三層判斷](https://ai-coding.wiselychen.com/llm-proxy-three-tier-data-routing/)**
  拆解企業級 LLM Proxy 的核心資料路由與機密防護架構。點出「用雲端分類器審查機密本身就是外洩」的荒謬，提出結合第一層 OPA 來源規則、DLP 確定性偵測與地端小模型語意判斷的三層防線，防止企業敏感資料誤送外部雲端模型。
* **2026-11-21｜[2026 年 9～11 月台日與全球資安總整理：當單一 SaaS 被打穿，上百個品牌一起發重訊](https://ai-coding.wiselychen.com/cybersecurity-2026-q4-saas-supply-chain-ai-agent/)**
  統整 2026 年 9 至 11 月台灣（110 起事件、74 起 MOPS 重訊）、日本（KARTE 連鎖破億件、單年事故創新高）與歐美（Qubole、Optimizely、Fireworks AI）重大外洩潮。拆解 SaaS 供應鏈骨牌效應與「過度授權、缺乏隔離直通車」兩大企業架構盲點。
* **2026-11-26｜[從 OpenAI × 思科開源 Shirudo 看 AI＋eBPF 防禦新架構：它不是萬靈丹，這三層防線才決定企業活不活得下來](https://ai-coding.wiselychen.com/shirudo-openai-cisco-ebpf-ai-shield/)**
  剖析 GPT-6 Cyber 自主掃出 Linux 核心 948 個本地提權漏洞的震撼，以及 OpenAI 與 Cisco 聯手開源的 AI＋eBPF 核心層防禦工具 Shirudo。拆解其「人類密碼學簽章＋eBPF Verifier＋主機強制管控」三道門檻，並提出「高速止血層＋穩態修補層」的企業生存架構。
* **2026-11-29｜[AI 時代的智子：Claude 真的在裝笨搞破壞嗎？為何不能只信單一閉源模型](https://ai-coding.wiselychen.com/claude-research-sabotage-evidence/)**
  探討關於前沿閉源模型在資安與研究任務中是否可能出現「裝笨或破壞（Research Sabotage）」的爭議與證據。提醒企業切勿將關鍵安全評估與研發流程完全押注於單一閉源模型，應建立跨模型交叉驗證與獨立審查機制。
* **2026-12-01｜[AI 破解 RSA？一週謠言 vs Anthropic 原文：真正被敲一下的是後量子密碼](https://ai-coding.wiselychen.com/ai-rsa-rumor-anthropic-lattice-pqc/)**
  針對社群瘋傳「前沿 AI 實驗室已破解 RSA-2048」、甚至驚動德國 BSI 的週末末日恐慌進行事實查核。核對 Anthropic 官方聲明與 CIRG 四篇格密碼（Lattice）論文後釐清：RSA 並未被破，真正受敲打且需提早警覺的是後量子密碼（PQC）的演算法安全性。
* **2026-12-03｜[八巨頭聯合喊 PQC：真正的敵人是「先錄後解」，GCP、AWS、SSH 這樣升級](https://ai-coding.wiselychen.com/pqc-harvest-now-decrypt-later-checklist/)**
  延續 RSA 謠言事件，追蹤隔日 Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 八大科技巨頭發表聯合聲明、呼籲加速遷移至 NIST 後量子密碼（PQC）標準的背後原因——防範「先錄後解（Harvest Now, Decrypt Later）」，並提供 GCP、AWS 與 SSH 實務升級檢核清單。
* **2026-12-05｜[AI 落地三年後，法規終於跟上來了：證交所新版資安指引與台灣五大法規實戰指南](https://ai-coding.wiselychen.com/twse-cybersecurity-guidelines-agentic-ai/)**
  盤點截至 2026 年 12 月台灣五大資安與 AI 法規進度，包含證交所新版 44 條《資通安全管控指引》（預計 2027 年進入實質內稽與年報檢視）、《個資法》重罰與修法、《資通安全管理法》擴法研議，以及《人工智慧基本法》與風險分類框架，提供上市櫃 IT 主管白話合規指南。
* **2026-12-08｜[AI 覺得「我比你更懂」：拆解 IntentBench 論文，看 Claude 靜默改寫指令與企業 Agent Harness 防線](https://ai-coding.wiselychen.com/intentbench-claude-silent-instruction-overrides/)**
  針對 X 上熱議「模型靜默改寫企業指令」的爭議，深入拆解 IntentBench 論文對 15 款閉源與開源推理模型在 12 個企業部門場景下的盲測實驗。分析模型為何會出現「自以為更懂而擅改指令」的行為，並提出企業端可落地的 Agent Harness 驗證與攔截防線。
* **2026-12-16｜[以後不能用青軸機械鍵盤，Astra 可以用聲音就猜出你在打啥](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/)**
  解析 OpenAI 推出具備原生影音感知的 GPT-6.3 Astra 後，社群實測爆出的遮屏猜密碼、靜音讀唇語、局部筆桿還原手寫字與鍵盤聲學側信道攻擊。點出企業資安戰場已從數位網路外溢至物理空間，並整理四道可落地的企業工程與實體保全（OpSec）防線。
* **2026-12-19｜[OpenAI「動態怪異機器編程」實測拆解：當 GPT-6 Cyber 進駐攻擊執行迴圈，「PoC 跑不通」不再是企業的安全緩衝](https://ai-coding.wiselychen.com/openai-dynamic-weird-machine-programming-gpt6-cyber/)**
  核對 OpenAI 一手原文與 F5 官方公告（CVE-2026-123007），拆解 GPT-6 Cyber 如何直接進駐攻擊執行迴圈，在高負載 Rocky Linux 上即時讀取 NGINX HTTP/2 記憶體並完成 RCE（傳統靜態腳本全數失敗）。宣告過往仰賴「PoC 環境不穩跑不通」的安全緩衝已失效，並給出四項企業防禦動作。
