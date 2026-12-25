---
layout: post
title: "2026 的聖誕禮物，跟 2027 的重新規劃"
date: 2026-12-25 18:30:00 +0800
permalink: /macbook-pro-48g-2027-agent-workstation/
description: "今年送自己的聖誕禮物是一台 48GB 的 MacBook Pro。家裡雖已有 RTX 5090，但算力在那裡不代表就在手邊。趁這次換機重新規劃 2027 多機 Agent 工作台：MacBook Pro 當主駕與全雙工語音副駕、舊 Air 跑 SkyDive、Mac mini 管 OpenClaw 知識庫、5090 與獨立 VM 扛重算力，並把 SSD 耗損隔離與三份備份先設好底線。"
categories: [AI 地端部署, AI Agent]
tags: [MacBook Pro, 48GB, 多機架構, AI Agent, SkyDive, OpenClaw, Orca, RTX 5090, Mac mini, 全雙工語音, 2027規劃]
image: /assets/images/macbook-pro-48g-2027-agent-workstation-cover.jpg
image_alt: "2026 年聖誕節剛拆箱的 48GB MacBook Pro 白色原廠外盒近拍，盒面印有深色機身圖樣與 MacBook Pro 字樣"
author: Wisely Chen
---

今年送自己的聖誕禮物，是一台 48GB 的 MacBook Pro。

老實說，我想要的是 64GB，甚至 128GB。但 48GB 是我現在搆得到的，所以目標很簡單：把它用好。

你可能會問，家裡不是已經有一張 RTX 5090 了嗎？

有。但我滑 X 想快速翻譯一段東西的時候，還是卡手卡腳。**算力在那裡，不代表它就在我手邊。**

所以這台 Mac 不只是換電腦，我順便把 2027 的工作台重新排了一次。

---

## 一台電腦，已經不夠用了

我現在同時跑一堆 agent，它們不斷讀、不斷寫，非常傷機器。如果全部塞在主電腦上，第一個被拖垮的就是我自己的工作。

所以我把角色拆開：

* **MacBook Pro（主駕）**：我的 command center。只下指令，重活丟出去。
* **舊的 MacBook Air（副駕）**：跑 SkyDive，聽我的命令，幫我操作電腦。
* **Mac mini**：知識庫的核心，跑 OpenClaw，當主動派工的總管，也即時看著我的環境。
* **RTX 5090**：高算力的工作交給它。
* **幾台 VM 和獨立機器**：跑 Orca 和後面那群 agent。有些要分開放，是因為網域和 VPN 需要特別配置。

為什麼 SkyDive 要獨立一台？因為它會搶螢幕。

就像之前談 [Computer Use 專用機](https://ai-coding.wiselychen.com/astra-computer-use-mac-mini-dedicated-ai-desktop/)時碰到的問題一樣：你在打字，它也要用畫面，**兩個人搶一個方向盤，誰都開不好。**把螢幕讓給獨立的舊 Air，它在旁邊照指令操作，我在主駕專心下決策，兩邊互不干擾。

---

## 雲端 VM 很好，為什麼還要 Mac？

因為現在很多 agent 的東西，就是需要 Mac。

像昨天在[週四 IT 日回顧](https://ai-coding.wiselychen.com/ai-era-review-recreate-all-software/)裡提到的，Mac 的 GUI 天生對 agent 友善，SkyDive 在 Mac 上比較好做，最新的 App 與工具也幾乎都先拿 Mac 當試驗場。

所以分工很清楚：**Mac 負責試新東西，5090 和雲端負責純算力。**

---

## 48GB，是為了一個坐在旁邊的副駕

我真正想在主電腦上養的，是**全雙工的語音模型**：可以邊聽邊講，可以插話，在旁邊即時給我建議，但**不碰我的螢幕**。

我覺得目前市面上的語音轉寫加上工具呼叫，還不夠強。所以我想在本機自己調教看看。

另一個理由是**斷網**。沒有網路的時候，我希望這台電腦自己也能扛下大部分的工作。

**雲端是加分，本機才是底線。**

---

## 大家都在算算力，很少人在算硬碟

這套配置裡，我最在意的反而是兩件很無聊的事：

1. **高耗損的 worker 要隔開。** Agent 一直讀寫，SSD 是會磨損的，不要讓它們跟你最重要的機器綁在一起。
2. **資料備三份：**雲端一份，地端一份，手邊一份。

**機器壞了可以再買，資料沒了就是沒了。**

---

## 這不是成果，是起點

這篇沒有 benchmark，也沒有教學，因為我才剛拆箱。

接下來我會在這台 Mac 上一路調教下去——全雙工、快速翻譯，也想跑跑 [Blender](https://ai-coding.wiselychen.com/rtx-spark-windows-local-ai-blender/)，玩一些有的沒的。結果再一篇一篇補給大家。

我要的不是一台更強的電腦，是一個坐在旁邊的副駕。

聖誕快樂。
