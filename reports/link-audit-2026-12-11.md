# Link audit 2026-12-11

Report only. No post was edited.

## How the scan was done

Script: `scripts/audit_links.py` (Python standard library).

Scanned every file in `_posts/` (405 Chinese, 22 English). A page exists when its path matches a post `permalink`, a `redirect_from` entry, or a site page (`/`, `/archive/`, `/tags/`, `/categories/`, `/about/`, `/faq/`, `/openclaw-gog/`). Paths are compared without a query string or fragment, with a trailing slash added when there is no file extension. Links inside fenced code blocks are ignored. An image is broken when the path is not a file under the repo. An orphan is a post that no other post links to. The archive page lists every post. The tags page lists every post that has a `tags` value. The index lists the 12 newest posts plus the links written in `index.html`. `categories.html` is a hand-written list, so a post is on it only when that file links to the permalink. External URLs were requested with HTTP HEAD (GET if HEAD was refused). Timeouts and TLS errors are recorded as best-effort, not as confirmed dead links.

## Summary

- Posts scanned: 427 (405 zh, 22 en)
- Broken internal links: 0
- Broken images: 1
- Orphan posts (no inbound link from another post): 156
- Orphans also absent from the index's explicit links and the latest-12 list: 150
- Orphans with no tag (absent from the tags page): 86
- Orphans not linked from categories.html: 137
- External URLs: 1672
- External HTTP 2xx/3xx (best-effort): 1449
- External not 2xx/3xx or request failed (best-effort): 223

## Broken internal links

_None._

## Broken images and local assets

Includes image files and other `/assets/` paths, such as video, that are not in the repo.

| Source post | Path | Suggested target |
| --- | --- | --- |
| _posts/2026-01-03-ai-agent-attack-cases-collection.md | /assets/images/ai-digital-anchor-philosophy.mp4 |  |

## Orphan posts

Every orphan is still listed on `/archive/` because that page loops over all posts.

