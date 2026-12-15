---
layout: post
title: "500 篇頂刊論文栽在 seed(42)：從 Blacklight 與 RTX 5090 看「確定性指紋＋AI 分診」的工程架構"
date: 2026-12-15 18:00:00 +0800
permalink: /blacklight-rngdetect-prng-audit-deterministic-harness/
description: "2026 年 12 月 10 日，Blacklight 與獨立研究員 Dan Elton 同日公布大規模論文隨機數審計結果：500 篇含 20 篇 Nature、168 篇 Nature Communications 的論文，其圖表數據竟能用 np.random.seed(42) 或 MATLAB 預設種子重現，連 2024 諾貝爾化學獎得主 David Baker 團隊論文也名列其中。本文直接下載 Blacklight 公開的 500 筆 CSV 與開源工具 rngdetect 原始碼拆解真相，並為企業研發團隊整理 Vibe Coding 時代防堵假數據外洩的四道工程防線。"
categories: [AI Agent, AI 資安]
tags: [Blacklight, rngdetect, Dan Elton, David Baker, Nature, PRNG, np.random.seed, RTX 5090, Deterministic Harness, AI Agent, Vibe Coding, Data Lineage, 學術誠信, 企業治理]
image: /assets/images/blacklight-rngdetect-prng-audit-deterministic-harness-cover.png
image_alt: "The-Metascience-Observatory/metascience-observatory-rng-detector（rngdetect）開源倉庫 GitHub 首頁截圖"
author: Wisely Chen
---

**這兩天社群都在瘋傳「AI 魔法打敗魔法」：一家叫 Blacklight 的新創一夜之間揪出 500 篇疑似用隨機數生成器冒充實驗數據的頂刊論文，連 2024 年諾貝爾化學獎得主 David Baker 都公開致歉；另一位獨立研究員靠家裡一張 RTX 5090 掃完 800 萬篇論文，還把工具開源了。**

