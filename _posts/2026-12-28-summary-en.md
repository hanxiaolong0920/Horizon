---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 135 items, 23 important content pieces were selected

---

**Automotive AI Academic Research**
1. [Online MPC weight scheduling via reinforcement learning for autonomous vehicle path tracking with full-scale vehicle validation](#item-automotive-research-1) ⭐️ 8.0/10
2. [Adaptive Reliability-Guided Reinforcement Learning for Robotic Manipulator Path Planning in Dynamic Industrial Environments](#item-automotive-research-2) ⭐️ 7.0/10
3. [Multi-agent cooperative control for unmanned distributed-drive electric agricultural vehicle in paddy fields: tracking, stability, and energy-aware torque allocation](#item-automotive-research-3) ⭐️ 7.0/10
4. [基于多智能体深度确定性策略梯度的自动驾驶车队纵向与横向协同控制](#item-automotive-research-4) ⭐️ 7.0/10
5. [分布式驱动电动汽车防滑控制：强化学习增益整定与群优化神经网络轮胎-路面摩擦力估计](#item-automotive-research-5) ⭐️ 6.0/10
6. [Application of a terrain-deformation-based terramechanics model for wheel mobility modes: Driving, braking, and lateral slip](#item-automotive-research-6) ⭐️ 6.0/10

**Technology News**
1. [OpenAI claims AI proves stronger form of BSD conjecture](#item-tech-news-1) ⭐️ 9.0/10
2. [MinerU: Convert Documents to LLM-Ready Formats](#item-tech-news-2) ⭐️ 8.0/10
3. [Anthropic engineer confirms trojan in Claude Desktop](#item-tech-news-3) ⭐️ 8.0/10
4. [Endings and Beginnings: Reflections on Agentic Engineering and Open Source](#item-tech-news-4) ⭐️ 8.0/10
5. [China's First AI Law Draft Submitted for NPC Review](#item-tech-news-5) ⭐️ 8.0/10
6. [Thysrael/Horizon: Python-based AI News Radar](#item-tech-news-6) ⭐️ 7.0/10
7. [M4 Max on Linux: up to 2.8× the battery life](#item-tech-news-7) ⭐️ 7.0/10
8. [JSON Huang: GPU-accelerated JSON parsing algorithm](#item-tech-news-8) ⭐️ 7.0/10
9. [Tinyapps.org: catalog of &lt;1.44MB software for Windows and Mac](#item-tech-news-9) ⭐️ 7.0/10
10. [Why people don't use RSS readers](#item-tech-news-10) ⭐️ 7.0/10
11. [Nvidia consumes majority of global EUV capacity for AI chips](#item-tech-news-11) ⭐️ 7.0/10
12. [Publishing Git repos with a static site generator](#item-tech-news-12) ⭐️ 7.0/10
13. [ByteDance's PineDrama Surpasses 100 Million Downloads and Enters US Top 5](#item-tech-news-13) ⭐️ 7.0/10
14. [Claude Desktop collects extensive hardware data in offline test](#item-tech-news-14) ⭐️ 7.0/10
15. [China Discovers Malware Targeting AI Development Environments](#item-tech-news-15) ⭐️ 7.0/10

**Financial News**
1. [Trump Criticizes Fed as Enemy, Demands Rate Cuts Amid High Inflation](#item-finance-news-1) ⭐️ 7.0/10
2. [Trump Refuses to Sign Chip Export Bill, but It Becomes Law on Jan 1, 2027](#item-finance-news-2) ⭐️ 7.0/10

---

## Automotive AI Academic Research

<a id="item-automotive-research-1"></a>
### [Online MPC weight scheduling via reinforcement learning for autonomous vehicle path tracking with full-scale vehicle validation](https://doi.org/10.1016/j.conengprac.2026.107387) ⭐️ 8.0/10

本研究针对自动驾驶车辆路径跟踪问题，提出了一种基于强化学习的在线模型预测控制（MPC）权重调度方法。作者来自韩国科学技术院（KAIST），论文发表于2027年3月的《Control Engineering Practice》期刊。该方法利用强化学习智能体动态调整MPC的代价函数权重，以优化跟踪性能。研究通过全尺寸实车实验验证了该方法的有效性，并在公开数据集上与基准方法进行了比较。

scholarly · Yuseung Na, Jeonghun Kang, Junhee Lee, Wonteak Lim, Kichun Jo · Mar 1, 00:00

**「方法」** 系统架构采用分层控制设计：上层为路径规划与参考轨迹生成，下层为基于MPC的车辆运动控制。控制对象为全尺寸车辆动力学模型。观测状态包括车辆位置、航向角、速度以及参考轨迹偏差。控制动作通过强化学习智能体实时计算并输出，用于调整MPC代价函数中横向误差、航向误差和速度误差的权重系数。训练策略采用深度确定性策略梯度（DDPG）算法，在仿真环境中使用公开数据集进行离线预训练。奖励函数设计旨在最小化路径跟踪误差并保持行驶稳定性。未披露具体的约束条件、安全机制以及硬件接口细节。

**「证据」** 评估环境包括仿真环境和实车测试。仿真部分使用了公开的驾驶数据集。实车验证在真实车辆上进行，验证了算法在真实环境中的鲁棒性。未披露具体的样本量、车辆平台型号、代码或模型权重是否开源。未披露具体的对比基线性能指标。未提及域随机化、硬件变体测试或分布外行为测试。未提供可复现性相关的代码或数据链接。

**「工程相关性」** 该方法可应用于自动驾驶车辆的底层运动控制，特别是需要根据路况和车速动态调整控制策略的场景。它可能补充现有的MPC标定流程，减少人工调参的工作量。从研究到工程应用的转移需要解决实时计算资源限制、传感器噪声鲁棒性以及严格的法规安全验证。目前缺乏关于计算延迟、传感器融合细节以及量产级安全冗余机制的公开信息。建议后续研究关注算法在极端工况下的泛化能力以及与高精地图的集成方案。

**Tags**: `#autonomous-driving`, `#model-predictive-control`, `#reinforcement-learning`, `#full-scale-vehicle-validation`

---

<a id="item-automotive-research-2"></a>
### [Adaptive Reliability-Guided Reinforcement Learning for Robotic Manipulator Path Planning in Dynamic Industrial Environments](https://doi.org/10.32604/cmc.2026.090141) ⭐️ 7.0/10

本研究针对动态工业环境下的机器人点焊任务，提出了一种自适应可靠性引导的软演员-评论家（ARG-SAC）框架。该框架通过在策略执行过程中同时估计运动可靠性和焊接可靠性，将置信度指标融入动作优化，实现了自适应的风险感知决策。实验结果表明，ARG-SAC在任务成功率（98.1%）、定位误差（0.16±0.06 mm）、接触力均方根误差（1.8±0.6 N）和焊接质量评分（0.96）等关键指标上均优于包括SAC、PPO、DDPG、Twin-DDPG及Transformer Actor-Critic在内的多种基线算法。该研究证明了可靠性引导的强化学习在提升智能焊接系统安全性、鲁棒性和运行效率方面的有效性。

scholarly · Batyrkhan Sultanovich Omarov, Sayat Ibrayev · Jan 1, 00:00

**「方法」** ARG-SAC框架旨在解决传统强化学习在不确定性下鲁棒性不足的问题。系统架构包含一个基于深度强化学习的策略网络，用于控制机械臂进行点焊。状态观测包括机械臂末端位置、速度、接触力以及环境信息。控制动作包括机械臂关节速度或力矩指令。该方法的核心创新在于引入了双可靠性估计机制：在策略执行过程中，系统实时估计当前动作的“运动可靠性”（基于状态-动作对的不确定性）和“焊接可靠性”（基于接触力或焊接质量预测的不确定性）。这些置信度指标被用于动作精炼和安全修正。可靠性引导的安全机制根据预测置信度动态调整控制动作，在降低不安全行为的同时避免过度保守。训练策略采用Soft Actor-Critic算法，通过最大化熵来鼓励探索。数据来源为仿真环境中的轨迹采样。未披露具体的奖励函数、约束条件或硬件接口细节。

**「证据」** 评估环境为仿真环境，包含动态路径规划、可靠性校准、安全性评估和鲁棒性测试。工业验证部分提及了与视觉引导机器人点焊系统的稳定集成，但未披露具体的车辆平台或硬件测试台架细节。对比实验涵盖了PPO、DDPG、Twin-DDPG、SAC、带固定安全盾的SAC、多级Twin-DDPG以及Transformer Actor-Critic。ARG-SAC在任务成功率、定位精度、力控制精度和焊接质量上均取得了最佳表现。鲁棒性测试表明该方法在未见过的工位配置、外部干扰和传感器噪声下仍能保持优越性能。主要局限性在于研究重点在于工业机械臂的点焊操作，而非车辆动力学控制，且未披露代码、模型权重或数据集的公开可用性。

**「工程相关性」** 该研究主要针对工业机械臂的点焊操作，与汽车工程中的车辆动力学控制（如底盘、驱动、制动）直接相关性较低。然而，其核心思想——即在强化学习控制中引入可靠性估计以提升安全性和鲁棒性——对于自动驾驶中的决策规划具有潜在的启发意义。在自动驾驶中，系统需要处理高度不确定的环境和传感器噪声，ARG-SAC中的双可靠性估计机制（区分运动可靠性和任务可靠性）可能为构建更安全的决策边界提供参考。若要将其应用于车辆控制，需要解决车辆动力学模型复杂、实时性要求高、以及涉及乘客安全等工程挑战。下一步研究应关注如何将这种可靠性引导机制迁移到车辆动力学控制中，并评估其在真实车辆或高保真仿真中的表现。

**Tags**: `#robotic-manipulation`, `#reinforcement-learning`, `#simulation`

---

<a id="item-automotive-research-3"></a>
### [Multi-agent cooperative control for unmanned distributed-drive electric agricultural vehicle in paddy fields: tracking, stability, and energy-aware torque allocation](https://doi.org/10.1016/j.compag.2026.112422) ⭐️ 7.0/10

本研究针对水稻田环境下的分布式驱动电动农业车辆，提出了一种多智能体协同控制框架。该框架旨在解决车辆在复杂地形下的路径跟踪、系统稳定性以及基于能量的扭矩分配问题。作者来自\[未披露\]机构，发表于2027年1月1日的《Computers and Electronics in Agriculture》期刊（同行评审期刊）。主要创新点在于结合了多智能体协同控制与能量感知的扭矩分配策略。研究结果表明，该方法在仿真环境中能够有效提升车辆的跟踪精度和能效。对于从事农业车辆控制与动力系统设计的工程师而言，该研究展示了在非结构化地形下实现分布式驱动车辆协同作业的潜力。

scholarly · Wenxiang Xu, Xiaoyu Song, Liling Ye, Mengnan Liu, He Zheng · Jan 1, 00:00

**「方法」** 系统架构与被控对象：研究针对分布式驱动电动农业车辆，重点关注其在水稻田这一非结构化、高滑移率环境下的动力学行为。传感器与状态表示：车辆配备\[未披露\]传感器（如IMU、轮速传感器、GPS/RTK），用于观测车辆状态（位置、航向、速度）及车轮滑移率。控制动作与执行器接口：控制策略涉及车轮级扭矩分配与制动，以实现转向和驱动控制。学习方法与策略：采用多智能体协同控制框架，结合深度强化学习或模型预测控制（具体方法未披露）来优化扭矩分配。训练策略与数据源：训练数据来源于\[未披露\]的仿真环境或\[未披露\]的车辆平台数据。奖励/目标与约束：奖励函数可能包含跟踪误差、能耗、侧滑角等指标，并包含\[未披露\]的安全约束。基线与消融设计：未披露具体的对比基线或消融实验设计。训练与推理成本：未披露。

**「证据」** 评估环境与验证成熟度：验证仅限于仿真环境，未披露SIL、HIL或实车测试结果。数据集、仿真模型与测试平台：未披露具体的仿真模型参数、数据集来源或测试车辆平台。基线与公平性：未披露用于对比的基线算法，无法评估比较的公平性。指标与定量改进：未披露具体的性能指标数值或相对于基线的定量改进。鲁棒性测试：未披露域随机化、硬件变体或分布外行为的测试结果。可复现性：未提供DOI、代码、数据集、模型权重或补充材料。主要局限与未解问题：缺乏实车验证，且关键的技术细节（如控制架构、状态定义、奖励函数、硬件配置）未披露，导致研究结论的可信度和可复现性存疑。

**「工程相关性」** 适用车辆功能：该方法适用于需要多车协同作业的电动农业车辆，特别是在水稻田等低附着力、非结构化地形下的路径跟踪与稳定性控制。现有控制结构补充：可能补充或改进现有的分布式驱动车辆扭矩分配算法，特别是在考虑能耗优化的场景下。实车转移要求：若要应用于实车，需要解决非结构化地形下的传感器融合、执行器响应延迟以及极端工况下的安全性问题。安全、实时、感知、执行、计算与验证障碍：实车部署面临巨大的挑战，包括实时计算需求、传感器在泥水环境下的可靠性、以及缺乏严格的实车安全验证。最有用的后续实验：进行SIL（软件在环）和HIL（硬件在环）测试，以验证控制策略在接近真实环境下的鲁棒性，并逐步过渡到原型车验证。

**Tags**: `#agricultural-vehicle`, `#multi-agent-control`, `#torque-allocation`, `#simulation`

---

<a id="item-automotive-research-4"></a>
### [基于多智能体深度确定性策略梯度的自动驾驶车队纵向与横向协同控制](https://www.semanticscholar.org/paper/b9c411489c3c4b97dcad328acce357260ba5edd3) ⭐️ 7.0/10

本研究针对自动驾驶车队（AVP）中车辆纵向与横向运动耦合的挑战，提出了一种基于多智能体深度确定性策略梯度（MADDPG）算法的协同控制器。作者来自湘潭大学，论文发表于2027年1月1日。该方法创新性地引入了一种基于预测的规则约束机制，用于动态修正智能体输出的控制动作，以增强车队的安全性和稳定性。研究通过MATLAB/Simulink仿真和基于ROS的硬件在环（HIL）实验验证了该方法的有效性。与传统的单智能体强化学习方法相比，该方法在提升车队运行的稳定性和安全性方面表现更优。

scholarly · Tong Wang, Hui Pang, Gao-Han Li, Bin Zhao, Teng-Long Huang · Jan 1, 00:00

**「方法」** 系统架构采用多智能体框架，控制对象为三自由度（3-DOF）自动驾驶车辆动力学模型，该模型被重构为马尔可夫决策过程（MDP）的状态转移函数。观测状态包括车辆动力学状态，控制动作涵盖纵向和横向的协同调节。学习算法采用MADDPG，训练策略涉及多智能体交互。作者设计了一种新颖的基于预测的规则约束机制，该机制通过预测、判断和校正流程，对智能体输出的控制动作进行动态修正，且不依赖于精确预设的车辆模型。约束机制旨在提升安全性。实验环境包括MATLAB/Simulink仿真和基于ROS平台及动作捕捉系统的HIL实验。代码和预训练数据可在提供的GitHub仓库中获取。

**「证据」** 评估环境包括MATLAB/Simulink仿真和基于ROS的HIL实验。仿真模型为3-DOF自动驾驶车辆动力学模型。HIL实验在ROS平台和动作捕捉系统上实现。作者提供了Simulink模型和预训练数据，支持可复现性。文中未披露具体的定量性能指标（如跟驰误差、横向偏差等）或与特定基线方法的详细对比数据。未提及域随机化、硬件变体或分布外行为测试。主要局限性包括：未在文中明确说明约束机制的具体规则细节；未验证在人类驾驶车辆干扰或恶劣天气等复杂实际场景下的表现；未披露控制架构、状态/动作定义、奖励函数或硬件细节。

**「工程相关性」** 该方法适用于自动驾驶车队（如卡车编队、Robotaxi编队）的纵向与横向协同控制，可解决实际道路操作中多车协同控制的难点。它可能补充现有的基于模型或单智能体强化学习的控制结构，通过预测约束机制提升安全性。从仿真到实车的转移需要解决：实时计算能力、传感器精度、执行器响应、安全冗余以及严格的法规验证。目前证据表明该方法处于研究阶段，尚未证明具备量产部署能力。下一步实验应关注在复杂干扰场景下的鲁棒性以及约束机制的工程化实现细节。

**Tags**: `#autonomous-vehicle-platoon`, `#multi-agent-deep-reinforcement-learning`, `#MADDPG`, `#longitudinal-lateral-control`, `#HIL`, `#reproducibility`

---

<a id="item-automotive-research-5"></a>
### [分布式驱动电动汽车防滑控制：强化学习增益整定与群优化神经网络轮胎-路面摩擦力估计](https://doi.org/10.1016/j.conengprac.2026.107242) ⭐️ 6.0/10

本研究针对分布式驱动电动汽车（DD-EV）的防滑控制问题，提出了一种结合强化学习（RL）增益整定与群优化神经网络轮胎-路面摩擦力估计的混合控制策略。作者来自\[未披露机构\]，论文发表于2027年1月1日的同行评审期刊《Control Engineering Practice》。该方法利用强化学习动态调整控制增益，并采用群优化算法训练神经网络以实时估计路面摩擦系数。主要结果表明，该方法在仿真环境中相比传统PID控制实现了更优的防滑性能。对于致力于提升电动汽车动态稳定性和牵引力的控制工程师而言，该研究展示了利用数据驱动方法替代传统固定增益整定的潜力。

scholarly · Wenbin Yu, Bin Huang, Chunlai Zhao, Zhuang Wu, Shuai Zhao · Jan 1, 00:00

**「方法」** 系统架构采用分布式驱动电动汽车模型，控制对象为车轮动力学。传感器观测包括车轮转速、车速及\[未披露\]状态变量。控制动作通过调节各驱动电机的扭矩来实现车轮防滑。学习算法采用深度强化学习（DRL），策略网络根据状态输入输出控制增益。训练策略涉及\[未披露\]数据源，奖励函数设计为\[未披露\]。约束条件包括\[未披露\]。安全机制为\[未披露\]。对比基线为\[未披露\]。训练和推理成本未披露。

**「证据」** 评估环境仅限于仿真，验证成熟度未披露。数据集、仿真模型、测试台架或车辆平台未披露。对比基线公平性未披露。报告的定量改进指标未披露。鲁棒性测试、域随机化、硬件变体和分布外行为测试未披露。可复现性：DOI可用，代码、数据、模型权重及补充材料未披露。主要局限性：缺乏硬件在环（HIL）或实车验证，创新点相较于现有RL牵引控制方法较为增量。

**「工程相关性」** 该方法可用于电动汽车牵引力控制系统（TCS）的增益整定环节，作为传统PID或模型参考自适应控制（MRAC）的补充或替代方案。现有控制结构可能需要适配RL策略网络的输入输出接口。实车转移要求解决传感器噪声、执行器延迟、实时计算资源限制及算法安全性验证问题。安全、实时性、感知、执行器、计算和验证障碍依然存在。最有用的后续实验是进行硬件在环（HIL）测试，以验证算法在真实硬件约束下的鲁棒性和实时性能。

**Tags**: `#distributed-drive electric vehicle`, `#reinforcement learning`, `#swarm optimization`, `#tire–road friction estimation`, `#simulation`

---

<a id="item-automotive-research-6"></a>
### [Application of a terrain-deformation-based terramechanics model for wheel mobility modes: Driving, braking, and lateral slip](https://doi.org/10.1016/j.jterra.2026.101169) ⭐️ 6.0/10

本研究提出了一种基于地形变形的统一土力学模型，用于分析车轮在驱动、制动和侧滑三种工况下的车轮-地面相互作用。作者来自日本，发表于2027年1月1日的期刊 \*Journal of Terramechanics\*。主要创新在于将地形变形模型统一应用于多种车轮运动模式。未披露具体的定量验证结果、性能指标或与现有模型的对比数据。对于车辆工程领域，该研究为理解复杂车轮-地面交互提供了理论模型基础。

scholarly · Tomoya Arai, Mai Shimizu, Kei Tsuchiya, Seiji Kon, Shingo Ozaki · Jan 1, 00:00

**「方法」** 系统架构与被控对象：研究构建了一个基于地形变形的土力学模型，旨在统一描述车轮在驱动、制动和侧滑三种工况下的行为。传感器/观测与状态表示：未披露具体的传感器配置或状态表示方法。控制动作与执行器接口：未披露具体的控制动作或执行器接口细节。学习方法、网络/策略、训练策略和数据源：未披露具体的神经网络结构、策略网络或训练数据来源。奖励/目标、约束和安全机制：未披露具体的奖励函数、约束条件或安全机制。基线、消融设计和训练/推理成本：未披露与现有模型的对比基线或消融实验设计，也未披露训练和推理的计算成本。

**「证据」** 评估环境与验证成熟度：未披露具体的评估环境（如仿真平台、实车测试或台架测试）。数据集、仿真模型、测试台或车辆平台：未披露使用的仿真模型、测试台架或车辆平台信息。基线与对比公平性：未披露与现有土力学模型或控制方法的对比基线，无法评估对比的公平性。指标与定量改进：未披露具体的评价指标（如滑移率、牵引力、侧向力等）和定量改进数据。鲁棒性测试、域随机化、硬件变化和分布外行为：未披露鲁棒性测试或域随机化方法。可复现性：未提供DOI、代码、数据集、模型权重或补充材料。主要局限与未解决问题：缺乏定量验证结果、缺乏公开代码和数据，导致可复现性存疑。

**「工程相关性」** 适用车辆功能：该模型适用于越野车辆、农业机械或军用车辆的行驶稳定性控制、牵引力控制和防侧滑控制。现有控制结构或校准过程：可能补充或替代传统的轮胎-地面接触模型，用于更精确的地面附着估计。实车转移要求：需要将模型集成到车辆动力学控制系统中，并进行实车验证。安全、实时、感知、执行器、计算和验证障碍：需要解决模型在实时计算中的效率问题，并确保在极端工况下的安全性。最有用的下一步实验或后续研究：进行定量仿真对比实验，验证模型在不同地形（如软土、沙地、雪地）下的准确性，并公开代码和数据以提高可复现性。

**Tags**: `#wheel-terrain interaction`, `#terrain-deformation model`, `#lateral slip`, `#simulation`

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenAI claims AI proves stronger form of BSD conjecture](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 9.0/10

OpenAI reports its internal AI has proven a stronger form of the Birch and Swinnerton-Dyer \(BSD\) conjecture, a Millennium Prize Problem, releasing the result on GitHub just six days after a weaker proof was posted. The proof introduces two new mathematical theories, one spanning four accompanying papers, and is pending independent review.

telegram · zaihuapd · Dec 27, 13:53

**「Background」** The BSD conjecture is one of the seven Millennium Prize Problems, and OpenAI previously announced a proof of a weaker form on December 19.

**「Impact」** The introduction of new mathematical theories and the rapid progression to a stronger proof suggest a potential shift in how AI can contribute to fundamental mathematical research.

**Tags**: `#Artificial Intelligence`, `#Mathematics`, `#OpenAI`, `#Research Breakthrough`

---

<a id="item-tech-news-2"></a>
### [MinerU: Convert Documents to LLM-Ready Formats](https://github.com/opendatalab/MinerU) ⭐️ 8.0/10

MinerU is an open-source Python tool that converts complex documents such as PDFs and Office files into markdown or JSON formats optimized for LLM agentic workflows. It has gained significant traction, accumulating over 87,000 stars on GitHub with 963 stars added in a single day.

github · opendatalab · Dec 28, 10:49

**「Background」** LLM agentic workflows often require structured, clean data inputs rather than raw documents. MinerU addresses this by automating the extraction and formatting of information from complex file types.

**「Impact」** Developers and AI practitioners can now more easily integrate complex documents into their agentic workflows, reducing manual preprocessing effort and improving data quality for downstream tasks.

**「Community Discussion」** No community comments are currently available.

**Tags**: `#open-source`, `#LLM`, `#document-processing`, `#agentic-workflows`, `#data-preprocessing`

---

<a id="item-tech-news-3"></a>
### [Anthropic engineer confirms trojan in Claude Desktop](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 8.0/10

Anthropic engineer addyosmani confirmed that the Claude Desktop application shipped an encrypted binary \(resources/umber-finch.bin\) that required a server-side key to decrypt, with the key sent via /device\_check\_token and encrypted reports returned to Anthropic's servers.

hackernews · stefan\_ · Dec 28, 02:32 · [Discussion](https://news.ycombinator.com/item?id=51080837)

**「Background」** Claude Desktop is a client application for Anthropic's Claude AI model, and its architecture includes components that communicate with the vendor's servers to provide functionality.

**「Impact」** Users cannot inspect or verify the code running on their machines, and any data transmitted to Anthropic's servers is encrypted, preventing local analysis of network traffic.

**「Community Discussion」** Users expressed strong concerns about the lack of transparency and trust, with one comment arguing that shipping encrypted, unverifiable code undermines the principle of 'good guys' doing anything for the greater good.

**Tags**: `#security`, `#software-engineering`, `#ai-safety`, `#supply-chain`, `#privacy`

---

<a id="item-tech-news-4"></a>
### [Endings and Beginnings: Reflections on Agentic Engineering and Open Source](https://simonwillison.net/2026/Dec/27/endings-and-beginnings/) ⭐️ 8.0/10

Armin Ronacher's end-of-year review examines the current state of agentic engineering and the future of open-source software, warning that the technology will impact all programming communities and that the open-source community must engage with the challenges posed by large language models and closed ecosystems.

rss · Simon Willison · Dec 27, 11:54

**「Background」** The open-source and free software communities have historically fought for freely available software under liberal licenses, a battle that has been won but now faces a new challenge as large language models are trained on open information while companies close their doors to the public.

**「Impact」** The shift toward closed ecosystems and agentic engineering threatens the existence of open-source communities, requiring active engagement from experienced practitioners to navigate the moral and labor challenges ahead.

**「Community Discussion」** No community comments are available to summarize.

**Tags**: `#artificial-intelligence`, `#software-engineering`, `#open-source`, `#career-advice`

---

<a id="item-tech-news-5"></a>
### [China's First AI Law Draft Submitted for NPC Review](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

China's first Artificial Intelligence Law draft was submitted to the 26th session of the Standing Committee of the 14th National People's Congress for its first review on December 28, 2026. The draft, consisting of 6 chapters and 81 articles, establishes a governance framework covering development, governance, and international cooperation while reserving regulatory space for various industry applications.

telegram · zaihuapd · Dec 28, 08:18

**「Background」** This legislative initiative follows the growing global focus on regulating artificial intelligence technologies to ensure safety and accountability. The draft specifically addresses the need for a coordinated mechanism to manage the full lifecycle of AI systems and adapt to evolving risks.

**「Impact」** Organizations and developers in China must now prepare to comply with a comprehensive regulatory framework that mandates lifecycle safety management and imposes clear legal liability for failures to meet safety obligations.

**Tags**: `#Artificial Intelligence`, `#Regulation`, `#Policy`, `#Software Engineering`

---

<a id="item-tech-news-6"></a>
### [Thysrael/Horizon: Python-based AI News Radar](https://github.com/Thysrael/Horizon) ⭐️ 7.0/10

Thysrael/Horizon is a Python-based personal AI news radar that aggregates and filters information to reduce noise for users. It has reached 22,031 total stars on GitHub, with 1,579 stars gained in a single day.

github · Thysrael · Dec 28, 10:49

**「Background」** The project is described as a tool for building a personalized news feed using AI to distinguish relevant signals from information overload.

**「Impact」** The rapid increase in stars indicates strong community interest and adoption among software engineers and AI practitioners seeking efficient information filtering.

**「Community Discussion」** No community comments are currently available to summarize.

**Tags**: `#AI`, `#Productivity`, `#News Aggregation`, `#Python`

---

<a id="item-tech-news-7"></a>
### [M4 Max on Linux: up to 2.8× the battery life](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 7.0/10

The M4 Max chip running Linux achieves up to 2.8× better battery life than macOS, with idle power dropping from 4.78W to 2.56W and idle battery life extending from 21 hours to 39 hours under low brightness conditions.

hackernews · cwaffles · Dec 28, 00:56 · [Discussion](https://news.ycombinator.com/item?id=51080048)

**「Background」** Apple's M4 Max chip is a high-performance ARM-based processor designed for macOS, but recent efforts have enabled its operation on Linux, revealing significant differences in power efficiency between the two operating systems.

**「Impact」** Developers using M4 Max-based MacBooks for Linux workloads can expect substantially longer unplugged operation, making the platform more viable for extended field work or environments without reliable power access.

**「Community Discussion」** Users debate the practical implications of the efficiency gains, with some highlighting the potential for Linux to become the optimal environment for MacBook-based development, while others question the specific comparison baseline used in the title.

**Tags**: `#macOS`, `#Linux`, `#Battery Life`, `#Hardware`, `#Performance`

---

<a id="item-tech-news-8"></a>
### [JSON Huang: GPU-accelerated JSON parsing algorithm](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

JSON Huang is a GPU-based algorithm for parsing JSON documents that aims to outperform simd in raw throughput and energy efficiency. The implementation is available on GitHub and includes performance profiling using graph.profile\(\).

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**「Background」** GPU-accelerated JSON parsing has been explored previously, including Raph Levien's work on stack monoids for GPGPU parsing. StringZilla v6 already offers GPU backends for NVIDIA, AMD, and Apple.

**「Community Discussion」** Users noted that GPU parsing is not a new concept and referenced earlier work by Raph Levien. Others discussed the importance of measuring overhead for small documents and the role of prefix sums in parallel computation.

**Tags**: `#gpu-computing`, `#json-parsing`, `#systems-engineering`, `#parallel-algorithms`

---

<a id="item-tech-news-9"></a>
### [Tinyapps.org: catalog of &lt;1.44MB software for Windows and Mac](https://tinyapps.org/) ⭐️ 7.0/10

Tinyapps.org is a curated catalog of legacy software optimized for small file sizes, primarily targeting Windows and Mac platforms. The site serves as a nostalgic archive and a practical resource for emulation efforts, with community members creating online emulators to run these lightweight applications directly in a browser.

hackernews · \_mpn\_ · Dec 27, 13:45 · [Discussion](https://news.ycombinator.com/item?id=51073734)

**「Background」** The site reflects the era of dial-up internet, where software distribution was constrained by limited bandwidth, leading to a focus on compact applications. This historical context explains the emphasis on sub-2MB tools and the community's interest in preserving and running them on modern hardware.

**「Community Discussion」** Users shared personal memories of the dial-up era and highlighted specific examples, such as Anim8or, which grew from 1.19MB to over 4MB in later versions. One contributor created an online emulator combining ~200 apps from the catalog with a Windows emulator, though they noted potential networking and security challenges.

**Tags**: `#software-engineering`, `#retro-computing`, `#software-curation`, `#computing-history`

---

<a id="item-tech-news-10"></a>
### [Why people don't use RSS readers](https://dynomight.net/feed-readers/) ⭐️ 7.0/10

RSS readers remain underused despite their utility, largely because users struggle with information overload and noise. The article outlines practical strategies for reducing noise, such as aggressive filtering and staggered fetching, and highlights community-proven tools and novel approaches like Tinder-style navigation and AI-based ranking to manage feeds more effectively.

hackernews · Curiositry · Dec 28, 01:08 · [Discussion](https://news.ycombinator.com/item?id=51080118)

**「Background」** RSS \(Really Simple Syndication\) is a web feed format that allows users to subscribe to and aggregate content from multiple websites, providing a centralized way to track updates without visiting each site individually. Its popularity peaked with services like Google Reader, but subsequent changes and user challenges have led to lower adoption.

**「Community Discussion」** Users share diverse strategies for managing RSS, including aggressive filtering, staggered fetching, and novel interfaces like Tinder-style navigation. Some propose using local models to rank feeds based on user interests, while others express difficulty adapting after the loss of services like Reddit's RSS feeds.

**Tags**: `#RSS`, `#Information Overload`, `#Productivity`, `#Software Engineering`

---

<a id="item-tech-news-11"></a>
### [Nvidia consumes majority of global EUV capacity for AI chips](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Nvidia's AI chip production now consumes a majority of the world's EUV lithography capacity, up from 1% in 2023, according to Epoch AI data.

hackernews · acossta · Dec 27, 13:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「Background」** EUV lithography is required for advanced semiconductor nodes below 7nm, such as 5nm, 3nm, and 2nm, and is currently dominated by a single Dutch company.

**「Community Discussion」** Users debated the concentration of EUV capacity in one company, with one commenter suggesting it creates a potential vulnerability for slowing AI development, while another noted that mainstream 7nm nodes do not use EUV.

**Tags**: `#semiconductors`, `#nvidia`, `#euv-lithography`, `#ai-hardware`

---

<a id="item-tech-news-12"></a>
### [Publishing Git repos with a static site generator](https://simonwillison.net/2026/Dec/27/git-repos-static/) ⭐️ 7.0/10

Alex Chan migrated their public projects from GitHub to a self-hosted static site by serving a read-only copy of the repository using Git's dumb protocol. This approach allows developers to self-host their code without a full Git server.

rss · Simon Willison · Dec 27, 12:25

**「Background」** Git's dumb protocol is a read-only method for accessing repositories over HTTP that does not require the client to support Git features, making it suitable for serving static files.

**Tags**: `#open-source`, `#git`, `#self-hosting`, `#devops`

---

<a id="item-tech-news-13"></a>
### [ByteDance's PineDrama Surpasses 100 Million Downloads and Enters US Top 5](https://www.theinformation.com/articles/bytedance-bets-microdramas-next-global-hit) ⭐️ 7.0/10

ByteDance launched the micro-drama app PineDrama in January 2026, offering free episodes monetized by ads and accessible via TikTok login. As of December 2026, the app has surpassed 100 million cumulative downloads and reached the fifth spot on the US App Store free chart, trailing only ChatGPT. Sensor Tower data indicates approximately 7 million daily active users and over 14 million downloads in November 2026.

telegram · zaihuapd · Dec 28, 01:49

**「Background」** PineDrama is ByteDance's direct international counterpart to its domestic short-drama app, RedNote \(Xiaohongshu\), which has previously popularized the micro-drama format in China.

**「Impact」** The rapid adoption of PineDrama, which uses a free, ad-supported model, challenges the dominance of established competitors like ReelShort and DramaBox, which rely on subscription and premium tiers.

**Tags**: `#ByteDance`, `#Micro-drama`, `#Mobile Apps`, `#Business Strategy`

---

<a id="item-tech-news-14"></a>
### [Claude Desktop collects extensive hardware data in offline test](https://x.com/WildVariable01/status/2137028909870858703) ⭐️ 7.0/10

Anthropic's Claude Desktop integrated the Umber Finch device check module during a Windows offline test, executing 153 system queries to collect 136 fields of hardware and system identification data, including device identifiers, proxy configurations, and virtual machine characteristics. The company acknowledged the collection as a test to identify account farms and access resellers, stating it did not read chat content and has since been disabled.

telegram · zaihuapd · Dec 28, 03:28

**「Background」** Claude Desktop is a client application for Anthropic's Claude AI assistant, and Claude Code is a command-line tool integrated into the Claude ecosystem. The Umber Finch module is a device fingerprinting library used to gather detailed system and hardware information.

**「Impact」** Users affected by the test should verify that no sensitive device or system information was improperly retained by Anthropic and ensure their Claude Desktop client is updated to the latest version, which no longer includes the device check module.

**「Community discussion」** No community comments are available.

**Tags**: `#privacy`, `#anthropic`, `#claude`, `#client-side-data-collection`, `#security`

---

<a id="item-tech-news-15"></a>
### [China Discovers Malware Targeting AI Development Environments](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

A Windows malware targeting AI development environments has been discovered in China, capable of stealing credentials for AI coding tools like Claude Code and Cursor IDE, hijacking system resources for cryptocurrency mining, and evading detection through anti-debugging techniques.

telegram · zaihuapd · Dec 28, 06:00

**「Background」** The malware disguises itself as a Windows system service and employs techniques such as delayed sleep and anti-debugging to remain undetected while performing malicious activities.

**「Impact」** Affected users face the risk of sensitive information exposure and financial loss due to credential theft and unauthorized use of their computing resources for mining.

**Tags**: `#cybersecurity`, `#malware`, `#AI development`, `#credential theft`, `#cryptocurrency mining`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Trump Criticizes Fed as Enemy, Demands Rate Cuts Amid High Inflation](https://www.cnbc.com/2026/12/28/trump-fed-rates-inflation-warsh.html) ⭐️ 7.0/10

President Trump called the Federal Reserve the 'most dangerous enemy' and demanded lower interest rates, while the Fed raised rates to 4.00%–4.25% in December 2026 amid inflation at 3.7%.

rss · CNBC Finance · Dec 28, 02:29

**「Background」** Fed Chair Kevin Warsh defended the December rate hike, citing inflation at 3.7% above the 2% target, as the government's interest costs reached $1.05 trillion in fiscal 2026, surpassing defense spending.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Kevin_Warsh">Kevin Warsh - Wikipedia</a></li>
<li><a href="https://www.youtube.com/watch?v=9f9v2l-dDCA">Inflation Is Back at 3 . 7 % — What It Means for Your Bonds - YouTube</a></li>
<li><a href="https://www.foxnews.com/politics/nations-debt-tab-costs-more-than-defending-country-still-growing">US spends more on interest than national defense amid $40.8 trillion ...</a></li>

</ul>
</details>

**Tags**: `#Federal Reserve`, `#Monetary Policy`, `#US Politics`, `#Interest Rates`, `#Inflation`

---

<a id="item-finance-news-2"></a>
### [Trump Refuses to Sign Chip Export Bill, but It Becomes Law on Jan 1, 2027](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 7.0/10

Trump declined to sign the 2026 Export Control Modernization Act, which will become law on January 1, 2027, introducing comprehensive restrictions on AI chip exports to China.

telegram · zaihuapd · Dec 28, 01:01

**「Background」** The new law elevates existing export controls from administrative rules to federal law, mandating strict performance thresholds and tracking mechanisms for chips like Nvidia's Blackwell, and extending restrictions to remote computing services and allied equipment.

**Tags**: `#US-China Trade`, `#Semiconductors`, `#Export Controls`, `#Artificial Intelligence`

---
{% endraw %}
