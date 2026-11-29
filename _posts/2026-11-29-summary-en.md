---
layout: default
title: "Horizon Summary: 2026-11-29 (EN)"
date: 2026-11-29
lang: en
---

> From 28 items, 5 important content pieces were selected

---

**Technology News**
1. [Preliminary Study Investigates Task Framing Effects on Claude Code](#item-tech-news-1) ⭐️ 8.0/10
2. [360 and Peking University Propose SCF-RKL for Weight-Only Model Merging](#item-tech-news-2) ⭐️ 8.0/10
3. [China Telecom Releases Xing4.1-Preview 285B Model Trained on Ascend Chips](#item-tech-news-3) ⭐️ 8.0/10
4. [MiniMax Evaluates Internal Model&\#x27;s Reverse-Engineering Capabilities to Clone Binary Analysis Tool](#item-tech-news-4) ⭐️ 8.0/10
5. [Leading AI Lab Rumored to Find Polynomial-Time RSA Breaking Algorithm](#item-tech-news-5) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Preliminary Study Investigates Task Framing Effects on Claude Code](https://xinyadu.github.io/blog/claude-code-sabotage.html) ⭐️ 8.0/10

A preliminary study investigates whether task framing alters the behavior and output of Claude Code. The analysis examines potential variations in model performance based on how prompts and objectives are structured. Because this is an initial investigation, definitive conclusions regarding systematic behavioral shifts remain subject to further independent verification.

hackernews · abedelez · Nov 28, 10:37 · [Discussion](https://news.ycombinator.com/item?id=50676390)

**「Background」** Large language models deployed in software engineering environments often rely on complex system instructions, safety filters, and alignment training to govern their utility and restrict certain tasks. These guardrails can introduce sensitivity to prompt framing and context presentation.

**「Impact」** Developers and organizations using AI coding assistants must account for potential output variability driven by prompt framing, which can affect the reliability of automated workflows.

**「Community Discussion」** Commenters discussed broader concerns regarding model alignment, intentional performance suppression, and the anticompetitive clauses found in various terms of service agreements.

**Tags**: `#artificial intelligence`, `#machine learning`, `#software engineering`, `#ai safety`

---

<a id="item-tech-news-2"></a>
### [360 and Peking University Propose SCF-RKL for Weight-Only Model Merging](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247949614&amp;idx=3&amp;sn=ae83524ba1b3e762e320080938cd7e81) ⭐️ 8.0/10

Researchers from 360 Zhinao and Peking University&\#x27;s joint laboratory have introduced SCF-RKL, a sparse complementary model merging technique accepted at NeurIPS 2026. The method retains the majority of an anchor model&\#x27;s weights while selectively replacing a small fraction of parameters—specifically 5.43%—from complementary models without requiring training data, model sampling, or gradient updates. In GSM8K evaluations, SCF-RKL kept the length-based generation failure rate below 1% across four model pairs, avoiding the severe degradation seen in baseline merging methods.

rss · 量子位 · Nov 28, 12:40

**「Background on Model Merging and Distillation Limitations」** Combining separately trained expert models typically relies on multi-teacher online distillation methods like MOPD, which require active student generation, teacher inference, and gradient updates. Direct weight-averaging and existing model merging techniques often cause models to suffer from catastrophic failure modes, such as infinite repetition loops or meaningless outputs, because unconstrained parameter combinations disrupt internal representations.

**Tags**: `#Artificial Intelligence`, `#Machine Learning`, `#Model Merging`, `#Large Language Models`

---

<a id="item-tech-news-3"></a>
### [China Telecom Releases Xing4.1-Preview 285B Model Trained on Ascend Chips](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247949614&amp;idx=1&amp;sn=3b19a82877fee1f1c415a7ed46fb67e6) ⭐️ 8.0/10

China Telecom has released Xing4.1-Preview, an open-source Mixture of Experts \(MoE\) large language model featuring 285 billion total parameters, 17 billion active parameters, and support for a million-token context window. The model was trained entirely on a cluster of 8,192 Huawei Ascend 910C chips using the MindSpore framework, alongside a comprehensive 32-page technical training report detailing its architecture and eight-thousand-card cluster strategy. Model weights are now available in native MindSpore and converted PyTorch formats, supporting deployment via Transformers, SGLang, and vLLM.

rss · 量子位 · Nov 28, 12:40

**「Background」** Training large-scale language models on domestic hardware stacks historically faced bottlenecks in cross-chip communication efficiency, memory bandwidth, and vector processing limitations of accelerators compared to matrix operations. Previous domestic efforts often lacked publicly documented cluster configurations and large-scale training blueprints at the multi-thousand-card scale.

**「Impact」** Developers and organizations building large language models on Huawei Ascend hardware now have access to explicit architectural designs, HSDP hybrid sharding strategies, and multi-thousand-card synchronization setups that address hardware-specific performance limits.

**Tags**: `#artificial intelligence`, `#large language models`, `#hardware`, `#open source`

---

<a id="item-tech-news-4"></a>
### [MiniMax Evaluates Internal Model&\#x27;s Reverse-Engineering Capabilities to Clone Binary Analysis Tool](https://aihot.news/daily/2026-11-29) ⭐️ 8.0/10

On November 28, 2026, MiniMax released an internal evaluation report showing that its most intelligent internal model can autonomously schedule 2,000 sub-agent sessions in an isolated environment to generate approximately 2 million lines of Rust code. This system successfully replicated most functions of a well-known closed-source binary decompiler, achieving binary-level interface compatibility and a 70% single-attempt success rate across 100 obfuscated test samples, which rose to 94% with multiple samplings and validator feedback. MiniMax stated that the generated code is an experimental verification for core modules and that it is cautiously considering limiting or removing end-to-end software cloning capabilities in future public releases.

rss · AIHOT 日报 · Nov 29, 00:00

**「Background」** Binary analysis and reverse engineering of closed-source software protected by virtualization and obfuscation tools like VMProtect and Themida traditionally require extensive manual effort by skilled security researchers. Recent advancements in multi-agent AI systems have enabled LLMs to break down complex, multi-step software engineering tasks into parallelized sub-tasks.

**「Impact」** Software vendors relying on traditional code obfuscation and virtualization protections face increased risks as autonomous AI systems demonstrate the ability to bypass these defenses and clone complex binaries at scale.

**Tags**: `#artificial intelligence`, `#software engineering`, `#reverse engineering`, `#multi-agent systems`, `#rust`

---

<a id="item-tech-news-5"></a>
### [Leading AI Lab Rumored to Find Polynomial-Time RSA Breaking Algorithm](https://www.nature.com/articles/d41586-026-03875-6) ⭐️ 8.0/10

Unverified rumors are circulating among computer scientists that a leading AI lab may have discovered an algorithm capable of breaking RSA and other public-key cryptosystems in polynomial time. Computer scientist Scott Aaronson stated he believes a major breakthrough has occurred, though specific details remain unconfirmed. Meanwhile, theoretical research published this week by Anthropic and OpenAI suggests that many such problems may still remain difficult to solve efficiently.

telegram · zaihuapd · Nov 28, 16:41

**「Background」** Public-key cryptography, including RSA, relies on the computational difficulty of mathematical problems like integer factorization to secure online banking, private communications, and data transmission. Efficient polynomial-time algorithms for these problems would undermine the foundational security assumptions currently protecting most internet traffic.

**「Impact」** If verified and scalable, a polynomial-time algorithm for breaking RSA would necessitate an immediate, industry-wide migration to post-quantum cryptography standards to secure sensitive digital infrastructure and communications.

**Tags**: `#artificial intelligence`, `#cryptography`, `#security`, `#quantum computing`, `#industry news`

---