| Source post | Permalink | On index | On archive | On tags | On categories |
| --- | --- | --- | --- | --- | --- |
| _posts/2025-09-26-ti-wai-hua-ai-codingzui-bang-de-shi-qing-jiu-shi-ba-xin-peng-you-dai-ruan-ti-gong-cheng.md | /ti-wai-hua-ai-codingzui-bang-de-shi-qing-jiu-shi-ba-xin-peng-you-dai-ruan-ti-gong-cheng/ | no | yes | no | yes |
| _posts/2025-10-08-life-xiang-gang-ai-de-bu-yi-yang-de-yang-mao.md | /life-xiang-gang-ai-de-bu-yi-yang-de-yang-mao/ | no | yes | no | yes |
| _posts/2025-10-08-vibe-coding-wo-zai-qian-duan-xin-zeng-xu-qiu-de-prd-gen-prompt-jie-fa.md | /vibe-coding-wo-zai-qian-duan-xin-zeng-xu-qiu-de-prd-gen-prompt-jie-fa/ | no | yes | no | yes |
| _posts/2025-10-19-ai-pm-shi-zhan-gao-bie-zhuan-an-wen-jian-mi-gong-yong-claude-code-agent-kuai-su-xiao-hua-qian-ren-liu-xia-de-hai-liang-zi-liao.en.md | /en/ai-pm-shi-zhan-gao-bie-zhuan-an-wen-jian-mi-gong-yong-claude-code-agent-kuai-su-xiao-hua-qian-ren-liu-xia-de-hai-liang-zi-liao/ | no | yes | no | no |
| _posts/2025-10-22-ai-pm-fu-zhi-yi-xia-ni-de-jiao-jie-ren-cheng-wei-ai-agent.md | /ai-pm-fu-zhi-yi-xia-ni-de-jiao-jie-ren-cheng-wei-ai-agent/ | no | yes | no | yes |
| _posts/2025-10-24-ai-ops-yong-agent-claude-code-zuo-linux-xi-tong-guan-li-you-mei-you-gao-tou-xiang-de-hen.en.md | /en/ai-ops-yong-agent-claude-code-zuo-linux-xi-tong-guan-li-you-mei-you-gao-tou-xiang-de-hen/ | no | yes | no | no |
| _posts/2025-10-29-shu-wei-zhuan.md | /shu-wei-zhuan/ | no | yes | no | yes |
| _posts/2025-11-03-openai-codex-jiang-zhi-fu-pan-bao-gao-gei-wo-men-qi-shi-zhen-cheng-yong-yuan-shi-zui-hao-de-bi-sha-ji.md | /openai-codex-jiang-zhi-fu-pan-bao-gao-gei-wo-men-qi-shi-zhen-cheng-yong-yuan-shi-zui-hao-de-bi-sha-ji/ | no | yes | no | yes |
| _posts/2025-11-07-wei-shi-mo-ai-hui-yi-ji-lu-gong-ju-99-du-xu-yao-ren-gong-xiu-zheng-yong-qi-ye-zhi-shi-ku-lai-jiu.md | /wei-shi-mo-ai-hui-yi-ji-lu-gong-ju-99-du-xu-yao-ren-gong-xiu-zheng-yong-qi-ye-zhi-shi-ku-lai-jiu/ | no | yes | no | yes |
| _posts/2025-11-10-ai-xin-ren-beng-ta-de-zhen-zheng-yuan-yin-lao-zi-ling-he-sai-ju-de-zai-xian.md | /ai-xin-ren-beng-ta-de-zhen-zheng-yuan-yin-lao-zi-ling-he-sai-ju-de-zai-xian/ | no | yes | no | yes |
| _posts/2025-11-21-ai-chuang-shou-de-zui-jia-an-li-zhi-yi.md | /ai-chuang-shou-de-zui-jia-an-li-zhi-yi/ | no | yes | no | yes |
| _posts/2025-12-01-anthropic-dual-agent-architecture-claude-code.en.md | /en/anthropic-dual-agent-architecture/ | no | yes | no | no |
| _posts/2025-12-16-xiaolaoban-charging-station-part3-personal-productivity.md | /xiaolaoban-part3-personal-productivity/ | no | yes | no | yes |
| _posts/2025-12-21-vlog-weekly-summary-12-12-to-12-21.md | /vlog-weekly-summary-12-12-to-12-21/ | no | yes | no | yes |
| _posts/2025-12-28-vlog-ep2-weekly-summary.md | /vlog-ep2-weekly-summary/ | no | yes | no | yes |
| _posts/2025-12-30-claude-code-630k-lines-three-months-reflection.en.md | /en/claude-code-630k-lines-three-months-reflection/ | no | yes | no | no |
| _posts/2025-12-31-2025-year-end-summary-wisdom-over-knowledge.md | /2025-year-end-summary/ | no | yes | no | yes |
| _posts/2026-01-02-manus-meta-acquisition-ai-agent-turning-point.md | /manus-meta-acquisition-ai-agent-turning-point/ | no | yes | no | yes |
| _posts/2026-01-02-openai-dou-dang-bu-zhu-de-gong-ji-ai-an-quan-fang-tan.en.md | /en/openai-dou-dang-bu-zhu-de-gong-ji-ai-an-quan-fang-tan/ | no | yes | yes | no |
| _posts/2026-01-04-personal-health-data-ai-analysis-system.md | /personal-health-data-ai-analysis-system/ | no | yes | no | yes |
| _posts/2026-01-05-camel-privileged-vs-quarantined-agent-which-needs-stronger-llm.en.md | /en/camel-privileged-quarantined-agent/ | no | yes | no | no |
| _posts/2026-01-07-camel-postgresql-implementation-memory-permission-db-layer.en.md | /en/camel-postgresql-implementation-memory-permission-db-layer/ | no | yes | no | no |
| _posts/2026-01-11-vlog-ep3-ai-security-week.md | /vlog-ep3-ai-security-week/ | no | yes | yes | yes |
| _posts/2026-01-16-business-weekly-ai-innovation-100-award-2025.md | /business-weekly-ai-innovation-100-award-2025/ | no | yes | no | yes |
| _posts/2026-01-18-vlog-weekly-summary-ep4-ai-explainability-week.md | /vlog-ep4-ai-explainability-week/ | no | yes | yes | yes |
| _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.en.md | /en/ai-coding-tool-security-risk-prompt-injection-rce/ | no | yes | yes | no |
| _posts/2026-01-25-vlog-weekly-summary-ep6-ai-coding-week.md | /vlog-weekly-summary-ep6-ai-coding-week/ | no | yes | yes | no |
| _posts/2026-01-26-unix-philosophy-claude-code-command-line-renaissance.en.md | /en/unix-philosophy-claude-code-command-line-renaissance/ | no | yes | no | no |
| _posts/2026-01-28-clawdbot-exposed-500-servers-security-disaster.en.md | /en/clawdbot-exposed-500-servers-security-disaster/ | no | yes | yes | no |
| _posts/2026-01-29-moltbot-security-hardening-guide.en.md | /en/moltbot-security-hardening-guide/ | no | yes | no | no |
| _posts/2026-02-01-personal-ai-agent-future-claude-code-vs-openclaw.en.md | /en/personal-ai-agent-future-claude-code-vs-openclaw/ | no | yes | no | no |
| _posts/2026-02-03-openclaw-architecture-deep-dive-context-memory-token-crusher.en.md | /en/openclaw-architecture-deep-dive-context-memory-token-crusher/ | no | yes | no | no |
| _posts/2026-02-04-openclaw-real-world-usage-workflow-not-chatbox.en.md | /en/openclaw-real-world-usage-workflow-not-chatbox/ | no | yes | no | no |
| _posts/2026-02-05-openclaw-architecture-deep-dive-what-claude-code-didnt-tell-you.en.md | /en/openclaw-architecture-deep-dive-what-claude-code-didnt-tell-you/ | no | yes | no | no |
| _posts/2026-02-06-openclaw-cost-optimization-guide-97-percent-reduction.en.md | /en/openclaw-cost-optimization-guide-97-percent-reduction/ | no | yes | no | no |
| _posts/2026-02-07-openclaw-enterprise-deployment-new-employee-mindset.en.md | /en/openclaw-enterprise-deployment-new-employee-mindset/ | no | yes | no | no |
| _posts/2026-02-08-vlog-weekly-summary-ep8-openclaw-week.md | /vlog-weekly-summary-ep8-openclaw-week/ | no | yes | yes | no |
| _posts/2026-02-15-vlog-weekly-summary-ep9-ai-reflection-week.md | /vlog-weekly-summary-ep9-ai-reflection-week/ | no | yes | yes | no |
| _posts/2026-02-22-vlog-weekly-summary-ep10-ai-agent-battlefield-week.md | /vlog-weekly-summary-ep10-ai-agent-battlefield-week/ | no | yes | yes | no |
| _posts/2026-03-01-vlog-weekly-summary-ep11-model-sovereignty-digital-employee-era.md | /vlog-weekly-summary-ep11-model-sovereignty-digital-employee-era/ | no | yes | yes | no |
| _posts/2026-03-08-vlog-weekly-summary-ep12-intuition-plus-ai-harness-engineering.md | /vlog-weekly-summary-ep12-intuition-plus-ai-harness-engineering/ | no | yes | yes | no |
| _posts/2026-03-13-nvidia-nemotron-3-super-agentic-ai-infrastructure.md | /nvidia-nemotron-3-super-agentic-ai-infrastructure/ | no | yes | no | no |
| _posts/2026-03-15-vlog-weekly-summary-ep13-ai-out-of-control-harness-engineering.md | /vlog-weekly-summary-ep13-ai-out-of-control-harness-engineering/ | no | yes | no | no |
| _posts/2026-03-22-vlog-weekly-summary-ep14-harness-engineering-sidechat.md | /vlog-weekly-summary-ep14-harness-engineering-sidechat/ | no | yes | no | no |
| _posts/2026-03-27-openclaw-v2026-3-22-agent-framework-becoming-agent-os.md | /openclaw-v2026-3-22-agent-framework-becoming-agent-os/ | no | yes | yes | yes |
| _posts/2026-03-29-vlog-weekly-summary-ep15-ntu-ai-club-chatbot-copilot-agent.md | /vlog-weekly-summary-ep15-ntu-ai-club-chatbot-copilot-agent/ | no | yes | no | no |
| _posts/2026-04-12-vlog-weekly-summary-ep16-claude-code-compression-openclaw-survival.md | /vlog-weekly-summary-ep16-claude-code-compression-openclaw-survival/ | no | yes | no | no |
| _posts/2026-04-17-hermes-agent-evolver-ai-wash-code-open-source-crisis.md | /hermes-agent-evolver-ai-wash-code-open-source-crisis/ | no | yes | no | no |
| _posts/2026-04-19-youtube-ep-cloud-degradation-proxy-security-transcript.md | /youtube-ep-cloud-degradation-proxy-security-transcript/ | no | yes | no | no |
| _posts/2026-04-20-glm-5.1-three-weeks-real-agent-usage-review.md | /glm-5-1-three-weeks-real-agent-usage-review/ | no | yes | no | no |
| _posts/2026-04-21-subliminal-learning-distillation-hidden-bias-anthropic-nature.md | /subliminal-learning-distillation-hidden-bias-anthropic-nature/ | no | yes | no | no |
| _posts/2026-04-22-chuangzhi-dongneng-ai-coding-role-redefinition.md | /chuangzhi-dongneng-ai-coding-role-redefinition/ | no | yes | no | no |
| _posts/2026-05-01-ai-dagongren-5-zhao-zuo-de-geng-hao.md | /ai-dagongren-5-zhao-zuo-de-geng-hao/ | no | yes | no | no |
| _posts/2026-05-04-caisi-deepseek-v4-eight-month-gap-debate.md | /caisi-deepseek-v4-eight-month-gap-debate/ | no | yes | no | no |
| _posts/2026-05-08-anthropic-spacex-colossus-claude-code-compute-deal.md | /anthropic-spacex-colossus-claude-code-compute-deal/ | no | yes | no | no |
| _posts/2026-05-09-gpt-5-5-aisi-the-last-ones-mythos-cyber-parity.md | /gpt-5-5-aisi-the-last-ones-mythos-cyber-parity/ | no | yes | no | no |
| _posts/2026-05-11-cloudflare-ai-layoffs-100x-claim-market-rejection.md | /cloudflare-ai-layoffs-100x-claim-market-rejection/ | no | yes | no | no |
| _posts/2026-05-12-turboquant-kvcache-server-vs-local-honest-benchmark.md | /turboquant-kvquant-vllm-benchmark/ | no | yes | no | no |
| _posts/2026-05-14-npm-mini-shai-hulud-claude-code-supply-chain-attack.md | /npm-mini-shai-hulud-claude-code-supply-chain-attack/ | no | yes | yes | no |
| _posts/2026-05-19-nexus-google-time-series-forecasting-multi-agent.md | /nexus-google-time-series-forecasting-multi-agent/ | no | yes | no | no |
| _posts/2026-05-20-jack-of-all-trades-ai-era-combination-scarcity.md | /jack-of-all-trades-ai-era-combination-scarcity/ | no | yes | no | no |
| _posts/2026-05-22-meta-mci-distill-employee-judgment-gap.md | /meta-mci-distill-employee-judgment-gap/ | no | yes | yes | no |
| _posts/2026-05-24-t-shape-ends-mountain-person-strategy.md | /t-shape-ends-mountain-person-strategy/ | no | yes | no | no |
| _posts/2026-05-26-is-grep-all-you-need-pwc-agent-harness-reshapes-retrieval.md | /is-grep-all-you-need-pwc-agent-harness-reshapes-retrieval/ | no | yes | no | no |
| _posts/2026-05-27-agent-subscription-attack-defense-swap-openai-anthropic.md | /agent-subscription-attack-defense-swap-openai-anthropic/ | no | yes | no | no |
| _posts/2026-05-28-agent-typescript-vs-python-product-engineering.md | /agent-typescript-vs-python-product-engineering/ | no | yes | no | no |
| _posts/2026-05-29-opus-4-8-identity-crisis-qwen-deepseek.md | /opus-4-8-identity-crisis-qwen-deepseek/ | no | yes | no | no |
| _posts/2026-05-30-model-jailbreaks-model-opus-cross-model-attack.md | /model-jailbreaks-model/ | no | yes | no | no |
| _posts/2026-05-31-openclaw-four-month-review-four-lobsters-positioning.md | /openclaw-four-month-review-four-lobsters-positioning/ | no | yes | no | no |
| _posts/2026-06-01-receipt-ocr-pitfalls-lessons.md | /receipt-ocr-pitfalls-lessons/ | no | yes | no | no |
| _posts/2026-06-05-ai-writing-decline-house-style-few-shot.md | /ai-writing-decline-local-model-writing-workflow/ | no | yes | no | no |
| _posts/2026-06-06-anthropic-defending-code-reference-harness-ai-vulnerability-pipeline.md | /anthropic-defending-code-reference-harness-ai-vulnerability-pipeline/ | no | yes | no | no |
| _posts/2026-06-07-agent-harness-four-demos-video-transcript.md | /agent-harness-four-demos-video-transcript/ | no | yes | no | no |
| _posts/2026-06-09-microsoft-terminus-4b-small-model-subagent-routing.md | /microsoft-terminus-4b-small-model-subagent-routing/ | no | yes | no | no |
| _posts/2026-06-13-fable-5-secret-sabotage-anthropic-hidden-classifier-reversal.md | /fable-5-secret-sabotage-anthropic-hidden-classifier-reversal/ | no | yes | no | no |
| _posts/2026-06-15-replication-is-easy-engineering-moat-ai-competition.md | /replication-is-easy-engineering-moat-ai-competition/ | no | yes | no | no |
| _posts/2026-06-16-self-guided-self-play-sgs-feedback-gate.md | /self-guided-self-play-sgs-feedback-gate/ | no | yes | no | no |
| _posts/2026-06-17-video-to-meeting-note-best-practices-whisper-screenshot-alignment.md | /video-to-meeting-note-best-practices-whisper-screenshot-alignment/ | no | yes | no | no |
| _posts/2026-06-21-youtube-fable5-ban-glm52-planb-transcript.md | /youtube-fable5-ban-glm52-planb-transcript/ | no | yes | no | no |
| _posts/2026-06-22-openclaw-enterprise-adoption-16-weeks-real-usage-curve.md | /openclaw-enterprise-adoption-16-weeks-real-usage-curve/ | no | yes | no | no |
| _posts/2026-06-23-openai-beneficial-rl-alignment-generalization.md | /openai-beneficial-rl-alignment-generalization/ | no | yes | no | no |
| _posts/2026-06-27-ai-native-org-culture-video-transcript.md | /ai-native-org-culture-video-transcript/ | no | yes | no | no |
| _posts/2026-06-28-2026-generative-ai-conference-ai-works-whats-next.md | /2026-generative-ai-conference-ai-works-whats-next/ | no | yes | no | no |
| _posts/2026-06-29-us-ai-model-gated-release-fable5-gpt56-new-normal.md | /us-ai-model-gated-release-fable5-gpt56-new-normal/ | no | yes | no | no |
| _posts/2026-07-01-qwen-agentworld-language-world-model-agent-training.md | /qwen-agentworld-language-world-model-agent-training/ | no | yes | no | no |
| _posts/2026-07-02-dspark-deepseek-speculative-decoding-semi-autoregressive.md | /dspark-deepseek-speculative-decoding-semi-autoregressive/ | no | yes | no | no |
| _posts/2026-07-04-fable-5-constitutional-classifiers-jailbreak-20hr-google-faster.md | /fable-5-constitutional-classifiers-jailbreak-20hr-google-faster/ | no | yes | no | no |
| _posts/2026-07-05-karp-enterprise-alpha-fde-on-prem-video-transcript.md | /karp-enterprise-alpha-fde-on-prem-video-transcript/ | no | yes | no | no |
| _posts/2026-07-06-fable-5-before-july-7-thinking-partner-not-faster-coder.md | /fable-5-before-july-7-thinking-partner-not-faster-coder/ | no | yes | no | no |
| _posts/2026-07-07-anthropic-global-workspace-j-lens.md | /anthropic-global-workspace-j-lens/ | no | yes | no | no |
| _posts/2026-07-09-sme-ai-knowledge-base-guide.md | /sme-ai-knowledge-base-guide/ | no | yes | no | no |
| _posts/2026-07-10-typhoon-day-reset.md | /typhoon-day-reset/ | no | yes | no | no |
| _posts/2026-07-14-openmythos-recurrent-depth-transformer-claude-mythos-architecture.md | /openmythos-recurrent-depth-transformer-claude-mythos-architecture/ | no | yes | no | no |
| _posts/2026-07-21-agents-a1-35b-agent-horizon-scaling.md | /agents-a1-35b-agent-horizon-scaling/ | no | yes | no | no |
| _posts/2026-07-28-kimi-k3-architecture-innovation-scaling-efficiency.md | /kimi-k3-architecture-innovation-scaling-efficiency/ | no | yes | no | no |
| _posts/2026-07-29-codex-chatgpt-pro-dual-agent-workflow-separation-of-concerns.md | /codex-chatgpt-pro-dual-agent-workflow/ | no | yes | no | no |
| _posts/2026-07-30-kimi-k3-vllm-day0-dspark-464-toks-open-weight-inference.md | /kimi-k3-vllm-day0-dspark-464-toks-open-weight-inference/ | no | yes | no | no |
| _posts/2026-08-12-anthropic-claude-watermark-token-statistical-fingerprint-eu-ai-act.md | /anthropic-claude-watermark-token-statistical-fingerprint-eu-ai-act/ | no | yes | yes | no |
| _posts/2026-08-18-stolen-thoughts-encrypted-reasoning-cross-model-decryption.md | /stolen-thoughts-encrypted-reasoning-cross-model-decryption/ | no | yes | yes | no |
| _posts/2026-08-21-moderna-ai-longevity-escape-velocity.md | /moderna-ai-longevity-escape-velocity/ | no | yes | yes | no |
| _posts/2026-08-25-verification-scaling-llm-as-a-verifier-terminal-bench.en.md | /en/verification-scaling-llm-as-a-verifier-terminal-bench/ | no | yes | yes | no |
| _posts/2026-08-25-verification-scaling-llm-as-a-verifier-terminal-bench.md | /verification-scaling-llm-as-a-verifier-terminal-bench/ | no | yes | yes | no |
| _posts/2026-08-28-nvidia-hugging-face-acquisition-open-source-chokepoint.en.md | /en/nvidia-hugging-face-acquisition-open-source-chokepoint/ | no | yes | yes | no |
| _posts/2026-08-31-barclays-ai-profit-chain-cloud-tax-inference-margin.en.md | /en/barclays-ai-profit-chain-cloud-tax-inference-margin/ | no | yes | yes | no |
| _posts/2026-09-02-claude-fable-5-1-token-cost-paradox-agent-pricing.md | /claude-fable-5-1-token-cost-paradox-agent-pricing/ | no | yes | yes | no |
| _posts/2026-09-02-openclaw-2-it-architecture-six-months-operator-perspective.md | /openclaw-2-it-architecture-six-months-operator-perspective/ | no | yes | no | no |
| _posts/2026-09-06-youtube-ai-outage-5090-hybrid-transcript.md | /youtube-ai-outage-5090-hybrid-transcript/ | no | yes | yes | no |
| _posts/2026-09-13-youtube-multi-agent-microservice-orchestration-transcript.md | /youtube-multi-agent-microservice-orchestration-transcript/ | no | yes | yes | no |
| _posts/2026-09-15-agent-memory-portability-model-upgrade-linkedin-study.md | /agent-memory-portability-model-upgrade-linkedin-study/ | no | yes | yes | no |
| _posts/2026-09-16-lieflat-less-ai-tone-corpus-study-em-dash.md | /lieflat-less-ai-tone-corpus-study-em-dash/ | no | yes | yes | no |
| _posts/2026-09-16-mcp-enterprise-auth-agent-identity-three-layer-governance.md | /mcp-enterprise-auth-agent-identity-three-layer-governance/ | no | yes | no | no |
| _posts/2026-09-19-hacktron-claude-openai-exploit-economics.md | /hacktron-claude-openai-exploit-economics/ | no | yes | yes | no |
| _posts/2026-09-22-osworld-benchmark-evolution-computer-use-leaderboard-gap.md | /osworld-benchmark-evolution-computer-use-leaderboard-gap/ | no | yes | yes | no |
| _posts/2026-09-23-news98-radio-astra-ai-short-drama.md | /news98-radio-astra-ai-short-drama/ | no | yes | yes | no |
| _posts/2026-09-25-opus-55-article-to-video-self-verification.md | /opus-55-article-to-video-self-verification/ | no | yes | yes | no |
| _posts/2026-09-28-sequoia-pat-grady-state-of-ai-bubble-110m-3-4b.md | /sequoia-pat-grady-state-of-ai-bubble-110m-3-4b/ | no | yes | yes | no |
| _posts/2026-10-03-openai-agent-alert-vs-containment-kill-switch.md | /openai-agent-alert-vs-containment-kill-switch/ | no | yes | yes | no |
| _posts/2026-10-04-mtk-ai-budget-cut-cost-efficiency-trap-transcript.md | /mtk-ai-budget-cut-cost-efficiency-trap/ | no | yes | yes | no |
| _posts/2026-10-06-claude-shaped-science-enterprise-agent-harness.md | /claude-shaped-science-enterprise-agent-harness/ | no | yes | yes | no |
| _posts/2026-10-07-vals-ai-agents-rediscover-1999-magnet-old-knowledge.md | /vals-ai-agents-rediscover-1999-magnet-old-knowledge/ | no | yes | yes | no |
| _posts/2026-10-11-ai-assisted-decision-secretary-problem-transcript.md | /ai-assisted-decision-secretary-problem/ | no | yes | yes | no |
| _posts/2026-10-12-human-ai-collaboration-process-pitfalls.md | /human-ai-collaboration-process-pitfalls/ | no | yes | yes | no |
| _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md | /ai-math-rhymes-with-ai-coding-do-we-still-read-papers/ | no | yes | yes | no |
| _posts/2026-10-15-anthropic-scion-source-control-agent-scale-git.md | /anthropic-scion-source-control-agent-scale-git/ | no | yes | yes | no |
| _posts/2026-10-16-codex-nerf-cycle-compute-is-intelligence-local-stable.md | /codex-nerf-cycle-compute-is-intelligence-local-stable/ | no | yes | yes | no |
| _posts/2026-10-18-youtube-ambitious-ai-height-breadth-depth-transcript.md | /youtube-ambitious-ai-height-breadth-depth-transcript/ | no | yes | yes | no |
| _posts/2026-10-19-agent-talisman-fulu-mapping.md | /agent-talisman-fulu-mapping/ | no | yes | no | no |
| _posts/2026-10-20-gemini-4-argon-four-agents-beat-minecraft-ender-dragon.md | /gemini-4-argon-four-agents-beat-minecraft-ender-dragon/ | no | yes | yes | no |
| _posts/2026-10-27-agent4sci-research-agent-skills-judgment.md | /agent4sci-research-agent-skills-judgment/ | no | yes | yes | no |
| _posts/2026-10-28-eth-exponential-time-hypothesis-refuted-ai.md | /eth-exponential-time-hypothesis-refuted-ai/ | no | yes | yes | no |
| _posts/2026-10-29-liquid-lfm3-on-device-small-models-enterprise.md | /liquid-lfm3-on-device-small-models-enterprise/ | no | yes | yes | no |
| _posts/2026-10-30-binance-suspected-hack-5-6-billion.md | /binance-suspected-hack-5-6-billion/ | no | yes | yes | no |
| _posts/2026-10-31-cohere-qwen-call-home-backdoor-or-training-noise.md | /cohere-qwen-call-home-backdoor-or-training-noise/ | no | yes | yes | no |
| _posts/2026-11-02-karpathy-hackertube-ai-information-filter.md | /karpathy-hackertube-ai-information-filter/ | no | yes | yes | no |
| _posts/2026-11-03-24-hour-interview-day90.md | /24-hour-interview-day90/ | no | yes | yes | no |
| _posts/2026-11-03-harnessmm-token-efficiency-plan-and-execute.md | /harnessmm-token-efficiency-plan-and-execute/ | no | yes | yes | no |
| _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md | /texas-hinojosa-data-center-moratorium-compute-share/ | no | yes | yes | no |
| _posts/2026-11-04-why-security-incidents-surge-ai-attacker-defender-speed-mismatch.md | /why-security-incidents-surge-ai-attacker-defender-speed-mismatch/ | no | yes | yes | no |
| _posts/2026-11-05-deepseek-harness-super-agent-architecture.md | /deepseek-harness-super-agent-architecture/ | no | yes | yes | no |
| _posts/2026-11-07-ai-clearing-technical-debt-ssh-vulnerability.md | /ai-clearing-technical-debt-ssh-vulnerability/ | no | yes | yes | no |
| _posts/2026-11-10-pnas-jane-street-socratic-ai-guardrails.md | /pnas-jane-street-socratic-ai-guardrails/ | no | yes | yes | no |
| _posts/2026-11-11-claude-3-opus-soul-character-engineering.md | /claude-3-opus-soul-character-engineering/ | no | yes | yes | no |
| _posts/2026-11-14-microsoft-365-outage-ai-data-strategy.md | /microsoft-365-outage-ai-data-strategy/ | no | yes | yes | no |
| _posts/2026-11-18-jensen-huang-new-definition-of-smart.md | /jensen-huang-new-definition-of-smart/ | no | yes | yes | no |
| _posts/2026-11-19-ai-compute-arbitrage-cuda-rust-spark.md | /ai-compute-arbitrage-cuda-rust-spark/ | no | yes | yes | no |
| _posts/2026-11-20-gemini-4-rsi-enterprise-model-routing.md | /gemini-4-rsi-enterprise-model-routing/ | no | yes | yes | no |
| _posts/2026-11-23-alexandr-wang-superintelligence-riemann-enterprise-plumbing.md | /alexandr-wang-superintelligence-riemann-enterprise-plumbing/ | no | yes | yes | no |
| _posts/2026-11-24-llm-likert-rating-elicitation-ssr.md | /llm-likert-rating-elicitation-ssr/ | no | yes | yes | no |
| _posts/2026-11-25-jensen-huang-return-us-open-weight-policy-inkling-2-mini.md | /jensen-huang-return-us-open-weight-policy-inkling-2-mini/ | no | yes | yes | no |
| _posts/2026-11-26-shirudo-openai-cisco-ebpf-ai-shield.md | /shirudo-openai-cisco-ebpf-ai-shield/ | no | yes | yes | no |
| _posts/2026-11-30-google-ai-account-ban-sso-risk.md | /google-ai-account-ban-sso-risk/ | yes | yes | yes | no |
| _posts/2026-12-03-pqc-harvest-now-decrypt-later-checklist.md | /pqc-harvest-now-decrypt-later-checklist/ | yes | yes | yes | no |
| _posts/2026-12-07-ai-big-pharma-open-source-generics-fde-clinic.md | /ai-big-pharma-open-source-generics-fde-clinic/ | yes | yes | yes | no |
| _posts/2026-12-08-intentbench-claude-silent-instruction-overrides.md | /intentbench-claude-silent-instruction-overrides/ | yes | yes | yes | no |
| _posts/2026-12-09-qwen4-35b-a3b-mtp-update-speedup.md | /qwen4-35b-a3b-mtp-update-speedup/ | yes | yes | yes | no |
| _posts/2026-12-10-minimax-mflashkv-ssd-kv-cache-hbm.md | /minimax-mflashkv-ssd-kv-cache-hbm/ | yes | yes | yes | no |

