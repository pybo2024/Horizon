---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

> 从 35 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [OpenAI 发布 12 篇模型生成的数学文稿并称已证明 abc 猜想](#item-tech-news-1) ⭐️ 10.0/10
2. [扩展黎曼猜想及数学形式化验证的技术讨论](#item-tech-news-2) ⭐️ 8.0/10
3. [联发科 Wi-Fi 驱动被曝 WPA2/WPA3 认证绕及密钥恢复漏洞](#item-tech-news-3) ⭐️ 8.0/10
4. [Home Assistant 发布 2026.12.2 关键安全更新](#item-tech-news-4) ⭐️ 8.0/10
5. [研究者利用百元 GPU 管道发现阿尔茨海默病论文中广泛存在图像复用](#item-tech-news-5) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenAI 发布 12 篇模型生成的数学文稿并称已证明 abc 猜想](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) ⭐️ 10.0/10

12 月 12 日，OpenAI 在其公开数学仓库中新增了 12 篇由内部模型生成的预印本文稿，宣称已借助 Lean 实现了对 abc 猜想、沙纽尔猜想以及涵盖经典黎曼假设的扩展黎曼假设的形式化证明。目前，麻省理工学院和滑铁卢大学的数学研究人员已独立核验并确认这三项猜想的核心形式化证明通过检查，但部分扩展结论及完整代码库仍有待进一步验证。

hackernews · asdfologist · 12月12日 18:11 · [社区讨论](https://news.ycombinator.com/item?id=50867875)

**「背景」** abc 猜想是数论中的一个核心未解难题，主要探讨整数加法与质数乘法之间的深层联系，而扩展黎曼假设则有助于揭示质数的分布规律。Lean 是一种广泛用于数学定理机器辅助证明的交互式定理证明器（Proof Assistant）。

**「影响」** 此次发布为数论领域几大著名长期猜想提供了由人工智能生成的、经过机器验证的形式化证明代码，标志着自动化数学推理取得了实质性进展。

**「社区讨论」** 评论者指出，这批开源的 Lean 形式化证明总规模约为 10 万行代码（不含 mathlib），其中包括约 2.7 万行的 abc 猜想证明以及约 7 万行的超越数相关证明。此外，社区还关注到该成果与近期其他研究团队利用 AI 求解黎曼相关问题的潜在关联。

**标签**: `#artificial intelligence`, `#mathematics`, `#formal verification`, `#lean`, `#research`

---

<a id="item-tech-news-2"></a>
### [扩展黎曼猜想及数学形式化验证的技术讨论](https://math.mit.edu/~drew/erh/) ⭐️ 8.0/10

社区围绕扩展黎曼猜想的数学探讨及形式化验证展开了高热度讨论。相关内容涉及利用 Lean 等工具进行定理验证的可靠性与方法论，引发了技术人员对自动化与形式化数学证明价值的思考。

hackernews · pelican0 · 12月12日 22:48 · [社区讨论](https://news.ycombinator.com/item?id=50870672)

**「背景」** 广义黎曼猜想（ERH）是黎曼猜想及相关狄利克雷 L 函数、戴德金ζ函数等的重要推广，属于数论中的核心猜想之一。

**「社区讨论」** 评论者 icyfox 指出，相关研究团队针对 Lean 论文的验证流程十分系统化，在通过多个内核验证后可信度极高。同时，verandaguy 质疑这类计算机辅助证明是否能像传统数学证明那样带来深刻的数学直觉和理解，nomilk 和 ks2048 则分别将“Vibe-mathing”与“vibe coding”作类比，并讨论了数学知识库与 AI 参与数学证明的未来趋势。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Extended_Riemann_hypothesis">Extended Riemann hypothesis - Wikipedia</a></li>
<li><a href="https://math.mit.edu/~drew/erh/">The extended Riemann hypothesis - MIT Mathematics</a></li>

</ul>
</details>

**标签**: `#mathematics`, `#research`, `#formal verification`, `#number theory`

---

<a id="item-tech-news-3"></a>
### [联发科 Wi-Fi 驱动被曝 WPA2/WPA3 认证绕及密钥恢复漏洞](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

安全研究人员 Mohammed al-Ramadany 于 2026 年 12 月 12 日披露，联发科（MediaTek）mt\_wifi 驱动程序存在多项严重漏洞。测试表明，攻击者可利用这些漏洞在不提供密码的情况下绕过 WPA2 或 WPA3 网络认证，恢复 WPA3 会话密钥，或在认证前阶段触发拒绝服务导致路由器重启。受影响的硬件包括搭载该驱动的 GL.iNet GL-MT6000 等设备，且当时检查的固件均未修复这些问题。

hackernews · throwaway887228 · 12月12日 17:42 · [社区讨论](https://news.ycombinator.com/item?id=50867581)

**「背景介绍」** Wi-Fi 网络的 WPA2 和 WPA3 协议用于保护无线通信安全，其中 WPA3 引入了 SAE（Simultaneous Authentication of Equals）握手来增强密码安全性。联发科的无线芯片组和驱动程序广泛应用于全球各类消费级路由器及企业级接入点中。

**「影响与建议」** 由于联发科芯片及驱动在各类路由器中极为普及，使用受影响设备的网络管理员和普通用户面临严峻的未授权访问和拒绝服务攻击风险。建议用户密切关注设备厂商发布的固件更新并及时进行升级。

**「社区讨论」** 评论指出联发科芯片组和 SoC 广泛应用于全球各种路由器及 OpenWrt 设备中，因此该漏洞的影响范围十分广泛。还有讨论对比了此前 Broadcom 路由器 Wi-Fi 栈中发现的类似严重漏洞，凸显出无线网络驱动的安全风险问题。

**标签**: `#security`, `#networking`, `#hardware`, `#vulnerabilities`, `#wifi`

---

<a id="item-tech-news-4"></a>
### [Home Assistant 发布 2026.12.2 关键安全更新](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) ⭐️ 8.0/10

Home Assistant 发布了 2026.12.2 版本，以修复一个严重的安全漏洞。该更新针对近期披露的关键安全问题进行了修补，建议所有用户尽快升级。此次版本更新旨在保障智能家居控制系统的安全性，防止潜在的远程安全威胁。

hackernews · coryalthoff · 12月12日 17:04 · [社区讨论](https://news.ycombinator.com/item?id=50867211)

**「背景」** Home Assistant 是一款广泛使用的开源智能家居自动化平台，支持本地控制和多种设备的集成管理。对于此类高权限的智能家居中心软件，及时应用安全更新是防范未授权访问和漏洞利用的关键防线。

**「影响」** 运行受影响版本的用户和管理员应立即将 Home Assistant 升级至 2026.12.2，以避免遭受安全漏洞的潜在威胁。

**「社区讨论」** 社区讨论中，有用户指出升级过程通常十分简便且自带备份，但也有 Docker 用户反馈在跨版本升级后遇到了设备名称丢失的问题。另有用户提到通过 WireGuard 等私有 VPN 访问可以在一定程度上降低安全风险。

**标签**: `#security`, `#home assistant`, `#open source`, `#vulnerability`

---

<a id="item-tech-news-5"></a>
### [研究者利用百元 GPU 管道发现阿尔茨海默病论文中广泛存在图像复用](https://science.caseyhandmer.com/alzheimers/) ⭐️ 8.0/10

研究人员开发了一种成本低于 100 美元且基于单个 GPU 的图像匹配管道，并在几天内揭示了阿尔茨海默病研究论文中广泛存在的图像复用现象。该自动化系统能够跨论文比对图像区域，并识别出经过裁剪、缩放、旋转、镜像、重新着色和对比度反转的相同像素。

hackernews · momentmaker · 12月12日 21:44 · [社区讨论](https://news.ycombinator.com/item?id=50870018)

**「背景」** 科学界长期面临对已发表学术论文中图像篡改和重复使用的审计难题。随着计算机视觉技术和低成本硬件的发展，研究人员开始能够通过自动化工具大规模筛查文献中的图像完整性问题。

**「影响」** 这一低成本筛查方法的实用性引发了社区对学术期刊为何不在每篇投稿中自动运行类似图像检查的质疑，并对科研出版物诚信审查提出了更高要求。

**「社区讨论」** 评论者赞赏了该工作的价值，但有评论指出文章带有明显的 AI 写作痕迹。此外，有学者澄清并指出，个别论文的数据造假并未误导整个阿尔茨海默病研究领域的“淀粉样蛋白假说”，因为该假说得到了大量独立医学研究的证实。

**标签**: `#artificial intelligence`, `#research integrity`, `#machine learning`, `#computer vision`, `#science`

---