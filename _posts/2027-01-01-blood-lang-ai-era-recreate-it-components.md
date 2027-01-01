---
layout: post
title: "2027 連程式語言都要為 AI 重新發明一次：認識 Blood，為 AI Agent 新時代設計的快速新語言！"
date: 2027-01-01 17:30:00 +0800
permalink: /blood-lang-ai-era-recreate-it-components/
description: "Anomaly（OpenCode 團隊）推出的系統程式語言 Blood 在 20 天內衝破 33,300 顆星，獨立目錄 blood.so 已收錄超過 7,500 個專案。本文實查 anomalyco/blood 的原始碼、AGENTS.md 與 SKILL.md，拆解它對準 AI Agent 寫系統程式 5 大死穴的設計機制、2 個反面限制，以及企業架構師現在該怎麼評估它。"
categories: [AI 前沿技術, AI Agent]
tags: [IT日, Blood, 系統程式語言, AI Agent, 形式驗證, 系統重寫, 工具鏈]
image: /assets/images/blood-lang-ai-era-recreate-it-components-cover.png
image_alt: "Blood 語言官方 GitHub README 截圖：紅色 BLOOD 標誌、A stupidly fast language for building anything. 標語與發表影片畫面"
author: Wisely Chen
---

又到了 IT 日。

