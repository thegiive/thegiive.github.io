---
layout: post
title: "RTX Spark 配 Windows，我一直覺得很奇怪。直到昨天。"
date: 2026-12-23 23:30:00 +0800
permalink: /rtx-spark-windows-local-ai-blender/
description: "參加 NVIDIA RTX Spark 合作夥伴大會擺攤與交流後的新體悟：原本覺得地端 AI 跑 Windows 是反潮流，直到看到 Adobe 夥伴現場示範用 Windows RTX Spark 跑地端 Agent 操作 Blender 還能多工流暢，才看懂 128GB 共用記憶體把 AI 搬進創作者日常桌面的真正價值。"
categories: [AI 地端部署, AI 觀點]
tags: [RTX Spark, NVIDIA, Windows, 地端 AI, Blender, Adobe, 128GB 記憶體, AI Agent, 胡嘉璽]
image: /assets/images/rtx-spark-windows-local-ai-blender-cover.png
image_alt: "Wisely Chen 與胡嘉璽老師於 2026 年 12 月 NVIDIA RTX Spark 合作夥伴大會現場的合照"
author: Wisely Chen
---

昨天我們公司受邀去了 NVIDIA 的場子擺攤宣傳產品，讓我對 RTX Spark 怎麼用，有了完全不同的想法。

---

## NVIDIA 場子就是頂，還遇到了胡嘉璽老師

這場是 RTX Spark 合作夥伴大會，現場同業很多，國內幾家鼎鼎有名的代理商也都到了。果然，NVIDIA 的場子就是頂。

我在現場跟幾位 NVIDIA 的同事和合作夥伴，從開源模型聊到推理引擎，再聊到量化，聊得非常開心。也很高興遇到了[胡嘉璽](https://www.facebook.com/profile.php?id=61579313407097&__tn__=-]K*F)老師，聊得很愉快。可惜胡老師演講時，我有客戶交流在身，沒能聽到。

---

## 本來以為 Windows 是反潮流

在這個場子裡，我有一個新的發現。

玩地端 AI 的人都知道，算力和推理引擎這一塊，基本上以 Linux 為主，再來就是這一波新潮的 Mac。這時候端出一台配 Windows 的地端機器，老實說，我原本覺得根本是反潮流。

直到 Adobe 合作夥伴的那一場分享。

他示範怎麼用一台跑 Windows 的 RTX Spark：用 Agent 跑地端模型直接操作 Blender，而且同時還能做其他事，整體依然游刃有餘。

---

## 硬體架構與使用場景，這下全說得通了

從硬體上來看也完全說得通。RTX Spark 的記憶體最大有 128GB，由 CPU 和 GPU 共用，模型和 3D 場景可以放在同一個大池子裡，不需要在主記憶體與顯卡記憶體之間來回搬運。

我這才想通自己原本的盲點：

* **過去的視角**：我是用「架推理伺服器」的角度在看這台機器，站在伺服器角度，當然是 Linux 順手。
* **現場看到的視角**：設計師、創作者每天開的軟體，很多本來就在 Windows 上。與其叫他們搬去 Linux 找 AI，不如讓 AI 搬進他們本來就在用的電腦。

這樣看下來，Windows 就不是反潮流，而是把地端 AI 帶到更多人的桌上。

---

## 出去見世面的好處

這就是出去見世面的好處：你永遠可以透過現場的真實案例，更新自己看事情的角度。

胡老師，下次你的場子，我一定先卡位！
