---
layout: post
title: "八巨頭聯合喊 PQC：真正的敵人是「先錄後解」，GCP、AWS、SSH 這樣升級"
date: 2026-12-03 18:00:00 +0800
permalink: /pqc-harvest-now-decrypt-later-checklist/
description: "12/2 Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 聯合聲明，支持美國政府加速遷移到 NIST 後量子密碼。觸發點不是量子電腦，是 AI 的數學突破。本文說明為什麼「先錄後解」讓這件事變成今天的問題，並整理 GCP、AWS、OpenSSH、OpenSSL 的升級做法、RSA 該怎麼處理，以及本月、本季、半年的檢查清單。"
categories: [AI 資安]
tags: [PQC, 後量子密碼, Harvest Now Decrypt Later, ML-KEM, ML-DSA, X25519MLKEM768, GCP, AWS, OpenSSH, OpenSSL, CISA, RSA, 企業架構]
image: /assets/images/pqc-harvest-now-decrypt-later-checklist-cover.png
image_alt: "美國網路安全暨基礎設施安全局（CISA）、國家安全局（NSA）與國家網路總監辦公室（ONCD）2026 年 12 月 2 日發布之《Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities》官方新聞稿截圖"
author: Wisely Chen
---

前天才寫完 [AI 破解 RSA 的一週謠言](/ai-rsa-rumor-anthropic-lattice-pqc/)，結論是 RSA 沒被破、Anthropic 的格密碼論文對現行系統沒有實際威脅。隔天（12 月 2 日），Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 八家公司卻發出[聯合聲明](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)，表態支持美國政府指引，改用 NIST 後量子密碼（PQC）標準，並且「盡快加速遷移」。

看起來像是前後矛盾，其實兩件事指向同一個結論：

> **沒有立即威脅，但時程已經沒辦法預測。在「先錄後解」的攻擊模型下，時程不可預測就等於現在就要動。**

這篇整理三件事：美國政府文件到底寫了什麼、為什麼「先錄後解」是核心，以及 GCP、AWS、OpenSSH、OpenSSL 實際要怎麼升級。

---

## 一、八家公司在挺什麼？這次的觸發點是 AI

八家公司的聯合聲明很短，沒有交代原因，只表態支持「美國政府的指引」。那份指引是同一天由美國國家網路總監辦公室（ONCD）、NSA、CISA 聯合發布的 [*Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities*](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)，重點只有四條：

- 前沿 AI 模型（文件稱為 "Super Intelligence"）已經展現出解決過去未解數學難題的能力。
- 美國 AI 公司已經揭露了影響部分現行加密安全性的發現。
- 政府與這些公司評估後認為，目前**不構成立即且廣泛的威脅**。
- 文件提到 2026 年 6 月簽署的行政命令 [EO 14412](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks)（*Securing the Nation Against Advanced Cryptographic Attacks*，原已要求聯邦高價值與高影響系統於 2030 年底完成 PQC 金鑰交換、2031 年底完成數位簽章遷移），並表示因為 AI 進展，政府已進一步加速這項工作。

這份聲明沒有點名受影響的演算法，也沒有給企業新的期限或實作步驟。時間點上，它緊接在 12 月 1 日 Anthropic 公布格密碼論文之後，內容描述也吻合；不過原文並未點名 Anthropic 或格密碼，因此兩者的對應關係仍屬合理推論。

值得注意的是，**整件事的觸發點不是量子電腦**。過去談 PQC，大家習慣拿「量子電腦還要十年、十五年」來估時程；這次推動的變數是 AI 在數學研究上的速度，而那條曲線目前沒人能準確預測。

---

## 二、為什麼現在就要動：先錄後解

「先錄後解」（Harvest Now, Decrypt Later）是整個 PQC 遷移最核心的理由，整個攻擊流程分三步：

| 步驟 | 發生什麼事 |
|---|---|
| 現在：錄 | 在網路路徑上（ISP、海纜、公共 Wi-Fi、被入侵的路由器）被動錄下 TLS、SSH 流量。不需要破解，也不會留下痕跡 |
| 未來：解 | 金鑰交換演算法（RSA、ECDHE）一旦被破，就能從錄下的握手推出 session key，解開全部內容 |
| 結果 | 密碼、session token、個資、合約、營業秘密全部外洩，而且是**回溯性的** |