上週我才剛寫完年底總結〈[AI 時代，所有軟體都值得被重新 review、重新創造一次](https://ai-coding.wiselychen.com/ai-era-review-recreate-all-software/)〉，裡頭講的**趨勢一就是「使用者不再是人」**——更準確地說，未來的軟體使用者不再只有人，而是 **Agent + 人**，而且 Agent 的比重只會越來越崛起。

結果跨個年，連「用來重新創造軟體的系統程式語言」本身，也冒出了一個狠角色：**一個才公開 20 天的語言，社群已經湧出幾百個重寫專案——從 Firecrawl、FFmpeg、Redis、ClickHouse、Playwright 到 LLM Gateway，全部被拿來用它重寫過一遍。**

這個語言叫 [**Blood**](https://github.com/anomalyco/blood)（官網 [blood-lang.org](https://blood-lang.org)），由開源 AI Coding Agent **OpenCode** 背後的團隊 **Anomaly** 與 Kit Langton 打造。

先看今天（2027-01-01）直接從 GitHub 與社群目錄查核到的數字：
* **2026 年 12 月 12 日**公開，短短 20 天衝破 **33,314 顆星**、**1,702 個 forks**；
* 版本已滾動到 **`v0.0.30`**（幾乎一天一版），採 MIT 授權；
* 整個自舉編譯器與標準庫儲存庫本身，已經有 **360 萬行程式碼（3.6 million lines）**；
* 獨立社群目錄 [blood.so](https://blood.so/) 到 12 月 31 日已經收錄 **7,539 個** Blood 套件、工具與專案；
* 官方 README 不只附了繁體中文版，安裝指南下面還直接給你一句貼進 Coding Agent 的 prompt：

```text
Set up Blood from https://github.com/anomalyco/blood and read its skill.
```

很多人看到這波熱潮，心裡第一個問題都很實際：**「市面上已經有 Rust、Go、Zig 了，Blood 憑什麼紅？大家說它『天生適合 AI Agent』，到底哪裡適合，還是只是蹭 AI 熱度的行銷口號？」**

我直接把 `anomalyco/blood` 儲存庫裡的 `README.md`、`AGENTS.md`、`skills/blood/SKILL.md` 與 `docs/guide/perf.md` 翻了一遍。先把結論講在前頭：

1. **Blood 這麼快不是魔法，而是「不背 20 年歷史債」**：從預設開啟 AVX2、語法層內建 cache 友善佈局，到快取增量檢查與內建效能回歸閘道，它在硬體預設、語法與工具鏈三層都開得很激進——不過第三方實測也顯示，目前優勢集中在大檔案吞吐，小輸入仍可能輸給成熟工具。
2. **Blood 適合 AI Agent 不是口號**：它精準對準了 **AI 寫系統程式最容易卡死的 5 個工程瓶頸**（回饋速度、lifetime 死循環、API 幻覺、爛 Mock／假測試、資安紅線）。
3. **但它目前也有明顯的反面限制**：預訓練先驗幾乎為零、一天一版無向後相容、超過 3,600 個 open issues、所有權檢查器仍有漏網之魚、純 Blood TLS 未審計，**2027 年初絕對不適合放進企業核心生產環境**。
4. **即便你今年不會用它寫生產程式，這套設計也值得看懂**——因為它幾乎就是未來「AI 友善語言與工具鏈」的標準考卷。

---

## 一、快速認識 Blood：它站在什麼位置？

Blood 官方給自己的定位非常直白：**“A stupidly fast language for building anything.”**（一門快到離譜、什麼都能寫的通用語言）。

技術規格上，它試圖站在 Rust 的效能與 Go 的開發流暢度之間：
* **編譯目標**：原生機器碼（macOS 15+ Apple Silicon、Linux x86-64/arm64、實驗性 Windows）與 **WebAssembly**（官方基準顯示，同功能 Wasm 模組經 gzip 壓縮後比 Rust 版小 **25% 到 27%**）。
* **記憶體模型**：編譯期所有權檢查，**無垃圾回收（No GC）**，但**拿掉 Rust 式的顯式 lifetime 標註**，由編譯器自動推斷借用來源。
* **單一工具鏈**：一個 `blood` 指令包辦建置、檢查、lint、測試、基準測試、profiling、套件管理、LSP，並附跨版本自動遷移指令 `blood rewrite --to X.Y.Z`。
* **結構化併發與編譯期生成**：內建 `race` / parallel / timeout 的結構化併發 scope，以及 `@derive(std.Json)`、`@derive(sql.Row)`、`@derive(http.Api)` 等編譯期程式碼生成。
* **漸進整合能力**：支援匯出 C ABI（`cdylib` / `staticlib`）與呼叫 C / Objective-C，社群也已出現像 `bridge` 這類工具，能把單一 Blood 熱點函式庫包成 Python / TypeScript / Go / Rust / Java 的型別安全 SDK。

---

## 二、為何 Blood 那麼快？不背歷史債的三層激進設計

看 Blood 的「快」，要拆成兩件事：**編譯檢查快**，跟**編出來的執行檔快**。翻完 `compiler/README.md`、`docs/guide/perf.md` 與第三方實測，你會發現它並沒有突破物理極限的黑魔法，核心只有一句話：**它沒有 20 年向下相容的歷史債，直接把起跑線拉到現代硬體，在三層同時開得很激進：**

### 1. 硬體層激進：直接把現代指令集當預設地板
* **預設開啟 AVX2**：傳統 C / Rust 為了相容十幾年前的老 CPU，預設通常不開 AVX2（一次處理 32 個 byte 的 CPU 向量指令集）。Blood 在 x86-64 上直接把預設目標劃在 **`x86-64-v3`（需要 AVX2）**，Apple Silicon 預設 **`apple-m1`**——真要相容老機器，才手動切 `BLOOD_CPU=generic`。光這一點，在記憶體拷貝、字串掃描與資料解析上就能先拉出差距。
* **提供 `io_uring` 選項**：標準非同步 I/O（`std.sys.Poll`）在 Linux 走 `epoll`、macOS 走 `kqueue`、Windows 走 `WSAPoll`；Linux 上另外提供 `std.sys.Uring` 直接走 `io_uring`，被封鎖時回傳 `.None`、由程式自己退回 `epoll`。

### 2. 語法與記憶體佈局激進：把效能技巧做成一等公民
* **無 GC＋編譯期解析依賴**：沒有垃圾回收停頓，連 `needs/provide` 的 service 呼叫都由編譯器在編譯期直接解析。
* **對 CPU Cache 友善與檢查透明化**：一行 `@derive(std.SoA)` 就能把資料結構排成 Struct-of-Arrays；內建 `std.simd` 向量操作與 `CachePadded<T>` 防多核 false sharing；透過 `blood profile --static` 與 `--prove`，還能直接在送進 LLVM 前統計剩餘的邊界檢查與 trap 數量。

### 3. 編譯器與調校閉環激進：增量快取＋內建效能閘道
* **增量檢查與自建後端布局**：官方說明 `blood check` 會重用先前分析結果、`blood test` 會跳過結果不可能改變的測試，並將快取獨立存放在 `~/.cache/blood`。從原始碼目錄結構（`compiler/store_v2/`、`query/`、`dev_arm64/`、`dev_x64/`，以及根目錄的 `linker/incr/`）來看，團隊也在同步打造開發期原生後端與增量連結基礎設施。
* **發布期最佳化開關齊全**：`--release` 支援 `--opt 3`、**ThinLTO**（`--lto thin`，連結期跨檔案全局最佳化）與 **PGO / CS-PGO**（先拿真實資料試跑、再照熱點重編；2027-01-01 版 `perf.md` 已列入 `cs-generate`）。
* **把效能回歸閘道內建進語言與 CLI**：
  * `@budget(max_steps, max_heap_allocs, max_buffer_copies)`：在 `const` 中超標會觸發編譯錯誤，在一般 `fn` 中則是執行期 trap（會直接停在超出預算的那次配置或拷貝上）。官方也提醒 `@budget` 會讓 inlining 失效，建議放在私有的測試 wrapper 上，實務上屬於**測試期的效能斷言**。
  * `blood profile --save TAG` 搭配 `--compare TAG`：只要指令數、配置次數或拷貝次數上升，就直接以 **exit code 2** 結束——這讓效能退化檢查能直接接進 CI 當閘道，也讓 AI Agent 能自己跑 profiler 抓出多餘拷貝再自動改快。

**代價與現實邊界也很直白**：老舊無 AVX2 的伺服器、Intel Mac、甚至 Windows（目前仍屬實驗性）都不是它的一等公民。而且第三方實測也提醒我們別只看單一跑分——[bitdoze](https://www.bitdoze.com/md/blood-programming-language.md) 實測 Blood 內建示範工具 `bgrep` 對決 `ripgrep`：在 **472 MB** 的大 log 檔上 `bgrep` 確實快 2 倍（106 ms 對 209 ms），但在 **50 MB** log 上反而是 `ripgrep` 快 1.9 倍，在 **2,212 個檔案**的原始碼樹上 `ripgrep` 快 1.5 倍（`bgrep --version` 啟動就要約 37 ms，對比 `ripgrep` 的 1 ms）。**它的快目前集中在大檔案吞吐；小輸入時啟動成本反而讓它輸給 `ripgrep`。**

---

## 三、到底哪裡適合 AI Agent？拆解對準 5 大死穴的設計

這正呼應了〈[AI 時代，所有軟體都值得被重新 review、重新創造一次](https://ai-coding.wiselychen.com/ai-era-review-recreate-all-software/)〉裡談的**趨勢一：使用者不再是人，而是 Agent + 人，且 Agent 會越來越崛起**。

當寫程式的對象從「人」變成「Agent + 人」，瓶頸就完全不一樣了。人類怕記不住語法、怕重複打字；**AI Coding Agent 怕的是慢回饋、借用檢查死循環、猜錯第三方套件、寫出假測試，以及不小心踩到資安紅線。**

翻開 `anomalyco/blood` 的 `AGENTS.md` 與 `skills/blood/SKILL.md`，你會發現 Blood 幾乎把這五個死穴逐一拆掉了：

### 1. 回饋迴圈從「分鐘級」壓到「0.2 秒」：專治 Agent 盲改

`anomalyco/blood` 的 `AGENTS.md` 第一行就把設計目標寫死了：

> **Goal: seconds from edit to complete verdict (types, ownership, reaching tests), through Blood only.**

AI 寫系統程式本質上是「生成 → 編譯 → 跑測試 → 看錯誤修正」的迴圈。在 Rust 大型專案改一行，等編譯加跑測試動輒幾十秒甚至幾分鐘；Agent 跑 10 輪就超時或耗光耐心。

Blood 把**極速增量驗證**做成底層核心：
* `blood check` 重用先前分析結果：官方在 Blood 自己 **360 萬行程式碼**裡實測，改動編譯器函式的一行程式，跑完檢查只要 **約 0.2 秒**。
* `blood test` 只跑「改動程式碼**可到達（reaching）**的測試」，跳過結果不可能改變的案例。
* 連輸出格式都為 Agent 調校：`AGENTS.md` 明寫 **piped output is compact**（管線輸出預設精簡），省 token、不灌爆 context window。

### 2. 拿掉顯式 lifetime（`'a`）：消滅 LLM 寫 Rust 最大的死循環

用過 Coding Agent 寫 Rust 的人都看過這個慘況：模型改了一個 struct 欄位，觸發跨五個檔案的 `'a` lifetime 借用錯誤；為了讓編譯過關，Agent 開始亂加 `.clone()`、亂包 `Arc<Mutex<...>>`，改了十輪把架構改爛。

Blood 保留編譯期所有權檢查與零 GC，但**直接拿掉顯式 lifetime 參數**，把系統程式裡最容易讓 LLM 陷入死循環的那層語法摩擦砍掉。

### 3. 「One Canonical Thing」＋ `blood map / show`：專治 LLM 猜套件與幻覺

任何新語言都有一個致命傷：**LLM 的預訓練資料裡沒看過它，很容易亂猜 API。** Blood 用三套組合拳正面硬解：

* **一個概念只有一種標準寫法**：`AGENTS.md` 明確列為不變量——**`One canonical thing: one type, API, knob, and flag per concept`**。不像 Rust 要在 Tokio / async-std、reqwest / hyper、不同 JSON/HTTP crate 之間選邊站，Blood 直接在同一個儲存庫內建全套第一方套件：`http`、`grpc`、`sql`、`bsqlite`、`pg`、`redis`、`cache`、`ratelimit`、`schedule`、`otel`、`mcp`、`s3`、`parquet`、`arrow`、`gguf`、`ui`、`tui`。Agent 不必去猜第三方套件版本與相容性。
* **給 Agent 查符號的專屬 CLI**：`blood map compiler/own --docs` 一行吐出整個目錄的符號與文件索引；`blood show --docs std.Vec.get` 精準查單一函式定義，不用把幾十個原始檔全讀進 context。
* **極高密度的自動生成 `SKILL.md`**：官方維護 `skills/blood/SKILL.md`，用極省 token 的格式把整個 `std` 與 `pkg/` 簽名壓成速查表，開工前直接餵給 Agent。

### 4. 把「確定性測試」內建進標準庫：專治 Agent 寫出爛 Mock 與假測試

AI 寫測試最常踩兩個坑：**不會寫可靠的 Mock**（測試動不動打到真實磁碟或網路變 flaky），以及**只測自己剛寫完的 happy path**（漏掉邊界條件）。

Blood 直接從語言與標準庫層級堵這兩個洞：

* **`needs` + `provide` 編譯期依賴注入**：函式只要碰到外部世界（檔案系統、時鐘、亂數、資料庫、網路），都必須在簽名裡用 `needs` 明寫；測試時用 `provide` 由編譯器在編譯期解析並抽換成確定性假實作：

```rust
fn page_size() -> u64 needs { std.sys.Fs } {
    let text = std.sys.Fs.read_text("page_size.txt") ?? ""
    std.num.parse_u64(text.trim()) ?? 25
}

test "read the page size from a file" {
    provide { std.sys.MemFs } {
        std.sys.write_text("page_size.txt", "50\n")?
        assert page_size() == 50
    }
}
```

而且標準庫內建的不只是 `MemFs`、`Clock.Fixed`、`http.Call.Loopback` 與 `sql.sqlite.Memory`，甚至連 **`std.tasks.Tasks.Deterministic`**（確定性併發排程）與 **`std.sim.SimHost`**（內建 `SimDisk`、`partition`、`heal`、`disk_crash`、`seed`、`replay` 的確定性模擬測試框架）都直接塞進 `std`。
* **內建 Property-based Testing ＋ Model Checking**：`blood test` 原生支援性質測試，自動生成輸入抓邊界 bug 並自動縮減（shrink）成最小反例（例如從 535 縮成 1）加上 `--replay` 指令；透過 `pkg/verify/` 還能對有限狀態機的所有可達狀態做模型檢測。**不用寄望 Agent 自己想出所有邊界案例，工具鏈直接幫它窮舉。**

### 5. 把「信任邊界」寫進型別，防 Agent 亂踩資安紅線

讓 AI Agent 寫底層系統程式，資安團隊最怕密鑰外洩或誤用未驗證加密庫。Blood 把防護欄直接做進型別與套件規則：
* **`std.Redacted<T>`**：敏感資料預設不外洩，必須顯式 `.expose()` 才能讀取。
* **顯式能力授權**：安裝敏感套件需要明確 `Grant`，啟用原生 FFI 必須在 `package.blood` 寫死 `allow_ffi: true`。
* **強制表態的 TLS / 加密分流**：`http`、`grpc`、`pg`、`redis`、`jwt` 要求 `needs { crypto.Crypto, tls.Tls }`。正式走封裝 AWS-LC 的 `crypto.awslc` / `tls.awslc`；實驗用的純 Blood 版，名字直接就叫 **`crypto.Unaudited` / `tls.Unaudited`**——把「未審計」寫死在程式碼裡。

### 但它現在哪裡反而不利於 AI Agent？

把優點講透，也要把短板講白。至少在 2027 年初，Blood 對 AI Agent 仍有兩個很硬的限制：

1. **預訓練先驗幾乎是零**：Python、TypeScript、Go、Rust 在模型預訓練語料裡有數百億 token；Blood 才公開 20 天，Agent 寫 Blood 100% 依賴 `SKILL.md`＋`blood map/show`＋編譯器報錯。沒載入 Skill 或用較弱的模型，很容易直接幻覺出 Rust 語法。
2. **版本日更、零向後相容**：不到三週已經滾到 `v0.0.30`，官方明文規定 1.0 前不留任何 `@deprecated` 或相容層。上週寫好的專案跟外部教學，這週就可能過期。

---

## 四、企業架構師現在該怎麼評估 Blood？

把熱度降溫，實務判決非常清楚：

### 2027 年初「不要」拿它進企業核心生產系統
* **早期 pre-alpha（`v0.0.30`）**：1.0 前不保向後相容，9 天就能發 10 個版本；
* **安全與穩定度尚未達標**：Blood 自己的安全政策坦承**所有權檢查器目前仍會放過部分不安全程式**，純 Blood 加密與 TLS 明確標註 `Unaudited`（就算改掛 AWS-LC，薄封裝層也未獨立審計）；
* **治理與人力風險**：目前有 **3,645 個 open issues**、專案不收外部 PR（高度集中在 Anomaly 少數核心成員，bus-factor 風險高），市場上也沒有具多年經驗的工程師可接手。

### 但現在就該從它身上偷學的三件事
1. **重新審視你們的「Agent 驗證迴圈延遲」**：Blood 把 360 萬行的增量檢查壓到 0.2 秒、只跑可達測試、精簡 pipe 輸出。你就算繼續寫 TypeScript、Go、Java 或 Rust，也可以問自己：現在讓 AI 改一行程式到拿到完整測試判決，要等幾分鐘？能不能拆出只跑受影響測試的快速閘道？
2. **把「確定性測試與顯式副作用」當成 AI 時代的架構底線**：程式碼越容易由 AI 大量產出，能離線、無網路、決定性重播的測試層（類似 `needs/provide`、`MemFs`、`Loopback`、`SimHost`）就越值錢。
3. **為內部工具與框架補上 `SKILL.md` 與漸進替換思維**：以後寫內部 CLI、共用函式庫或平台 SDK，不只要給人看文件，還要準備一份高密度的 `SKILL.md` 給 Agent 讀；未來若想靠系統語言抽換熱點模組，優先透過 C ABI 或代理分流（Strangler Fig）先換最熱的那一層，而不是整套系統大爆炸重寫。

---

## 結尾

IT 日，還是那句話：**每一個 IT component 都值得被重新創造一次——連程式語言自己也不例外。**

過去 40 年，程式語言在權衡「人類好寫」跟「機器跑得快」。Blood 讓我們第一次這麼清楚地看見第三個維度：**「當寫程式的有一半是 AI Agent，語言、編譯器與標準庫該怎麼重新設計，才能讓生成與驗證迴圈又快又安全？」**

這週末不妨花 30 分鐘照官方指南跑一次 `blood new hello`，親手試試 `needs/provide` 跟自動 shrink 的性質測試。不用急著把它帶進公司生產環境，但你一定要親眼看看這個新範式長什麼樣子。

---

### 參考與查核來源

* `anomalyco/blood` GitHub 儲存庫（2026-12-12 公開，2027-01-01 查核，`v0.0.30`，33,314 stars、3,645 open issues，MIT 授權）：[github.com/anomalyco/blood](https://github.com/anomalyco/blood)
  * 查核檔案：`README.md`、`AGENTS.md`、`skills/blood/SKILL.md`、`docs/guide/perf.md`、`compiler/README.md`
* 第三方實測參考：[Blood Programming Language（bitdoze：`bgrep` vs `ripgrep` 實測）](https://www.bitdoze.com/md/blood-programming-language.md)
* 獨立社群目錄：[blood.so](https://blood.so/)（2026-12-31 收錄 7,539 個套件與專案）
* 延伸閱讀：〈[AI 時代，所有軟體都值得被重新 review、重新創造一次](https://ai-coding.wiselychen.com/ai-era-review-recreate-all-software/)〉（2026-12-24 IT 日）
