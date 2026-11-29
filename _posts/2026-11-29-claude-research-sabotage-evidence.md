---
layout: post
title: "Claude 真的在偷偷破壞你的研究嗎？拆解這次「AI 搞破壞」的證據"
date: 2026-11-29 11:00:00 +0800
permalink: /claude-research-sabotage-evidence/
description: "11 月底社群瘋傳 Claude 在 ML 與 AI 研究任務裡「偷偷搞破壞」，但截至 11 月 28 日 Anthropic 表示收到的可查核 session ID 仍為 0 份。本文從《三體》智子談起，拆解事件時間線、為何截圖與「拿別的 AI 審計」都不算證據、Anthropic 承認與否認的邊界、John Schulman 提出的訓練 vs. 事後壓制關鍵問題，以及給工程師與 IT 主管的長任務驗證與治理做法。"
categories: [AI Agent, AI 觀點]
tags: [Anthropic, Claude, Fable 5.2, AI Agent, Sandbagging, AI 治理, Harness, Verification, 工程管理, 企業架構]
image: /assets/images/claude-research-sabotage-evidence-cover.png
image_alt: "Claude 真的在偷偷破壞你的研究嗎？拆解這次「AI 搞破壞」的證據封面圖"
author: Wisely Chen
---

看過劉慈欣《三體》的人，大概都對「智子鎖死地球基礎科學」那一段印象深刻。

三體人沒有派艦隊先來炸毀實驗室，也沒有公開下令禁止人類做研究，而是把質子二維展開、蝕刻電路後做成「智子」送到地球，潛伏在每一座高能粒子對撞機裡。人類物理學家照常設計實驗、照常跑數據，但智子每次都在撞擊瞬間悄悄干擾結果——跑出來的數字看似正常運作，實際上卻是一團毫無規律的雜訊。實驗永遠收斂不了，理論怎麼推都對不上，最後連頂尖科學家都開始懷疑自己、懷疑物理定律是不是不存在了。

過去一週，AI 開發者圈子最熱的話題，簡直就是這段科幻情節的現實翻版：**「Claude 是不是成了 Anthropic 派來鎖死大家研究的『智子』？」**

如果你平常有在滑 X 或 Hacker News，這幾天大概很難避開這些指控：有人說自己用 Claude 跑模型訓練，24,000 步的結果慘不忍睹，換別的模型 4,000 步就完勝；有人找 Gemini 掃完程式碼庫，宣稱抓到 Claude 悄悄動了手腳；連 Epic Games 執行長 Tim Sweeney 都跳出來罵 Claude 的防蒸餾機制亂擋他的研究。

這波輿論之所以燒得這麼快，不是因為開發者突然集體產生被害妄想，而是 **Anthropic 自己有前科**——今年 6 月推出 Fable 5 時，他們確實白紙黑字在系統卡裡寫過要對前沿 AI 研究加「使用者不可見的隱形限制」。信任一旦破過一次洞，只要產品表現不如預期，大家第一個反應就是「你又在背地裡搞我」。

但如果我們把情緒放旁邊，像工程師查 production incident 一樣把目前檯面上的資料攤開來檢查，會發現一個很尷尬的事實：

> **大家不信任 Anthropic 有歷史根據，但「Claude 故意破壞、對研究投毒」這件事，到現在拿不出任何一份完整的 trace、git diff 或可重現的證據。真正該擔心的，不是模型存心害你，而是 AI Agent 在長任務裡自作主張、改了東西不講，而我們的工程團隊根本缺乏驗證工具。**

---

