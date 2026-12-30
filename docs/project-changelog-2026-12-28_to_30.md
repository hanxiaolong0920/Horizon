# Horizon 项目变更记录（2026-12-28 至 2026-12-30）

> 范围：仓库 `hanxiaolong0920/Horizon`，默认分支 `main`。本记录覆盖基准提交 `bc1e324cc6fb34c50c93f4cd77c7f77d17acd7e7` 至提交 `cae6deb35c780841223cacf09820d81cc1d71bb2`。GitHub Compare 显示该区间包含 **199 个提交**。以下按功能归类，列出代表性提交和已核对的代码行为；不是对 199 个提交逐条逐行的完整审计。

## 一、总体概览

这三天的工作主要围绕五条主线展开：

1. **汽车 AI 情报覆盖扩展**：建立汽车 AI 专题，进一步覆盖整车控制、底盘/车辆动力学、混动动力总成、发动机启停、越野牵引与车身姿态控制。
2. **学术研究来源接入**：接入 OpenAlex、Crossref、Semantic Scholar，建立独立的学术检索和初始回填流程。
3. **筛选质量与可解释性**：增加研究验证阶段、采集/筛选漏斗、来源统计、评分分布和 AI 策略评估信息。
4. **报告与飞书交付**：增加单篇 PDF 简报、飞书应用机器人发送、消息体积控制和交付诊断。
5. **AI 调用稳定性与免费额度保护**：限制供应商重试、处理限流/配额耗尽、快速熔断，并避免供应商不可用后继续进行无效批处理。

## 二、按日期记录

### 2026-12-28：建立汽车 AI 专题与学术来源能力

#### 1. 汽车 AI 专题和整车控制覆盖

- 新增 `automotive-ai` 处理档案及 RSS 来源，并将其加入日报档案顺序。
- 扩大内容匹配范围：不再只关注狭义自动驾驶或标题中明确出现“AI”的内容，也覆盖有技术证据支撑的学习型控制、数据驱动控制、强化学习和自适应控制。
- 明确提高以下方向的优先级：整车扭矩协调与分配、底盘控制、车辆动力学、混动动力总成、发动机启停与重启品质、发电机拖动起动、NVH、能量管理、越野牵引和车身姿态控制。
- 增加汽车行业新闻与学术研究的区分，避免把论文与产业新闻按同一套时效逻辑处理。

