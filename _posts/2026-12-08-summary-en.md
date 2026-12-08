---
layout: default
title: "Horizon Summary: 2026-12-08 (EN)"
date: 2026-12-08
lang: en
---

> From 89 items, 5 important content pieces were selected

---

**Technology News**
1. [Alpöge Reports Proofs for ABC, Vojta, and Other Number Theory Conjectures](#item-tech-news-1) ⭐️ 9.0/10
2. [Finding a Zero-Day RCE in Zoom&\#x27;s Custom Video Codec](#item-tech-news-2) ⭐️ 8.0/10
3. [Neural Deformable Optimizer: Learned Iterative Solver for Cloth Simulation](#item-tech-news-3) ⭐️ 8.0/10
4. [Unprivileged Users Can Hijack TCP Ports on Linux Kernels Since 4.11](#item-tech-news-4) ⭐️ 8.0/10
5. [21-Year-Old Linux Kernel Vulnerability Allows Firewall Bypass via Crafted IPv6 Packets](#item-tech-news-5) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Alpöge Reports Proofs for ABC, Vojta, and Other Number Theory Conjectures](https://twitter.com/__alpoge__/status/2130080183470411888) ⭐️ 9.0/10

Mathematician Alpöge has reportedly claimed proofs for major number theory conjectures, including the ABC and Vojta conjectures. The claimed developments have sparked widespread discussion regarding the capability of AI models to engage in mathematical theory building and discovery.

hackernews · magoghm · Dec 7, 23:34 · [Discussion](https://news.ycombinator.com/item?id=50802204)

**「Background」** Proposed by Paul Vojta in 1987, Vojta&\#x27;s conjecture is a sweeping framework in arithmetic geometry that implies many other major number-theory problems, including the abc conjecture and the Bombieri–Lang conjecture.

**「Community Discussion」** Commenters expressed astonishment at the inclusion of the Vojta conjecture, noting its foundational role alongside other major mathematical problems. Participants also debated the broader implications for AI-driven theory building, pointing to recent machine-assisted advances in complexity theory and mathematics.

<details><summary>References</summary>
<ul>
<li>What is Vojta&#x27;s conjecture? The bigger claim behind Levent Alpöge&#x27;s abc announcement</li>

</ul>
</details>

**Tags**: `#number theory`, `#mathematics`, `#research`, `#artificial intelligence`

---

<a id="item-tech-news-2"></a>
### [Finding a Zero-Day RCE in Zoom&\#x27;s Custom Video Codec](https://mrbruh.com/zoom/) ⭐️ 8.0/10

A security researcher published a technical analysis detailing the discovery of a zero-day remote code execution vulnerability located within Zoom&\#x27;s custom video codec. The finding highlights critical security implications stemming from complex, proprietary parsing implementations in widely deployed video conferencing software. Specific exploitation mechanics, patch availability, and affected version ranges depend on the researcher&\#x27;s disclosures and vendor updates.

hackernews · mtlynch · Dec 8, 01:32 · [Discussion](https://news.ycombinator.com/item?id=50803168)

**「Background」** Video conferencing applications often implement proprietary or customized codecs to optimize streaming performance across diverse network conditions. These complex media parsing components handle untrusted input streams at a low level, making them frequent targets for memory corruption and remote code execution vulnerabilities when rigorous bounds checking is absent.

**「Community Discussion」** Commenters shared separate frustrations regarding Zoom&\#x27;s installation behavior, noting that background update tasks can persist and interfere with strict testing environments even when non-administrative users are logged out.

**Tags**: `#security`, `#zero-day`, `#remote-code-execution`, `#vulnerability`, `#reverse-engineering`

---

<a id="item-tech-news-3"></a>
### [Neural Deformable Optimizer: Learned Iterative Solver for Cloth Simulation](https://zhoujingyu.com/nedo/) ⭐️ 8.0/10

Neural Deformable Optimizer introduces a hybrid approach for real-time cloth simulation that combines physics-based solvers with machine learning. Instead of replacing physics entirely, the learned model is used specifically to update constraints within iterative solvers. The method demonstrates generalization capabilities to complex interactions, including smashing glass.

hackernews · lnyan · Dec 8, 02:03 · [Discussion](https://news.ycombinator.com/item?id=50803387)

**「Background」** Traditional cloth simulation relies on hand-coded physics equations and numerical solvers to compute fabric deformations and collisions over time. Recent computer graphics research increasingly explores machine learning techniques to accelerate or approximate these computationally intensive calculations.

**「Community Discussion」** Commenters noted that while the title suggests a fully learned approach, the technique is actually a hybrid that preserves underlying physics solvers by using machine learning only for constraint updates. Participants expressed surprise at the method&\#x27;s ability to generalize to complex scenarios like smashing glass, while questioning the training requirements and runtime constraints.

**Tags**: `#artificial intelligence`, `#machine learning`, `#computer graphics`, `#physics simulation`, `#algorithms`

---

<a id="item-tech-news-4"></a>
### [Unprivileged Users Can Hijack TCP Ports on Linux Kernels Since 4.11](https://www.openwall.com/lists/oss-security/2026/12/07/3) ⭐️ 8.0/10

A security vulnerability affecting Linux kernels since version 4.11 allows unprivileged users to hijack TCP ports under specific conditions. The issue arises from how port binding and dual-stack sockets interact, potentially enabling an attacker with an existing shell to intercept traffic if mitigating conditions like IPv6 support or port privilege checks are absent.

hackernews · acossta · Dec 7, 21:06 · [Discussion](https://news.ycombinator.com/item?id=50800677)

**「Background」** Linux kernels since version 4.11 introduced changes to the network stack&\#x27;s TCP port handling and binding logic that ultimately enabled unprivileged local users to interfere with port binding under specific conditions.

**「Impact」** Systems hosting multiple unprivileged users, such as shared servers or jump boxes, face a risk of local privilege escalation or traffic interception once an attacker gains a local shell.

**「Community Discussion」** Commenters noted that the vulnerability is limited if the legitimate service supports IPv6 or uses privileged ports below 1024, though others pointed out that cross-family binding exploits may still apply. Users also recommended auditing systems and applying the latest kernel updates, while noting that official changelogs regarding the fix are terse.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50800677">Unprivileged users can hijack TCP ports on Linux kernels since 4.11</a></li>

</ul>
</details>

**Tags**: `#linux kernel`, `#security vulnerability`, `#networking`, `#tcp`

---

<a id="item-tech-news-5"></a>
### [21-Year-Old Linux Kernel Vulnerability Allows Firewall Bypass via Crafted IPv6 Packets](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/) ⭐️ 8.0/10

A 21-year-old vulnerability in the Linux kernel&\#x27;s IPv6 fragment handling allows attackers to bypass firewalls by sending crafted packets. The flaw resides in the network stack&\#x27;s packet reassembly and connection tracking mechanisms, potentially exposing management interfaces and internal networks on systems running unpatched kernels.

hackernews · talboren · Dec 7, 21:20 · [Discussion](https://news.ycombinator.com/item?id=50800830)

**「Background」** IP fragmentation allows large packets to be split into smaller pieces before transmission and reassembled at the destination, a process historically prone to security bypasses and handling errors in operating system networking stacks.

**「Community Discussion」** Commenters noted that IP fragmentation remains a persistent source of complex security bugs and firewall bypasses across networking implementations. Participants discussed how host-level fragmentation handling continues to complicate packet inspection and connection tracking.

**Tags**: `#Linux Kernel`, `#IPv6`, `#Security`, `#Networking`, `#Vulnerabilities`

---