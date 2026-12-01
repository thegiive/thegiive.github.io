---
layout: post
title: "AI 破解 RSA？一週謠言 vs Anthropic 原文：真正被敲一下的是後量子密碼"
date: 2026-12-01 16:40:00 +0800
permalink: /ai-rsa-rumor-anthropic-lattice-pqc/
description: "這幾天 X 上瘋傳「AI 破解 RSA-2048」，連 Elon Musk 都回了一句聽說過、德國聯邦資訊安全局（BSI）出面檢視。但台北時間 12/1 07:01 Anthropic 與 CIRG 正式公布後，真相完全不是 RSA：而是四篇格密碼理論論文與 Lean 4 形式化證明，打的是 ML-KEM／ML-DSA 背後結構化格的長期信心，對現行系統零實際威脅。本文完整還原一週謠言傳播鏈、拆解 galactic 量子演算法與 n=256 的數學關鍵，並給出台灣工程師與 IT 主管的落地建議。"
categories: [AI 資安, AI 觀點]
tags: [Anthropic, Claude, RSA, 後量子密碼, PQC, 格密碼, ML-KEM, ML-DSA, Lean 4, CIRG, 資安, 企業架構]
image: /assets/images/ai-rsa-rumor-anthropic-lattice-pqc-cover.png
image_alt: "Cryptography Incident Review Group（cirg.org）2026 年 11 月 30 日發布的 Anthropic 格密碼研究初步評估聲明截圖，說明 Anthropic 提出針對部分模組格問題的量子準多項式時間演算法，對古典攻擊與非結構化格無突破"
author: Wisely Chen
---

過去這一週，如果你的 X（Twitter）時間軸上有關注 AI 或資安圈，應該很難躲過這句話：

**「前沿 AI 實驗室已經破解 RSA-2048 了。」**

先是一個不具名的傳言，接著貼文衝破四百多萬瀏覽，Anthropic 工程師貼出一個還空白的神秘網域 `cirg.org`，連 Elon Musk 都親自回了一句「我也從好幾個人那裡聽說了」，甚至德國聯邦資訊安全局（BSI）都出來說正在審查這項說法。整個週末，從工程師群組到加密貨幣市場，彌漫著一股「明天起來網路銀行跟 SSH 是不是要全炸了」的末日氛圍。