關鍵就在「回溯性」三個字。等到哪天新聞爆出某演算法被破才開始升級，過去幾年已經被錄走的流量完全救不回來。密碼學界常用 Mosca 不等式來評估急迫度：

> **資料需要保密的年限 ＋ 完成遷移需要的時間 ＞ 演算法被破的時間 → 已經來不及**

假設一份客戶個資要保密十年，企業完成全線遷移要三年，只要演算法在十三年內被破，今天傳出去的資料就已經在風險裡。這次 CISA 聯合聲明的真正訊號，是「被破的時間」這一項已經不能單靠量子硬體的進度來估。

照這個模型排下來的優先順序非常清楚：

1. **最優先**：走網際網路的金鑰交換。使用者連到你的網站、你 SSH 進伺服器、你的 App 呼叫外部 API，這些都是外部最容易被動錄流量的地方。
2. **其次**：用非對稱演算法加密的靜態資料，例如用 RSA 包裝金鑰的備份、PGP 加密的檔案。只要檔案外流，等同流量被錄下。
3. **較低**：內網流量。攻擊者得先進入內網才錄得到，可以排在正常升級節奏裡。
4. **不適用先錄後解**：數位簽章。偽造簽章必須在演算法被破之後即時進行，錄下舊簽章沒有回溯價值，因此簽章可以等生態成熟再換，但現在就該先盤點。

---

## 三、一個諷刺：要遷移的 ML-KEM，正是被敲了一下的結構化格

NIST 的主力後量子標準 **ML-KEM**（金鑰交換）與 **ML-DSA**（數位簽章），數學基礎都是結構化格（Structured Lattice）。偏偏 12 月 1 日 Anthropic 那四篇論文，敲的正是結構化格的長期信心。雖然 CIRG 的初步評估確認對 NIST 現行參數沒有實際威脅，但這提醒了一件事：**不要把雞蛋押在單一數學假設上**。

實務上的答案是**混合式（hybrid）金鑰交換**，例如 `X25519MLKEM768`：把傳統的 X25519 與 ML-KEM-768 綁在一起，必須兩邊都被破才會失效。外界無法預測 AI 下一個數學發現會打到哪一類問題，混合式就是不確定環境下最好的保險。好消息是，接下來要講的 GCP、AWS、OpenSSH、OpenSSL，預設走的都是混合式。

---

## 四、OpenSSH 和 OpenSSL：兩個都要看，而且彼此獨立

很多人以為把伺服器上的 OpenSSL 升級完，SSH 就一起保護到了，其實兩者管的是完全不同的連線與實作：

