---
layout: post
title: "Qwen4-35B-A3B 免費提速 30%～40%：12/7 官方低調更新 MTP 權重與實測整理"
date: 2026-12-09 20:15:00 +0800
permalink: /qwen4-35b-a3b-mtp-update-speedup/
description: "Qwen 官方於 2026 年 12 月 7 日低調更新 Qwen4-35B-A3B 的 Multi-Token Prediction（MTP）模組權重。模型文本本體一字未改、輸出品質不受影響，補上新版權重並搭配推論參數 --spec-type draft-mtp --spec-draft-n-max 2 後，在 RTX 5090、Mac M5 Max 與 DGX Spark 上可免費提速 28%～40%。"
categories: [AI 地端部署, AI 工具實測]
tags: [Qwen4, Qwen4-35B-A3B, MTP, Multi-Token Prediction, Unsloth, MLX, RTX 5090, Mac M5 Max, DGX Spark, 地端推論]
image: /assets/images/qwen4-35b-a3b-mtp-update-speedup-cover.png
image_alt: "Hugging Face 上 Qwen/Qwen4-35B-A3B 模型頁面截圖，顯示 2026/12/07 更新 Multi-Token Prediction (MTP) 模組以提升生成速度的官方說明"
author: Wisely Chen
---

Qwen4 35B 的免費加速你知道了嗎？

很多人還不知道，Qwen 官方在 2026 年 12 月 7 日悄悄更新了 `Qwen/Qwen4-35B-A3B` 的新版 **MTP（Multi-Token Prediction）** 權重。模型文本本體一字未改，但補上這次更新並搭配推論引擎優化後，旗艦硬體可以免費提速 **30%～40%**。

![Hugging Face 上 Qwen/Qwen4-35B-A3B 2026/12/07 MTP 更新公告](/assets/images/qwen4-35b-a3b-mtp-update-speedup-cover.png)

## 驗證與參數設定：別用舊檔，甜區設為 2

如果你要在地端驗證這次加速，有兩個關鍵細節要先確認：

1. **檢查下載日期，早於 12 月 7 日請重拉**
   Unsloth 等主流倉庫已經同步更新，但 **12 月 4–6 日下載的舊版 GGUF 仍使用舊解碼頭**。如果你的模型檔早於 12 月 7 日，請直接重新拉取最新版本。
2. **推論參數甜區設為 `2`**
   啟動推論引擎時，加上以下參數提速最穩：

   ```bash
   --spec-type draft-mtp --spec-draft-n-max 2
   ```

   實測將 `--spec-draft-n-max` 設為 `3` 或 `4` 反而更慢，維持在 `2` 是目前最穩定的甜區。

## 社群硬體實測數據

更新 MTP 權重並套用上述參數後，社群在三大主流地端硬體上的實測表現如下：

| 硬體平台 | 實測速度變化 | 加速倍率 |
|---|---|---|
| **RTX 5090** | 174.9 → 224.0 tok/s | 1.28× |
| **Mac M5 Max** | 91.2 → 118.5 tok/s | 寫程式最高 1.40× |
| **DGX Spark** | 62.8 → 81.3 tok/s | 1.29× |

## Mac 玩家避坑提醒

如果你使用 Mac，下載前務必留意倉庫版本：

> **Unsloth 的 34GB `MLX-4bit` 為純文本精簡版，已經移除視覺編碼器（Vision Encoder）與 MTP 頭。**

想要完整吃到這次 MTP 加速或保留多模態能力，下載前請確認清楚該倉庫版本是否包含 MTP 權重。

---

開源就是這麼好玩。別默默地玩，有時候回頭看一下官方的 Model Card 訊息，模型默默地就又免費升級了一次。
