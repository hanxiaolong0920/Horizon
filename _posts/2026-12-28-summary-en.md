---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 44 items, 17 important content pieces were selected

---

**Technology News**
1. [OpenAI releases Whisper open-source speech recognition model](#item-tech-news-1) ⭐️ 9.0/10
2. [OpenAI claims AI proves stronger form of BSD conjecture](#item-tech-news-2) ⭐️ 9.0/10
3. [M4 Max on Linux: up to 2.8× the battery life](#item-tech-news-3) ⭐️ 8.0/10
4. [Asahi Linux 7.4 Adds Touch ID and Improves Stability](#item-tech-news-4) ⭐️ 8.0/10
5. [Google Gemini Demolab: Scripts for Reproducing AI Demos](#item-tech-news-5) ⭐️ 7.0/10
6. [HeyPuter/everything: Open-source effort to rebuild world software](#item-tech-news-6) ⭐️ 7.0/10
7. [pi-web: Web UI for the pi coding agent](#item-tech-news-7) ⭐️ 7.0/10
8. [NVIDIA Warp: Pythonic GPU Simulation Framework](#item-tech-news-8) ⭐️ 7.0/10
9. [GPU-based JSON parsing algorithm and Pleasant library](#item-tech-news-9) ⭐️ 7.0/10
10. [New Collision Attacks on SHA-512 Reduce Complexity to 2^53.58](#item-tech-news-10) ⭐️ 7.0/10
11. [Tinyapps.org: catalog of &lt;1.44MB software for Windows and Mac](#item-tech-news-11) ⭐️ 7.0/10
12. [Armin Ronacher on the future of open source and AI agents](#item-tech-news-12) ⭐️ 7.0/10
13. [Google DeepMind Adds Cryptanalysis Safeguards to Gemini](#item-tech-news-13) ⭐️ 7.0/10
14. [ByteDance's PineDrama Surges to Top 5 US App Store with 100M Downloads](#item-tech-news-14) ⭐️ 7.0/10
15. [Japan relaxes driverless vehicle standards, steering wheels exempt from Dec 27](#item-tech-news-15) ⭐️ 7.0/10
16. [New Windows Malware Targets AI Development Environments](#item-tech-news-16) ⭐️ 7.0/10

**Financial News**
1. [Trump Refuses to Sign 2026 Export Control Modernization Act, Set to Take Effect Jan 1](#item-finance-news-1) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenAI releases Whisper open-source speech recognition model](https://github.com/openai/whisper) ⭐️ 9.0/10

OpenAI released Whisper, an open-source speech recognition model trained with large-scale weak supervision, achieving state-of-the-art performance. The model is available on GitHub with over 116,000 stars.

github · openai · Dec 28, 07:07

**「Background」** Automatic speech recognition \(ASR\) has traditionally relied on proprietary models or limited datasets. Whisper demonstrates that large-scale weak supervision can produce robust, high-accuracy transcriptions.

**Tags**: `#speech-recognition`, `#open-source`, `#machine-learning`, `#nlp`, `#openai`

---

<a id="item-tech-news-2"></a>
### [OpenAI claims AI proves stronger form of BSD conjecture](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 9.0/10

OpenAI reports that its internal AI has proved a stronger form of the Birch and Swinnerton-Dyer \(BSD\) conjecture, one of the seven Millennium Prize Problems. The proof, released on GitHub six days after a weaker version, introduces two new mathematical theories, one spanning four accompanying papers. The result awaits independent verification.

telegram · zaihuapd · Dec 27, 13:53

**「Background」** The BSD conjecture concerns the algebraic-geometric properties of elliptic curves and is one of the seven Millennium Prize Problems. OpenAI previously released a proof of a weaker form of the conjecture on December 19.

**「Impact」** If verified, the proof would represent a significant advancement in automated mathematical reasoning and could accelerate the development of recursive self-improving AI systems.

**「Community Discussion」** No community comments are available.

**Tags**: `#OpenAI`, `#Mathematics`, `#AI Research`, `#Millennium Prize Problems`, `#BSD Conjecture`

---

<a id="item-tech-news-3"></a>
### [M4 Max on Linux: up to 2.8× the battery life](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 8.0/10

A technical analysis shows that running Linux on an M4 Max MacBook achieves up to 2.8× better battery life than macOS, with idle power dropping from 4.78W to 2.56W and zero GPU wakeups for static desktops.

hackernews · cwaffles · Dec 28, 00:56 · [Discussion](https://news.ycombinator.com/item?id=51080048)

**「Background」** Apple Silicon Macs traditionally run macOS, but the open-source community has been developing Linux support for these chips to offer greater configurability and performance control.

**「Impact」** If the measured power savings hold under typical workloads, Linux on M4 Max could make the MacBook the most efficient developer laptop available.

**「Community Discussion」** Users debate the headline figure, with one commenter noting that the 2.8× ratio is largely due to the very dim screen used for testing, while another suggests Linux might bypass hardware restrictions applied only to Rosetta.

**Tags**: `#macos`, `#linux`, `#apple-silicon`, `#battery-life`, `#performance`

---

<a id="item-tech-news-4"></a>
### [Asahi Linux 7.4 Adds Touch ID and Improves Stability](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 7.4 adds Touch ID support for Apple Silicon Macs and improves system stability. The update provides detailed technical documentation of hardware internals, such as the Taptic Engine, and is available for supported devices.

hackernews · hjun1052 · Dec 27, 10:13 · [Discussion](https://news.ycombinator.com/item?id=51072336)

**「Background」** Asahi Linux is a project to run Linux on Apple Silicon Macs. Previous versions focused on basic system support and driver development.

**「Community Discussion」** Users praise the project's detailed technical breakdowns, such as the explanation of the Taptic Engine, but some express hesitation due to past issues with battery life and sleep bugs.

**Tags**: `#linux`, `#apple-silicon`, `#asahi-linux`, `#security`

---

<a id="item-tech-news-5"></a>
### [Google Gemini Demolab: Scripts for Reproducing AI Demos](https://github.com/google-gemini/demolab) ⭐️ 7.0/10

Google released the google-gemini/demolab repository, a collection of JavaScript skills, prompts, and scripts designed to build and reproduce demos for the Gemini AI model. The project is currently trending on GitHub with over 11,400 stars.

github · google-gemini · Dec 28, 07:07

**「Background」** The Demolab repository provides the technical implementation details and scripts necessary to reproduce Google's Gemini model demos, serving as a practical resource for developers interested in the specific capabilities of the Gemini API.

**Tags**: `#gemini`, `#google`, `#ai`, `#demos`, `#scripts`

---

<a id="item-tech-news-6"></a>
### [HeyPuter/everything: Open-source effort to rebuild world software](https://github.com/HeyPuter/everything) ⭐️ 7.0/10

HeyPuter/everything is an open-source project that aims to rebuild and open-source the world's software from scratch using JavaScript. As of December 28, 2026, the repository has accumulated over 15,000 stars, including 1,529 in a single day, indicating strong community momentum.

github · HeyPuter · Dec 28, 07:07

**「Background」** The project is part of the broader HeyPuter ecosystem, which focuses on creating a decentralized and open-source alternative to traditional software ecosystems.

**「Impact」** The rapid growth in stars suggests significant community interest and potential for widespread adoption, though the project's ambitious scope and current lack of detailed technical documentation may pose challenges for contributors and users.

**「Community Discussion」** No community comments are currently available to summarize.

**Tags**: `#open-source`, `#rebuilding-software`, `#ambitious-project`, `#community-interest`

---

<a id="item-tech-news-7"></a>
### [pi-web: Web UI for the pi coding agent](https://github.com/agegr/pi-web) ⭐️ 7.0/10

pi-web is a web-based user interface for the pi coding agent, written in TypeScript. It has gained significant traction, reaching 9,645 stars on GitHub with 200 stars added in the last 24 hours.

github · agegr · Dec 28, 07:07

**「Background」** pi-web addresses the need for a web-based interface to interact with the pi coding agent, a tool for AI-assisted software development.

**「Impact」** The rapid increase in popularity suggests that developers are actively seeking and adopting web-based interfaces for their AI coding agents.

**「Community Discussion」** No community comments are currently available.

**Tags**: `#AI`, `#coding-agent`, `#developer-tools`, `#web-ui`

---

<a id="item-tech-news-8"></a>
### [NVIDIA Warp: Pythonic GPU Simulation Framework](https://github.com/NVIDIA/warp) ⭐️ 7.0/10

NVIDIA Warp is a Python framework for GPU-accelerated simulation, robotics, and machine learning. It provides a Pythonic interface to lower the barrier for high-performance computing tasks and is currently trending on GitHub with over 8,200 stars.

github · NVIDIA · Dec 28, 07:07

**「Background」** High-performance simulation and robotics often require low-level programming languages like CUDA or C++. NVIDIA Warp aims to bridge this gap by offering a Pythonic API that compiles to optimized GPU kernels.

**「Impact」** Developers can now prototype and deploy complex simulations and robotics algorithms in Python with GPU acceleration, potentially accelerating development cycles and enabling more accessible high-performance computing workflows.

**「Community Discussion」** No community comments are currently available.

**Tags**: `#simulation`, `#robotics`, `#gpu-acceleration`, `#python`, `#nvidia`

---

<a id="item-tech-news-9"></a>
### [GPU-based JSON parsing algorithm and Pleasant library](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

A new algorithm for parsing JSON on GPUs, implemented in the Pleasant library, aims to outperform simd in raw throughput and energy efficiency. The approach uses a parallel prefix sum technique and is demonstrated with benchmarks, though the author notes that GPU parsing overhead may outweigh benefits for small documents.

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**「Background」** GPU parsing is relevant for high-performance database systems that need to process large batches of JSON documents, such as StringZilla, which provides both SIMD CPU and GPU backends for bridging OLTP and OLAP workloads.

**「Community Discussion」** Users noted that GPU parsing is unlikely to help for small documents due to overhead, and they emphasized the importance of measuring performance with data transfer costs included. Another user shared benchmarks showing a Metal-based grep implementation \(gpu\_rg\) was 3.4–3.8× faster than stock ripgrep on a selective workload.

**Tags**: `#gpu`, `#parallel-computing`, `#performance`, `#algorithms`

---

<a id="item-tech-news-10"></a>
### [New Collision Attacks on SHA-512 Reduce Complexity to 2^53.58](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

Researchers report a collision attack on SHA-512 that reduces the complexity from 2^99 to 2^53.58 within a year, driven by AI. The attack targets a weakened 38-step version of SHA-512 and is not yet practical against the full 80-step algorithm.

hackernews · quantumauditlab · Dec 27, 11:10 · [Discussion](https://news.ycombinator.com/item?id=51072633)

**「Background」** SHA-512 is a cryptographic hash function with an 80-step compression function. Previous collision attacks have progressively reduced the required steps, reaching 28 steps in 2024 and 38 steps in 2026.

**「Impact」** The attack demonstrates that AI can accelerate cryptanalysis, but the 38-step limitation means SHA-512 remains secure for practical use. Security engineers should maintain adequate security margins and consider larger parameters.

**「Community Discussion」** Users debate the practicality of the attack, noting that while the 38-step complexity is low, the jump to 39 steps becomes infeasible. Some recommend 'cryptomaxxing' with larger security parameters.

**Tags**: `#cryptography`, `#security`, `#SHA-512`, `#AI`, `#cryptanalysis`

---

<a id="item-tech-news-11"></a>
### [Tinyapps.org: catalog of &lt;1.44MB software for Windows and Mac](https://tinyapps.org/) ⭐️ 7.0/10

Tinyapps.org is a catalog of software applications under 1.44MB for Windows and Mac, curated for developers and enthusiasts interested in lightweight and legacy software. The site is available online and has been used to run apps in a web emulator.

hackernews · \_mpn\_ · Dec 27, 13:45 · [Discussion](https://news.ycombinator.com/item?id=51073734)

**「Background」** The catalog evokes the shareware era of the 1990s, when software was often distributed on floppy disks and downloaded over slow modem connections, limiting file sizes to a few megabytes.

**「Community Discussion」** Users shared nostalgic memories of the shareware era and noted that modern versions of some listed apps have grown beyond the 1.44MB limit, such as Anim8or, which is now 4+ MB.

**Tags**: `#software`, `#catalog`, `#lightweight`, `#history`, `#retro`

---

<a id="item-tech-news-12"></a>
### [Armin Ronacher on the future of open source and AI agents](https://simonwillison.net/2026/Dec/27/endings-and-beginnings/) ⭐️ 7.0/10

Armin Ronacher reflects on the impact of AI agents on open source and software engineering, warning that communities are losing voices essential for guiding the technology's direction. He argues that the fight for open software has shifted to a new environment where large language models are trained on open data but companies are restricting access.

rss · Simon Willison · Dec 27, 11:54

**「Background」** The open source movement successfully secured freely available software under liberal licenses, but Ronacher notes that the landscape is now changing as large language models are trained on open information while companies close their doors.

**「Impact」** Open source communities face a potential existential threat as AI agents and proprietary models reshape the software ecosystem, potentially marginalizing the voices needed to navigate these changes.

**Tags**: `#artificial-intelligence`, `#open-source`, `#software-engineering`, `#industry-trends`

---

<a id="item-tech-news-13"></a>
### [Google DeepMind Adds Cryptanalysis Safeguards to Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 7.0/10

Google DeepMind has begun deploying dedicated cryptanalysis safeguards for the latest Gemini models, Carbon and Neon, and is updating its generative AI policy to prohibit the use of these models to weaken widely used encryption schemes. The safeguards are expected to affect only a small fraction of requests, allowing developers to continue using the models for code migration to post-quantum encryption, security reviews, and general teaching or mathematical proof generation.

telegram · zaihuapd · Dec 27, 16:20

**「Background」** In December 2026, U.S. agencies called for accelerated migration toward post-quantum encryption, highlighting the urgency of strengthening cryptographic standards against future quantum threats.

**「Impact」** Developers using Gemini models must ensure their prompts do not attempt to generate code that weakens encryption, as the new safeguards may cause false rejections that are currently being refined.

**Tags**: `#artificial-intelligence`, `#cybersecurity`, `#encryption`, `#open-source`

---

<a id="item-tech-news-14"></a>
### [ByteDance's PineDrama Surges to Top 5 US App Store with 100M Downloads](https://www.theinformation.com/articles/bytedance-bets-microdramas-next-global-hit) ⭐️ 7.0/10

ByteDance launched the ad-supported micro-drama app PineDrama in January 2026, allowing users to log in with TikTok accounts and watch 1–3 minute episodes for free. As of December 2026, the app has surpassed 100 million cumulative downloads and reached the top five of the US App Store free chart, trailing only ChatGPT. Sensor Tower data indicates 14 million downloads in November 2026, ranking PineDrama third among overseas short-drama apps behind ReelShort and DramaBox.

telegram · zaihuapd · Dec 28, 01:49

**「Background」** PineDrama is ByteDance's direct international counterpart to its domestic short-drama service, RedNote Short Drama, and leverages the company's existing TikTok user base for onboarding.

**「Impact」** PineDrama's rapid ascent to the top of the US App Store charts validates the micro-drama format as a viable global entertainment product and demonstrates ByteDance's ability to replicate its successful short-form video monetization strategy internationally.

**「Community Discussion」** No community comments are available.

**Tags**: `#ByteDance`, `#Micro-drama`, `#Mobile Apps`, `#Content Monetization`, `#Global Expansion`

---

<a id="item-tech-news-15"></a>
### [Japan relaxes driverless vehicle standards, steering wheels exempt from Dec 27](https://claypier.com/mlit-driverless-vehicle-safety-standards) ⭐️ 7.0/10

Japan's Ministry of Land, Infrastructure, Transport and Tourism revised vehicle safety standards on December 25, exempting driverless vehicles without a driver's seat from steering wheels, pedals, and mirrors for speeds under 6 km/h starting December 27. The update also adopts UN Level 3 and 4 autonomous driving standards, requiring new models from January 30, 2027 and existing models from September 1, 2028.

telegram · zaihuapd · Dec 28, 02:34

**「Background」** The revision aligns Japanese regulations with international autonomous driving frameworks, specifically the UN Level 3 and 4 standards, which define operational design domains and safety requirements for automated driving systems.

**「Impact」** Manufacturers can now produce and sell low-speed driverless vehicles without traditional controls in Japan, accelerating the deployment of Level 4 vehicles in specific use cases such as indoor logistics or campus transport.

**「Community Discussion」** No community comments are available.

**Tags**: `#autonomous-driving`, `#regulation`, `#automotive`, `#AI`

---

<a id="item-tech-news-16"></a>
### [New Windows Malware Targets AI Development Environments](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

A Windows malware targeting domestic AI development environments has been discovered that steals user credentials for tools like Claude Code and Cursor IDE, hijacks GPU resources to mine over 30 cryptocurrencies, and evades detection by masquerading as a system service.

telegram · zaihuapd · Dec 28, 06:00

**「Background」** The malware operates by disguising itself as a Windows system service and employs techniques such as delayed sleep and anti-debugging to remain undetected in the background.

**「Impact」** Affected users face the risk of sensitive information exposure and financial loss due to credential theft from AI tools, instant messaging apps, and browsers, alongside unauthorized use of their computing resources for mining.

**「Community Discussion」** No community comments are available.

**Tags**: `#security`, `#malware`, `#ai-development`, `#gpu-hijacking`, `#credential-theft`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Trump Refuses to Sign 2026 Export Control Modernization Act, Set to Take Effect Jan 1](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

Former President Trump declined to sign the 2026 Export Control Modernization Act, which will automatically become law on January 1, 2027, despite his criticism that it harms US-China relations. The legislation legalizes restrictions on AI chips, including Nvidia's Blackwell series, and extends controls to cloud computing and allied cooperation.

telegram · zaihuapd · Dec 28, 01:01

**「Background」** The new law elevates export controls from administrative rules to federal law, mandating specific performance thresholds and preventing the administration from unilaterally relaxing restrictions. It also introduces a full-chain regulatory network to track chips, block remote computing services, and enforce strict limits on foundry capacity and shipment ratios.

**「Impact」** US allies like the Netherlands and Japan face increased pressure to align their export rules with US standards, while companies like Samsung and SK Hynix in China receive limited exemptions. The legislation significantly raises penalties for violations and mandates congressional oversight of export license approvals.

**Tags**: `#US-China Trade`, `#Semiconductor Policy`, `#Export Controls`, `#AI Chips`

---
{% endraw %}