代表性提交：
- [91bccb2](https://github.com/hanxiaolong0920/Horizon/commit/91bccb2b60ecabd1b938f531ea9cab6a8553eb25) — 新增汽车 AI 档案和 RSS 来源。
- [06c6a9b](https://github.com/hanxiaolong0920/Horizon/commit/06c6a9b7bfa461a4b055a8b17882299e4e89dab9) — 扩展至整车控制、混动动力总成和车辆运动控制等方向。
- [3911b3c](https://github.com/hanxiaolong0920/Horizon/commit/3911b3c0d68609e7e7bfdeb9835b10078414a580) — 增加整车控制 AI 定向新闻源。

#### 2. 学术元数据 API 接入

- 新增 ScholarlyScraper，接入 OpenAlex、Crossref、Semantic Scholar。
- 将不同平台的论文元数据归一化为 Horizon 内容条目，处理 DOI、标题、作者、发表日期、摘要等字段。
- 增加学术来源配置和采集统计；对 Crossref 日期字段提供补充解析逻辑。
- 增加汽车学术研究专题和独立的初始回填配置/工作流。

代表性提交：
- [4d276f2](https://github.com/hanxiaolong0920/Horizon/commit/4d276f2cf6a791281de96677291eae6e71218d82) — 新增 OpenAlex、Crossref、Semantic Scholar 采集器。
- [7e447f0](https://github.com/hanxiaolong0920/Horizon/commit/7e447f0e4e0a7546e76b7e7cbcc456c8f82793ad) — 在汽车回填配置中启用学术元数据 API。
- [22dd8fd](https://github.com/hanxiaolong0920/Horizon/commit/22dd8fd4e189efff3ac239a92c0caf3fdfee951c) — 新增汽车专题初始回填工作流。
- [6c3f7ff](https://github.com/hanxiaolong0920/Horizon/commit/6c3f7ff1286075fb6aab30912413a4b899f8e22f) — 支持初始及周期性回填。

#### 3. AI 供应商链与限流处理初步调整

- 调整 Gemini Flash 与智谱 GLM 的供应商回退配置。
- 增加 AI 认证失败后的供应商禁用/回退逻辑和相应测试工作流。
- 针对 HTTP 429 调整分析及 enrichment 阶段的重试行为，避免因限流重复执行整批工作。

代表性提交：
- [52c92cd](https://github.com/hanxiaolong0920/Horizon/commit/52c92cd9b7f1d05260a07668371429132091cf7f) — Gemini Flash 主用、智谱回退。
- [74f6f26](https://github.com/hanxiaolong0920/Horizon/commit/74f6f262a6d7c4530f7eb92ab0e418246e0afb05) — 配置智谱 GLM-4.7-Flash。
- [2fc0b56](https://github.com/hanxiaolong0920/Horizon/commit/2fc0b567f96b956b33cd84e8757739ec38053470) — 避免 HTTP 429 时重放完整分析。

### 2026-12-29：学术时间窗、筛选审计和 PDF/飞书交付

#### 1. 新闻与学术采用不同时间窗口

- 学术采集默认时间窗调整为 180 天，覆盖约半年的研究成果。
- 日常采集继续保持增量模式；学术历史回填与日常新闻采集拆分，避免每日重复进行大范围历史抓取。
- 初始回填工作流按独立流程运行，日常新闻仍按 24 小时窗口执行。
- 增加回填防重复保护和 RSS 来源健康信息。

代表性提交：
- [6a5f216](https://github.com/hanxiaolong0920/Horizon/commit/6a5f216928efed8db18057982ad871a979cebbbb) — 配置独立学术采集时间窗。
- [95b4db9](https://github.com/hanxiaolong0920/Horizon/commit/95b4db9f5bedfc8570c1fe1c153a44b46f38e188) — 按 RSS 档案应用学术时间窗。
- [3606da8](https://github.com/hanxiaolong0920/Horizon/commit/3606da885f4b7bf67ae66fb8a6e713605221bd50) — 将 180 天学术回填与日常新闻采集分开；工作流运行参数仍使用 24 小时，避免将新闻也扩展为 180 天。

#### 2. 研究验证成熟度字段

- 在结构化分析结果中增加 `validation_stage`，可表达理论、离线数据、仿真、SIL、HIL、台架、样车、量产车或未披露等阶段。
- 对学术记录采用较保守的发表状态与验证成熟度分类，并在日报中展示相关证据。
- 该字段用于帮助读者判断研究证据成熟度，不等同于对论文结论真实性的自动认证。

代表性提交：
- [0ba846e](https://github.com/hanxiaolong0920/Horizon/commit/0ba846ec9cbcc016df33718b11a25673c0504853) — 增加结构化研究验证阶段。
- [ad4b74c](https://github.com/hanxiaolong0920/Horizon/commit/ad4b74cbcae08274de275ce0259f88bef8af5ba5) — 定义保守的验证成熟度分类。
- [83c1abc](https://github.com/hanxiaolong0920/Horizon/commit/83c1abc1cecc95f40d7302be92adf8c0d025fbfa) — 在日报中呈现研究状态和验证成熟度。

#### 3. 日报数据漏斗与 AI 策略审计

- 新增本轮运行的采集和筛选诊断，覆盖采集量、跨源去重、AI 分析成功/失败、评分门槛通过、主题去重、复分析和最终入选数量。
- 增加来源维度的采集结果统计和档案维度的评分分布。
- 将运行诊断传递到日报摘要、Webhook/飞书卡片。
- 当 AI 分析失败时，明确提示未分析条目不能简单视为低分淘汰，避免把模型限流造成的数据缺失误判为筛选门槛过严。
- 对临界分数条目给出抽样复核建议，不自动降低评分阈值。

代表性提交：
- [be0113d](https://github.com/hanxiaolong0920/Horizon/commit/be0113dd1363c4d81af03272ba0e3dad9381ee22) — 增加日报运行漏斗和 AI 策略诊断。
- [e1e7604](https://github.com/hanxiaolong0920/Horizon/commit/e1e7604960c36b5b2a9ef9e4ce95ab7dadffb774) — 在日报中发布运行诊断。
- [7a8df07](https://github.com/hanxiaolong0920/Horizon/commit/7a8df072635f036a83545d75f9f6e1cbcf726201) — 在飞书日报卡片中呈现运行审计。
- [fb12d9e](https://github.com/hanxiaolong0920/Horizon/commit/fb12d9e58a836b03dba783eb4f519997a20b8fe7) — 增加门槛通过率和最终产出率。

#### 4. PDF 简报和飞书应用机器人

- 增加单条内容 PDF 简报生成。
- 增加飞书应用机器人上传文件并发送 PDF 的能力，以及手动 smoke test 工作流。
- 将 PDF 生成依赖作为工作流运行依赖处理，避免影响不启用 PDF 的常规运行。
- 增加 PDF 文件名、Markdown 转换和飞书文件消息格式相关修正。
- 日报工作流一度将 PDF 投递设置为显式开关，随后在配置好应用凭据后启用；是否真正送达仍取决于飞书租户权限和运行时认证结果。

代表性提交：
- [e9e1e8d](https://github.com/hanxiaolong0920/Horizon/commit/e9e1e8d2e092d5e3e706eacf70b249a0d3f0ced0) — 生成单条内容 PDF 简报。
- [b52b29f](https://github.com/hanxiaolong0920/Horizon/commit/b52b29f2218f9271001c911daac286cd46338a49) — 增加飞书应用机器人 PDF 上传和发送。
- [34585ec](https://github.com/hanxiaolong0920/Horizon/commit/34585ec6968610f36b3d5c5502e95a42bc4604bd) — 将单篇 PDF 投递接入发布流程。
- [79bd99d](https://github.com/hanxiaolong0920/Horizon/commit/79bd99dd7c77e9107167df7e79883ca370f92661) — 增加手动 PDF 投递 smoke test。
- [f32dc9d](https://github.com/hanxiaolong0920/Horizon/commit/f32dc9d27b352c1826366c80c9f7421884722041) — 在日报工作流中启用 PDF 投递开关和飞书应用凭据环境变量。

#### 5. 免费额度约束和学术 API 限流

- 增加免费层 AI 供应商 allowlist，避免测试工作流意外调用不在允许范围内的供应商。
- 对 Semantic Scholar 429 处理 `Retry-After` 并限制重试预算，避免限流时持续发起请求。
- 区分 AI 配额耗尽与临时服务过载，减少无效重试。

代表性提交：
- [8b5664f](https://github.com/hanxiaolong0920/Horizon/commit/8b5664fd146d7de4b535a29b334d9631cce71914) — 强制免费层 AI 供应商白名单。
- [a1d7a3b](https://github.com/hanxiaolong0920/Horizon/commit/a1d7a3b6bc5192edfd9628d48ddfb5359b40613c) — 遵循 Semantic Scholar 的 Retry-After。
- [e644621](https://github.com/hanxiaolong0920/Horizon/commit/e6446213b9cc68fdc4ca01028562df773c4e9841) — AI 供应商限流后停止重复尝试。

### 2026-12-30：AI 熔断、降级发布和飞书问题定位

#### 1. Zhipu 过载熔断和快速停止

- 针对智谱返回的 1305 过载错误，关闭 SDK 内部重试，避免内部重试拖延上层熔断。
- 将供应商 1305 过载、硬配额耗尽和连续限流纳入供应商级禁用逻辑。
- 增加 `all_providers_disabled` 状态，让分析批处理在所有供应商都不可用时及时停止排队。
- Enrichment 阶段在供应商链耗尽后快速跳过；对被包装成 RuntimeError 的 429 不再做无意义重试。
- 增加显式状态判断，避免测试替身或非布尔真值误触发“所有供应商耗尽”的快速跳过逻辑。

代表性提交：
- [3f600a2](https://github.com/hanxiaolong0920/Horizon/commit/3f600a25e66b5387b0ffb548b2aea2eeb3ca7130) — 修复智谱过载熔断和重试行为。
- [ec0e215](https://github.com/hanxiaolong0920/Horizon/commit/ec0e215f0cc96e497de10f5f7a5cc4bff3c0f49a) — 所有 AI 供应商不可用时停止分析批处理。
- [3ce4959](https://github.com/hanxiaolong0920/Horizon/commit/3ce4959b6e5df7f2d52c32b013ea2d8aa7408620) — 供应商链耗尽后跳过 enrichment。
- [310fc71](https://github.com/hanxiaolong0920/Horizon/commit/310fc7105f0d7c31dcc1338cf5cd32e257c2819c) — 不再重试被包装的供应商限流错误。
- [1e2a2bc](https://github.com/hanxiaolong0920/Horizon/commit/1e2a2bc244483d21bd0f2818a9901545207e35bc) — 仅在明确确认供应商全部耗尽后才快速跳过。

#### 2. AI enrichment 不可用时保留已完成分析结果

- 当本地化 enrichment 不可用时，发布流程可回退到第一阶段 AI 分析结果，避免因可选增强阶段失败而完全没有日报内容。
- PDF 渲染可基于已有分析结果生成分析版简报。
- 这是降级发布，不代表 enrichment 成功，也不代表所有条目都完成了完整本地化。

代表性提交：
- [505c35d](https://github.com/hanxiaolong0920/Horizon/commit/505c35d64c648402a920bca8cb681975a6608b85) — enrichment 不可用时发布分析版摘要和 PDF。
- [f22653e](https://github.com/hanxiaolong0920/Horizon/commit/f22653e7e461d94f005f8fe4b1e7f3a63905f2fe) — 增加分析结果缺少 enrichment artifact 时的 PDF 测试。

#### 3. 飞书卡片体积保护

- 增加飞书交互卡片的序列化 UTF-8 字节数计算。
- 以 27 KiB 作为安全上限，低于平台约 30 KB 的限制预留余量。
- 超限时优先移除低优先级的可折叠内容面板，并保留概览；如果概览本身仍超限，则明确报错。
- 在卡片中说明因平台体积限制而省略的低优先级内容，完整报告仍以网站/PDF 为准。

代表性提交：
- [3c396f8](https://github.com/hanxiaolong0920/Horizon/commit/3c396f895c3660f7be3d7a19d83daa1a91b86d5d) — 增加飞书日报卡片体积限制保护。
- [6d23b66](https://github.com/hanxiaolong0920/Horizon/commit/6d23b66d478ebb46802fd08da161da952b2417cc) — 优化卡片裁剪和字节数测量。
- [e81d56c](https://github.com/hanxiaolong0920/Horizon/commit/e81d56c136fc429121cab5d9ddb842ad45c208c4) — 增加卡片体积保护测试。

#### 4. 飞书 Token 认证问题诊断

- 对飞书 Token 请求失败增加安全诊断日志，避免输出敏感凭据。
- 曾尝试调整自建应用 tenant access token 流程，随后恢复此前使用的 OAuth token 流程。
- 增加 GitHub Actions Runner 出口网络诊断信息，用于辅助定位请求被企业安全策略拦截的问题。
- **当前状态：**代码侧已补充诊断，但飞书 Token 请求仍遇到企业数据安全/访问控制策略拒绝。现有证据不能证明是代码参数或 Runner 地理位置导致；在企业策略未解除前，不能把飞书 PDF 投递视为稳定可用。

代表性提交：
- [8620d52](https://github.com/hanxiaolong0920/Horizon/commit/8620d52472d654d1338a287c8d5d328fe27b8530) — 尝试调整飞书自建应用 Token 流程。
- [29f55e3](https://github.com/hanxiaolong0920/Horizon/commit/29f55e391d2df28745994cfd99bd01b5313ec09d) — 恢复此前 OAuth Token 流程。
- [f2a9640](https://github.com/hanxiaolong0920/Horizon/commit/f2a96403952d287fb5fc57a88bceb8299f6387be) — 增加安全的 Token 错误诊断。
- [cae6deb](https://github.com/hanxiaolong0920/Horizon/commit/cae6deb35c780841223cacf09820d81cc1d71bb2) — 记录 Runner 出口网络诊断信息。

## 三、验证记录与当前边界

### 已验证

- 最近一次记录的 CI：Python 3.12 和 3.13 测试通过，依赖锁检查通过，测试结果为 **1594 passed，2 warnings**；构建 sdist/wheel 成功。
- 两项警告分别涉及 Pydantic 的未解析 `lifespan` 类型注解，以及可选 SOCKS 依赖 PySocks 未安装。
- 相关 AI 熔断、快速跳过、分析版降级发布和飞书卡片体积保护均增加了对应单元测试。
- GitHub Pages 最近一次记录的部署运行成功。

### 尚未验证或仍有风险

- **飞书生产环境投递仍未恢复稳定**：企业安全策略阻止 Token 权限访问；代码测试通过不等于真实租户可投递。
- **免费 API 额度受服务商策略影响**：熔断可减少无效请求，但不能保证 Gemini/智谱在每天的实际额度内始终可用。
- **学术源召回质量仍需观察**：接入多个元数据源扩大了覆盖面，但需要通过连续日报检查重复率、相关性、论文日期准确性和 API 限流表现。
- **筛选质量需结合真实日报评估**：漏斗统计能说明条目在哪个环节减少，但不能单凭数量证明 AI 评分策略合理。
- **本记录不是完整逐提交审计**：199 个提交中列出的是代表性功能提交；测试、配置、工作流和修复提交还有不少未逐项展开。

## 四、后续建议

1. 保持新闻 24 小时、学术 180 天的分窗策略，观察连续运行数据，不要因单日召回量偏低就直接降低评分门槛。
2. 优先分析日报漏斗：区分采集源不足、跨源重复、AI 分析失败、评分门槛淘汰和最终配额限制。
3. 在企业安全策略解除前，将飞书交付标记为受阻项；不要用重复触发完整日报的方式测试 Token。
4. 保留当前每日定时任务，先观察下一次计划运行结果；避免为了验证交付而额外消耗免费 AI 额度。
5. 后续如需做更深层审计，应按提交逐个检查完整 diff，并对工作流权限、第三方 Action 固定版本、依赖和配置进行独立安全审查。

## 五、关键区间

- 基准提交：[`bc1e324`](https://github.com/hanxiaolong0920/Horizon/commit/bc1e324cc6fb34c50c93f4cd77c7f77d17acd7e7)
- 截止提交：[`cae6deb`](https://github.com/hanxiaolong0920/Horizon/commit/cae6deb35c780841223cacf09820d81cc1d71bb2)
- 完整比较：[GitHub Compare：bc1e324...cae6deb](https://github.com/hanxiaolong0920/Horizon/compare/bc1e324cc6fb34c50c93f4cd77c7f77d17acd7e7...cae6deb35c780841223cacf09820d81cc1d71bb2)