直到台北時間 **2026 年 12 月 1 日早上 07:01**，Anthropic 正式發文、同步公開 [CIRG 聲明](https://cirg.org/statements/1/) 與 GitHub 上[四篇格密碼論文](https://github.com/anthropics/formal-math/tree/main/lattices)之後，這場持續近一週的集體恐慌才正式落地。

先把核心結論寫在最前面：

> **RSA 根本沒被破。這幾天「AI 破解 RSA-2048」是一路沒有新證據、卻被層層放大的謠言。Anthropic 真正公布的是四篇格密碼（Lattice Cryptography）理論論文，敲了一下 ML-KEM／ML-DSA 背後「結構化格」的長期信心，但對現行系統與現有後量子標準沒有任何實際威脅。真正的大新聞不是 RSA 死了，而是：AI 已經能做出前沿密碼學理論研究，還能自己把整套證明寫成 Lean 4 形式化驗證。**

---

## 一、謠言傳播鏈：從「不確定的炸彈」到「RSA 已死」

回頭把這七天的時間線排開來看，你會發現一件很荒謬、但在現代社群媒體極度典型的事：**從 11 月 25 日到 11 月 30 日，整條傳播鏈上幾乎沒有任何新證據出現，只有每一個節點的訊號不斷被放大、轉譯、再扭曲。**

以下依公開紀錄還原完整時間線（皆為台北時間 UTC+8）：

| 時間（台北時間） | 關鍵人物／機構 | 發生什麼事 |
|---|---|---|
| **11/25–26** | Scott Aaronson（[部落格原文](https://scottaaronson.blog/?p=10379)） | 量子計算複雜度學者 Scott Aaronson 在 *Shtetl-Optimized* 發文（標題連打四次 `HOLY SHIT`），提到自己聽到傳言說前沿實驗室可能握有「Factoring in P（多項式時間質因數分解）」等級的炸彈，但也明講自己無法確定真假。 |
| **11/26–28** | `@franzbruckhoff` | 把不確定的傳言直接寫成更聳動的說法——「frontier labs cracked 2048-bit RSA（前沿實驗室破解了 2048 位元 RSA）」，單則貼文滾到約 **487 萬次瀏覽**，成為破圈引爆點。 |
| **11/29** | Anthropic 工程師 Steve Weis | 在社群上貼出當時還是空白頁面的 `cirg.org`（Cryptography Incident Review Group），幾乎沒有附加說明，貼文衝破約 **695 萬次瀏覽**。在大家已經疑神疑鬼的當下，這個「還沒開張的密碼學事件審查組織」直接把想像空間拉滿。 |
| **11/30 01:40** | Elon Musk | 親自留言回覆一句：`「I've heard this from a few people」`（我也從好幾個人那裡聽說了）。名人背書一進場，謠言立刻從技術圈外溢到金融與大眾媒體。 |
| **11/30 08:01** | Peter Shor（[X 原文](https://x.com/PeterShor1/status/2127191261425639762)） | 提出 Shor 演算法的本人親自出來潑冷水：目前完全沒看到證據，而且如果真的破了 RSA，要證明其實非常容易。結果留言區竟有網友一本正經地叫他「去讀點量子力學」。 |
| **11/30 18:57** | Nadim Kobeissi（[X 原文](https://x.com/kaepora/status/2127356379153211694)） | 密碼學家出面降溫，明確表示確實有重要結果即將公布，但**跟 RSA 無關**。 |
| **11/30 晚間** | Reuters（[後量子報導](https://www.reuters.com/technology/anthropic-plans-announcement-around-security-post-quantum-encryption-sources-say-2026-11-30/)）、德國 BSI（[CNA 轉載 Reuters](https://www.channelnewsasia.com/business/german-cybersecurity-agency-examines-claim-rsa-2048-encryption-was-cracked-6593351)） | Reuters 率先披露 Anthropic 的聲明與「後量子加密」有關、與 RSA 無關；同一時間，德國聯邦資訊安全局（BSI）則證實正在審查「RSA-2048 被破解」的網路說法。 |
| **12/1 07:01** | Anthropic（[官方發文](https://x.com/AnthropicAI/status/2127538548119339339)）與 CIRG（[第 1 號聲明](https://cirg.org/statements/1/)） | 真相揭曉：Anthropic 正式釋出四篇格密碼理論論文與 Lean 4 形式化證明（[GitHub](https://github.com/anthropics/formal-math/tree/main/lattices)），CIRG 同步發布獨立初步評估，確認對現行系統無實際威脅。 |

你看這條傳播鏈的結構，跟這幾年科技圈每一次大型謠言幾乎一模一樣：

1. **學術圈的模糊耳語**（「聽說有大東西，不確定是不是 Factoring in P」）；
2. **社群帳號的確定性改寫**（去掉所有保留條件，變成「已破解 RSA-2048」）；
3. **無關上下文的神秘訊號**（空白的 `cirg.org` 被自動腦補成「大事不妙、準備宣布網路末日」）；
4. **頂級流量帳號的二手附和**（Musk 一句「我也聽過」，讓幾百萬人直接跳過查證）。

整個過程裡，沒有人拿出半個被分解的合數，也沒有人展示任何攻擊程式，但市場和社群已經自己把劇本演完了。

---

## 二、Shor 被叫去讀量子力學：怎樣才算「可驗證的破密」？

這場風波裡最具喜劇效果的一幕，絕對是 **11 月 30 日早上 Peter Shor 發聲之後的留言區**。

稍微科普一下：1994 年就是 **Peter Shor** 提出著名的 **Shor 演算法**，證明只要未來做出夠大的容錯量子電腦，就能在多項式時間內完成質因數分解、破解 RSA。換句話說，全世界所有「量子電腦會破 RSA」的討論，源頭就是他本人。

當 Shor 在 X 上冷靜指出「沒看到證據，而且如果真的破了 RSA，要證明給大家看其實非常容易」時，留言區居然有人回嘴叫他**去讀一下量子力學**——這大概是 2026 年網際網路「對本尊說教（mansplaining the inventor）」的年度名場面。

但笑完之後，Shor 講的那句「**要證明其實很容易**」，其實是每個工程師與技術主管面對「某某加密被破了」這類傳言時，最該記住的**第一道防偽常識**。

為什麼？因為密碼學裡像 RSA 這類公鑰加密，具備一個極度乾淨的特性——**難算，但極好驗證（NP 問題的典型特徵）**：

* 國際上早就有行之有年的公開 **RSA Factoring Challenge** 挑戰題（例如尚未被分解的 RSA-2048 公開合數 `N`）。
* 如果任何實驗室真的發現了能快速破解 RSA-2048 的演算法，**他們根本不需要公開演算法細節、也不用交出模型權重或原始碼**，只要把那個公開挑戰數字 `N` 的兩個質因數 `p` 和 `q` 貼出來就好。
* 全世界任何一台筆電，用 Python 一秒內就能算 `p * q == N`，立刻 100% 獨立驗證，零模糊空間。

至於這幾天社群上流傳的另一種陰謀論——「因為涉及國安封口令，所以實驗室不能發表」——到目前為止完全**沒有任何公開證據支持（屬於未證實說法）**。而且事實已經證明：Anthropic 早在 **11 月 16 日**就依負責任揭露流程，把數學結果交給由 21 位學者與密碼專家組成的獨立小組 CIRG 審閱，並於 12 月 1 日完整公開論文與程式碼，這套流程跟「被國安封口」完全相反。

---

## 三、Anthropic 原文：Galactic 量子演算法、n=256 與 Lean 4 形式化證明

把謠言剝乾淨之後，我們直接看一手資料：Anthropic 放在 [`anthropics/formal-math/tree/main/lattices`](https://github.com/anthropics/formal-math/tree/main/lattices) 的四篇論文，以及 [CIRG 第 1 號初步評估](https://cirg.org/statements/1/)、[WIRED](https://www.wired.com/story/anthropic-lattice-post-quantum-encryption-research/) 與 [NPR](https://www.npr.org/2026/11/30/nx-s1-6058206/anthropic-ai-lattice-advanced-encryption) 的報導。

Anthropic 這次丟出來的四篇論文，是由**內部研究版 Claude 模型發現結果，再由 AI 模型撰寫 Lean 4 形式化證明**：

1. **Paper 1**：*Galactic quasi-polynomial quantum algorithms for integral and module lattices*（針對整數格與模組格的銀河級準多項式量子演算法）
2. **Paper 2**：*Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP*
3. **Paper 3**：*A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates*
4. **Paper 4**：*Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus*

這四篇論文真正講了三件關鍵的事，每一件都跟「RSA 被破」八竿子打不著：

### 1. 對象是「結構化格」，不是 RSA，也不是「非結構化格」

後量子密碼（PQC）裡的主力路線之一是「格密碼（Lattice-based cryptography）」，裡面又分兩大類：

* **結構化格（Structured lattices，特別是 Module lattices）**：效能好、金鑰尺寸小，是美國 NIST 現行主力後量子標準 **ML-KEM**（原 Kyber，金鑰封裝）與 **ML-DSA**（原 Dilithium，數位簽章）的數學基礎。
* **非結構化格（Unstructured lattices）**：效能較差、體積較大，但少了代數結構，潛在攻擊面也較少。

Anthropic 最受矚目的第一篇論文，提出了一個**量子、準多項式時間（quasi-polynomial-time）演算法**，專門利用結構化格的代數特性，攻擊特定版本的 Ring-LWE 與 Module-LWE 問題，漸近時間複雜度為 `n^(poly(k) log(n))`（在固定 rank `k` 時為 `n^(O(log n))`）。

相對地，Anthropic 明確指出：**在傳統（非量子）攻擊上，對任何主流格密碼都沒有任何突破；在量子攻擊上，對「非結構化格」也沒有突破。** 甚至其餘論文的歸約結果，反而**強化了非結構化格密碼的理論安全基礎**。

### 2. 為什麼對現行 ML-KEM／ML-DSA 零實際威脅？兩個硬傷：「Galactic」與「n=256」

電腦科學裡有個很傳神的術語叫 **Galactic algorithm（銀河級演算法）**——意思是理論上當輸入規模 `n → ∞` 時，它的漸近複雜度比較漂亮，但在任何真實宇宙能造出來的硬體與實際參數下，它都慢到完全沒辦法跑。

Anthropic 的這篇第一論文，自己就在標題上誠實寫了 **Galactic**。具體慢到什麼程度？

* **真實參數下比既有攻擊還慢得多**：根據 CIRG 聲明，審查團隊甚至用 AI 模型幫忙最佳化這個新演算法並估算成本，結果發現在 NIST 最小參數集（`ML-KEM-512` 與 `ML-DSA-44`）下，就算給攻擊者最有利的假設，**這個新攻擊的成本仍遠高於 `2^1000` 次量子運算**——而且還需要規模龐大的容錯量子電腦（遠超今天任何硬體）。
* **更關鍵的數學現實——`n` 固定在 256**：這個新演算法的漸近加速，是在結構化環的次數 **`n` 不斷放大**時才會出現。但 NIST 的 ML-KEM 與 ML-DSA 設計上，**`n` 永遠固定在 256**，提高安全等級靠的是增加模組秩（rank **`k`**），而不是放大 `n`。換句話說，這個漸近加速在現行 NIST 標準的擴展方向上**根本用不上**。

所以，它打到的不是你今天伺服器上跑的 ML-KEM，而是密碼學界對「結構化格在極端參數下是否真如過去所想那麼難」的**長期信心**——敲了一下警鐘，提醒大家別把所有雞蛋押在單一結構化格假設上。

### 3. 真正被低估的大新聞：AI 做出前沿密碼學研究，還能自己寫 Lean 4 形式化證明

如果只看「有沒有破密」，你可能會覺得「喔，原來虛驚一場」。但站在 AI 工程化與研究自動化的角度來看，這件事其實比謠言更值得盯緊。

看 Anthropic 的 GitHub repo 規格：

* 四篇論文合計 **132 條主定理**、**190 條延伸命題與備註**，外加 **63 條量子計算機模型（Quantum word RAM，定義 P / BPP / PSPACE / BQP）的基礎定理**。
* **不依賴任何外部猜想、不跳過任何引用定理**：連論文裡引用的前人結果，全都從頭形式化並補齊證明，最終只依賴 Lean 的三個標準公理（`propext`、`Classical.choice`、`Quot.sound`）。
* 整個專案不只通過 `lake build`（12 核、12 GB RAM、21 GB 磁碟跑約一小時多），還交給獨立驗證工具 **Comparator** 在 Lean 核心與另一個獨立核心 `nanoda` 重播核對。

過去我們最怕 AI 寫數學論文是「一本正經胡說八道、審稿人要花三個月抓隱蔽邏輯漏洞」。這次 Anthropic 示範的範式是：**用 AI 探索前沿密碼分析，同時用 AI 把整個證明翻譯成機器可驗證的 Lean 4 程式碼**——把「人類逐行審查」的瓶頸，往前推進到「只審定義與命題是否對齊論文原意，證明過程交給型別檢查器把關」。

這才是 2026 年底真正值得記進里程碑的新聞。

---

## 四、密碼學專家怎麼看？冷靜共識背後的一點保留

論文與 CIRG 聲明公開後，幾位一線密碼學與實務專家的反應高度一致——**「現在不用慌，但結構化格的長期研究必須更謹慎」**：

* **Bas Westerbaan（Cloudflare 密碼學家，[X 原文](https://x.com/bwesterb/status/2127538833671545311)）**：第一時間從實務部署角度定調「後量子密碼依然安全」。他強調現行 ML-KEM／ML-DSA 固定 `n=256`、新攻擊屬於銀河級複雜度，且需要目前根本不存在的龐大量子硬體；Cloudflare 線上大規模部署的混合式（hybrid）後量子加密完全不受影響。
* **Martin Albrecht（倫敦國王學院密碼學教授）**：在接受媒體訪問時直言，一般使用者「沒有任何需要立刻擔心的事」，但這組結果確實是一個**理論警訊**——提醒學界，我們對這些格問題數學難度的理解，或許還沒有過去以為的那麼透徹。
* **Kenn White（Open Crypto Audit Project 創辦人）**：對週末的末日恐慌給出一句最直接的工程師評價——**「這件事不會讓我睡不著覺（I'm not losing sleep over this one）。」**
* **Steven Murdoch（倫敦大學學院電腦科學教授）**：在恐慌期間就先協助澄清傳言與 RSA 無關，論文公開後也指出，這確實對「把後量子防禦重壓在結構化格」提出合理的長期疑問，但離實際威脅還非常遙遠。

綜合來看，專家圈沒有人認為明天要停用 ML-KEM，也沒有人認為 RSA 突然安全了；真正的共識是：**必須防範未來有人把這類理論攻擊繼續優化，同時加速推動非結構化格、編碼型或雜湊型等多元後量子標準作為備援。**

---

## 五、炒作批評與事實邊界：賣關子、空白網站與未證實動機

雖然技術內容本身紮實，但這場風波結束後，社群對「資訊釋出過程」的批評聲量也不小。

最直接的槽點集中在 **11 月 29 日 Steve Weis 貼出空白的 `cirg.org`**。在 X 上已經有近五百萬人次看到「前沿實驗室破解 RSA-2048」的當下，身為 Anthropic 資安工程師卻丟出一個沒有任何內容、名字聽起來又極具危機感的「密碼學事件審查組織」網址，確實讓許多開發者質疑這是在**刻意賣關子、製造懸念**。

社群上也因此冒出各種陰謀論與動機猜測，包括「Anthropic 是不是故意放風聲炒作、配合 IPO 節奏拉抬聲勢」。

這裡我必須嚴格畫出**已查核事實 vs. 未證實事項**的邊界，不能把社群吐槽當成定論：

| 事項 | 查核狀態 | 說明 |
|---|---|---|
| Anthropic 11/16 先私下向 CIRG 負責任揭露，12/1 07:01 公開四篇論文與 Lean 4 證明 | **已查核** | 見 CIRG 第 1 號聲明與 `anthropics/formal-math` repo。 |
| 謠言最早的私下源頭、以及 Elon Musk 所說「從好幾個人那裡聽說」的消息來源 | **未證實** | 當事人未公開來源，外界無法追查源頭是否來自內部外洩或二手誤傳。 |
| 「因為國安封口令所以不能發表」 | **未證實** | 無任何公開文件或官方消息佐證，且論文已完整公開。 |
| 「Anthropic 故意炒作以配合 IPO」的動機說 | **未證實** | 屬於社群對揭露節奏與空白網站的推測，缺乏實證支持。 |
| NIST／NSA／CISA 正式回應、以及德國 BSI 審查最終結果 | **待觀察（尚未公布）** | 截至台北時間 12 月 1 日下午，尚未見上述機構針對本次論文發布正式技術定論。 |

從危機溝通的角度來看，Anthropic 在技術揭露上走的是正規的負責任揭露（提前兩週交給獨立密碼學家審查），但在**社群預期管理**上確實出了縫隙——當外圍謠言已經失控燒到 RSA-2048 時，任何沒有上下文的預告或空白網域，都會被演算法放大成十倍恐慌。

---

## 六、給台灣工程師與 IT 主管：別被謠言打亂節奏，把四件基本功做起來

回到我們最關心的企業現場。每次這種「加密要被 AI 破了」的新聞一出，台灣企業 IT 或資安部門最常出現兩種極端反應：要嘛老闆早上轉新聞叫團隊「今天把所有 RSA 換掉」，要嘛大家看完澄清文就鬆一口氣、把後量子遷移計畫繼續壓在抽屜底層。

這兩種反應都不對。照著這次 CIRG 的建議與企業架構實務，我建議台灣工程師與 IT 主管立刻聚焦四件事：

### 1. 後量子遷移（PQC Migration）繼續做，不要因為這篇論文踩煞車
CIRG 講得很直白：**拖延後量子遷移，只會延長系統依賴 RSA／ECC 的時間**——而未來要破解 RSA／ECC 所需的量子資源，遠低於這次理論攻擊對格密碼所需的天文數字。今天該推進的 TLS 1.3 後量子支援與合規路線圖，照原定節奏繼續走。

### 2. 上線就用 Hybrid（混合模式），別單押單一演算法
不管是對外 API Gateway、CDN（如 Cloudflare）還是內部高敏感通道，優先採用 **Hybrid 金鑰交換**（例如傳統 `X25519` 搭配 `ML-KEM`，也就是 `X25519MLKEM768` 這類組合）。只要其中一邊沒被破，連線就依然安全；同時也遵守 CIRG 建議，在效能允許的前提下選用較高的安全參數等級。

### 3. 把「密碼敏捷度（Crypto-Agility）」當作架構驗收條件
這次事件最大的啟示，不是某個演算法明天會死，而是**AI 已經能把前沿密碼分析的速度大幅拉快**。你的系統如果把演算法寫死在程式碼、硬體憑證或無法遠端輪替的設定檔裡，未來哪天真的出現實用級突破，你就只能眼睜睜看著系統停擺。把金鑰管理、憑證簽發、TLS 套件與簽章驗證抽離成可熱切換的設定與抽象層，保留隨時替換成非結構化格、雜湊型（如 SLH-DSA）或其他備援演算法的彈性。

### 4. 趁這波話題，把「盤點 RSA 憑證與 SSH 金鑰」這件早該做的基本功補齊
說句老實話，多數台灣中大型企業今天最大的資安破口，根本不是什麼銀河級量子演算法，而是**根本不知道公司裡面散落了多少張過期邊緣的 RSA 憑證、誰的機器上還留著五年前離職員工的 SSH 金鑰、哪幾套老舊 ERP 還在跑 TLS 1.1 或弱加密套件**。

趁著管理層這兩天剛好被新聞嚇到、願意批預算跟排程的時候，直接把 **CBOM（Cryptographic Bill of Materials，密碼學物料清單）** 盤點做起來：把所有外部憑證、內部 CA、SSH 金鑰、API 簽章與長期儲存加密的位置全部列帳納管。

這比去擔心一個需要超過 `2^1000` 次量子運算的理論演算法，務實一萬倍。

---

## 參考來源

* **一手發布與獨立評估**
  * [Anthropic 官方貼文（2026-12-01 07:01 台北時間）](https://x.com/AnthropicAI/status/2127538548119339339)
  * [CIRG 第 1 號初步評估：Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/)
  * [Anthropic GitHub：`anthropics/formal-math/tree/main/lattices`（四篇論文與 Lean 4 形式化證明）](https://github.com/anthropics/formal-math/tree/main/lattices)
* **時間線與學者／專家發言**
  * [Scott Aaronson 部落格（*Shtetl-Optimized*，2026-11-25/26）](https://scottaaronson.blog/?p=10379)
  * [Peter Shor 回應（2026-11-30 08:01 台北時間）](https://x.com/PeterShor1/status/2127191261425639762)
  * [Nadim Kobeissi 澄清（2026-11-30 18:57 台北時間）](https://x.com/kaepora/status/2127356379153211694)
  * [Bas Westerbaan 分析（2026-12-01）](https://x.com/bwesterb/status/2127538833671545311)
* **主流媒體報導**
  * [Reuters：Anthropic plans announcement around security, post-quantum encryption（2026-11-30）](https://www.reuters.com/technology/anthropic-plans-announcement-around-security-post-quantum-encryption-sources-say-2026-11-30/)
  * [CNA 轉載 Reuters：German cybersecurity agency (BSI) examines claim RSA-2048 encryption was cracked](https://www.channelnewsasia.com/business/german-cybersecurity-agency-examines-claim-rsa-2048-encryption-was-cracked-6593351)
  * [WIRED：Anthropic Lattice Post-Quantum Encryption Research](https://www.wired.com/story/anthropic-lattice-post-quantum-encryption-research/)
  * [NPR：Anthropic AI Lattice Advanced Encryption（2026-11-30）](https://www.npr.org/2026/11/30/nx-s1-6058206/anthropic-ai-lattice-advanced-encryption)