熱鬧很好看，但如果你是企業裡的 AI 架構師或研發主管，光當八卦看就太可惜了。我直接去撈了 Blacklight 官網公開的 500 筆一手資料集（`seeded_in_paper.csv`）、讀完獨立研究員 Dan Elton 在 `More is Different` 的技術實錄，也翻了開源專案 [`metascience-observatory-rng-detector`](https://github.com/The-Metascience-Observatory/metascience-observatory-rng-detector)（`rngdetect`）的 README 與運作管線。

把二手轉述的誇飾撥開，這起事件底下藏著三個對企業 AI 工程化極具價值的現實訊號：

1. **真正抓出異常的底層引擎靠確定性數學，AI 只負責最後一公里的語意分診（Triage）。**
2. **我直接跑完 500 筆 CSV 統計，看到的不只有 2024–2026 的爆發曲線，還有「越透明越先被抓到」的審計倖存者偏差。**
3. **除了蓄意造假，2025–2026 年暴衝的 `seed(42)` 異常，也映照出企業 Vibe Coding 時代最容易被忽略的風險：AI 寫的 Mock Placeholder 沒換掉，就直接進了正式報表與產品。**

以下先把一手事實與數據校準清楚，再把這套「確定性指紋＋AI 分診」的 Harness 架構拆回企業現場。

---

## 一、還原時間線與原理：抓造假靠確定性數學，AI 只做 Triage

這整波大規模清算的起點，來自 2026 年 10 月 PubPeer 上的一則匿名評論：有人發現一篇 2026 年 *Nature Biomedical Engineering* 論文的向量圖點位，與 Python 執行 `np.random.seed(42)` 後產生的常態／均勻分佈序列高度吻合。科普作者 Neuroskeptic 在 Substack 報導了這件事，研究誠信新創 **Blacklight** 創辦人 Derik Kauffman 看到後立刻著手規模化掃描，並在 6–7 週前通知了 Metascience Observatory 的研究員 **Dan Elton**，兩人約定在 **2026 年 12 月 10 日**同步公開成果。

很多中文轉述把這件事簡化成「用 AI 掃描百萬篇論文抓造假」，這其實誤讀了最關鍵的工程分層。

電腦本身無法憑空生出真隨機數。程式語言裡的偽隨機數生成器（PRNG）都是確定性公式：只要給定相同的演算法與種子（Seed），全世界的電腦跑出來的數字序列就完全一模一樣。教學範例裡最常出現的 `np.random.seed(42)`，或是 MATLAB 每次啟動都固定的預設種子，就像留在數據裡的數位指紋。

Blacklight 在報告裡舉了兩個極具說服力的一手案例：

- **小數點後 14 位精確吻合**：一篇 2026 年 *PLOS One* 論文（`doi:10.1371/journal.pone.0344573`，Zenodo 17702665）展示 15 名運動員 3,000 公尺計時賽的攝氧量數據，結果存檔數值與 `VO2 = 3.58 + 0.25 * np.random.randn(15)`（seed 42）吻合至**小數點後 14 位**；報告估算這種強度純屬巧合的機率約為 $1 / 10^{200}$。
- **MATLAB 預設序列抓包**：一篇 2021 年 *Nature* 論文（Hoijman et al., *Nature* 590, 618–623）的 Figure 2h 呈現 78 個胚胎凋亡細胞移動方向角，結果與 MATLAB 預設 `randn(1236, 1)` 擷取第 1,159 筆起的 `round(30 * z(1159:end), 4)` 逐筆一致（精確至小數點後 4 位）。

看懂了嗎？**第一步根本不需要 LLM 去「猜」這張圖有沒有問題。** 翻開 Dan Elton 開源的 `rngdetect`，整個系統拆成非常乾淨的三層管線：

| 管線層級 | 執行引擎 | 具體工作 | 設計目的 |
|---|---|---|---|
| **第一層：確定性指紋掃描** | PyTorch ＋ Triton GPU 矩陣比對（RTX 5090，**不跑 LLM**） | 預先建置 **18 種常見 PRNG**（NumPy、Python `random`、R、MATLAB、Stata、SPSS、Excel VBA、Excel Analysis ToolPak）× **1,105 個常見種子**的 12 GB 索引；從 PDF 向量圖、內文表格與補充檔案抽數字，用 GPU 算相關性 | 以零幻覺、高吞吐的方式，8–9 天掃完 Europe PMC 約 800 萬篇 Open Access 論文，把大海縮成 **419 篇**頂層命中（佔比約 **0.0052%**） |
| **第二層：AI Agent 語意分診** | `scripts/run_repo_agents.py`（預設呼叫 Claude Code / **Claude Opus 5.5**；亦支援 `agy` / **Gemini 3.8 Flash High**） | 讀論文全文與方法章節，過濾掉合法揭露的模擬、繪圖軟體自動加的 jitter（散點抖動）、蛋白質體學常見的缺失值填補（imputation），並為異常案件自動產出可重現的 GitHub Repo | 把確定性引擎產生的「數值來源命中」，收斂成 **380 篇**「未揭露且缺乏合理說明」的候選清單 |
| **第三層：人工覆核與判讀** | 人類研究者透過 Workbench 逐案審查 | 在介面中對照標記出來的區域、種子與重現程式碼，標記為真實問題、合法模擬、解析誤判或不確定 | Dan 坦承目前僅人工複核約 **30 篇**，AI 分診估計準確率 >95%，但未複核集不保證零誤報 |

這套三層設計，正是我反覆強調的 **Deterministic Harness ＋ Agentic Triage**。很多人誤以為那張 RTX 5090 上面跑了本地大型語言模型，其實完全相反——**5090 跑的是 PyTorch ＋ Triton 純數學矩陣比對，真正需要讀懂論文的 LLM（Claude Opus 5.5）只處理最後篩出來的 0.005% 樣本**。把重算力留給確定性數學，把貴又慢的 LLM 留給最後一公里的語意判斷與打包，這才是能上生產線的 AI 審計架構。

---

## 二、親手跑完 Blacklight 500 筆 CSV：透明度懲罰效應與 2024–2026 爆發曲線

為了確認社群轉述的數字有沒有加油添醋，我直接下載了 Blacklight 報告附帶的 `seeded_in_paper.csv`（500 筆紀錄）並在本地跑了一次交叉統計。結果非常值得細看：

### 1. 期刊分佈：為何《Nature Communications》高居第一？

| 排名 | 期刊名稱 | 命中篇數 | 佔比（500 篇） |
|---:|---|---:|---:|
| 1 | *Nature Communications* | **168** | 33.6% |
| 2 | *PLOS One* | **47** | 9.4% |
| 3 | *Nature* | **20** | 4.0% |
| 4 | *PeerJ* | **19** | 3.8% |
| 5 | *Communications Biology* | **14** | 2.8% |
| 6 | *Scientific Reports* | **12** | 2.4% |

社群上很多人看到 *Nature Communications* 佔了 168 篇、*Nature* 佔了 20 篇，第一反應是「Nature 系列品管崩壞」。但 Blacklight 自己在報告裡說得很直白：***Nature Communications* 榜上有名，主因是它強制要求作者把圖表背後的 Source Data（通常是 Excel）以可批次抓取的格式公開。**

這在審計學上叫「透明度懲罰效應」——願意把原始資料攤開的期刊先被掃出問題，而把數據鎖在付費牆、只放扁平點陣圖，或寫一句「Data available upon request」的期刊，自動掃描器根本進不去。

### 2. 年份分佈：2024 至 2026 年佔了 83.2%

把 500 筆資料按發表年份攤開，曲線陡峭得驚人（以下為我直接從 `seeded_in_paper.csv` 統計的實測數字）：

| 年份 | 2014–2019 | 2020 | 2021 | 2022 | 2023 | **2024** | **2025** | **2026** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **篇數** | 12 | 6 | 18 | 21 | 27 | **56** | **140** | **220** |

2024 到 2026 三年合計 **416 篇**，佔全體名單的 **83.2%**。當然，我們必須誠實考慮兩個疊加變因：一是近年期刊強制要求公開 Source Data 的覆蓋率逐年拉高，二是 Blacklight 自己也特別指出，命中論文的**比例（proportion）在過去一年確實翻了一倍**，並推測 AI 工具降低了偽造（或快速產出模擬數據腳本）的門檻。同時 Blacklight 估算，考量目前只掃了常見演算法與固定種子，實證論文中將隨機數當成實測數據呈現的真實比例**超過 1%**（屬於外部研究團隊推估，尚未全面實測覆蓋付費牆文獻）。

### 3. 為什麼 Blacklight 與 Dan Elton 的重疊只有 147 篇？

兩邊同日發布，Blacklight 公布 500 篇、Dan Elton 經 AI 篩選後公布 380 篇，但兩者重疊僅 **147 篇**。這恰好說明了自動化審計中「廣度 vs. 深度」的經典工程取捨：

- **Blacklight（深掃）**：掃描逾 100 萬篇論文的公開 Source Data，測試更多種子、更多 PRNG 種類與更多數值轉換方式；它在 Europe PMC 的 *Nature Communications* 語料中命中率高達 **0.45%**。
- **Dan Elton / `rngdetect`（廣掃）**：靠借來的一張消費級 RTX 5090，8–9 天橫掃 Europe PMC 約 **800 萬篇**論文（含表格、補充檔與 PDF 向量圖），整體命中率約 **0.0052%**（每 10 萬篇約 5 篇），在 *Nature Communications* 的命中率為 **0.073%**。

只要把掃描深度再往下挖一層（例如加入更多語言的預設 RNG、線性平移與截斷分佈），這座冰山還會繼續浮上來。

### 4. 還原 David Baker 團隊案例：克制的事實與正確的危機處理

這次最受矚目的個案，是 2024 年諾貝爾化學獎得主 David Baker 共同掛名的 2026 年 *Nature* 論文 *De novo design of quasisymmetric two-component protein cages*（`doi:10.1038/s41586-026-10464-0`）。

核對 Blacklight CSV 裡的摘要：該論文 **Figure 2d** 展示三種蛋白質籠設計（8°、10°、13°）由電子顯微鏡影像量測的尺寸，結果 `np.random.normal()` 重現了每組 150 筆、共 **450 筆數值**（僅少數經過微調）；在 10° 設計的原始資料表裡，這批生成數值甚至就排在 22 筆確實對應 Supplementary Figure S3 標註顆粒的實測值旁邊，而發表的箱型圖與回覆審稿人的平均尺寸／均勻度（如 131 nm、CV 0.10）都把這批生成數值算了進去。

但這裡有兩個極重要、常被社群標題黨忽略的細節：

1. **Blacklight 明確聲明「不做意圖指控」**：報告特別強調，工具只能證明數值來自 PRNG，無法斷言背後是蓄意造假、寫草稿時忘記替換的 placeholder，還是漏寫說明的模擬步驟；但只要分析建立在從未實際量測的數據上，結論就必須重新檢視。
2. **華盛頓大學蛋白質設計研究所（IPD）的回應方式**：David Baker 並未推託，而是公開致謝 Blacklight、向讀者與期刊致歉並啟動內部調查；IPD 隨後也公布 Figure 2d 的階段性更新——研究人員已從 **67 張電子顯微鏡原始影像**以 ImageJ 重新人工量測尺寸分佈，並把標註後的原圖與更新箱型圖全部公開供獨立複核（另有一項共焦顯微螢光強度數據則由合作實驗室展開獨立調查）。

---

## 三、拉回企業現場：Vibe Coding 時代的「假數據外洩」風險

看到這裡，企業技術主管與 AI 架構師應該會背脊一涼。

把場景從學術期刊換成企業內部：這兩年大量團隊導入 Coding Agent 與 Vibe Coding，工程師、PM 或資料分析師隨手丟一句 prompt 讓 AI 寫數據分析腳本、做 POC 效能測試、畫經營報表圖表。當資料管線缺欄位、API 暫時連不上，或測試環境還沒接通真實資料庫時，LLM 最愛幹的事是什麼？

**為了讓腳本順利跑完、畫出漂漂亮亮的圖表，順手塞一段 `np.random.seed(42)` 的 mock data 當 fallback。**

在趕上線、趕簡報、趕審稿的壓力下，只要缺乏自動化資料血緣檢查，這些原本只是「先跑通畫面」的佔位數值，就會一路穿過 PR Review，流進正式的客戶報告、AI 模型評測基準（Benchmark），甚至合規稽核文件裡。就像 Baker 實驗室那張表一樣，真實的 22 筆量測值旁邊，神不知鬼不覺躺著 450 筆 `np.random.normal()`。

這起事件對企業 AI 工程化提供了四道非常具體的防線：

### 1. 把 PRNG 與 Mock Fallback 檢查前移進 CI/CD 閘門
在產出報表、評測數據與正式分析的程式碼庫裡，透過靜態掃描（AST／Linter 規則）嚴格禁止在非 `tests/` 目錄出現無條件的 `random` fallback 或硬編碼 `seed(42)` 生成業務數值；對關鍵對外發布的 CSV／Excel 數據集，甚至可以直接把類似 `rngdetect` 的輕量掃描掛進發布前檢核。

### 2. 建立不可變的 Data Lineage（資料血緣），消滅「手動貼表」斷點
IPD 事後能快速止血，靠的是他們還拿得出 **67 張原始電鏡影像**讓外界用 ImageJ 重新驗證。企業做 AI 系統評測、資安掃描或財務營運報表時，產出的每一張圖表與 KPI，都應該綁定唯讀的原始查詢語句、原始日誌雜湊（SHA-256）與執行時間戳；只要中間存在「人工匯出 Excel 再手動複製貼上」的斷點，就遲早會混進未受控的佔位數據。

### 3. 用「確定性引擎＋AI 分診」作為 AI Agent Harness 與企業稽核的 Verify 框架
這樣的「確定性程式 filter ＋ 篩選後小樣本 AI 判斷 ＋ 人工覆核」，其實正是 AI 時代 **Verify（驗證）** 的標準框架。不論你是做 **AI Agent Harness 稽核**（監控 Agent 是否偷懶硬寫 `seed(42)` mock、虛報測試通過或越權改檔）、金融交易異常稽核，還是 SOC 資安日誌審計，都不該拿 LLM-as-a-Judge 去硬讀 100% 的執行紀錄，而是直接借鏡 `rngdetect` 的分層：
- **第一層**：用確定性規則、AST 檢查、Exit Code／雜湊比對或 GPU 批量運算，從海量 Trace 與紀錄中抓出硬證據候選（零幻覺、可重現、近乎零 Token 成本）。
- **第二層**：讓 AI Agent 只讀那極少數（例如 0.005%–1%）被標記的異常上下文、調閱工單與文件、踢除已授權的白名單例外，並自動整理出「最小可重現調查包」。
- **第三層**：把最終裁決權與例外標記留在人類審核介面（Workbench），並把每次新發現的偷懶／異常模式回寫進第一層的確定性規則，讓 Harness 越跑越嚴謹。

### 4. 投資「透明度的驗證基礎設施」，而非把資料藏起來
有人開玩笑說「看吧，就是 *Nature Communications* 強制公開原始資料才這麼難看」。企業千萬不能學這套邏輯。把數據藏在扁平簡報與口頭彙報裡，只會讓錯誤在內部悄悄發酵，直到外部監管或大客戶踩雷才一次引爆。真正成熟的工程組織，會像 IPD 這次的後續處理一樣，把原始憑證留存與自動化自檢做成日常標配。

---

## 四、結語與限制說明

回到那張在社群瘋傳的「RTX 5090 九天掃 800 萬篇論文」畫面：過去學術打假靠少數偵探用愛發電、一張張肉眼摳圖；現在只要一張消費級顯卡、12 GB 的 PRNG 種子索引，加上一層會讀論文上下文的 AI Agent，審計成本直接從「數年人力」壓到「幾百塊電費」。

這波衝擊不會只停在學術界。所有依賴數據、圖表與程式碼建立信任的行業——生技製藥、金融投研、企業軟體與 AI 模型評測——都即將面對同一件事：**造假與偷懶的成本被 AI 打穿了，但「確定性驗證＋自動化審計」的門檻也同步被一張消費級顯卡打穿了。** 趁早把自己的資料血緣與驗證 Harness 補齊，比等別人拿著 `rngdetect` 幫你抓包，體面得多。

> **查核與限制說明**
> - 本文引用之 Blacklight 500 篇清單、期刊分佈、年份統計（2014–2026）與 David Baker 團隊 *Nature* (2026) 論文摘要，均係筆者於 2026 年 12 月 15 日直接下載 Blacklight 官方 [`seeded_in_paper.csv`](https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv) 並實測統計。
> - `rngdetect` 管線規格、RTX 5090 掃描數據（800 萬篇、419 篇頂層命中、380 篇 AI 篩選、147 篇重疊、約 30 篇人工複核）均核對自 [Dan Elton 原文](https://moreisdifferent.blog/p/detecting-random-number-generator) 與 [GitHub 官方倉庫](https://github.com/The-Metascience-Observatory/metascience-observatory-rng-detector)。
> - 「實證論文真實比例超過 1%」、「過去一年命中比例翻倍」為 Blacklight 報告之推估與統計陳述；筆者未對付費牆論文執行獨立復測。
> - 企業 Vibe Coding 風險與四道工程防線屬筆者基於企業 AI 工程實務之架構推論。

---

## 參考來源

1. Blacklight (2026-12-10). *Hundreds of papers report randomly generated numbers as data*. https://blacklight.science/posts/papers-report-rng-data/
2. Blacklight 公開數據集：`seeded_in_paper.csv`. https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv
3. Dan Elton (2026-12-10). *Detecting unreported random number generator usage in scientific papers and datasets*. More is Different. https://moreisdifferent.blog/p/detecting-random-number-generator
4. The Metascience Observatory. `metascience-observatory-rng-detector` (`rngdetect`) GitHub Repository. https://github.com/The-Metascience-Observatory/metascience-observatory-rng-detector
5. University of Washington Institute for Protein Design (IPD). David Baker & IPD official statement and Figure 2D reanalysis update regarding *Nature* (2026), `doi:10.1038/s41586-026-10464-0`.
