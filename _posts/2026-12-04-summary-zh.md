---
layout: default
title: "Horizon Summary: 2026-12-04 (ZH)"
date: 2026-12-04
lang: zh
---

> 从 66 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [Prelude 9B：欧洲推出完全开源的 9B 语言模型](#item-tech-news-1) ⭐️ 8.0/10
2. [开源权重模型落后闭源模型多远？](#item-tech-news-2) ⭐️ 8.0/10
3. [在单张 RTX 4090 上运行未修改的 DeepSeek-v4.1-Flash](#item-tech-news-3) ⭐️ 8.0/10
4. [Google Chrome 将于 2027 年停止信任 ECDSA P-256 证书](#item-tech-news-4) ⭐️ 8.0/10
5. [Qwen4-35B-A3B 开源大模型发布并引发广泛关注](#item-tech-news-5) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Prelude 9B：欧洲推出完全开源的 9B 语言模型](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 8.0/10

Prelude 9B 是一个全新的欧洲开源语言模型，在 Apache 2.0 许可证下发布。该发布不仅包含基础模型权重，还公开了训练数据、配置代码、中间检查点、W&amp;B 训练日志以及评估结果，实现了全方位的训练透明度。

hackernews · magru · 12月3日 17:32 · [社区讨论](https://news.ycombinator.com/item?id=50749376)

**「背景」** OpenEuroLLM 是一个致力于推动欧洲技术主权和开源人工智能发展的联盟，而 Prelude 9B 是该联盟推出的首个密集型基础语言模型。

**「影响」** 研究人员和开发者能够获得完整的训练透明度与开源代码，用于审查、复现或进一步微调该模型。

**「社区讨论」** 评论者对该模型提供完整的训练代码、数据和日志的真正开源做法表示赞赏，并指出其有助于推动欧洲的技术主权，同时也有人对其资金背景和实际影响力持观望态度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openeurollm.eu/prelude">Prelude 9B - OpenEuroLLM</a></li>
<li><a href="https://openeurollm.eu/blog/prelude-announcement">Prelude 9B: the first open model from OpenEuroLLM</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#llm`, `#european technology`

---

<a id="item-tech-news-2"></a>
### [开源权重模型落后闭源模型多远？](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) ⭐️ 8.0/10

Sebastian Raschka 的分析探讨了当前开源权重 AI 模型与闭源专有模型之间的性能差距与动态变化。该文章评估了两者在基准测试及实际应用中的表现。分析指出虽然闭源实验室拥有硬件与资源的巨大优势，开源模型依然保持了紧密的追赶态势。

hackernews · ModelForge · 12月3日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=50748168)

**「背景」** 长期以来，人工智能领域存在开源权重模型与闭源商业模型性能差距的讨论。闭源模型在算力和资金上占优，而开源模型通过学术界与社区的协作不断缩小这一鸿沟。

**「社区讨论」** 评论者指出开源模型在信息不对称和硬件资源差距的情况下能紧跟步伐令人惊叹，且闭源实验室也经常借鉴开源社区的创新成果。不过，也有观点认为单纯依赖基准测试分数来评估两者的差距意义有限，实际任务中两年前的模型配合正确护栏也可能完全够用。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`

---

<a id="item-tech-news-3"></a>
### [在单张 RTX 4090 上运行未修改的 DeepSeek-v4.1-Flash](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) ⭐️ 8.0/10

该研究探讨了如何在单张 RTX 4090 消费级显卡上，通过高内存卸载技术运行规模庞大的 DeepSeek-v4.1-Flash 模型。相关技术细节和硬件配置引发了社区关于大模型本地推理性能及内存开销的讨论。

hackernews · bobbitybobob · 12月3日 20:30 · [社区讨论](https://news.ycombinator.com/item?id=50751970)

**「背景」** DeepSeek-V4.1-Flash（型号 deepseek-ai/DeepSeek-V4.1-Flash-1017）是一款拥有 7480 亿参数的大规模人工智能模型，官方发布时采用了 FP8 与 MXFP4 权重。

**「社区讨论」** 评论区用户分享了各自在不同硬件（如 AMD 显卡、老旧 Xeon 处理器搭配大容量内存、多卡配置等）上运行大模型的实际体验与推理速度。部分用户指出，极端的内存卸载虽然可行，但也带来了对高配置系统内存或 NVMe 性能的依赖。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090">Unmodified 748B DeepSeek - V 4 . 1 - Flash on one RTX 4090 · Axel Labs</a></li>

</ul>
</details>

**标签**: `#artificial intelligence`, `#hardware`, `#machine learning`, `#inference optimization`

---

<a id="item-tech-news-4"></a>
### [Google Chrome 将于 2027 年停止信任 ECDSA P-256 证书](https://blog.google/security/keeping-https-connections-safe-in-chrome/) ⭐️ 8.0/10

Google 宣布 Chrome 浏览器计划于 2027 年 3 月 15 日起停止信任使用 ECDSA P-256 \(secp256r1\) 密钥的证书颁发机构 \(CA\)。证书链受影响的网站必须在此之前更换证书，否则访问时将遭遇全屏安全警告页面。同日，Mozilla 也宣布 Firefox 将调整相关加密配置以适应后量子密码过渡。

hackernews · arwt · 12月4日 05:16 · [社区讨论](https://news.ycombinator.com/item?id=50756729)

**「背景」** 随着量子计算威胁的迫近和行业向后量子密码学演进，主流浏览器和安全标准正逐步淘汰传统的椭圆曲线密码学配置，以防范未来的计算破解风险。

**「影响」** 依赖 ECDSA P-256 根证书或中间证书的网站管理员必须在 2027 年 3 月前完成证书更新，以避免用户在访问时遭遇浏览器全屏警告并导致业务中断。

**「社区讨论」** 社区讨论集中探讨了此次调整背后的密码学原因，部分评论者推测这可能与 ECC 曲线潜在的安全弱点或向抗量子算法过渡的行业趋势有关。

**标签**: `#cryptography`, `#security`, `#browsers`, `#chrome`, `#post-quantum`

---

<a id="item-tech-news-5"></a>
### [Qwen4-35B-A3B 开源大模型发布并引发广泛关注](https://huggingface.co/Qwen/Qwen4-35B-A3B) ⭐️ 8.0/10

Qwen4-35B-A3B 是新发布的开源人工智能模型，因其模型规模、本地部署能力以及在 Artificial Analysis 评测中的表现而受到软件和机器学习社区的强烈关注。该模型采用 Apache 2.0 许可证授权，其体量使其具备在笔记本电脑等本地硬件上运行的潜力。

hackernews · Philpax · 12月4日 02:12 · [社区讨论](https://news.ycombinator.com/item?id=50755448)

**「背景信息」** Qwen 系列模型此前已凭借多代开源大模型在微调生态和本地部署领域积累了广泛的开发者基础。

**「影响与兼容性」** Unsloth 已提供该模型的量化权重（GGUF 格式）及量化分析图表，方便开发者根据硬件条件选择适合的版本进行下载和本地部署。

**「社区讨论」** 社区用户分享了该模型在特定硬件（如配备 NVFP4 的 RTX-6000 MaxQ）上的吞吐量测试、图像转 HTML 的构建效果以及与其他模型的基准跑分对比，同时指出其在复杂任务中的指令遵循能力仍有提升空间。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#language models`

---