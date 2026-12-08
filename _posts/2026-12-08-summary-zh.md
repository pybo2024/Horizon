---
layout: default
title: "Horizon Summary: 2026-12-08 (ZH)"
date: 2026-12-08
lang: zh
---

> 从 89 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [Alpöge 声称证明了 ABC 和 Vojta 等数论核心猜想](#item-tech-news-1) ⭐️ 9.0/10
2. [Zoom 自定义视频 codec 中发现零日远程代码执行漏洞](#item-tech-news-2) ⭐️ 8.0/10
3. [Neural Deformable Optimizer：用于布料模拟的混合学习迭代求解器](#item-tech-news-3) ⭐️ 8.0/10
4. [Linux 内核 4.11 及更高版本存在非特权用户劫持 TCP 端口漏洞](#item-tech-news-4) ⭐️ 8.0/10
5. [Linux 内核存在 21 年之久的 IPv6 漏洞允许绕过防火墙](#item-tech-news-5) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Alpöge 声称证明了 ABC 和 Vojta 等数论核心猜想](https://twitter.com/__alpoge__/status/2130080183470411888) ⭐️ 9.0/10

研究人员 Alpöge 据报道声称已完成了对 ABC 猜想和 Vojta 猜想等数论核心猜想的证明。这一宣称引发了关于数学理论构建及大模型能力边界的广泛关注。

hackernews · magoghm · 12月7日 23:34 · [社区讨论](https://news.ycombinator.com/item?id=50802204)

**「背景」** Vojta 猜想是保罗·沃伊塔（Paul Vojta）于 1987 年提出的一项数论预测，该猜想将代数几何与丢番图逼近联系起来，并包含了 abc 猜想和邦比亚里-兰格（Bombieri-Lang）猜想等多个核心问题。

**「社区讨论」** 社区评论对 Vojta 猜想被攻克感到震惊，并讨论了 AI 在数学理论构建和寻找正确定义方面的能力。部分评论者认为，这类进展展示了下一代预测模型在创造新理论方面的潜力，同时也引发了对未来生物医学或物理学领域突破的猜测。

<details><summary>参考链接</summary>
<ul>
<li>What is Vojta&#x27;s conjecture? The bigger claim behind Levent Alpöge&#x27;s abc announcement</li>

</ul>
</details>

**标签**: `#number theory`, `#mathematics`, `#research`, `#artificial intelligence`

---

<a id="item-tech-news-2"></a>
### [Zoom 自定义视频 codec 中发现零日远程代码执行漏洞](https://mrbruh.com/zoom/) ⭐️ 8.0/10

安全研究员披露了在 Zoom 自定义视频 codec 中发现的一个零日远程代码执行（RCE）漏洞。该漏洞允许攻击者通过潜在的远程攻击向量在目标系统上执行代码，目前暂未提供公开的具体修复补丁或版本细节。

hackernews · mtlynch · 12月8日 01:32 · [社区讨论](https://news.ycombinator.com/item?id=50803168)

**「背景」** 视频会议软件通常会实现自定义的音视频编解码器来优化传输性能和带宽，但这也使其成为逆向工程和寻找底层内存安全漏洞的高价值目标。

**「社区讨论」** 有评论者分享了其使用 Zoom 时遇到的非预期行为，称即使在非管理员账户下，Zoom 也会自动安装每小时运行一次的更新检查计划任务，从而干扰了其他需要严格环境检测的考试软件。

**标签**: `#security`, `#zero-day`, `#remote-code-execution`, `#vulnerability`, `#reverse-engineering`

---

<a id="item-tech-news-3"></a>
### [Neural Deformable Optimizer：用于布料模拟的混合学习迭代求解器](https://zhoujingyu.com/nedo/) ⭐️ 8.0/10

Neural Deformable Optimizer 提出了一种用于高级实时布料模拟的混合方法，利用机器学习来更新迭代求解器中的约束条件。该方法结合了基于物理的约束与机器学习，并展现出能够处理复杂交互（如粉碎玻璃）的出色泛化能力。

hackernews · lnyan · 12月8日 02:03 · [社区讨论](https://news.ycombinator.com/item?id=50803387)

**「背景」** 传统的布料模拟长期以来一直依赖于显式编写物理公式并使用迭代求解器进行计算。随着机器学习的发展，研究人员开始探索将神经网络引入图形学模拟流程中。

**「社区讨论」** 评论者指出该方法采用混合架构，仅使用模型来更新约束而非完全抛弃物理求解器，并对该模型能够泛化到粉碎玻璃等复杂场景感到惊叹。

**标签**: `#artificial intelligence`, `#machine learning`, `#computer graphics`, `#physics simulation`, `#algorithms`

---

<a id="item-tech-news-4"></a>
### [Linux 内核 4.11 及更高版本存在非特权用户劫持 TCP 端口漏洞](https://www.openwall.com/lists/oss-security/2026/12/07/3) ⭐️ 8.0/10

自 Linux 内核 4.11 版本起存在的一个安全漏洞允许非特权用户在特定条件下劫持 TCP 端口。该漏洞在受影响的系统上可能被已获取 shell 的攻击者利用。

hackernews · acossta · 12月7日 21:06 · [社区讨论](https://news.ycombinator.com/item?id=50800677)

**「背景」** Linux 内核在 4.11 版本引入了网络子系统相关改动，此前低权限用户在特定网络绑定场景下的套接字处理逻辑为此类端口劫持漏洞埋下了隐患。

**「社区讨论」** 社区讨论指出，若合法服务支持 IPv6 或受到 1024 以下端口权限检查等限制，则可能不会受到此漏洞影响。评论者还提到，该漏洞可能对堡垒机或跳板机等共享系统构成威胁，且攻击方式可能双向适用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50800677">Unprivileged users can hijack TCP ports on Linux kernels since 4.11</a></li>

</ul>
</details>

**标签**: `#linux kernel`, `#security vulnerability`, `#networking`, `#tcp`

---

<a id="item-tech-news-5"></a>
### [Linux 内核存在 21 年之久的 IPv6 漏洞允许绕过防火墙](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/) ⭐️ 8.0/10

Linux 内核的 IPv6 片段处理机制中被披露存在一个长达 21 年的漏洞，攻击者可借助精心构造的 IPv6 数据包绕过防火墙。该漏洞源于网络栈对 IPv6 片段的处理缺陷，影响多个依赖 Linux 内核的系统及设备。

hackernews · talboren · 12月7日 21:20 · [社区讨论](https://news.ycombinator.com/item?id=50800830)

**「背景」** IPv6 协议允许源主机对数据包进行分片，以便在传输过程中适应不同链路的 MTU 限制。然而，这种由主机端负责分片并在接收端或中间设备进行重组的机制，长期以来在网络协议栈的安全实现中面临复杂的边界条件和校验挑战。

**「社区讨论」** 社区评论指出，IP 分片技术长期以来一直是网络漏洞的重灾区，几乎大多数防火墙绕过问题都与其重组逻辑相关。评论还担忧运行旧版内核的路由器管理界面可能会因此类漏洞而暴露在 IPv6 网络中。

**标签**: `#Linux Kernel`, `#IPv6`, `#Security`, `#Networking`, `#Vulnerabilities`

---