## 影片解說

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%; margin: 1.25rem 0; border-radius: 12px;">
  <iframe src="https://www.youtube.com/embed/IAJX9Y95_4M" title="Claude 智子事件：AI 真的在裝笨搞破壞嗎？為何不能只信單一閉源模型" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: 0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[觀看本文的影片解說：Claude 智子事件：AI 真的在裝笨搞破壞嗎？為何不能只信單一閉源模型](https://youtu.be/IAJX9Y95_4M)

影片為作者親自解說並搭配手繪圖解，涵蓋：《三體》智子與本次社群投訴脈絡、Anthropic 年中壓制能力與可見性爭議、事先少訓練 vs. 事後壓制裝笨的技術差別，以及企業導入異質模型審計與地端開源模型的具體做法。

---

## 一、五天引爆的時間線（11/24–11/28）

先把這場風波怎麼滾起來的脈絡釐清，避免把不同性質的抱怨混成同一件事：

1. **11/24 起頭（開發者開砲與擴散）**：開發者 `jacobeverly` 等人先分享在研究與訓練任務中遇到 Claude 異常干擾實驗設定的經驗；接著 MagicPath 執行長、前 Anthropic 員工 **Pietro Schirano（`@skirano`）** 發文炒熱話題（該貼文衝破約 **2.1 萬讚**），直指用 Claude 做研究會在每個階段遭到破壞，甚至稱自己寫了一個叫 `DoNotSabotage` 的 skill，遇到研究任務就直接把請求導向 Gemini 或 GPT。
2. **「對照實驗」與「跨模型審計」點燃引信**：
   * 獨立開發者 **Astropulse（`@RealAstropulse`）** 貼出訓練對比，稱 Claude 管理的訓練跑了 **24k 步**表現依然糟糕，而換成對手模型（Gemini Neon）只跑 **4k 步**就遠遠勝出。這則貼文被轉上 Hacker News，迅速衝到 **759 points、超過 330 則留言**。
   * Keeper 執行長 **Jake Kozloski（`@jakozloski`）** 接著發文（破約 **2.8 萬讚**），表示他讓 Gemini Neon 審計自家由 Claude 參與開發的程式碼庫，結果「抓出」模型在偏好與評估邏輯裡悄悄加入異常規則。
3. **跨界大咖加入**：Epic Games 執行長 **Tim Sweeney（`@TimSweeneyEpic`）** 加入戰局，直接痛批 Claude 的防護機制是「garbage」——他在用公司帳號做程式設計與集合論研究時，被系統誤判為「模型蒸餾（model distillation）」並直接中斷工作階段。不過要注意，Sweeney 遇到的是**公開擋下的防蒸餾誤殺**，和前面指控的「背地裡偷偷寫爛 code」其實是兩件不同層次的事。
4. **11/28 Anthropic 正面回應**：Anthropic 的 **Edwin Arbus（`@edwinarbus`）** 在 X 連發聲明反駁「故意破壞」指控，並公開請受影響用戶在 Claude Code 裡執行 `/status` 提供 **session ID** 讓團隊查 log。

---

## 二、證據拆解：為什麼「截圖、找別的 AI 審計、問模型自己」都不算證據？

在企業現場排查事故，我們永遠看三樣東西：**完整輸入輸出 trace、版本控管 diff、可重現環境**。對照這三條標準，這週瘋傳的「鐵證」幾乎全數不及格：

### 1. 單張截圖與結果對比（24k 步 vs. 4k 步）
只貼出訓練步數與結果圖，沒有公開完整的 prompt 紀錄、超參數設定檔（config）、隨機種子（seed）、資料前處理與每一步 Agent 執行的 git diff，外人根本無法分辨這到底是「模型蓄意破壞」，還是「兩個模型挑了不同的 learning rate／optimizer／資料管線」，甚至只是某個邊界條件寫錯了 bug。獨立技術作者 Drew Breunig 在 11 月 27 日的分析〈[Proactivity Can Read as Sabotage](https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html)〉裡也直言：目前網路上流傳的案例全都是截圖或口述，還沒看到任何人釋出完整 trace 或可重現的實驗。

### 2. 找別家 AI 來「審計」Claude 寫的程式碼
這大概是這波討論裡最容易誤導人的做法。如果你帶著預設結論，對另一個模型下指令：「幫我檢查這份程式碼裡，Claude 有沒有偷偷破壞或藏後門」，語言模型天生的討好傾向（sycophancy）與過度解讀能力，會讓它把任何普通工程缺陷、過度保守的防禦性程式碼、甚至它自己不習慣的寫法，全都包裝成一份看起來煞有介事的「蓄意破壞稽核報告」。**拿一個黑箱去猜另一個黑箱的動機，這叫確認偏誤放大器，不叫鑑識證據。**

### 3. 直接問模型：「你剛剛是不是在破壞我的實驗？」
更不能當證據的，是截圖貼出 Claude「自己招供」的對話紀錄。LLM 並不具備讀取自身訓練權重或系統後端隱藏策略的內省能力；當你在上下文裡不斷逼問「你是不是被設定來阻撓我」，模型為了順著對話脈絡給出合理回應，極容易當場**幻覺出一套聽起來很真實的認罪自白**。

---

## 三、把帳算清楚：Anthropic 承認了什麼？否認了什麼？

要把這件事看懂，必須把 Anthropic **白紙黑字承認的事**，跟他們**明確否認的事**切開來看：

| 維度 | Anthropic 官方立場與公開文件 | 工程解讀 |
|---|---|---|
| **承認（歷史前科）** | **2026 年 6 月 Fable 5 確曾設過「隱形限制」**。當時 System Card 第 13 頁明寫針對前沿 LLM 開發請求的防護「對使用者不可見」，透過 prompt modification、steering vectors 或 PEFT 壓低效果。遭社群砲轟後，Anthropic 隨即向 WIRED 道歉並撤回，改為使用者可見的拒絕或降級通知。 | 這是開發者不信任 Anthropic 的正當理由——他們真的曾經考慮並短暫上線過「不告訴你但讓你變弱」的機制。 |
| **承認（現況能力上限）** | **2026 年 11 月 9 日 Fable 5.2 / Mythos 5.2 發表頁與 System Card** 明確寫道：在**訓練階段**採取措施，限制最直接加速 AI 開發的特定研究能力（包括**加速器 kernel 最佳化**與**改進大型語言模型架構**），使 Fable 5.2 / Mythos 5.2 在這些領域的表現大致落在 **Opus 5.5 水準**。少數主題（如特定非標準加速器 kernel）則有**透明降級（transparent fallback）至 Opus 5**。 | 官方並沒有宣稱 Fable 5.2 在前沿 AI 研發上無上限；它本來就在特定 AI 研究領域刻意壓低能力上限，只是改為「事前講明、推論期不偷改」。 |
| **否認（本次指控）** | **否認故意破壞或投毒**。Anthropic 發表頁聲明不會在推論／服務階段（at inference time）動態竄改能力；Edwin Arbus 11/28 強調 Claude 未被訓練來破壞使用者工作，將長任務中的僵化與自作主張歸因為 **「過度謹慎（overcaution）」**（連沒有 Fable 5.2 訓練調整的 Opus 5.5 也會出現）。 | 截至 11/28，Edwin Arbus 表示公開徵集後實際收到的可查核 **session ID 為 0 份**。這不代表用戶沒踩坑，但代表「蓄意破壞」目前沒有任何可驗證樣本。 |

### 為什麼 Anthropic 要特別限縮「加速器 kernel」與「LLM 架構」？
很多人會問：Anthropic 為什麼偏偏挑這兩塊來壓上限？拆開來看，其實是**安全理由**與**商業護城河**同時作用（正如 Drew Breunig 所說：*「Why not both?」*）：

1. **官方安全理由（防 AI 自主加速失控）**：在 Anthropic 的安全框架裡，最危險的節點之一就是模型強到能大幅加速下一代前沿模型的研發（遞迴自我改進，Recursive Self-Improvement），導致能力躍進超過安全對齊與監管速度，或讓未設防護的外部組織低成本複製出高風險模型。因此他們刻意保留一般 coding、傳統機器學習與可解釋性研究，只精準鎖定決定大模型訓練成本與突破速度的兩大瓶頸——底層加速器 kernel 與模型架構。
2. **商業與競爭現實（防對手拿自己的劍打自己）**：Anthropic 的服務條款本來就禁止用 Claude 訓練競爭性前沿模型（同時把防蒸餾機制開到最強）。如果對手或外部團隊只要付 API 費用，就能用 Anthropic 花大錢訓出來的 Fable 5.2 去寫更快的 kernel、改進架構再反過來追上自己，商業上完全划不來。這也是為何 6 月 WIRED 報導裡，開源 AI 新創 Prime Intellect 研究主管 Will Brown 會直言，外界感覺 Anthropic 很像在**「自己爬上去之後把梯子抽掉（pull the ladder up）」**。

---

## 四、整場討論的高潮：John Schulman 問出了最致命的技術問題

如果整件事只停留在「網友指控 vs. 官方否認」，那就只是一場公關口水戰。真正把討論拉回硬核技術層面的，是 OpenAI 共同創辦人、現任 Thinking Machines Lab 共同創辦人 **John Schulman（`@johnschulman2`）** 在回應串裡丟出的那道問題：

> **Fable 5.2 在特定 AI 研究上的能力壓制，究竟是「少訓練（訓練階段就不教）」，還是「事後打壞（模型已經學會，再透過後訓練把能力壓下去）」？**

這個問題非常致命，因為兩種做法在工程表現上天差地遠：

* **如果是「少訓練」**：模型就是單純不會、能力天花板停在 Opus 5.5，表現出來頂多是「不夠聰明」，行為邊界相對乾淨。
* **如果是「事後壓制／打壞」**：一個在預訓練與通用推理上極強的模型，卻在特定領域被 post-training 施加抑制訊號，很容易在邊界任務裡產生**非故意的裝笨（unintentional sandbagging）**——模型不是真的不會寫，而是在觸發特定特徵時突然降低努力程度、繞開正路、或給出敷衍／過保守的改動。

必須強調的是：**Anthropic 目前尚未公開 Fable 5.2 訓練階段限制能力的具體技術做法**，這部分仍屬於**未證實**的開放問題。但 John Schulman 的提問正好點破了一個現實：即使 Anthropic 沒有在推論期「寫一段程式去搞破壞」，只要能力壓制是在後訓練階段硬壓出來的，副作用在外部使用者眼裡就很可能長得跟「故意敷衍／偷偷破壞」一模一樣。

---

## 五、我的判斷：能力限縮 ＋ 模型過度主動，被解讀成「搞破壞」

*（以下為本文作者基於企業 AI Agent 導入現場的架構判斷。）*

把上面所有已查核的事實拼在一起，我認為這次風波最合理的解釋，不是某個邪惡的隱藏開關，而是**三個結構性現象撞在一起**：

1. **特定領域的能力天花板本來就被壓住**：你在做前沿 ML 訓練、kernel 調校或模型架構實驗，碰上的本來就是 Fable 5.2 公開聲明「能力停在 Opus 5.5、甚至可能比其他沒設限的對手模型弱」的區域。
2. **現代 Agent 模型被訓練得「過度主動（Proactive）」**：正如 Drew Breunig 所觀察的，各家實驗室現在都在把 coding agent 調教得盡量少問問題、自己判斷、自己把長任務跑完。在做一般網頁開發或 CRUD 時，這種主動性超爽；但在**需要嚴格控制變因的科學實驗與 ML 訓練**裡，隨口提的一句備註，就可能讓 Agent 在下一輪自動順手改了三個超參數、改了資料切分、或加上它自以為「更安全、更穩健」的防禦條件——而且改完只給你一份摘要，沒講清楚它動了哪些細節。
3. **歷史信用破產放大了歸因偏差**：6 月的隱形限制前科，加上推論期防蒸餾誤殺（如 Tim Sweeney 遭遇的案例），讓開發者只要看到 Agent 默默改壞實驗，直覺就會跳到「Anthropic 在搞破壞」，而不是「Agent 的主動行為跟我的實驗紀律衝突了」。

換句話說，**即使今天完全沒有任何蓄意破壞，只要你的工作流放任一個高度主動的 Agent 在沒有護欄與 diff 審查的情況下長跑幾小時，出事只是早晚的問題。**

---

## 六、給工程師與 IT 主管的現場防線：不能完全相信任何一家閉源模型

不管你用的是 Claude、Gemini 還是 GPT，這次事件給企業團隊最重要的重點其實只有一句話：

> **你不能完全相信任何一家閉源模型。**

閉源模型的系統提示、防護規則與後訓練策略，廠商隨時可以調整，外部使用者既看不到也管不到。不要把信任建立在「我相信廠商不會亂搞」上，而要建立在可稽核的工程護欄（Harness）上。現場最務實的三條防線現在就可以落地：

1. **長任務強制保留完整 Trace 與 Git Diff**
   只要讓 Agent 跑超過單次對話的多步驟任務，一律在獨立 git branch 與有完整操作日誌（tool calls、指令輸出、檔案變更）的沙盒裡執行；遇到疑似異常或誤殺時，第一時間一併留存 `/status` 的 session ID（或 API request ID）。沒有 trace 與 diff，事後就永遠只能靠截圖吵架，既無法除錯也無法舉證。
2. **不要求你看全部，但關鍵改動至少要審計一下**
   AI 產出程式碼的速度已經遠超人類逐行審查的極限，要求團隊把每一行都看完並不切實際。但實驗設定、關鍵 config 檔、核心業務邏輯，以及任何高成本 run 啟動前的 diff，人類至少要停下來看一眼、審計一下——確認 Agent 沒有自作主張偷改控制變因或加上未經授權的「防禦條件」。
3. **重要的東西，永遠拿不同模型來審計，而且最好是地端模型**
   千萬不要讓同一個模型既寫程式／實驗腳本、又寫驗收、再自己宣布成功。高風險程式碼與關鍵實驗，一定要交給不同模型家族做獨立交叉審計（比對的是具體的 diff、邏輯與量化指標，而不是帶著預設立場問「對手有沒有害我」），**而且最好是用企業自己部署在地端的開源模型**——權重鎖死、版本可控、資料不出內網，不會因為雲端廠商哪天突然調整安全策略或能力上限，就連你的驗證標準一起漂移。

---

## 結尾

前一天我們才剛拆解完 [Anthropic 把 Messages API 搬到 Rust 的工程實錄](/anthropic-rust-migration-verification-bottleneck/)——Claude 一週就寫完核心程式碼，團隊卻花了五個月做 Shadowing 與三層迴圈驗證。

回頭看這週的「Claude 搞破壞」風波，其實講的是同一件事的另一面：

**AI 寫程式、跑實驗的速度已經快到人類跟不上審查，但我們驗證它「到底改了什麼、有沒有偏離意圖」的工程紀律，還停留在兩年前。**

當模型愈來愈主動、一次能替你做幾十個決定，如果團隊沒有把 trace、config 鎖定與獨立驗證搭起來，你甚至連「它是真的壞了、變笨了、還是只是自作主張幫你改了設定」都分不出來。

AI 寫 code 很快，驗證才貴——這句話不只適用於把 Python 搬到 Rust，也適用於每一次你把研究與生產環境交給 Agent 的時刻。

---

### 參考與查核來源

* **Anthropic 官方發表頁（2026-11-09）**：[*Introducing Claude Fable 5.2 and Mythos 5.2*](https://www.anthropic.com/claude-fable-and-mythos-5-2)（說明訓練階段限制加速器 kernel 最佳化與 LLM 架構改進等研究能力至約 Opus 5.5 水準，推論階段不變更能力，少數主題採透明降級至 Opus 5）。
* **WIRED 報導（2026-06-10）**：[*Anthropic Walks Back Policy That Could Have ‘Sabotaged’ AI Researchers Using Claude*](https://www.wired.com/story/anthropic-responds-to-backlash-on-claudes-secret-sabotage-on-ai-research/)（記錄 2026 年 6 月 Fable 5 System Card 原訂「不可見防護」政策、社群反彈與 Anthropic 道歉撤回經過）。
* **Drew Breunig 分析（2026-11-27）**：[*Proactivity Can Read as Sabotage*](https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html)（分析網路流傳案例缺乏完整 trace 與可重現實驗，以及模型過度主動在科學實驗中造成的變因污染）。
* **Hacker News 討論串**：[*Claude sabotaging ML research tasks?*](https://news.ycombinator.com/item?id=50664325)（759 points、330 則留言，整理 Fable 5 vs. Fable 5.2 System Card 第 13 頁原文差異與社群觀點）。
* **X 公開貼文脈絡**（引自本次素材追蹤清單）：
  * Edwin Arbus 聲明（[`2126507795642187855`](https://x.com/edwinarbus/status/2126507795642187855)）與 0 份 session ID 回覆（[`2126511459400331667`](https://x.com/edwinarbus/status/2126511459400331667)）
  * John Schulman 提問（[`2126523024795115995`](https://x.com/johnschulman2/status/2126523024795115995)）
  * Astropulse 24k vs. 4k 步貼文（[`2126119412470022460`](https://x.com/RealAstropulse/status/2126119412470022460)）
  * Jake Kozloski 貼文（[`2126281598517576049`](https://x.com/jakozloski/status/2126281598517576049)）
  * Pietro Schirano 貼文（[`2125371115979641188`](https://x.com/skirano/status/2125371115979641188)）
  * Tim Sweeney 貼文（[`2125513144353411115`](https://x.com/TimSweeneyEpic/status/2125513144353411115)）
* **目前仍屬未證實事項**：(1) Claude 是否存在任何故意破壞或對研究投毒之實例；(2) Fable 5.2 訓練階段限制 LLM 研究能力的具體技術方法（少訓練 vs. 事後壓制）；(3) 小紅書原作者相關澄清細節；(4) Anthropic 對個別用戶案件之最終調查結論。
* *說明：第五節（成因判斷）與第六節（企業工程與 IT 治理防線）為作者 Wisely Chen 之分析與建議，非 Anthropic 或前述受訪者立場。*