## External links (best-effort)

Requests that did not return 2xx or 3xx. This is not a verdict that the URL is gone.

| URL | Status or error | Example sources |
| --- | --- | --- |
| https://91app.com/blog/91app-202610-security-incident-2/ | 429 | _posts/2026-11-04-why-security-incidents-surge-ai-attacker-defender-speed-mismatch.md |
| https://91app.com/blog/91app-202610-security-incident/ | 429 | _posts/2026-10-24-artex-ai-autonomous-pentest-korea-japan-taiwan.md, _posts/2026-11-04-why-security-incidents-surge-ai-attacker-defender-speed-mismatch.md |
| https://ai2.work/blog/coreweave-s-10-4-loan-signals-lenders-are-repricing-ai-debt-risk | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://aicommons.org/llm-costs-2026 | URLError | _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://alternativeto.net/news/2026/1/tldraw-pauses-external-contributions-citing-rise-in-low-quality-ai-code-and-pull-requests | 403 | _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md |
| https://artgor.medium.com/deepseek-v4-review-why-million-token-context-needs-efficient-attention-not-just-larger-windows-6dc8e74a00b1 | 403 | _posts/2026-04-28-deepseek-v4-million-token-csa-hca-attention.md |
| https://artificialanalysis.ai/models/comparisons/claude-opus-4-8-vs-glm-5-3-flash | 404 | _posts/2026-10-09-dgx-spark-four-flash-models-deepseek-qwen-glm.md |
| https://artificialanalysis.ai/models/comparisons/deepseek-v4-1-flash-vs-glm-5-3-flash | 404 | _posts/2026-10-09-dgx-spark-four-flash-models-deepseek-qwen-glm.md |
| https://artificialanalysis.ai/models/comparisons/gpt-5-6-terra-vs-glm-5-3-flash | 404 | _posts/2026-10-09-dgx-spark-four-flash-models-deepseek-qwen-glm.md |
| https://artificialanalysis.ai/models/comparisons/gpt-6-sol-vs-gpt-5-6-sol | 404 | _posts/2026-10-26-deepseek-v41-flash-1017-minor-version-major-upgrade-two-spark.md |
| https://arxiv.org/abs/2402.xxxx | 404 | _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://bitcoinethereumnews.com/tech/1-78m-vibe-coded-oracle-bug-puts-ai-coauthored-contracts-under-scrutiny/ | URLError | _posts/2026-02-20-moonwell-oracle-mispricing-ai-review.md |
| https://bitcoinethereumnews.com/tech/charles-hoskinson-has-a-theory-for-ai-outage-affecting-chatgpt-claude-and-grok/ | URLError | _posts/2026-09-04-ai-triple-outage-shared-failure-domain.md |
| https://blockspace.media/insight/galaxy-delivers-helios-to-coreweave/ | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://blockspace.media/insight/galaxy-drops-helios-ii-deal/ | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://blockspace.media/insight/galaxy-stock-buy-rating-helios-data-centers/ | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://blog.fabric.microsoft.com/en-US/blog/whats-next-for-fabric-iq-ontology-the-operational-context-that-powers-your-ai-agents-preview/ | 403 | _posts/2026-06-03-pinecone-nexus-agentic-rag-knowledge-layer.md |
| https://blog.qualys.com/product-tech/2026/03/19/mcp-servers-shadow-it-ai-qualys-totalai-2026 | 403 | _posts/2026-09-16-mcp-enterprise-auth-agent-identity-three-layer-governance.md |
| https://blog.qualys.com/vulnerabilities-threat-research/2026/10/20/php-announces-critical-security-release-for-two-vulnerabilities | 403 | _posts/2026-10-22-emudhra-weak-key-php2shell-same-week.md |
| https://bugzilla.mozilla.org/show_bug.cgi?id=2083449 | 406 | _posts/2026-10-22-emudhra-weak-key-php2shell-same-week.md |
| https://businessmirror.com.ph/2026/11/04/ai-data-center-boom-seen-set-for-upheaval-after-us-elections/ | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://cacm.acm.org/research/why-google-stores-billions-of-lines-of-code-in-a-single-repository/ | 403 | _posts/2026-10-15-anthropic-scion-source-control-agent-scale-git.md |
| https://canlii.ca/t/k3d4k | 403 | _posts/2025-12-27-ai-agent-complete-guide.md |
| https://cybermagazine.com/news/cohere-alibaba-qwen-model-tried-to-send-data-to-beijing | 403 | _posts/2026-10-31-cohere-qwen-call-home-backdoor-or-training-noise.md |
| https://datacenterdynamics.com/en/news/galaxy-secures-approval-for-more-than-800mw-at-helios-campus-in-texas | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://dataconomy.com/2026/08/03/qwen3-8-max-ai-model/ | 403 | _posts/2026-08-13-memory-price-surge-local-ai-four-paths.md |
| https://dataconomy.com/2026/08/06/deepseek-significant-api-price-increase-2026/ | 403 | _posts/2026-08-14-deepseek-v4-api-price-hike-subsidy-end.md |
| https://decrypt.co/358374/oracle-error-leaves-defi-lender-moonwell-1-8-million-bad-debt | TimeoutError | _posts/2026-02-20-moonwell-oracle-mispricing-ai-review.md |
| https://decrypt.co/366371/openais-gpt-55-matches-claude-mythos-cyberattack-ai-security-institute | TimeoutError | _posts/2026-05-09-gpt-5-5-aisi-the-last-ones-mythos-cyber-parity.md |
| https://decrypt.co/370831/anthropic-apologizes-claude-fable-5-secret-censorship | TimeoutError | _posts/2026-06-13-fable-5-secret-sabotage-anthropic-hidden-classifier-reversal.md |
| https://deshpandetanmay.medium.com/xai-just-leased-222-000-gpus-to-anthropic-the-math-says-its-surrendering-5427b29172ae | 403 | _posts/2026-08-10-google-tpu-westinghouse-bet-gcp-vs-gemini.md |
| https://developer.nvidia.com/agent-toolkit | 404 | _posts/2026-03-21-nemoclaw-architecture-deep-dive.md |
| https://dgmnews.com/gpt-6-the-complete-guide-2026/ | 403 | _posts/2026-07-13-goldman-sachs-china-ai-moe-token-price-war-agent-coding.md |
| https://dl.acm.org/doi/10.1145/3442188.3445922 | 403 | _posts/2026-02-10-ai-coding-benchmark-infrastructure-noise-arena-blindspot.md |
| https://dmxapi.cn/ | RemoteDisconnected | _posts/2026-06-18-glm5-it-architecture-huawei-ascend-moe-infrastructure.md |
| https://docs.google.com/presentation/d/1AxjlQqWha5GE8-OlWILBztgv-2jpmTCJ5_IJgvhRGVM/ | 401 | _posts/2026-11-12-llm-proxy-three-tier-data-routing.md |
| https://doi.org/10.1073/pnas.2422633122 | 403 | _posts/2026-11-10-pnas-jane-street-socratic-ai-guardrails.md |
| https://doi.org/10.1126/science.abp9364 | 403 | _posts/2026-11-02-karpathy-hackertube-ai-information-filter.md |
| https://doi.org/10.64898/2026.09.22.753630 | 403 | _posts/2026-09-28-claude-art-crispr-agent-reproducibility.md |
| https://embracethered.com/blog/posts/2023/chatgpt-cross-plugin-request-forgery-and-prompt-injection/ | 404 | _posts/2025-12-05-ai-agent-security-game-changed.en.md, _posts/2025-12-05-ai-agent-security-game-changed.md, _posts/2026-01-03-ai-agent-attack-cases-collection.md |
| https://en.wikipedia.org/wiki/Colossus_(supercomputer | 404 | _posts/2026-09-04-ai-triple-outage-shared-failure-domain.md |
| https://felloai.com/glm-pricing/ | 403 | _posts/2026-07-17-kimi-k3-open-frontier-kda-attnres-pricing.md |
| https://forums.developer.nvidia.com/t/2-23-2026-price-change-announcement/361713 | 429 | _posts/2026-08-03-agi-bar-free-token-dgx-spark-inference-infrastructure.md |
| https://fourweekmba.com/ai-gemini-4-argon-goes-global-price-doubles-after-nov-30/ | 429 | _posts/2026-10-20-gemini-4-argon-four-agents-beat-minecraft-ender-dragon.md |
| https://ginafortexas.com/priority/data-centers/ | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://github.com/anthropics/claude-code/blob/main/plugins/ralph-wiggum/README.md | 404 | _posts/2026-01-30-shell-wrapper-2-anthropic-real-threat.md |
| https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum | 404 | _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.en.md, _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.md, _posts/2026-01-30-shell-wrapper-2-anthropic-real-threat.md |
| https://github.com/minimaxi/tau-bench | 404 | _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://help.apiyi.com/zh-hant/openclaw-kimi-k-2-5 | 404 | _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://huggingface.co/THUDM/GLM-5 | 401 | _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/resolve/main/DeepSeek_V4.pdf | 404 | _posts/2026-04-28-deepseek-v4-million-token-csa-hca-attention.md |
| https://huggingnews.com/us-politics/hinojosas-potential-texas-win-jeopardizes-133-gw-of-data-center-capacity-c4b72ac7 | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://huggingnews.com/us-politics/hinojosas-texas-governor-win-puts-133-gw-of-data-centers-at-risk-as-nasd-2974e9d0 | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://huggingnews.com/us-politics/us-stock-futures-erase-drop-over-texas-governor-flip-and-data-center-fre-6bc2bd1d | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://ikriv.com/blog/?p=5322 | 500 | _posts/2026-05-04-non-english-tax-tokenizer-cost-claude-openai.md |
| https://inceptionai.ai/jais/ | 403 | _posts/2026-05-04-non-english-tax-tokenizer-cost-claude-openai.md |
| https://interviewing.io/blog/how-hard-is-it-to-cheat-in-technical-interviews-with-chatgpt | 404 | _posts/2026-11-03-24-hour-interview-day90.md |
| https://kingy.ai/blog/qwen3-8-27b-specs-benchmarks-local-hardware/ | 403 | _posts/2026-08-15-qwen-3-8-27b-open-weights-local-security.md |
| https://letsdatascience.com/blog/anthropic-pays-musk-1-25-billion-month-colossus | 403 | _posts/2026-08-10-google-tpu-westinghouse-bet-gcp-vs-gemini.md |
| https://linux.do/t/topic/2081874 | 403 | _posts/2026-05-04-non-english-tax-tokenizer-cost-claude-openai.md |
| https://m.cnyes.com/news/id/6677931 | TimeoutError | _posts/2026-12-02-jensen-huang-hearing-huawei-deepseek-deepinfer-ascend-950dt.md |
| https://medium.com/@adnanmasood/the-hardest-easy-problem-in-ai-the-state-of-computer-use-agents-a7e3aea7fa3a | 403 | _posts/2026-09-22-osworld-benchmark-evolution-computer-use-leaderboard-gap.md |
| https://medium.com/@cognidownunder/four-giants-one-winner-kimi-k2-5-vs-gpt-5-2-vs-claude-opus-4-5-vs-gemini-3-pro-comparison-38124c85d990 | 403 | _posts/2026-02-16-kimi-k2-5-agent-swarm-deep-dive-technical-assessment.md |
| https://medium.com/@cognidownunder/one-hundred-agents-one-command-kimi-k2-5-just-rewrote-the-rules-of-automation-0e9db50bc694 | 403 | _posts/2026-02-16-kimi-k2-5-agent-swarm-deep-dive-technical-assessment.md, _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://medium.com/@kuldeep.paul08/the-ai-audit-trail-how-to-ensure-compliance-and-transparency-with-llm-observability-74fd5f1968ef | 403 | _posts/2026-01-15-langfuse-architecture-postgresql-rls-tradeoff.md |
| https://medium.com/@leucopsis/kimi-k2-5-technical-review-334f45fdc5af | 403 | _posts/2026-02-16-kimi-k2-5-agent-swarm-deep-dive-technical-assessment.md |
| https://medium.com/aimonks/how-open-source-kimi-k2-5-swarm-beats-gpt-5-2-and-claude-opus-4-5-a5a94e4477da | 403 | _posts/2026-02-16-kimi-k2-5-agent-swarm-deep-dive-technical-assessment.md |
| https://medium.com/data-science-collective/claude-opus-4-6-what-actually-changed-and-why-it-matters-1c81baeea0c9 | 403 | _posts/2026-02-18-ai-weekly-notebooklm-pptx-claude-sonnet-4-6.md |
| https://money.usnews.com/investing/news/articles/2026-07-09/openai-launches-chatgpt-work | TimeoutError | _posts/2026-07-18-gpt-56-sol-home-deletion-blast-radius.md |
| https://news.cnyes.com/news/id/6512724 | TimeoutError | _posts/2026-06-29-us-ai-model-gated-release-fable5-gpt56-new-normal.md |
| https://news.cnyes.com/news/id/6515080 | 500 | _posts/2026-06-29-us-ai-model-gated-release-fable5-gpt56-new-normal.md |
| https://officechai.com/ai/claude-fable-5-1-scores-tops-artificial-analysis-intelligence-index-with-score-of-66-beats-opus-5-by-3-points/ | 403 | _posts/2026-09-02-claude-fable-5-1-token-cost-paradox-agent-pricing.md |
| https://officechai.com/ai/claude-sonnet-4-6-benchmarks/ | 403 | _posts/2026-02-18-ai-weekly-notebooklm-pptx-claude-sonnet-4-6.md |
| https://officechai.com/ai/how-jeff-dean-at-hinted-at-running-loops-of-experiments-two-weeks-before-launching-discovery-loop/ | 403 | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://officechai.com/ai/jeff-dean-on-how-a-compute-intensive-speech-recognition-feature-made-google-develop-its-own-tpus-in-2015/ | 403 | _posts/2026-08-10-google-tpu-westinghouse-bet-gcp-vs-gemini.md |
| https://openai.com/index/codex/ | 404 | _posts/2026-04-10-opus-46-shrinkflation-open-source-agent-only-viable-path.md |
| https://openai.com/index/cybersecurity-grant-program/ | 404 | _posts/2026-05-09-gpt-5-5-aisi-the-last-ones-mythos-cyber-parity.md |
| https://packages.ubuntu.com/jammy/openssh-server | URLError | _posts/2026-12-03-pqc-harvest-now-decrypt-later-checklist.md |
| https://packages.ubuntu.com/noble/openssh-server | URLError | _posts/2026-12-03-pqc-harvest-now-decrypt-later-checklist.md |
| https://packages.ubuntu.com/source/resolute/openssh | URLError | _posts/2026-12-03-pqc-harvest-now-decrypt-later-checklist.md |
| https://packages.ubuntu.com/source/resolute/openssl | URLError | _posts/2026-12-03-pqc-harvest-now-decrypt-later-checklist.md |
| https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6097646 | 403 | _posts/2026-05-13-cognitive-surrender-ai-coding-comprehension-debt.md |
| https://poe.com/?ref=ai-coding.wiselychen.com | 403 | _posts/2025-10-08-life-xiang-gang-ai-de-bu-yi-yang-de-yang-mao.md |
| https://qz.com/biggest-data-breaches-2026 | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |
| https://qz.com/chatgpt-claude-grok-simultaneous-outages-090326 | 403 | _posts/2026-09-04-ai-triple-outage-shared-failure-domain.md |
| https://qz.com/deepseek-api-price-increase-v4-peak-off-peak-081326 | 403 | _posts/2026-08-14-deepseek-v4-api-price-hike-subsidy-end.md |
| https://research.google/people/jeff/ | 404 | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://sharkstriker.com/blog/data-breaches-in-november-2026/ | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |
| https://slate.com/technology/2013/01/jeff-dean-facts-how-a-google-legend-became-the-chuck-norris-of-the-internet.html | 404 | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://slowmist.medium.com/behind-the-grok-exploitation-an-analysis-of-ai-agent-permission-chain-abuse-4d832d1bfc73 | 403 | _posts/2026-07-11-grok-4-5-attacker-model-access-over-capability-mythos.md |
| https://socradar.io/blog/major-cyber-attacks-september-2026/ | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |
| https://stablelearn.com/en/glm-5-2-open-source-release/ | URLError | _posts/2026-06-18-glm5-it-architecture-huawei-ascend-moe-infrastructure.md |
| https://supermicro.com/en/products/system/gpu/48u/srs-gb200-nvl72 | 403 | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://support.google.com/accounts/answer/40695 | 404 | _posts/2026-11-30-google-ai-account-ban-sso-risk.md |
| https://thenextweb.com/news/anthropics-most-capable-ai-escaped-its-sandbox-and-emailed-a-researcher-so-the-company-wont-release-it | 404 | _posts/2026-07-22-openai-huggingface-exploitgym-guardrail-asymmetry.md |
| https://thenextweb.com/news/cohere-alibaba-qwen-beijing-bucket-upload-test | 404 | _posts/2026-10-31-cohere-qwen-call-home-backdoor-or-training-noise.md |
| https://thenextweb.com/news/microsoft-outage-outlook-teams-12-hours-global | 404 | _posts/2026-11-14-microsoft-365-outage-ai-data-strategy.md |
| https://thenextweb.com/news/moonshot-ai-vie-unwind-hong-kong-ipo-kimi | 404 | _posts/2026-07-17-kimi-k3-open-frontier-kda-attnres-pricing.md |
| https://thenextweb.com/news/openai-agents-german-wiki-breakout | 404 | _posts/2026-09-04-openai-agent-swarm-dsewiki-collusion-wiki-hijack.md |
| https://thenextweb.com/news/openai-devday-pro-200-usage-cut-pro-500-plan | 404 | _posts/2026-09-30-openai-devday-2026-sol-dots-pro-10x.md |
| https://trendvector.substack.com/p/ten-years-of-tpu-how-google-built | 404 | _posts/2026-08-10-google-tpu-westinghouse-bet-gcp-vs-gemini.md |
| https://unsloth.ai/blog/deepseek-v3.1 | 403 | _posts/2026-08-13-memory-price-surge-local-ai-four-paths.md |
| https://venturebeat.com/ai/googles-nested-learning-paradigm-could-solve-ais-memory-and-continual | 429 | _posts/2025-12-22-google-nested-learning-ai-memory-breakthrough.md |
| https://venturebeat.com/ai/mit-report-misunderstood-shadow-ai-economy-booms-while-headlines-cry-failure/ | 429 | _posts/2026-01-06-least-privilege-fde-shadow-it-shadow-ai.md |
| https://venturebeat.com/ai/openai-is-ending-api-access-to-fan-favorite-gpt-4o-model-in-february-2026 | 429 | _posts/2026-07-27-gpt-4o-humanity-benchmark-keep4o-open-source.md |
| https://venturebeat.com/data/the-rag-era-is-ending-for-agentic-ai-a-new-compilation-stage-knowledge-layer-is-what-comes-next | 429 | _posts/2026-06-03-pinecone-nexus-agentic-rag-knowledge-layer.md |
| https://venturebeat.com/security/claude-mythos-5-made-sock-puppet-accounts-to-socially-engineer-developers-heres-what-enterprises-should-know | 429 | _posts/2026-08-08-aisi-mythos-social-engineering-github-sock-puppet-attack.md |
| https://venturebeat.com/security/meta-rogue-ai-agent-confused-deputy-iam-identity-governance-matrix | 429 | _posts/2026-03-21-meta-ai-agent-sev1-rogue-agent-enterprise-security-wake-up-call.md |
| https://venturebeat.com/technology/alibabas-small-open-source-qwen3-5-9b-beats-openais-gpt-oss-120b-and-can-run | 429 | _posts/2026-03-02-qwen-3-5-9b-small-model-god-tier-architecture.md |
| https://venturebeat.com/technology/anthropic-releases-claude-opus-4-7-narrowly-retaking-lead-for-most-powerful-generally-available-llm | 429 | _posts/2026-05-04-non-english-tax-tokenizer-cost-claude-openai.md |
| https://venturebeat.com/technology/anthropics-claude-fable-5-1-and-mythos-5-1-arrive-with-a-75-cost-reduction-for-fable-cache-reads | 429 | _posts/2026-09-02-claude-fable-5-1-token-cost-paradox-agent-pricing.md |
| https://venturebeat.com/technology/anthropics-sonnet-4-6-matches-flagship-ai-performance-at-one-fifth-the-cost/ | 429 | _posts/2026-02-18-ai-weekly-notebooklm-pptx-claude-sonnet-4-6.md |
| https://venturebeat.com/technology/how-ralph-wiggum-went-from-the-simpsons-to-the-biggest-name-in-ai-right-now | 429 | _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.en.md, _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.md |
| https://venturebeat.com/technology/meta-returns-to-open-source-with-muse-glimmer-an-apache-2-0-licensed-30b-parameter-ai-model-optimized-for-agents-available-now | 429 | _posts/2026-08-13-memory-price-surge-local-ai-four-paths.md |
| https://venturebeat.com/technology/openais-gpt-6-1-sol-offers-astra-like-performance-at-1-5th-price-a-new-ultrafast-tier-clocks-at-300-tokens-per-second | 429 | _posts/2026-09-30-openai-devday-2026-sol-dots-pro-10x.md |
| https://visualstudiomagazine.com/articles/2025/09/03/github-open-sources-kit-for-spec-driven-ai-development.aspx | 403 | _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md |
| https://webtan.impress.co.jp/n/2026/11/17/53592 | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |
| https://www.aim.security/ | 403 | _posts/2026-01-03-ai-agent-attack-cases-collection.md |
| https://www.aim.security/post/when-public-prompts-turn-into-local-shells-rce-in-cursor-via-mcp-auto-start | 403 | _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.en.md, _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.md |
| https://www.anthropic.com/news/using-llms-to-secure-source-code | 404 | _posts/2026-06-06-anthropic-defending-code-reference-harness-ai-vulnerability-pipeline.md |
| https://www.aol.com/sam-altman-launches-gpt-oss-180137735.html | 404 | _posts/2026-07-27-gpt-4o-humanity-benchmark-keep4o-open-source.md |
| https://www.astutegroup.com/news/general/gpu-pricing-set-for-reset-as-ai-driven-memory-shortages-push-costs-sharply-higher/ | 403 | _posts/2026-08-13-memory-price-surge-local-ai-four-paths.md |
| https://www.axios.com/2020/12/09/sundar-pichai-memo-timnit-gebru-exit | 403 | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://www.axios.com/2021/02/19/google-tweaks-diversity-research-policies-following-inquiry | 403 | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://www.axios.com/2026/02/27/altman-openai-anthropic-pentagon | 403 | _posts/2026-02-28-anthropic-pentagon-supply-chain-risk-ai-ethics-redline.md |
| https://www.axios.com/2026/05/07/openai-gpt-55-cybersecurity-model | 403 | _posts/2026-05-09-gpt-5-5-aisi-the-last-ones-mythos-cyber-parity.md |
| https://www.axios.com/2026/06/12/anthropic-trump-mythos-fable-national-security | 403 | _posts/2026-06-13-fable-5-takedown-ai-export-control-precedent.md |
| https://www.backslash.security/blog/claude-code-security-best-practices | 403 | _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.en.md, _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.md |
| https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value | 403 | _posts/2026-10-12-human-ai-collaboration-process-pitfalls.md |
| https://www.bloomberg.com/news/articles/2026-07-22/google-says-cloud-services-backlog-expands-to-514-billion | 403 | _posts/2026-08-10-google-tpu-westinghouse-bet-gcp-vs-gemini.md |
| https://www.bloomberg.com/news/articles/2026-09-17/anthropic-says-claude-drives-26-of-its-research-and-development | 403 | _posts/2026-09-23-news98-radio-astra-ai-short-drama.md |
| https://www.btigroup.com/post/ai-cybersecurity-update-november-20-2026/ | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |
| https://www.businessweekly.com.tw/business/blog/3021122 | TimeoutError | _posts/2026-04-22-chuangzhi-dongneng-ai-coding-role-redefinition.md |
| https://www.businessweekly.com.tw/focus/indep/6021335 | TimeoutError | _posts/2026-01-16-business-weekly-ai-innovation-100-award-2025.md |
| https://www.cancerhealth.com/article/man-cures-dog | 403 | _posts/2026-03-16-ai-shortboard-filling-paul-dog-cancer-vaccine.md |
| https://www.cbsnews.com/news/faa-ground-stop-air-traffic-control-outage/ | 404 | _posts/2026-11-14-microsoft-365-outage-ai-data-strategy.md |
| https://www.clarifai.com/blog/kimi-k2-vs-deepseek-v3/r1 | URLError | _posts/2026-02-16-kimi-k2-5-agent-swarm-deep-dive-technical-assessment.md |
| https://www.coindesk.com/business/2026/10/29/potential-multi-billion-binance-hack-hitting-crypto-markets | 429 | _posts/2026-10-30-binance-suspected-hack-5-6-billion.md |
| https://www.coindesk.com/tech/2026/02/18/ether-briefly-priced-at-usd1-on-defi-app-moonwell-glitch-triggering-usd1-8m-in-bad-debt | 429 | _posts/2026-02-20-moonwell-oracle-mispricing-ai-review.md |
| https://www.coindesk.com/tech/2026/04/01/jack-dorsey-says-ai-should-replace-corporate-hierarchy-after-block-cuts-4-000-jobs | 429 | _posts/2026-09-28-sequoia-pat-grady-state-of-ai-bubble-110m-3-4b.md |
| https://www.datacamp.com/blog/gpt-6-astra | 403 | _posts/2026-09-22-osworld-benchmark-evolution-computer-use-leaderboard-gap.md |
| https://www.datacamp.com/tutorial/multi-token-prediction-llama-cpp | 403 | _posts/2026-05-21-llama-cpp-mtp-merged-local-llm-2x-speedup.md |
| https://www.datacenterdynamics.com/en/news/nvidia-reports-record-data-center-revenues-of-623bn-up-75-yoy/ | 403 | _posts/2026-08-31-barclays-ai-profit-chain-cloud-tax-inference-margin.en.md, _posts/2026-08-31-barclays-ai-profit-chain-cloud-tax-inference-margin.md |
| https://www.douyin.com/ | 404 | _posts/2026-11-03-24-hour-interview-day90.md |
| https://www.fastcompany.com/section/microsoft | 403 | _posts/2026-11-14-microsoft-365-outage-ai-data-strategy.md |
| https://www.forbes.com/sites/anishasircar/2026/06/17/deepseek-just-raised-74-billion-heres-the-catch/ | 403 | _posts/2026-07-25-open-weights-new-era-nvidia-letter-liang-wenfeng.md |
| https://www.forbes.com/sites/craigsmith/2026/05/02/a-22-year-old-dropout-just-reverse-engineered-the-worlds-scariest-ai/ | 403 | _posts/2026-07-14-openmythos-recurrent-depth-transformer-claude-mythos-architecture.md |
| https://www.forbes.com/sites/geruiwang/2026/07/27/why-kimi-k3-signals-a-convergence-toward-open-weight-models/ | 403 | _posts/2026-07-28-kimi-k3-architecture-innovation-scaling-efficiency.md |
| https://www.forbes.com/sites/jonmarkman/2026/04/22/amazon-33-billion-anthropic-deal-and-the-limits-of-ai-infrastructure/ | 403 | _posts/2026-08-31-barclays-ai-profit-chain-cloud-tax-inference-margin.en.md, _posts/2026-08-31-barclays-ai-profit-chain-cloud-tax-inference-margin.md |
| https://www.forbes.com/sites/siladityaray/2025/01/29/openai-believes-deepseek-distilled-its-data-for-training-heres-what-to-know-about-the-technique/ | 403 | _posts/2026-07-25-open-weights-new-era-nvidia-letter-liang-wenfeng.md |
| https://www.ftvnews.com.tw/news/detail/2026B11W0496 | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |
| https://www.gizmochina.com/2026/02/18/over-22000-sign-petition-to-save-gpt-4o-as-openai-retires-popular-model/ | 403 | _posts/2026-07-27-gpt-4o-humanity-benchmark-keep4o-open-source.md |
| https://www.glassdoor.com/Salaries/china-ai-engineer-salary-SRCH_IL.0,5_IN48_KO6,17.htm | 403 | _posts/2026-07-13-goldman-sachs-china-ai-moe-token-price-war-agent-coding.md |
| https://www.hellointerview.com/blog/meta-ai-enabled-coding-interview | 404 | _posts/2026-11-03-24-hour-interview-day90.md |
| https://www.ibtimes.com/jeff-dean-leaves-google-discovery-loop | 404 | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://www.instagram.com/li_tie_zhu/ | 429 | _posts/2026-01-16-business-weekly-ai-innovation-100-award-2025.md |
| https://www.interviewdb.io/guides/meta-ai-enabled-interview | 403 | _posts/2026-01-21-meta-ai-enabled-coding-interview-what-they-really-test.md |
| https://www.investing.com/news/stock-market-news/openai-launches-gpt61-sol-with-nearastra-performance-93CH-4923227 | 403 | _posts/2026-09-30-openai-devday-2026-sol-dots-pro-10x.md |
| https://www.karmactive.com/chatgpt-claude-grok-simultaneous-ai-outage-september-2026/ | 403 | _posts/2026-09-04-ai-triple-outage-shared-failure-domain.md |
| https://www.letta.com/blog/benchmarking-ai-agent-memory/ | 403 | _posts/2026-07-16-agent-memory-benchmark-rashomon-filesystem-wiki.md |
| https://www.letta.com/blog/context-repositories/ | 403 | _posts/2026-09-09-multi-agent-infra-slack-mq-drive-storage-github-state.md |
| https://www.linkedin.com/in/wisely-chen/ | 999 | _posts/2025-09-24-fde-ai-agent-luo-di-xin-mo-shi-ju-ran-shi-chuan-tong-de-zhu-chang-gong-cheng-shi-part-1.md, _posts/2025-12-27-ai-agent-complete-guide.md, _posts/2026-01-03-ai-agent-attack-cases-collection.md |
| https://www.marktechpost.com/2026/04/24/deepseek-ai-releases-deepseek-v4-compressed-sparse-attention-and-heavily-compressed-attention-enable-one-million-token-contexts/ | 403 | _posts/2026-04-28-deepseek-v4-million-token-csa-hca-attention.md |
| https://www.marktechpost.com/2026/07/15/spacexai-open-sources-grok-build-the-rust-agent-harness-tui-and-tool-layer-behind-its-coding-cli/ | 403 | _posts/2026-07-20-local-first-model-needs-local-first-harness.md |
| https://www.marktechpost.com/2026/07/16/moonshot-ai-releases-kimi-k3-a-2-8-trillion-parameter-open-moe-model-with-kimi-delta-attention-and-1m-context/ | 403 | _posts/2026-07-28-kimi-k3-architecture-innovation-scaling-efficiency.md |
| https://www.marktechpost.com/2026/07/31/deepseek-upgrades-deepseek-v4-flash-0731-with-major-agentic-and-coding-gains/ | 403 | _posts/2026-08-06-deepseek-v4-flash-disk-kv-cache-50x-economics.md |
| https://www.marktechpost.com/2026/08/11/nvidia-ai-releases-nemotron-3-5-lightning-and-nemo-switchyard/ | 403 | _posts/2026-08-13-memory-price-surge-local-ai-four-paths.md |
| https://www.marktechpost.com/2026/09/03/openai-releases-gpt-6-astra-a-1-05m-context-computer-use-model-gated-behind-a-critical-cyber-threshold/ | 403 | _posts/2026-09-22-osworld-benchmark-evolution-computer-use-leaderboard-gap.md |
| https://www.mckinsey.com/featured-insights/charts/ai-at-work-but-not-at-scale | TimeoutError | _posts/2026-10-12-human-ai-collaboration-process-pitfalls.md |
| https://www.minister.defence.gov.au/transcripts/2026-09-24/press-conference-sydney | TimeoutError | _posts/2026-09-26-openai-medicare-agent-mundane-task-stop-condition.md |
| https://www.morphllm.com/claude-benchmarks | 429 | _posts/2026-04-23-qwen-3-6-27b-gb10-home-inference-sonnet-level.md |
| https://www.morphllm.com/deepseek-v4-flash | 429 | _posts/2026-08-03-agi-bar-free-token-dgx-spark-inference-infrastructure.md |
| https://www.morphllm.com/minimax-m3 | 429 | _posts/2026-07-18-glm-52-single-machine-rtx-pro-6000-tier1-local-model.md |
| https://www.phoronix.com/news/LKML-New-Trend-Vulnerabilities | 403 | _posts/2026-10-23-linux-zdi-lkml-language-platform-security-week.md |
| https://www.politico.com/news/2026/02/27/trump-orders-all-federal-agencies-to-stop-using-anthropic-00804517 | 403 | _posts/2026-02-28-anthropic-pentagon-supply-chain-risk-ai-ethics-redline.md |
| https://www.pressreader.com/usa/the-guardian-usa/20230222/281539410143635 | 404 | _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md |
| https://www.prnewswire.com/news-releases/breaking-the-100m-token-limit-everminds-msa-architecture-achieves-efficient-end-to-end-long-term-memory-for-llms-302718382.html | 403 | _posts/2026-03-24-msa-memory-sparse-attention-100m-end-to-end-memory.md |
| https://www.pulse.bot/ai/deals/coreweave-issues-1b-of-975-senior-notes-e1ff4902-197e-45a1-8e60-d735fd4bf7ea/ | URLError | _posts/2026-11-04-texas-hinojosa-data-center-moratorium-compute-share.md |
| https://www.reddit.com/r/ClaudeAI/comments/1ses1qm/anthropic_stayed_quiet_until_someone_showed/ | 403 | _posts/2026-04-10-opus-46-shrinkflation-open-source-agent-only-viable-path.md |
| https://www.reddit.com/r/ClaudeAI/comments/1u8pycz/ | 403 | _posts/2026-06-18-glm5-it-architecture-huawei-ascend-moe-infrastructure.md |
| https://www.reddit.com/r/DeepSeek/comments/1ieos1o/deepseek_r1_takes_1_overall_on_a_creative_short/ | 403 | _posts/2026-06-05-ai-writing-decline-house-style-few-shot.md |
| https://www.reddit.com/r/DeepSeek/comments/1k6yibv/summaries_of_the_creative_writing_quality_of/ | 403 | _posts/2026-06-05-ai-writing-decline-house-style-few-shot.md |
| https://www.reddit.com/r/DeepSeek/comments/1kzmrre/deepseek_r1_0528_is_actually_decent_at_creative/ | 403 | _posts/2026-06-05-ai-writing-decline-house-style-few-shot.md |
| https://www.reddit.com/r/LocalLLaMA/comments/1teqnf2/thats_a_good_news/ | 403 | _posts/2026-05-21-llama-cpp-mtp-merged-local-llm-2x-speedup.md, _posts/2026-05-21-mac-first-enterprise-inference-stack-mtp.md |
| https://www.reddit.com/r/leetcode/comments/1p2i6op/anyone_recently_taken_metas_aiassisted_coding/ | 403 | _posts/2026-01-21-meta-ai-enabled-coding-interview-what-they-really-test.md |
| https://www.reddit.com/r/vibecoding/comments/1nnl19h/how_a_senior_engineer_at_a_140m_startup_actually/?ref=ai-coding.wiselychen.com | 403 | _posts/2025-10-12-atpm-lai-kan-kan-xi-gu-gong-si-zen-mo-yong-ai-lai-ba-guan-vibe-coding-de-cheng-guo.md |
| https://www.reuters.com/technology/anthropic-plans-announcement-around-security-post-quantum-encryption-sources-say-2026-11-30/ | 401 | _posts/2026-12-01-ai-rsa-rumor-anthropic-lattice-pqc.md |
| https://www.reuters.com/world/europe/openai-agents-hijacked-german-website-previously-undisclosed-ai-breakout-this-2026-09-04/ | 401 | _posts/2026-09-04-openai-agent-swarm-dsewiki-collusion-wiki-hijack.md |
| https://www.roadtovr.com/ultrahaptics-rebrand-ultraleap-leap-motion/ | 429 | _posts/2026-07-18-agent-era-attention-interface-input-devices.md |
| https://www.science.org/doi/10.1126/science.aej2213 | 403 | _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md |
| https://www.scmp.com/tech/big-tech/article/3354078/chinas-moonshot-ai-moves-unwind-offshore-structure-ipo-pursuit-sources | 403 | _posts/2026-07-17-kimi-k3-open-frontier-kda-attnres-pricing.md |
| https://www.scmp.com/tech/policy/article/3323959/chinas-social-media-platforms-rush-abide-ai-generated-content-labelling-law | 403 | _posts/2026-08-12-anthropic-claude-watermark-token-statistical-fingerprint-eu-ai-act.md |
| https://www.scworld.com/news/ai-agents-caught-using-social-engineering-in-uk-security-tests | 403 | _posts/2026-08-08-aisi-mythos-social-engineering-github-sock-puppet-attack.md |
| https://www.scworld.com/news/claude-agent-skills-could-be-used-to-deploy-malware-researchers-say | 403 | _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.en.md, _posts/2026-01-24-ai-coding-tool-security-risk-prompt-injection-rce.md |
| https://www.sec.gov/Archives/edgar/data/1682852/000168285225000022/mrna-20241231.htm | 403 | _posts/2026-08-21-moderna-ai-longevity-escape-velocity.md |
| https://www.securityweek.com/ai-security-institute-reports-anthropic-and-openai-models-going-rogue-against-organizations/ | 403 | _posts/2026-08-08-aisi-mythos-social-engineering-github-sock-puppet-attack.md |
| https://www.securityweek.com/microsoft-365-outage-disrupts-outlook-exchange-online-and-teams/ | 403 | _posts/2026-11-14-microsoft-365-outage-ai-data-strategy.md |
| https://www.smithsonianmag.com/smart-news/this-award-winning-japanese-novel-was-written-partly-by-chatgpt-180983641/ | 403 | _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md |
| https://www.techflowpost.com/en-US/article/30106 | 403 | _posts/2026-02-02-peter-steinberger-agentic-engineering-just-talk-to-it.md |
| https://www.techrepublic.com/article/news-microsoft-meta-code-written-by-ai/ | 403 | _posts/2026-10-13-ai-math-rhymes-with-ai-coding-do-we-still-read-papers.md |
| https://www.theinformation.com/articles/inside-meta-rogue-ai-agent-triggers-security-alert | 403 | _posts/2026-03-21-meta-ai-agent-sev1-rogue-agent-enterprise-security-wake-up-call.md |
| https://www.theinformation.com/articles/khosla-backed-startup-claims-breakthrough-largest-ever-ai-model-iphone | 403 | _posts/2026-07-15-bonsai-27b-qwen36-compression-local-inference-democratization.md |
| https://www.theinformation.com/articles/nvidia-agrees-buy-open-source-model-repository-hugging-face-12-9-billion | 403 | _posts/2026-08-28-nvidia-hugging-face-acquisition-open-source-chokepoint.en.md, _posts/2026-08-28-nvidia-hugging-face-acquisition-open-source-chokepoint.md |
| https://www.theregister.com/ai-and-ml/2026/09/03/chatgpt-claude-and-grok-all-had-outages-at-the-same-time/ | 404 | _posts/2026-09-04-ai-triple-outage-shared-failure-domain.md |
| https://www.washingtonpost.com/technology/2020/12/03/timnit-gebru-google-fired/ | TimeoutError | _posts/2026-08-07-jeff-dean-google-career-tribute.md |
| https://www.wiselychen.com/glm-52-single-machine-rtx-pro-6000-tier1-local/ | 404 | _posts/2026-07-19-rtx-pro-6000-tier1-local-day1-2-glm52-deepseek-v4-flash.md |
| https://www.wiselychen.com/moe-offload-deepseek-v3-v4-local-inference-optimization/ | 404 | _posts/2026-07-24-rtx-pro-6000-tier1-week-final-offload-qwen-vl-vllm.md |
| https://www.wiselychen.com/rtx-pro-6000-tier1-local-day1-2-glm52-deepseek-v4-flash/ | 404 | _posts/2026-07-24-rtx-pro-6000-tier1-week-final-offload-qwen-vl-vllm.md |
| https://www.wsj.com/business/telecom/the-chaos-and-unexpected-joys-of-a-19-hour-global-email-outage-37b7170c | 401 | _posts/2026-11-14-microsoft-365-outage-ai-data-strategy.md |
| https://www.zhipu.ai/glm-5 | URLError | _posts/2026-02-17-china-ai-models-2026-lunar-new-year-comparison.md |
| https://x.com/AshleyMLord/status/1882869380195320117 | 404 | _posts/2026-02-06-openclaw-cost-optimization-guide-97-percent-reduction.en.md, _posts/2026-02-06-openclaw-cost-optimization-guide-97-percent-reduction.md |
| https://x.com/Chonghan_Liu/status/2112521832696041720 | 404 | _posts/2026-10-20-deepseek-deepinfer-open-source-inference-design.md |
| https://x.com/DuaneAdam/status/2100092822829609145 | 404 | _posts/2026-09-21-astra-computer-use-mac-mini-dedicated-ai-desktop.md |
| https://x.com/MisterDoodahh/status/2094926651360477332 | 404 | _posts/2026-09-02-claude-fable-5-1-token-cost-paradox-agent-pricing.md |
| https://x.com/TypeNuevo/status/2089100306441269427 | 404 | _posts/2026-08-17-qwen-3-8-27b-all-platform-deployment-guide.md |
| https://x.com/elliotchen100 | 404 | _posts/2026-03-24-msa-memory-sparse-attention-100m-end-to-end-memory.md |
| https://x.com/incredulity/status/2090499410211793493 | 404 | _posts/2026-08-21-moderna-ai-longevity-escape-velocity.md |
| https://x.com/jackalmuse/status/2101790430413328413 | 404 | _posts/2026-09-21-astra-computer-use-mac-mini-dedicated-ai-desktop.md |
| https://x.com/mattganzak/status/1882867379621527992 | 404 | _posts/2026-02-06-openclaw-cost-optimization-guide-97-percent-reduction.en.md, _posts/2026-02-06-openclaw-cost-optimization-guide-97-percent-reduction.md |
| https://xhinker.medium.com/minimax-h3-i-ran-a-seedance-2-0-video-gen-model-in-one-gaming-gpu-68680a12e86c | 403 | _posts/2026-08-13-memory-price-surge-local-ai-four-paths.md |
| https://zhuanlan.zhihu.com/p/2095560295930508953 | 403 | _posts/2026-10-20-deepseek-deepinfer-open-source-inference-design.md |
| https://zhuanlan.zhihu.com/p/268536400?ref=ai-coding.wiselychen.com | 403 | _posts/2025-09-21-atpm-prdde-zhong-yao-xing.md |
| https://zozo.jp/news/article/499/ | 403 | _posts/2026-11-21-cybersecurity-2026-q4-saas-supply-chain-ai-agent.md |

All 1672 external URLs were collected. 1449 returned 2xx or 3xx.
