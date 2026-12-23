---
layout: post
title: "AI 時代，所有軟體都值得被重新 review、重新創造一次"
date: 2026-12-24 09:00:00 +0800
permalink: /ai-era-review-recreate-all-software/
description: "2026 年最後一篇週四 IT 日回顧。把今年文章排一遍，背後都在講同一件事：老系統默認了幾十年的假設「使用者是人」撐不住了。拆解今年 IT 日三大趨勢——使用者不再是人、老工具換角色與重寫驗證成本、以及 AI Agent 治理，並整理今年表現最好的五篇老 IT 文。重寫變便宜了，驗證沒有；驗證，就是重新創造的門票。"
categories: [AI 觀點, AI Agent]
tags: [週四IT日, 2026年度總結, AI Agent, AI 治理, Harness, 企業架構, CI/CD, 軟體工程, 驗證]
image: /assets/images/ai-era-review-recreate-all-software-cover.jpg
image_alt: "2026 週四 IT 日年終回顧封面：64 篇 2026 IT 實戰筆記封面 8×8 灰階漸層拼貼與中央大字標題「AI 時代，所有軟體都值得被重新 review、重新創造一次」"
author: Wisely Chen
---

又到了保證無聊的 IT 日，這是今年最後一篇。

一開始開這個專欄，是因為它是我的第二個風格校準器。IT 文章我知道不一定大家會喜歡，但我當了 20 年工程師，這是我的家鄉，也是 AI 時代第一個被全面顛覆的第一線（好啦，寫作和客服可能更早）。我希望親眼見證它的改變。

回頭把今年週四的文章排一遍，我發現大部分其實在講同一件事：老東西被 AI 重新審了一次。

審出來的不是工具壞了，是工具背後那些我們默認了幾十年的假設，撐不住了。最大的一個假設是：使用者是人。使用者不再是人，所以所有的老工具都可能有新用法；也所以，所有軟體都值得被重新 review、重新創造一次；而 agent 的治理，會越來越重要。這就是今年 IT 日的三個趨勢。

---

## 趨勢一：使用者不再是人

Git 是 2005 年為 kernel 社群設計的，假設使用者是「會離線的人」。