| | OpenSSH | OpenSSL（或其他 TLS 函式庫） |
|---|---|---|
| 管哪些連線 | SSH、scp、rsync over SSH、git over SSH | HTTPS、nginx、curl、Python、Node、資料庫 TLS |
| PQ 演算法 | `mlkem768x25519-sha256`（[10.0 起預設](https://www.openssh.org/pq.html)）<br>`sntrup761x25519-sha512`（9.0 起支援） | `X25519MLKEM768`（[3.5 起預設](https://openssl-library.org/news/openssl-3.5-notes/)） |
| 依賴關係 | PQ 由 OpenSSH 自行實作，跟 OpenSSL 版本無關 | 跟 OpenSSH 無關 |

動手升級前，還有兩件事要先放在心上：

- **兩端都要支援才會啟用。** 只要一端版本太舊，握手就會靜默退回傳統演算法，不會報錯也不會斷線，所以改完一定要實測。
- **不是每個程式都用 OpenSSL。** Go 寫的工具（cloudflared、Tailscale 等）看 Go 的版本，[Go 1.24 起 `crypto/tls` 預設啟用 `X25519MLKEM768`](https://pkg.go.dev/crypto/tls)；Chrome 和 Cloudflare 用 BoringSSL；Java、.NET 各有自己的 TLS 實作。

---

## 五、各平台怎麼升級

最省事的做法是**盡量在前端放 Cloud Load Balancer**，把對外 TLS 交給雲端廠商處理；不經過 LB 的主機、SSH 與自架反向代理，再逐一升級 OpenSSH 與 OpenSSL。以下逐項列出各平台的具體做法與驗證方式。

### GCP：SSL policy 明確設成 `ENABLED`

Google Cloud 的 Application Load Balancer 與 Proxy Network Load Balancer 支援 `X25519MLKEM768`，由 SSL policy 裡的 post-quantum key exchange 模式控制（[Post-quantum TLS](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls)、[Use SSL policies](https://docs.cloud.google.com/load-balancing/docs/use-ssl-policies)）：

1. **先盤點現況**：用這三行查出目前所有 HTTPS proxy、SSL policy 與轉送規則：

```bash
gcloud compute target-https-proxies list --format="table(name,sslPolicy,urlMap)"
gcloud compute ssl-policies list
gcloud compute forwarding-rules list --format="table(name,loadBalancingScheme,IPProtocol,portRange,target)"
```

2. **明確套用 `ENABLED`**：`sslPolicy` 欄位空白的 proxy 走的是平台預設行為。雖然官方 Load Balancing 文件寫明自 2026 年 10 月起預設啟用（`ENABLED` 與 `DEFAULT` 均啟用），但部分 `gcloud` SDK 參考頁仍殘留舊版描述（寫成 `DEFAULT` 在全面 rollout 前為關閉）。與其猜預設值，不如照官方 [Use SSL policies](https://docs.cloud.google.com/load-balancing/docs/use-ssl-policies) 建立一個明確設成 **`ENABLED`** 的 SSL policy 套上去，千萬別選會把 PQ 暫緩到 2027 年 10 月的 `DEFERRED`。
3. **留意保護邊界**：PQ 只在 TLS 1.3 生效，且官方明寫**只支援前端**（用戶端到 LB 這一段）。Passthrough Network LB（L4）不終止 TLS，實際協商取決於後端 VM 自己的 OpenSSL 與服務設定。
4. **靜態資料與簽章**：Cloud KMS 已提供 ML-DSA、SLH-DSA 簽章金鑰，以及 ML-KEM、X-Wing（X25519 加 ML-KEM-768 混合式）加密金鑰（[Google Cloud 部落格](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms)）。

### AWS：換 PQ security policy，並清查 IaC 範本

AWS 在 2025 年 11 月讓 ALB 與 NLB 支援 ML-KEM 混合式金鑰交換（[AWS 公告](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls)），具體分三步：

1. **切換 listener 的 security policy**：換成名稱含 `PQ` 的版本，一般建議用 `ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09`，有 FIPS 合規需求改選 `ELBSecurityPolicy-TLS13-1-2-FIPS-PQ-2025-09`：

```bash
aws elbv2 modify-listener --listener-arn <ARN> --ssl-policy ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09
```

2. **清查 IaC 範本（最容易踩的坑）**：在 AWS Console 建立 listener 時預設已帶 PQ policy，但 CLI、CloudFormation 與 CDK 沒有明確指定時，預設仍是舊版的 `ELBSecurityPolicy-2016-08`（[NLB security policies 文件](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html)）。用 Terraform（`aws_lb_listener` 的 `ssl_policy`）、CloudFormation（`SslPolicy`）或 CDK 管基礎設施的團隊，務必全域清查並明寫 PQ policy。
3. **CloudFront 免額外設定**：CloudFront 從用戶端到邊緣節點這一段，預設已經啟用 PQ（[AWS PQ readiness](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)）。

### OpenSSH：升級版本、設定 `KexAlgorithms` 並實測

根據 [OpenSSH 官方 PQC 說明](https://www.openssh.org/pq.html)與 [Google Cloud Post-quantum SSH 指南](https://docs.cloud.google.com/compute/docs/connect/ssh-best-practices/post-quantum-ssh)，做法很單純：

1. **升級伺服器與用戶端版本**：以 **OpenSSH 10.0 以上**為目標（預設 `mlkem768x25519-sha256`），最低也要 9.0（支援 `sntrup761x25519-sha512`）。以 Ubuntu LTS 來看，[Ubuntu 22.04 內建 8.9](https://packages.ubuntu.com/jammy/openssh-server) 不支援 PQ，必須升版；[Ubuntu 24.04 內建 9.6](https://packages.ubuntu.com/noble/openssh-server) 可先跑 `sntrup761`；[Ubuntu 26.04 內建 10.2](https://packages.ubuntu.com/source/resolute/openssh)，開箱就能啟用 ML-KEM 混合式交換。
2. **將 PQ 排在優先順位**：在 `sshd_config`（或 `/etc/ssh/sshd_config.d/`）明確指定順序，同時保留傳統演算法相容舊用戶端：

```
KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512@openssh.com,curve25519-sha256
```

3. **主機金鑰維持 `ed25519`**：OpenSSH 目前還沒有正式的 PQ 簽章演算法可替換。
4. **從外部實測確認沒有靜默降級**：

```bash
ssh -v <host> exit 2>&1 | grep "kex: algorithm"
```

### OpenSSL 與 nginx：升到 3.5 LTS 並驗證協商群組

[OpenSSL 3.5](https://openssl-library.org/news/openssl-3.5-notes/) 是長期支援版（LTS 維護至 2030 年 4 月），預設在 TLS 1.3 送出 `X25519MLKEM768` 與 `X25519`（[OpenSSL PQC Readiness](https://openssl-corporation.org/post-quantum.html)），升級照三步走：

1. **跟著作業系統升級**：直接升到內建 3.5 的系統版本（例如 [Ubuntu 26.04 LTS 已內建 OpenSSL 3.5](https://packages.ubuntu.com/source/resolute/openssl)），不要手動編譯去覆蓋系統的 OpenSSL，避免後續安全修補失控。
2. **確認 nginx 連結版本並設定曲線順序**：

```bash
nginx -V 2>&1 | grep -i openssl
```

```nginx
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1;
```

3. **從外部逐一實測對外網域**（本機 OpenSSL 需 3.5 以上），確認回傳的協商群組確實是 `X25519MLKEM768`：

```bash
openssl s_client -connect <domain>:443 -tls1_3 -groups X25519MLKEM768 </dev/null 2>&1 | grep -i group
```

---

## 六、前面放了 GLB，內部就能慢慢來嗎？

大致可以。使用者經網際網路連到 LB 這一段，是先錄後解風險最高的地方，LB 開了 PQ 就先收掉大半風險。GLB 到後端、VM 之間、VM 到私有 IP 的 Cloud SQL，都在雲端業者的內部骨幹裡，可以排進正常的系統升級時程。

不過下面這幾條路線**不經過 LB、會直接走網際網路**，不能跟著內網慢慢等：

- **SSH 管理連線**：工程師電腦直連 VM 或跳板機的流量。
- **App 呼叫外部服務**：金流、第三方 API、LLM API。這時你的伺服器扮演用戶端，保護力取決於執行環境自己的 TLS 函式庫版本。
- **沒掛在 LB 後面的入口**：Cloud Run 預設網址、直接綁外部 IP 的 VM、Storage signed URL，以及另外開出的獨立 API 網域。
- **跨雲、跨地點的連線**：VPN、地端機房專線或合作夥伴 API。

另外別忘了，LB 只解決**金鑰交換**這一段。網站憑證、JWT、API token 的數位簽章目前仍是 RSA 或 ECC，必須獨立列冊盤點。

---

## 七、RSA 還能用嗎？

現在還能用，但要當作進入倒數計時，不再新增任何依賴。實務上不能一刀切，關鍵是按用途拆開處理：

| RSA 的用途 | 現況 | 建議 |
|---|---|---|
| TLS 1.2 的 RSA 金鑰交換（非 ECDHE） | 應該早就關掉 | 沒有前向保密，最怕被錄。立即移除 `TLS_RSA_*` cipher |
| 用 RSA 加密資料（備份、PGP、包裝金鑰） | 優先處理 | 靜態資料同樣有先錄後解風險，新資料改用 ML-KEM 或 X-Wing |
| 網站憑證簽章 | 可以繼續用 | PQ 憑證生態還沒準備好，等 CA 與瀏覽器到位 |
| JWT（RS256）、API 簽章 | 暫時可以 | 先盤點，新系統改用 ML-DSA，架構上預留可切換介面 |
| SSH 金鑰（ssh-rsa） | 可以，建議換 | 改用 ed25519 |

特別提醒一點：把 RSA 金鑰從 2048 位元加長到 4096 位元**沒有用**。根本性的數學或演算法突破會讓整類問題一起失效，加長位元數只能多擋一點傳統算力進步。與其花力氣換金鑰長度，不如直接規劃遷移到 PQ 或混合式方案。

---

## 八、客戶端要更新嗎？

**一般終端使用者（瀏覽器）幾乎不用做什麼。** 根據 [Cloudflare PQC 支援整理](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)，Chrome 131+、Edge 131+ 與 Firefox 132+（桌面版）都已預設啟用 `X25519MLKEM768`；[Apple 官方文件（HT122756）](https://support.apple.com/en-us/122756)也確認自 iOS 26、iPadOS 26、macOS Tahoe 26 與 visionOS 26 起，Safari 與系統 TLS 都會送出 `X25519MLKEM768`，平常保持更新就自動吃到。舊瀏覽器會靜默退回傳統演算法，不會斷線。

真正需要工程團隊主動盤點並處理的，是**你自己控制的用戶端**（每一類的做法如下）：

- **自家 App**：iOS 的 URLSession 自 [iOS 26](https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web) 起預設支援；Android 則取決於實際打包的 TLS 函式庫（Conscrypt／BoringSSL）與系統版本。做法是在測試環境抓封包確認 `ClientHello` 是否送出 `X25519MLKEM768`，或直接查 LB／伺服器日誌的實際協商群組。
- **後端呼叫外部服務**：這時你的伺服器就是用戶端。做法是把容器底層映像或主機執行環境升到 OpenSSL 3.5 以上或 Go 1.24 以上（Java、.NET 依各自執行期版本核對），升級後對支援 PQ 的測試端點實測握手結果。
- **腳本與 CLI**：`curl`、Python `requests`、`gcloud` 都吃底層連結的 TLS 函式庫。做法是先用 `curl --version` 與 `python3 -c "import ssl; print(ssl.OPENSSL_VERSION)"` 盤點底層 OpenSSL 是否達 3.5 以上，再排進映像或套件升級。
- **SSH 用戶端**：先用 `ssh -V` 確認工程師本機版本。Windows 內建 OpenSSH 版本常偏舊，應換裝新版 OpenSSH；使用 PuTTY 的人員需升到 0.78 以上（支援 `sntrup761`）或 0.83 以上（支援 `mlkem768`），並用 `ssh -v` 抽測連線。
- **企業套裝軟體**：BI 工具、資料庫 GUI 常自帶獨立 TLS 函式庫，光升級作業系統的 OpenSSL 對它們沒用。做法是先向原廠確認 PQC 支援版本；原廠到位前，可在前面架一層支援 PQ 的反向代理（如 nginx 或 Cloud LB）承接外網段流量。
- **門市設備、POS、IoT**：最難處理，韌體很少更新，可能好幾年都只能跑傳統演算法。做法是先獨立建冊標記為高風險資產、在網路層做好網段隔離，並提早編列硬體汰換預算。

---

## 九、常見誤解：開了二階段認證就沒事？

不是。二階段認證（2FA）防的是「帳號登入」，PQC 防的是「傳輸內容被解密」與「簽章被偽造」，兩者處理的威脅面完全不同：

- 先錄後解的攻擊者根本不需要登入。錄下加密流量、日後解開，就能直接讀出裡面的所有明文資料。
- 解開的流量裡，甚至可能包含讓 2FA 失效的憑證材料：例如啟用 2FA 時 QR code 背後的 TOTP 種子、長效 refresh token 與 API key。
- 如果簽章演算法遭破解，攻擊者可以偽造網站憑證進行即時中間人攻擊，簡訊驗證碼與 TOTP 都擋不住。
- Passkey 與 FIDO 金鑰底層也使用橢圓曲線簽章，長期來看同樣需要升級到 PQ 版本。

2FA 依然有價值，至少能讓只拿到舊密碼的攻擊者無法直接登入。但它是另一層防線，沒辦法拿來替代 PQC。

---

## 十、檢查清單：本月、本季、半年

### 本月

- GCP 的 SSL policy 明確設成 `ENABLED`，套用到所有 HTTPS proxy
- AWS 的 ALB／NLB 換成 PQ policy，回頭清查 Terraform／CDK／CloudFormation 範本的預設值
- 所有 sshd 升到 9.0 以上，以 10.0（或 Ubuntu 26.04 LTS）為目標
- 盤點不經 LB 的對外入口，移除 TLS 裡殘留的 `TLS_RSA_*` 金鑰交換
- 用 `openssl s_client` 實測每個對外網域，確認實際協商出 `X25519MLKEM768`

### 本季

- 外連服務的執行環境升級（OpenSSL 3.5 以上、Go 1.24 以上）
- 自架 nginx 升級 OpenSSL 並設定 `ssl_ecdh_curve`
- 用 RSA 加密的靜態資料改用 ML-KEM 或 X-Wing
- 盤點自家 App、SSH 用戶端與企業套裝軟體的 TLS 版本

### 半年內

- 簽章盤點：JWT、KMS 非對稱金鑰、service account key（順便清掉沒在用的舊金鑰）
- 新建的簽章金鑰改用 ML-DSA
- 將加密演算法改成可透過設定檔切換（crypto agility）
- 完成門市設備、POS 與 IoT 的風險評估及汰換預算

上述每一步都保留傳統演算法作為備援。混合式設定不會打斷任何舊用戶端，這也是整套升級能在本月就安全上線的原因。

---

## 參考來源

- **聲明與政府文件**
  - [Anthropic：Joint statement on transition to post-quantum cryptography（2026-12-02）](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
  - [CISA／NSA／ONCD：Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities（2026-12-02）](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
  - [Federal Register：Executive Order 14412 — Securing the Nation Against Advanced Cryptographic Attacks（2026-06-22）](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks)
- **Google Cloud**
  - [Post-quantum TLS](https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls)
  - [SSL policies overview](https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts)
  - [Use SSL policies](https://docs.cloud.google.com/load-balancing/docs/use-ssl-policies)
  - [Best practices for using post-quantum SSH](https://docs.cloud.google.com/compute/docs/connect/ssh-best-practices/post-quantum-ssh)
  - [Quantum-safe digital signatures in Cloud KMS](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms)
  - [PQC in plaintext：Google Cloud 後量子路線圖](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap)
- **AWS**
  - [ALB／NLB 支援後量子金鑰交換（2025-11）](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls)
  - [NLB security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html)
  - [AWS PQ readiness](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
- **OpenSSH、OpenSSL、Go 與作業系統／瀏覽器**
  - [OpenSSH：Post-Quantum Cryptography](https://www.openssh.org/pq.html)／[OpenSSH Release Notes](https://www.openssh.org/releasenotes.html)
  - [Ubuntu Packages：`openssh-server`（22.04 Jammy 8.9）](https://packages.ubuntu.com/jammy/openssh-server)／[24.04 Noble 9.6](https://packages.ubuntu.com/noble/openssh-server)／[26.04 Resolute 10.2](https://packages.ubuntu.com/source/resolute/openssh)／[26.04 `openssl` 3.5](https://packages.ubuntu.com/source/resolute/openssl)
  - [OpenSSL 3.5 Series Release Notes](https://openssl-library.org/news/openssl-3.5-notes/)／[OpenSSL Post-Quantum Readiness](https://openssl-corporation.org/post-quantum.html)
  - [Go 1.24 Release Notes](https://go.dev/doc/go1.24)／[`crypto/tls` 官方文件](https://pkg.go.dev/crypto/tls)
  - [Cloudflare Docs：PQC support（Chrome／Edge／Firefox）](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)
  - [Apple Support：Prepare your network for quantum-secure encryption in TLS（HT122756）](https://support.apple.com/en-us/122756)／[Apple Platform Security：Quantum-secure cryptography](https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web)
- **前文**
  - [AI 破解 RSA？一週謠言 vs Anthropic 原文：真正被敲一下的是後量子密碼](/ai-rsa-rumor-anthropic-lattice-pqc/)