十月 [Anthropic 自己寫了一套版本控制](https://ai-coding.wiselychen.com/anthropic-scion-source-control-agent-scale-git/)：他們的 monorepo，每天合併數從五月的 2,500 筆，漲到九月超過 30,000 筆，光 CI 一天就 checkout 約 2,500 萬次。使用者變成永遠在線、跑完就消失的 job，Git 的三個設計假設各撞一面牆。他們最後的答案是自己寫一套新的，這個留到趨勢二再講。

十一月[微軟大當機 26 小時](https://ai-coding.wiselychen.com/microsoft-365-outage-ai-data-strategy/)，也是同一件事。以前信箱壞了，大家重整兩次就去茶水間喝咖啡，伺服器自然有喘息空間。現在幾億台設備、背景腳本，加上各家 AI 連接器，全都寫死了斷線自動重試。剛開一條縫的大門，瞬間又被重連風暴擠癱。

Exchange 是二十多年前的郵件系統，一層層被疊上新服務，變成一棟不斷加蓋、地基卻沒換過的老房子。

[Windows](https://ai-coding.wiselychen.com/ai-agent-os-tax-windows-powershell-hidden-ceiling/) 也一樣。shell、process model、自動化 API，都是三十年前給人用的設計。agent 先寫 bash、報錯、再套一層 PowerShell，最後在引號裡打轉。

這也或許是 SkyDive 先出現在 Mac 上的原因：Mac 所有的 GUI 都能讀成一棵像 DOM 的樹，agent 看得懂、點得到，天生就 agent friendly。

使用者換成機器，速度也就不再是人的速度。

二月寫 [CI/CD 那篇](https://ai-coding.wiselychen.com/ai-coding-framework-deterministic-tools-control-ai/)時，GitHub 的數據是：導入 Copilot 後，PR 量暴增 98%，審查時間也增加 91%。你不審，品質沒人兜底；你審了，你就是整條流水線上最慢的瓶頸。

十一月[從 SSH 漏洞看技術債](https://ai-coding.wiselychen.com/ai-clearing-technical-debt-ssh-vulnerability/)那篇也一樣。很多漏洞已經存在五年、十年，只是以前沒人有時間把所有組合都測一遍。AI 把測試成本打下來，十年的技術債就一次抖出來。

十二月的 [PQC](https://ai-coding.wiselychen.com/pqc-harvest-now-decrypt-later-checklist/) 更直接。過去談後量子密碼，大家拿「量子電腦還要十年」來估時程。這次逼八大廠聯合表態的變數，是 AI 解數學題的速度，而那條曲線沒人估得準。

使用者換成機器，連出錯的方式都變了：以前系統錯了會報錯，現在 AI 會錯得很安靜。

傳統後端收到錯的參數，會直接噴 400、500。LLM 幾乎什麼 prompt 都吞得下去，少一段 system prompt 照樣吐答案。錯了不報錯，測試就抓不到。

一月寫 [Langfuse](https://ai-coding.wiselychen.com/langfuse-postgresql-clickhouse-rls-tradeoff/) 也是同一件事。傳統軟體除錯靠 log 和 stack trace，LLM 是 non-deterministic，連觀測平台都得把資料庫從 PostgreSQL 搬到 ClickHouse。

六月寫[回單 OCR](https://ai-coding.wiselychen.com/receipt-ocr-pitfalls-lessons/)，踩完坑的結論是一句話：辨識最小化、系統最大化、不確定就交人。

---

## 趨勢二：老工具有了新用法，所有 IT 都值得再審視一次

AI 越不確定，能給出明確答案的老工具就越值錢。今年我看到好幾個老東西，程式沒換，角色換了：

* **CI/CD 變成 AI 的護欄。** 二月[那篇](https://ai-coding.wiselychen.com/ai-coding-framework-deterministic-tools-control-ai/)我寫過：CI/CD 是看漲的資產。Agent 產出越快，能自動驗證的測試就越值錢。
* **PostgreSQL 的 RLS 變成 agent 的權限牆。** 一月寫 [CaMeL 落地 PostgreSQL](https://ai-coding.wiselychen.com/camel-postgresql-implementation-memory-permission-db-layer/)：安全邊界不能只活在應用層的 if-else，要下沉到資料庫。
* **Command line 變成 AI 的介面。** 一個用文字理解世界的腦，接上一個用文字暴露系統狀態的介面，pipeline 又變回最好的 UI。
* **Slack、Drive、GitHub 變成 agent 的基礎建設。** 九月寫[多 Agent 架構](https://ai-coding.wiselychen.com/multi-agent-infra-slack-mq-drive-storage-github-state/)：Slack 當 message queue、Drive 當檔案儲存、GitHub 當狀態。行程間通訊、檔案系統、版本控制，1970 年代的作業系統就在解這三件事。
* **eBPF 變成 AI 時代的止血貼。** 十一月寫 [Shirudo](https://ai-coding.wiselychen.com/shirudo-openai-cisco-ebpf-ai-shield/)：不重啟、不改程式碼，直接在核心層擋住漏洞。

這也是重新創造。不一定要重寫程式碼，有時候是重新定義它在 AI 時代的角色。

過去工程界奉行 Joel Spolsky 的名言：永遠不要從頭重寫系統。AI 讓這條鐵律鬆動了。十一月有人[花 67 美元把 TRELLIS.2 改寫成 CUDA](https://ai-coding.wiselychen.com/ai-compute-arbitrage-cuda-rust-spark/)（其中 Claude 只花了約 7 美元，其餘幾乎都在租 H200 跑驗證），快了 5.3 倍；把 Python、Ruby 改寫成 Rust，直接砍掉雲端 VM 帳單。

最完整的例子是 Anthropic 自己。十一月他們公開了用 Claude 把 Messages API [從 Python 重寫成 Rust](https://ai-coding.wiselychen.com/anthropic-rust-migration-verification-bottleneck/) 的經驗，大約一週就寫完核心路徑。成果很漂亮：每個請求的 CPU 降約 70%，記憶體降超過 80%。

過程就沒那麼漂亮。700 個整合測試通過約 98%，接上真實流量一比對，行為完全吻合的只有約 24%，因為趨勢一講的那種安靜的錯。他們從四月底驗到八月，九月才正式切換。寫一週，驗了五個月。

Git 也是。Anthropic 先把 Git 的三個設計假設拆清楚，再用七個人、五個月寫出 Scion 換掉它：基礎建設的 CPU 和記憶體需求少了 200 倍，checkout 從分鐘級變成秒級。Hacker News 上很多人吐槽「這不就是 SVN」。對，這正是重點：重新創造出來的東西，常常長得像老設計。

連我自己的判斷也被審了。一月我寫「Claude Code 幾乎無可取代」。七月就寫了同一顆 Kimi K3，[換第三方 harness 贏原廠 10 個百分點](https://ai-coding.wiselychen.com/local-first-model-needs-local-first-harness/)（Maka 自報，還沒有第三方復現）。到了年底，大家在看的已經是 Orca、T3 這一類新工具。

一年前我以為是終點的東西，一年後只是堆疊裡的一層。AI 時代，每一個 IT component 都在被重新定位，連 AI 工具自己也不例外。

所以每一套 IT 系統都值得再審視一次。動手重新創造之前，先問三件事：

1. 我的系統背後的假設，還成立嗎？
2. 重新創造之後，我有辦法證明它是對的嗎？
3. 重新創造省下來的錢，付得起驗證的成本嗎？

Scion 是 Anthropic 一天三萬筆合併逼出來的。重新創造不是照抄。大部分公司遠遠不到這個量，跟風重寫 Git，只會幫自己造一座驗證地獄。你該重新創造的，是被你自己的假設卡住的那一套。

---

## 趨勢三：AI agent 治理越來越重要

使用者換成 agent，第一個要回答的問題就變成：這個 agent 是誰、能碰什麼、能花多少。

一月寫 [AI Coding On-Prem 的三條路](https://ai-coding.wiselychen.com/ai-coding-on-prem-three-paths/)，我的最終判決是：治理 > 技術。那時候比較像直覺，到了年底，它變成每家企業都要回答的架構題：

* **把 agent 當員工來管。** 二月寫 [OpenClaw 如何部署在企業](https://ai-coding.wiselychen.com/openclaw-enterprise-deployment-new-employee-mindset/)：把 AI Agent 當成一個全新的員工。三月拆 [NemoClaw](https://ai-coding.wiselychen.com/nemoclaw-architecture-deep-dive/)，看 NVIDIA 怎麼把龍蝦鎖進三層安全堡壘，也寫了[企業 Agent 這塊田很大](https://ai-coding.wiselychen.com/nemoclaw-vs-openclaw-enterprise-starting-line/)。
* **誰能碰什麼。** 九月寫 [MCP 的企業安全](https://ai-coding.wiselychen.com/mcp-enterprise-auth-agent-identity-three-layer-governance/)：從 IdP 授權到 runtime enforcement，agent 要有自己的身分。十一月的[微軟當機](https://ai-coding.wiselychen.com/microsoft-365-outage-ai-data-strategy/)也證明了，Exchange 其實是整間公司的 AuthZ 總管，它一鎖，agent 就廢了一半。
* **哪些資料能出去、留下什麼紀錄。** 十一月寫 [LLM Proxy](https://ai-coding.wiselychen.com/llm-proxy-three-tier-data-routing/)：三層判斷、Policy 先擋，判斷不出來就當機密。一月的 [CaMeL 落地 PostgreSQL](https://ai-coding.wiselychen.com/camel-postgresql-implementation-memory-permission-db-layer/) 把權限直接下沉到資料庫；[Langfuse](https://ai-coding.wiselychen.com/langfuse-postgresql-clickhouse-rls-tradeoff/) 那篇則講多租戶隔離和 Audit Trail，出事之後要查得到 agent 做了什麼。
* **能做到哪、誰來把關。** 三月寫 [AI 可以寫 Code，但不能自己上 Production](https://ai-coding.wiselychen.com/harness-engineering-architecture-overview-ai-code-production-guardrails/)，[Harness 控制平面](https://ai-coding.wiselychen.com/harness-engineering-control-plane-pattern-agent-review-loop/)用 risk contract 和 preflight gate 先攔再跑。六月的結論是 [Prompt 是建議，機制才是規則](https://ai-coding.wiselychen.com/agent-harness-three-migrations-mechanism/)。十一月的 [Shirudo](https://ai-coding.wiselychen.com/shirudo-openai-cisco-ebpf-ai-shield/) 講三層防線，[Rust 遷移](https://ai-coding.wiselychen.com/anthropic-rust-migration-verification-bottleneck/)那篇我寫過：三層驗證迴圈，就是 AI 治理的核心。
* **能花多少錢。** 二月寫 [OpenClaw Token 優化](https://ai-coding.wiselychen.com/openclaw-cost-optimization-guide-97-percent-reduction/)，開頭是一句很常見的抱怨：跑了一週，API 帳單 200 美金，其實沒怎麼用。預設配置把所有任務都丟給 Opus，連「你在嗎？」的心跳檢測也是，等於僱律師來檢查信箱。光心跳每天就要 5 到 15 美金，改到本地小模型就是零。我自己實測，前兩招就省了一半以上。我的原則是：寧可讓 agent 偶爾被擋下來，也不要半夜收到 500 美金的帳單。

**Token 也是要治理的資源。** 身分、資料、稽核、審核、預算，以前是 IT 管人的方法，現在要拿來管 agent。

---

## 今年表現最好的五篇老 IT 文

[週二那篇](https://ai-coding.wiselychen.com/2026-ai-papers-year-in-review/)我放了流量 Top 5。這篇把 Blog 和社群加起來，看今年的老 IT 文哪幾篇走得最遠：

1. [微軟當機 26 小時：Exchange 原來是業務層 AuthZ 總管](https://ai-coding.wiselychen.com/microsoft-365-outage-ai-data-strategy/)
2. [MCP 的企業安全：從 IdP 授權到 runtime enforcement 的三層治理](https://ai-coding.wiselychen.com/mcp-enterprise-auth-agent-identity-three-layer-governance/)
3. [八巨頭聯合喊 PQC：真正的敵人是「先錄後解」](https://ai-coding.wiselychen.com/pqc-harvest-now-decrypt-later-checklist/)
4. [多 Agent 架構：Slack 當 MQ、Drive 當儲存、GitHub 當狀態](https://ai-coding.wiselychen.com/multi-agent-infra-slack-mq-drive-storage-github-state/)
5. [「這段 Prompt 能外送嗎？」企業 LLM Proxy 的三層判斷](https://ai-coding.wiselychen.com/llm-proxy-three-tier-data-routing/)

五篇裡有三篇，就是趨勢三講的 AI 治理：微軟當機、MCP、LLM Proxy。讀者用點擊投票了，AI 治理這一塊越來越紅。

有趣的是，十月 Git 那篇在 LinkedIn 的開頭，我寫的就是今天這篇的標題：AI 時代，所有的軟體都值得被重新創造一次。

---

## 結尾

年初我在寫 PostgreSQL，年底我在寫 Git、SSH 和 Exchange。中間追了一整年的模型和顯卡，最後擋在前面的，還是這些老東西。

AI 時代，所有軟體都值得被重新 review、重新創造一次。重寫變便宜了，驗證沒有。驗證，就是重新創造的門票。

我們 2027 年的週四見。
