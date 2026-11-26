# 演讲备注（v4.10，中文版）："Near-Cloud Quality on a Local Device?"

演讲前：用秒表把所有『讲：』段落完整念一遍；如果超过 18:30，就用下面的删减清单。

副标题：Program-Analysis-Guided Decision Models for C/C++ Memory-Leak Detection（用程序分析引导的 decision model 做 C/C++ 内存泄漏检测）。
演讲：幻灯片加现场 demo 共 17:55（必须 ≤ 18:00），之后是 Q&A（课程时段 15–20 分钟）。结构：Introduction → Methods → Results（以现场 demo 结尾）→ Discussion。章节分隔页不占时间。

**怎么用这份备注（v4.10，评审第 1–2 轮）。** 这是 `notes.md` 的中文版，结构、页号和数字都和英文版一致；英文版保持不变。每张幻灯片分两部分。**讲：** 是要说出口的话：英文版按时间预算每秒最多约 2 个词（整场 ≈ 120 wpm）；中文版每秒最多约四点二个汉字，每个数字按三个字算。**被问到时：** 是其他所有内容（CI、来源、附带结果）；除非有人问，否则不要念。`make check` 运行 `tools/count_say.py`，按页打印英文 SAY 的词数、总数和 wpm，分原始和"有效"两种（每个读出来的数字算 3 个词），某页超预算或有效总数超过 2,250 词时给出警告；`tools/count_say.py --zh` 对本文件做同样的统计（汉字数，每个数字另加三个字），同样只警告、不报错。

幻灯片上的所有数字都来自 `figures/numbers.tex`，由 `make figures` 从结果文件生成（DeadFree 质量：`juliet_full/analysis/deadfree/deadfree_quality.json`；DeadFree 延迟：`juliet_full/analysis/deadfree/latency_deadfree.csv`，primary 行）。**数字以幻灯片为准，不要照这份备注念**；下面的数值是 2026-11-25 的构建结果。来源在第一次出现时用上标编号，整套幻灯片统一编号；最后一张 backup 幻灯片 "References" 列出全部来源；课程讲义、DeepSeek 和 Jev 直接点名，不加引用。从数据集那几张幻灯片开始，所有模型比较都在 **DeadFree** 上（eval 集，2,656 个 unit，39 个 flow variant，从未用于 prompt、τ 或 checkpoint）。

主线一句话：**程序分析的引导做了大部分工作——未微调的 Qwen3.5-4B 在 DeadFree 上已经缩小了本地与云端差距的大约三分之二，靠的是 Clang SA 提示（gen. L3，69 %）或事实问题加 Datalog（read-out L4-D，66 %）；对 yes/no 模型来说，正是事实让它起作用（read-out L1 .351 → L4-D .752）。在这些事实上微调是唯一胜过所有未微调形式的做法（.826，比 gen. L3 高 +.067，缩小 89 % 的差距，比 DeepSeek L1 快 1.9×）；在 unit 标签上微调没有帮助——而且按我们自己预注册的测试，它还不是 near-cloud。Clang SA 支配（dominates：又快又准）所有本地 LM。**

措辞规则："near-cloud" 只指预注册的是/否测试（DeadFree 上 macro-F1 ≥ DeepSeek L1 − 0.02，在第 24 张幻灯片定义；这个指标的含义在 Introduction 第二张的『讲：』里解释）。正面结论永远要量化："缩小了本地–云端差距的 X"（差距 = 未微调 Qwen L1 → DeepSeek L1），再加上相对 DeepSeek L1 的加速。不要把 "close" 当形容词用（不要说『很接近云端』）。说 "unit-label LoRA" / "FT L1"，不要说 "old LoRA"。

| # | 部分 | 幻灯片（断言式标题，与幻灯片上的英文一致） | 时间 | 累计 |
|---|---------|-------------------------|------|---------|
| 0 | — | Title | 0:15 | 0:15 |
| 1 | Intro | Leak checks must fit a developer's time budget | 0:45 | 1:00 |
| 2 | Intro | On DeadFree, cloud models are far ahead of local ones | 0:45 | 1:45 |
| 3 | Intro | Original Juliet can be gamed: a one-line rule beats Clang SA | 0:35 | 2:20 |
| 4 | Intro | Question: near-cloud quality on a local device? | 0:20 | 2:40 |
| 5 | Methods | Original Juliet CWE-401: synthetic, templated, gameable | 0:30 | 3:10 |
| 6 | Methods | Debiased: good units now look like bad units | 0:30 | 3:40 |
| 7 | Methods | DeadFree adds a free that never runs | 0:45 | 4:25 |
| 8 | Methods | We test on unseen flow variants | 0:20 | 4:45 |
| 9 | Methods | L1–L3: ask for the verdict, with more or less help | 0:30 | 5:15 |
| 10 | Methods | L4 and L4-D: the model supplies facts, Datalog decides | 0:25 | 5:40 |
| 11 | Methods | L4: the LLM writes facts, a points-to program decides | 0:30 | 6:10 |
| 12 | Methods | Which facts? L4 builds them bottom-up, L4-D top-down | 0:30 | 6:40 |
| 13 | Methods | Three rules turn the answers into a verdict | 0:25 | 7:05 |
| 14 | Methods | L4-D on one unit: sites → yes/no questions → facts → verdict | 0:35 | 7:40 |
| 15 | Methods | The design follows the course's program-analysis ideas | 0:45 | 8:25 |
| 16 | Methods | Asking only what the rules read halves the questions | 0:35 | 9:00 |
| 17 | Methods | Fine-tuning: one recipe, different labels per strategy | 0:40 | 9:40 |
| 18 | Results | DeadFree removes the label shortcuts; one cue is left in G2B goods | 0:35 | 10:15 |
| 19 | Results | Models: 2 cloud, 3 local baselines, ours | 0:20 | 10:35 |
| 20 | Results | Facts lift every local decision model; the 4B generator writes them poorly | 0:40 | 11:15 |
| 21 | Results | **Same Qwen3.5-4B: unit-label FT < untuned generator < fact-label FT** （关键页） | 0:55 | 12:10 |
| 22 | Results | Clang SA dominates every local LM; FT L4-D is the most accurate of them （Pareto 图） | 0:40 | 12:50 |
| 23 | Results | Cost: rented GPU ≈ DeepSeek L1; owned GPU pays only electricity | 0:40 | 13:30 |
| 24 | Results | Not yet near-cloud: untuned Qwen closes 2/3 of the gap, FT L4-D 89 % | 0:40 | 14:10 |
| 25 | Results | Where is the remaining gap? Fixing exec_all alone gives 0.957 | 0:40 | 14:50 |
| 26 | Results | Live: one dead free fools grep and the unit-label LoRA, not L4-D | 1:30 | 16:20 |
| 27 | Discussion | Privacy: a local model sends no code; a cloud model sends every unit | 0:30 | 16:50 |
| 28 | Discussion | Take-aways: program-analysis guidance does most of the work | 0:30 | 17:20 |
| 29 | Discussion | Limitations | 0:20 | 17:40 |
| 30 | Discussion | Team and division of labor | 0:05 | 17:45 |
| 31 | Discussion | Near-cloud quality on a local device? （+ 提问） | 0:10 | 17:55 |

时间不够时：第 8 和第 19 张各压缩成一句话；第 11 张（L4 facts）只讲弱点那一句；第 12 张（which facts）只讲橙色底线那一句；第 15 张只讲前两行；第 25 张（where is the gap）只念标题。第 23 张（cost）可以压缩成『成本不是本地的优势』；第 27 张（privacy）只讲橙色那一句。永远不要删第 14、20、21、22、24 张和 demo（26）。如果 demo 失败，就放 backup 幻灯片 "demo, all detectors on the stage unit"。

## 0. Title（标题） (0:15)
**讲：** "我们想回答一个问题：在一张消费级显卡上跑的模型，能不能在 C/C++ 内存泄漏检测上达到云端的质量？云端指 DeepSeek 和 Jev，本地指一张 RTX 3090。"

**被问到时：**
- DeepSeek V4.1 Flash 是生成式 LLM API；Jev（TypeSafe）是 decision-model API（只输出是/否概率的判别式模型）。本地 = 一切不在云端的环境；这里是一张 24 GB 的 RTX 3090（只用 CPU 的工具跑在 dell 的 CPU 上）。

## 1. Leak checks must fit a developer's time budget（泄漏检查必须放进开发者的时间预算） (0:45)
**讲：** "泄漏检查必须放进开发者的时间预算：在编辑器里要低于十分之一秒，pre-commit 要低于一秒，CI 里要低于十秒。柱子是每个 unit 的中位延迟，一次只发一个请求。云端模型大约要 900 毫秒，主要花在网络往返上。本地模型省掉了这一步：Intern 只要 135 毫秒，我们微调过的 4B 模型 472 毫秒。所有本地模型都在 pre-commit 预算内，云端只是勉强够。所以，本地快。"

**被问到时：**
- 柱子：DeadFree 每个 unit 在 concurrency 1（一次一个请求）下的中位延迟，同一个客户端：DeepSeek L1 895 ms，Jev L1 912 ms，Qwen L1 347 ms，Intern L1 135 ms，ours（FT L4-D，opt.）472 ms。没有任何基于模型的方法能满足 IDE 预算。
- "Ours" 就是第 10–17 张幻灯片介绍的微调 L4-D 模型；策略名称到 Methods 部分才定义。

## 2. On DeadFree, cloud models are far ahead of local ones（在 DeadFree 上，云端模型远远领先本地模型） (0:45)
**讲：** "但本地模型质量差。这是我们的难测试集 DeadFree，两分钟后我会解释。每个点是一种 prompting 策略，横轴是 macro-F1，也就是 leak 和 no leak 两个类别 F1 的平均值。云端模型在 .86 到 .95 之间。最好的未微调本地模型 Qwen3.5-4B 最多到 .76，Intern-Decision .66，而 VulnLLM-R，一个已发表的七十亿参数漏洞模型，只有 .47。永远回答 leak 也能得 .33。所以本地快，但明显差很多。"

**被问到时：**
- 云端：DeepSeek .863–.900，Jev .942–.949。本地未微调：Qwen3.5-4B .533–.760（L1–L4），Intern-Decision-4B .500–.664（L1–L3），VulnLLM-R-7B .471（用它作者的 prompt）。
- Macro-F1 = "leak" 和 "no leak" 两个 F1 的平均；它没有正类之分，两个类别同等重要。

## 3. Original Juliet can be gamed: a one-line rule beats Clang SA（原版 Juliet 可以被投机：一行规则就赢过 Clang SA） (0:35)
**讲：** "为什么要新测试集？在原版 Juliet 的泄漏 unit 上，两条一行规则就赢了。规则『没有 free 就是 leak』得 .935，规则『有 static void 就是 good』得满分 1.0。Clang SA，一个真正的路径敏感分析器，只得 .822。模板把标签泄露了，所以学习型模型可以只学模板，而不学泄漏本身。"

**被问到时：**
- 在 Juliet 里，good 函数都是 `static void` 辅助函数；标签就写在模板里。Infer .770 和 CodeQL .785 是另外两根蓝色柱子。模板和数据集捷径以前就有人报告过（Germano et al.；Risse & Böhme）。

## 4. Question: near-cloud quality on a local device?（问题：本地设备能达到接近云端的质量吗？） (0:20)
**讲：** "我们的问题是：哪种策略对本地模型帮助最大？微调有没有用？离云端能有多近、速度多快？任务是：给一个 Juliet unit，判断泄漏还是不泄漏，在 DeadFree 上评测。"

**被问到时：**
- near-cloud 测试的具体标准和"差距"的定义放在第 24 张幻灯片，用到的时候再讲。
- 两个框：云端 = 准确，但有网络往返、代码会离开本机；本地 = 快且私密，但弱。框里故意没写成本：第 23 张幻灯片显示，按租用价格，本地每个 unit 并不更便宜。

## 5. Original Juliet CWE-401: synthetic, templated, gameable（原版 Juliet CWE-401：合成的、模板化的、可投机的） (0:30)
**讲：** "Juliet 1.3 有 1,658 个泄漏用例，每个用例给出一个 bad unit 和一个 good unit。bad unit 会泄漏。good unit 是 static 辅助函数，要么用栈内存，要么把堆块 free 掉。这正好是第 3 张幻灯片里的两个线索。Debiased 去掉结构线索，DeadFree 去掉 free 线索。"

**被问到时：**
- NIST SARD Juliet C/C++ 1.3：42 个 family（分配调用 × 数据类型）× 48 个 flow variant，共 3,316 个 unit。
- goodG2B 用栈（ALLOCA，没有堆）；goodB2G 会 free。线索的数值在第 3 张幻灯片上，不要重复。

## 6. Debiased: good units now look like bad units（Debiased：good unit 现在看起来和 bad unit 一样） (0:30)
**讲：** "Debiased 把每个 unit 放进一个入口函数，去掉包装函数和 static 关键字。现在 good unit 要么是 good-to-bad，完全没有堆；要么是 bad-to-good，有 malloc 也有 free。bad unit 不变。所以形状和长度不再泄露标签，static-void 规则也失效了。"

**被问到时：**
- 在每个 flow 类别里，G2B 和 B2G 两种 good 大约各占一半，50/50（backup "task and data"）。

## 7. DeadFree adds a free that never runs（DeadFree 加入一个永远不执行的 free） (0:45)
**讲：** "DeadFree 加入一个永远不会执行的 free：它放在一个恒为假的常量条件下面，bad 和 good unit 都加。幻灯片上展示的是 bad 版本；good unit 也会加 dead free，所以两种标签里 free 的数量一样多。good unit 真正的 free 移到一个恒为真的条件下面。标签不变。只有路径可行性能决定结果：这个 free 到底会不会执行？Placebo 是我们的对照组：同样的条件，但里面是一个 print 而不是 free，所以只改变了分支。"

**被问到时：**
- 幻灯片上是一对示意代码。每个真正的 free 都在恒为真的条件下面；每个缺陷位置变成一个 dead free；有些组会在两个 unit 里各多加一个 dead free；每一对 bad/good 里 free 的数量都相等，所以『有没有 free』不提供任何信息。
- 如果一个模型在 DeadFree 上掉分而在 Placebo 上不掉，那骗过它的是 dead free，而不是多出来的分支（backup "Placebo"）。
- 每个数据集的全部 3,316 个 unit 都能用 gcc 和 clang 编译；标签通过实际运行重新核对过（backup）。

## 8. We test on unseen flow variants（我们在没见过的 flow variant 上测试） (0:20)
**讲：** "我们按 flow variant 划分，而不是按 unit：九个 dev variant 用来固定 prompt、阈值和 checkpoint，三十九个没见过的 eval variant 分成三折。微调模型在两折上训练，预测留出的第三折。"

**被问到时：**
- Macro-F1 = "leak" 和 "no leak" 两个 F1 的平均（永远答 "leak" 得 .33）。95 % CI（置信区间，表示估计值的不确定范围）：在 42 个 family 上做 bootstrap，重抽样 2,000 次；同一个 family 的 unit 几乎是复制品，所以按 unit 重抽样会让区间过窄。

## 9. L1–L3: ask for the verdict, with more or less help（L1–L3：直接要判断，给的帮助多少不同） (0:30)
**讲：** "L1 直接问，L2 加上示例，L3 再把 Clang SA 的警告作为证据加进去。生成式模型用文字写出答案。decision model 只回答 yes 或 no：如果 yes 的概率高于阈值 τ，就判为 leak。Qwen read-out 就是用这种方式读出的未微调 Qwen，也是我们 LoRA 的起点。"

**被问到时：**
- 生成式输出例如 `{"label": "vulnerable", "confidence": 0.99}`，再解析。decision model：一次前向传播，在答案位置比较 P(Yes) 和 P(No)。我们的模型在 dev 上选 τ；Jev 和 Intern-Decision 用 0.5。
- 每个模型用同样的 prompt 文本（VulnLLM-R 用它作者的 prompt）；temperature 0，关闭 thinking；prompt 在 dev 上冻结。

## 10. L4 and L4-D: the model supplies facts, Datalog decides（L4 和 L4-D：模型提供事实，Datalog 做判断） (0:25)
**讲：** "在 L4 和 L4-D 里，模型提供事实，Datalog 做判断。L4 的 LLM 用文本写出事实。L4-D 里由 parser 找出位置：a 表示分配，f 表示 free，r 表示 realloc，s 表示任意语句；模型针对这些位置回答五类 yes/no 问题。"

**被问到时：**
- 示例问题：exec_all(s) 把第 s 行藏在 `__TARGET__();` 后面，问它是否在每次运行时都会执行。
- 引擎：Soufflé。相关的 LLM + 程序分析工作：NESA、LLMDFA（见脚注）。

<!-- zh-only -->
**补充说明（自己理解和答问用，不必念）：L4-D 的 5 个 facts 是什么意思、为什么选这 5 个**

先说"位置"（site）。parser 用 tree-sitter 做纯词法扫描，不用模型，在代码里找出下面几类位置：
- **a（分配位置）**：malloc / calloc / strdup / wcsdup / new / new[] 等调用。ALLOCA/alloca 在词法上也算进来，是不是堆内存交给 heap 问题判断。
- **r（realloc 位置）**：realloc 调用。
- **f（释放位置）**：free / delete / delete[]。realloc 也会释放旧块，所以 r 也可以充当 f。
- **s（任意语句）**：泛指一条语句，a、r、f 都是语句。

每个 fact 是模型对一个 yes/no 问题的回答：P(Yes) ≥ τ 就记为真。

| fact | 含义 | 问模型的问题（模板大意） | 训练标签从哪来 |
|---|---|---|---|
| heap(a) | 位置 a 分配的是程序必须释放的堆内存 | "第 X 行这个调用是否分配了必须释放的堆内存？ALLOCA/alloca 这样的栈内存、静态缓冲区、字符串字面量都不算。" | 分配/释放追踪（用 -Wl,--wrap 包装 malloc/free，重载 operator new/delete） |
| exec_any(s) | 语句 s **至少在一次**运行中会执行。这是 may：存在一条路径 | 把第 X 行换成 `__TARGET__();`，问"这一行能否在至少一次运行中执行？" | gcov 覆盖率，每个程序跑多次 |
| exec_all(s) | 语句 s **在每一次**运行中都会执行。这是 must：所有路径都执行 | 同样遮住，问"这一行是否在每一次运行中都执行？" | gcov 覆盖率 |
| rel(f, a) | 释放位置 f 释放的正是位置 a 分配的那块内存，中间可能经过函数传参或指针拷贝 | "第 Y 行的释放是否释放了第 X 行得到的那块内存？这块内存可能被传给了别的函数，或拷贝到了别的变量。" | 分配/释放追踪，按内存地址配对 |
| realloc_safe(r) | 如果 realloc 失败、返回 NULL，原来那块内存之后仍会被释放 | "如果第 X 行的 realloc 失败返回 NULL，原来的块之后还会被释放吗？" | realloc 失败注入：强制 realloc 返回 NULL，再看有没有泄漏 |

**三条规则怎么用这些 facts：**
- 释放：有一个释放 f 确实释放 a（rel），而且 f 每次都执行（exec_all），a 才算被释放（freed）。
- 泄漏：a 是堆内存（heap），它的分配可能执行（exec_any），却没有被"必然释放"，那就是泄漏。
- realloc：realloc 可能执行，但失败后旧块不再被释放（不满足 realloc_safe），也算泄漏。

**为什么 exec 问题要把语句遮住：** 遮住以后，模型只能根据控制流（条件、调用关系）判断这一行会不会执行，没法看到"这是一个 free"就去猜。这正是为了避开"有 free 就不泄漏"这条捷径。

**为什么选这 5 个：**
1. **直接从泄漏定义拆出来（自顶向下）。** 所有方法用的是同一份泄漏定义（`juliet_full/llm/prompts/task.txt`），我们逐句拆开：
   - "heap memory" → heap
   - "on some paths"（在某些路径上分配了）→ exec_any
   - "released" → rel
   - "on every path"（在每条路径上都释放）→ exec_all
   - "a reallocation fails" → realloc_safe

   定义里的每个关键词都对应一个 fact，没有多余的。
2. **每个都不可少（定性分析，没有做逐项删除的实验）：**
   - 没有 heap：C 语言的 G2B good 用 ALLOCA 在栈上分配、本来就不 free，会被误报成泄漏。
   - 没有 exec_any：在永远不执行的分支里的分配也会被报成泄漏。
   - 没有 exec_all、只问"有没有释放"：DeadFree 加的 dead free，以及只在随机分支里执行的 free（flow variant 12），都会被当成已释放，造成漏报。这正是 DeadFree 要考的地方。
   - 没有 rel：如果 free 的是别的变量，或者内存经过函数传参、指针拷贝之后才释放（flow variant 31–45 的数据流，51–68 的跨函数），就没法确认释放的是不是这块内存。
   - 没有 realloc_safe：malloc_realloc 那类（realloc 失败时旧块泄漏，共 108 组）会全部漏掉。
3. **够用。** 把 5 种 facts 都换成真实值（也就是动态分析得到的标签），这 3 条规则在 dev 上 macro-F1 是 1.000，在 eval 上是 .991。剩下的错误全是误报，没有漏报：在 flow variant 12 里，两个互补的随机分支各有一个 free，单看每一个 free，exec_all 都是"否"，但合起来其实每次都会释放。所以 facts 是选对了的，L4-D 的错误来自模型答错了 facts，而不是 facts 选得不够。
4. **适合 yes/no 模型。** decision model 只能输出 P(Yes)/P(No)，写不出变量名和行号。所以由 parser 负责"问哪里"，模型只回答"是不是"，每个问题都是局部的语义问题。
5. **对应课程概念：**
   - 分配位置抽象（allocation-site abstraction，L10）：同一行分配出来的所有对象当作一个抽象对象 a。
   - may/must 分析（L3–4）：exec_any 是 may，exec_all 是 must。只有"必然释放"才算释放，这是保守的做法。
   - Datalog（L17）：facts 是 EDB，freed 和 leak 是推导出的 IDB，规则里的"没有被释放"是分层否定。
   - rel 相当于把整套 points-to 分析（L11–12）压缩成一个问题，交给模型回答。
6. **标签能自动得到。** 覆盖率、分配/释放追踪、realloc 失败注入都是动态分析，可以大规模、自动地生成训练数据，不需要人工标注，也不需要大模型来标。
<!-- /zh-only -->

## 11. L4: the LLM writes facts, a points-to program decides（L4：LLM 写事实，points-to 程序做判断） (0:30)
**讲：** "在 L4 里，LLM 为整个 unit 写出十类小事实：分配、free、指针拷贝、调用和死代码行。然后 Soufflé 在这些事实上跑 points-to 分析并给出判断。弱点是：一个变量名写错、漏掉一次指针拷贝或者漏掉一行死代码，判断就会翻转。DeepSeek 能做好，.900；Qwen 做不好，.706。"

**被问到时：**
- 十种形式：alloc、realloc、free、assign、pass、retval、ret、call、global、dead，每个都带函数和行号（backup "L4 fact forms and how the rule set was fixed"）。规则：从 main 出发、跳过死代码行的调用图（L9），Andersen 风格的 points-to（L11）；leak 是从未被一个活的 free 释放的块，或者是丢失旧块的 realloc。
- Qwen3.5-4B：只有 67 % 的输出是合法事实，而且只有 57.7 % 的事实指向真正包含它的那一行。这就是 L4-D 改问 yes/no 问题的原因。
- 规则集只在 dev 上修订过：事实必须引用自己的行号（这去掉了一个凭空捏造的 free），realloc 也单独成为一类事实；之后在 eval 之前用 hash 冻结（backup）。

<!-- zh-only -->
**补充说明（自己理解和答问用，不必念）：L4 的 10 种 facts 是什么意思、为什么这样选**

L4 由 LLM（DeepSeek，或把 Qwen 当生成器用）直接写出 facts，每行一条。每条都带所在函数 Func 和行号 Line：

| fact | 含义 |
|---|---|
| alloc(Obj, Var, Func, Line) | 在函数 Func 的这一行，Var = malloc / calloc / strdup / wcsdup / new / new[]。Obj 是给这块内存起的新编号 a1、a2…，一个分配位置一个编号，也就是 allocation-site abstraction |
| realloc(Obj, Dst, Src, Func, Line) | Dst = realloc(Src, …)。Obj 是 realloc 返回的新块的编号 |
| free(Var, Func, Line) | free(Var)、delete Var 或 delete[] Var |
| assign(Dst, Src, Func, Line) | 指针拷贝 Dst = Src |
| pass(Callee, Param, Arg, Func, Line) | Func 调用 Callee 时，把指针 Arg（或它的地址、引用）传给形参 Param |
| retval(Dst, Callee, Func, Line) | Func 把 Callee 返回的指针存进 Dst |
| ret(Func, Var, Line) | Func 返回指针 Var |
| call(Caller, Callee, Line) | Caller 调用 Callee，包括方法、构造函数，以及局部对象或被 delete 对象的析构函数 Class::~Class |
| global(Var) | Var 是全局变量或文件级 static 变量 |
| dead(Line) | 这一行在一个永远不会执行的分支里。只标那些含有上面某个 fact 的行 |

**规则（`leak.dl`，在 Soufflé 里跑）怎么用它们：**
1. **reach**：从 main 出发，沿 call / pass / retval 找出会被执行的函数，跳过 dead 行上的调用。这一步就是调用图（L9）。
2. **pts**：Andersen 风格、流不敏感的包含式 points-to 分析（L11）：
   - alloc / realloc 产生对象；
   - assign 把指向关系拷过去；
   - pass 让形参和实参互为别名，用来处理 out 参数和引用；
   - retval 加 ret 把返回值传回调用者，对应 L12 "带方法调用的指针分析"；
   - global 和 Class::member 共用一个全局作用域，所以不同函数里同名的全局变量是同一个节点。
3. **freed(o)**：某个会执行、不在 dead 行上的 free(v)，而 v 可能指向 o。成功的 realloc 也会释放旧块。
4. **leak(o)**：有两种情况。
   - o 被分配了，却从来没被释放（never_freed）。
   - 写成 p = realloc(p, …)：realloc 一旦失败，NULL 会覆盖唯一指向旧块的指针（realloc_fail）。

**为什么这样选（自底向上）：**
1. **它们正好是指针分析需要的输入。** 课上 Andersen 分析要的是 new、copy、参数、返回值（L11–12），再加上调用图（call，L9）、释放（free）、作用域（global）和路径可行性（dead）。规则就是教科书式的 points-to 加可达性，没有专门为 Juliet 写的规则。LLM 会写名字和行号，所以可以让它直接写这些底层事实。
2. **每条都带行号，用来做 grounding check。** fact 引用的那一行必须真的有这条语句，否则丢掉。这一招去掉了模型凭空编出来的 free。
3. **realloc 单独成为一类。** 早期版本让 LLM 自己判断"realloc 失败会不会泄漏"，结果 DeepSeek 对泄漏版和修复版写出了完全相同的 facts。改成只报告 realloc 语句、由规则来判断之后才对。
4. **dead(Line) 是 L4 处理 DeadFree 唯一需要的路径信息。** dead free 所在的行被标成 dead，那个 free 就被忽略，泄漏保留下来。
5. **规则集只在 dev 上修订过，eval 之前用 hash 冻结。**

**代价：** facts 多，而且名字必须写对。写错一个变量名、漏掉一次 assign 或 pass、漏标一个 dead 行，points-to 链就断了，判断随之翻转。DeepSeek 写得好（DeadFree .900）；Qwen3.5-4B 只有 67 % 的输出是合法 facts（DeadFree .706）。这就是 L4-D 改成"parser 定位置、模型只答 yes/no"的原因。第 12 页把两者并排对比：L4 是很多小事实加聪明的规则，L4-D 是少量语义事实加简单规则。
<!-- /zh-only -->

## 12. Which facts? L4 builds them bottom-up, L4-D top-down（要哪些事实？L4 自底向上，L4-D 自顶向下） (0:30)
**讲：** "要哪些事实？L4 是自底向上：它要的是指针分析需要的输入。L4-D 是自顶向下：我们把 leak 的定义本身拆成几部分。堆内存对应 heap，在某条路径上被分配对应 exec_any，被释放对应 rel，在每条路径上都释放对应 exec_all。一句话：L4 是很多小事实加聪明的规则；L4-D 是少量语义事实加简单规则。"

**被问到时：**
- 『重新分配失败』对应 realloc_safe。parser 只列出要问哪里（分配位置，L10）。一个 L4-D 事实替代好几个 L4 事实：rel ≈ assign + pass + ret + points-to；exec_* ≈ call + dead + 分支。
- yes/no 模型写不出变量名和行号，所以只给它少量高层问题。
- 用真实事实时，规则在 dev 上得 1.000，在 eval 上得 .991，所以这五种事实就够了；我们没有调整它们（backup "how L4-D was designed"、"why these five L4-D facts"）。

## 13. Three rules turn the answers into a verdict（三条规则把回答变成判断） (0:25)
**讲：** "三条规则把回答变成判断。只有当一个匹配的释放在每条路径上都执行时，这个块才算被释放。leak 就是一个堆块：它的分配可能执行，但并不是在每条路径上都被释放。realloc 规则是同样的思路，针对 realloc 失败的情况。"

**被问到时：**
- `freed(a) :- rel(f,a), exec_all(f).`  `leak(a) :- heap(a), exec_any(a), !freed(a).`
  `leak(a) :- realloc(a), exec_any(a), !realloc_safe(a).` dead free 通不过 exec_all，所以 leak 保留下来。
- 这些规则是我们在任何 L4-D 数据出现之前写好的。它们在 Soufflé 里运行；我们也用 Python 重新实现了一遍，在每个 unit 上都和 Soufflé 给出相同的判断（backup "why these five L4-D facts"）。
- 模型只回答局部的小问题，而不是整个判断。

## 14. L4-D on one unit: sites → yes/no questions → facts → verdict（L4-D 在一个 unit 上：位置 → 是/否问题 → 事实 → 判断） (0:35)
**讲：** "这是 demo 用的 unit。第 13 行是 strdup；第 20 行的 free 受 sym 61 大于 4 这个条件保护，但 sym 61 等于 4，所以这个 free 永远不会执行。我们的微调模型回答四个问题：是 heap 吗，是；能执行吗，是；释放这个块吗，是；在每条路径上都执行吗，否。所以推不出 freed，规则报告 leak。这是对的。"

**被问到时：**
- parser 找到的位置：alloc L13、stmt L15、release L20 → 8 个问题；规则只读其中 4 个（第 16 张幻灯片）。
- 答案来自我们的微调模型（第 17 张幻灯片），fold 0，τ = 0.818 在 dev 上选定；yes 的答案 p > 0.999，exec_all(L20) 的 p < 0.001。
- good 双胞胎（条件 `sym_82 == 5`，真的为真）：exec_all(L20) p > 0.999 → freed → no leak。两个都对。
- 这些数字是从保存的答案重新计算的，并和保存的判断核对过。

## 15. The design follows the course's program-analysis ideas（设计沿用了课程里的程序分析思想） (0:45)
**讲：** "这个设计沿用了课程里的思想。每个分配位置一组事实，就是指针分析里的 allocation-site abstraction，也就是用分配位置代表它创建的所有对象，第 10 讲。exec_any 是 may 分析，exec_all 是 must 分析：may 是某条路径上成立，must 是所有路径上都成立，就像 reaching definitions 和 available expressions。所以 leak 就是 may 被分配、但不是 must 被释放。事实加上带否定的规则，就是基于 Datalog 的程序分析，第 17 讲。只问查询需要的东西，就是 demand-driven 分析。而且因为事实来自模型，完全没有 soundness 保证。"

**被问到时：**
- 数据流分析：第 3–4 讲。demand-driven 分析：第 10 讲。真实的分析器大多也只是 "soundy"（第 1 和第 18 讲）。

## 16. Asking only what the rules read halves the questions（只问规则会读的东西，问题数减半） (0:35)
**讲：** "我们只问规则会读的东西。从 leak 查询出发，沿着规则图往回走；没有任何规则会读的事实就不问，比如 free 上的 exec_any。每个 unit 问题数的中位数从 13 降到 6，在全部四个数据集上判断完全相同。这是 eval 跑完之后才决定的；模型相同、τ 相同，所以它只改变延迟。"

**被问到时：**
- 保留：分配位置上的 heap；分配/realloc 上的 exec_any；release/realloc 上的 exec_all；(release, allocation) 对上的 rel；realloc 上的 realloc_safe。去掉：其余的（例如普通语句上的 exec_*）。
- 数据集：Original、Debiased、DeadFree 和 Placebo；判断差异为 0。DeadFree 上的 demo unit strdup_char_01：bad 版本问了 8 个问题里的 4 个，good 版本也是 8 个里的 4 个。
- 后面幻灯片上的 "L4-D (opt.)" = 剪枝后的版本；它只改变延迟。

## 17. Fine-tuning: one recipe, different labels per strategy（微调：同一套配方，每种策略标签不同） (0:40)
**讲：** "微调对每种策略都用同一套配方：Qwen3.5-4B 加 LoRA，再加一个分类头，用 yes 和 no 两个 token 的 embedding 初始化。只有标签不同。L1 和 L3 用 unit 标签训练，leak 或 no leak。L4-D 用动态分析得到的事实标签训练：覆盖率、分配 trace 和 realloc 失败注入。Datalog 规则保持冻结。我们按 flow variant 分三折，每折在两张 3090 上大约一小时。"

**被问到时：**
- LoRA r16 α32，作用在所有语言模型线性层上（32.5 M 参数，0.70 %）；score = logit_Yes − logit_No。
- L1/L3：balanced CE + bad > good 的排序损失。L4-D：按（问题类型，标签）做 class-balanced CE。
- dev 用来选 checkpoint 和 τ；每折 ≈68 分钟，两张 RTX 3090（DDP）。L2 不训练。

<!-- zh-only -->
**补充说明（自己理解和答问用，不必念）：训练用的标签从哪里来**

一句话：**所有标签都是自动得到的。** 要么来自 Juliet 自带的 bad/good 标注，要么来自我们自己跑的动态分析。没有人工标注，也没有用 DeepSeek 之类的大模型来打标签。训练只用 Debiased（layer ①）里两个训练折的 unit；DeadFree、Placebo、Original 只用来测试，从不参与训练。

**1. FT L1 / FT L3：unit 标签（这个 unit 泄漏还是不泄漏）**
- **来源：** Juliet 本身。每个测试用例都有 NIST 写好的 bad 函数（有泄漏）和 good 函数（没有泄漏），我们直接沿用：bad unit 标 leak，good unit 标 no leak。
- **核对：** 每个 unit 都编译并实际运行一遍 ASan/LSan，核对 Juliet 给的标签。
  - 绝大多数一致。
  - 不一致的只有三类，都是普通 LSan 看不到、但确实算泄漏的情况：程序结束时内存仍被全局指针拿着（68 组）；只在 realloc 失败时才泄漏（108 组）；flow variant 12 里随机分支没走到（8 组）。
  - 增强版动态分析会做三件事：注入 realloc 失败、把全局变量仍持有的内存算作泄漏、variant 12 多跑几次。用它重新检查，在 eval 上和 Juliet 的标签全部一致（macro-F1 1.000）。所以 unit 标签是可靠的。
- **训练数量：** 每折用另外两折的全部 unit，分别是 1,712、1,808、1,792 个，bad 和 good 各一半。
- **问题：** 这种标签只告诉模型"整体泄不泄漏"，不告诉它为什么。模型就学到了"代码里有 free 就不泄漏"这条捷径，所以在 DeadFree 上崩掉了（FT L1 只有 .372）。

**2. FT L4-D：fact 标签（每个 yes/no 问题的标准答案）**

由脚本 `juliet_full/l4d/gold.py` 生成，做法如下：
- **准备：** 把 unit 的代码拷一份，让每个位置的语句各占一行。然后加 `--coverage -O0 -g` 编译，并链接我们写的追踪库：
  - 用 `-Wl,--wrap` 包装 malloc / calloc / realloc / free / strdup / wcsdup；
  - C++ 再重载全局的 operator new / new[] / delete / delete[]；
  - 每次分配、释放都记下调用栈，再用 addr2line 映射回源代码行号。
- **exec_any / exec_all：** 用 gcov 覆盖率。每个程序跑 8 次，每次给 `time()` 一个不同的种子，这样 variant 12 里 rand() 决定的随机分支各种组合都会走到。
  - 至少一次执行 → exec_any = 是。
  - 8 次都执行 → exec_all = 是。
  - 编译器根本没为这一行生成代码（比如永远到不了的 switch 分支）→ 两个都是"否"。
- **heap：** 这一行执行时，追踪库是否记录到一次堆分配。这一行从没执行过的话就按名字判断：ALLOCA/alloca 为否，其余为是。
- **rel(f, a)：** 在某次运行里，位置 f 的释放是否释放了位置 a 分配出来的那块内存。按内存地址配对，所以经过传参、拷贝都能对上。如果 f 或 a 从来不执行，这个问题没法观察，标为空，训练时丢掉。
- **realloc_safe：** 对每个 realloc 调用单独重跑一遍，强制它失败、返回 NULL，看旧块之后是否还被释放。每次注入都被释放，才算"是"。

**训练数据怎么组成：**
- 题目只来自 Debiased（layer1）里另外两折的 unit，每折约 1,700–1,800 个 unit，每折抽 14,000 道题，标签为空的题丢掉。
- 各类题的是/否很不平衡。例如 fold 0 的 exec_all 是 5,981 个"是"对 1,562 个"否"，realloc_safe 只有 54 个"否"。所以：
  - 每个（问题类型，标签）格子最多取一定数量；
  - 再用 class-balanced 权重：越少见的格子权重越大。
- dev 的 660 个 unit 也按同样方法打标签，只用来选 checkpoint 和 τ，不参与训练。

**为什么这样做是可信的：**
- 标签是程序真实运行时观察到的事实，不是模型或人的主观判断。
- 用这些标签替换模型的回答，再走同一套 Datalog 规则，dev 上 macro-F1 1.000，eval 上 .991。也就是说，标签和最终的 unit 标签（Juliet）是自洽的。
- 打全部标签只用了 0.139 CPU 小时，很便宜，可以大规模生成。
- **注意：** 训练时模型从来没见过 DeadFree 里的 dead free。它在 DeadFree 上的 .826 是迁移出来的：原版 Juliet 的 flow variant 02–22 本来就有很多"常量条件下永远不执行的分支"，模型在训练里学到了判断这类语句会不会执行。
<!-- /zh-only -->

## 18. DeadFree removes the label shortcuts; one cue is left in G2B goods（DeadFree 去掉了标签捷径；G2B good 里还剩一个线索） (0:35)
**讲：** "修复有效吗？grep 从 .935 掉到 .333，static-void 规则从 1.0 掉到 .333。还剩一个要老实承认的残留：good-to-bad 的 good 仍然用 ALLOCA 或 new 而不是 malloc，所以词法模型仍然能把它们分开。Clang SA 是参照行，.855。从这里开始，所有模型比较都在 DeadFree 上。"

**被问到时：**
- 词袋（bag-of-words）logistic regression：1.000 → .979 → .752；G2B good 的 AUROC .986，B2G good 的 AUROC .609。

## 19. Models: 2 cloud, 3 local baselines, ours（模型：2 个云端、3 个本地 baseline、我们的） (0:20)
**讲：** "两个云端参照，DeepSeek 和 Jev。三个本地 baseline：作为生成器的 Qwen、Intern-Decision 和 VulnLLM-R。还有我们的，Qwen 加 LoRA。Qwen read-out 是同一份未微调的 Qwen 权重，当作 decision model 使用。"

**被问到时：**
- 静态和动态工具是参照，不是竞争对手。来源在幻灯片脚注里。

## 20. Facts lift every local decision model; the 4B generator writes them poorly（事实提升了所有本地 decision model；4B 生成器写事实写得很差） (0:40)
**讲：** "左边是写文字的模型，右边是回答 yes 或 no 的模型。橙色表示事实。同一份 Qwen 权重当 yes/no 模型用：read-out 加上事实问题从 .351 升到 .752，我们的达到 .826。Qwen 自己写事实只得 .706，比它带 Clang SA 提示的 L3，.760，还低。"

**被问到时：**
- 颜色 = 策略（浅蓝 → 深蓝是 L1 → L3，橙色是 L4 / L4-D），斜线 = 云端，绿色粗体 = 我们的，"–†" = 没跑这个策略（read-out 和 FT 没有 L2：FT 已经见过 ≈1,800 个带标签的 unit，而且 L2 的 prompt 长 2.4×）。
- DeepSeek L4 .900 是它的最好成绩；Qwen gen. L4 .706 < L3 .760。同一份 Qwen 权重：问事实（read-out L4-D .752）胜过写事实（gen. L4 .706）。
- Jev 在 L1–L3 已经很强（L3 .949）；用同样的事实，Jev L4-D（τ 0.5，事先指定）是 .907：≈ DeepSeek L4（+.007 [−.028, +.039]，n.s.），但低于 Jev L3（−.042 [−.071, −.013]）。Jev 路径问题答得好（exec_all 事实准确率 .975，我们的 LoRA 是 .831）；它 238 个误报的 leak 里，大部分包含一个错误的 realloc_safe 回答（`realloc(NULL)` + exit，属于 gold 约定的情况）。所有数字：backup "two tracks, all numbers"。

## 21. Same Qwen3.5-4B: unit-label FT < untuned generator < fact-label FT（同一个 Qwen3.5-4B：unit 标签微调 < 未微调生成器 < 事实标签微调） (0:55)
**讲：** "这是关键的一张：同一份 Qwen 权重，LoRA 之前和之后。虚线是同一份权重未微调、当生成器用的成绩；在 L4-D 那组里它是生成式 L4。微调学到什么取决于标签。用 unit 标签训练，它学到的是：有 free 就没有 leak。L1 在 Debiased 上得 .984，在 DeadFree 上只有 .372，L3 是 .639；两者都低于未微调的生成器。用动态分析得到的事实训练，它能迁移：从 .752 到 .826，比最好的未微调形式高 .067。程序分析的引导做了大部分工作；在事实上微调胜过所有未微调形式；在判断上微调反而有害。"

**被问到时：**
- 只做纵向比较（同一份权重）。Intern-Decision 是另一个模型，不用来解释我们的提升。
- 配对 Δ FT − read-out：L1 +.021 [−.007, +.054]（n.s.），L3 +.304 [+.280, +.331]，L4-D +.074 [+.053, +.097]。
- FT L1 在 DeadFree 上的 leak recall 是 .041。未微调生成器：gen. L1 .533，L3 .760；FT L4-D − gen. L3 = +.067 [+.039, +.099]。

## 22. Clang SA dominates every local LM; FT L4-D is the most accurate of them（Clang SA 支配所有本地 LM；FT L4-D 是其中最准的） (0:40)
**讲：** "横轴是延迟，对数刻度；纵轴是质量。Pareto 前沿从 grep 经过 Cppcheck 和 Clang SA，到 DeepSeek L3 和 Jev。Clang SA 是 .855、18 毫秒，比所有本地 LM 都准，而且快得多，所以没有一个本地 LM 在前沿上。在本地 LM 里，我们微调的 L4-D 最准，472 毫秒 .826，大约是云端模型的两倍快。"

**被问到时：**
- 坐标轴：DeadFree 每个 unit 在 concurrency 1 下的中位延迟（对数）；DeadFree macro-F1。形状 = track（圆形是生成式，菱形是 decision），橙色 = 云端，蓝色 = 本地，绿色星形 = 我们的。
- 前沿：grep（.333，1 µs）→ Cppcheck（.492，9 ms）→ Clang SA（.855，18 ms）→ DeepSeek L3（.875，810 ms）→ Jev L1（.946，912 ms）→ Jev L3（.949，923 ms）。FT L4-D 也支配未微调的 Intern L4-D（658 ms 下 .799）。
- 其他灰色方块：Infer 256 ms 下 .815，CodeQL 7.4 s 下 .766。动态分析（虚线，只作参照，需要编译、运行和正确的输入）：ASan/LSan 135 ms 下 .948，Dynamic-enhanced 1.17 s 下 1.0。
- Jev L4-D（967 ms 下 .907）把一个 unit 的问题并发发送；我们的 FT L4-D 在一次前向传播里批量处理；Intern-Decision L4-D 一个一个地问。小标记：其他策略，全部在 backup 里标注。

## 23. Cost: rented GPU ≈ DeepSeek L1; owned GPU pays only electricity（成本：租 GPU ≈ DeepSeek L1；自有 GPU 只付电费） (0:40)
**讲：** "成本是多少？每一千个 unit，我们的模型在租来的 3090 上花七美分，和 DeepSeek L1 差不多。如果是你已经有的 GPU，只算电费，不到一美分，训练是一次性的，大约一美元。所以成本不是本地的优势。本地赢在延迟，比 DeepSeek L1 快 1.9 倍，还有代码留在本机，这是 demo 之后要讲的一点。"

**被问到时：**
- 云端那几行是我们实际被收的费用（DeepSeek 非高峰时段加 prefix cache；高峰时 2×，DeepSeek L1 $0.131）。我们的模型在 RunPod Secure（$0.50/h）上：每 1,000 个 unit $0.070，对比 DeepSeek L1 $0.065、Jev L3 $0.039、DeepSeek L4 $0.110、Jev L4-D $0.182（每个 unit ≈5.9 次调用）。
- 电费：350 W × 中国工商业电价 = 每 1,000 个 unit $0.006（下界：不含硬件、主机和空闲时间）。
- 一次性成本：训练 2.3 GPU-h ≈ 租用 $1.16 + 动态标注 0.14 CPU-h。按租用价格，相对 Jev L4-D 的回本点 ≈11k 个 unit，相对 DeepSeek L4 ≈31k；相对 DeepSeek L1 或 Jev L3 永远回不了本。细节：backup "cost details"。

## 24. Not yet near-cloud: untuned Qwen closes 2/3 of the gap, FT L4-D 89 %（还不是 near-cloud：未微调 Qwen 缩小 2/3 差距，FT L4-D 89 %） (0:40)
**讲：** "测试标准在主实验之前就定好了：near-cloud 指最多比 DeepSeek L1 低 0.02。差距从未微调的 Qwen L1，.533，到 DeepSeek L1，.863。未微调的 Qwen 靠 Clang SA 提示或者事实问题，已经缩小了大约三分之二的差距。FT L4-D 缩小了 89 %，但它比 DeepSeek L1 低 .037，所以还不是 near-cloud。它快 1.9 倍。而 Clang SA 不是语言模型，却通过了测试。"

**被问到时：**
- 这个测试在 2026-11-23 预注册，早于 L4-D 的运行；按点估计判断。参照 = DeepSeek L1。
- Gen. L3（未微调）−.103 [−.131, −.072]，69 %；read-out L4-D −.111 [−.127, −.095]，66 %；FT L4-D −.037 [−.055, −.017]，89 %；对 DeepSeek L4 是 −.074 [−.092, −.055]，80 %。Clang SA −.008 [−.066, +.043]，97 %：一个静态分析器，不是 LM，通过了（它的 CI 很宽；测试按点估计判断）。没有本地 LM 通过。
- 延迟：FT L4-D 472 ms，DeepSeek L1 895 ms。Debiased backup 里的 ≈7× 是 Debiased 上单 prompt 的 FT L1，这里不适用。
- 同样的事实、云端 decision model：Jev L4-D .907，比 FT L4-D 高 +.081 [+.047, +.111]；Jev L3 .949 仍然是 decision track 的上限。瓶颈不在事实接口，而在我们 4B 模型给出的事实答案（下一张幻灯片）。

## 25. Where is the remaining gap? Fixing exec_all alone gives 0.957（剩下的差距在哪？只修正 exec_all 就到 0.957） (0:40)
**讲：** "剩下的差距在哪？我们从模型自己的答案出发，.826。然后每次把一类事实换成动态分析给出的真实值，规则保持冻结。heap 和 exec_any 几乎没有变化；rel 有帮助。只修正 exec_all 就到 .957，超过 DeepSeek。所有事实都用真实值，规则达到 .991。所以瓶颈是路径可行性：这个 free 在每条路径上都执行吗？下一步更好的本地模型就该在这里训练。"

**被问到时：**
- 柱子：+ heap .826，+ exec_any .828，+ realloc_safe .834，+ rel .898，+ exec_all .957，全部真实 .991；规则冻结。
- 所有事实都用真实值时：FN 0，FP 24，全部是 flow-variant-12 的 good，它们的 free 在互补的随机分支里；规则表达不了『每条路径上都有某个 free』。

## 26. Live: one dead free fools grep and the unit-label LoRA, not L4-D（现场：一个 dead free 骗过了 grep 和 unit-label LoRA，没骗过 L4-D） (1:30)
**讲：** "现在现场演示，用的是和刚才例子相同的 unit。每一行是一个检测器，每一列是这个 unit 的一个版本。bad 和 good 双胞胎：大家都对。现在来攻击：我们加上 dead free，条件是 sym 61 大于 4，它永远不会执行。标签仍然是 leak。grep 翻转成 no leak：它只看有没有 free。两个 unit-label LoRA 也翻转了：它们学到的是有 free 就没有 leak。Clang SA、L4-D、DeepSeek 和 Jev 都保持正确。而且 L4-D 能说出原因：这个 free 不是在每条路径上都执行，所以这个块没有被释放。判断来自三条规则，而不是模型。"

**被问到时：**
- 演讲前：在第二个终端里启动 replay（`demo.py --replay recordings/stage_final_v2.json`）并保持暂停，这样网络出问题只损失一次按键。最后的退路：`demo/recordings/` 里的 mp4。
- 幻灯片上所有行，包括 FT L4-D，都来自现场录制 stage_final_v2.json。backup demo 表里的 "ms" 是这一个 unit 含进程启动的时间，不是 DeadFree 的中位数。

## 27. Privacy: a local model sends no code; a cloud model sends every unit（隐私：本地模型不发送代码；云端模型发送每个 unit） (0:30)
**讲：** "本地模型不发送任何代码；云端模型要把它检查的每个 unit 都发出去。对泄漏检测来说，这些代码可能有漏洞而且还没打补丁，所以发出去就等于在修复之前泄露了 bug。隐私是坚持本地的最强理由：FT L4-D 达到 .826，而离开设备的代码是零字节。"

**被问到时：**
- 这是结构性的，不是测量出来的。对泄漏检测，代码按定义就可能有漏洞、没打补丁；发出去就在修复前泄露了它。数据保留和使用由服务商条款决定；无法离线使用；别名背后的模型可能会变（我们请求 jev-latest，拿到的是 1.14.0）。
- 我们的记录（所有 dev + eval + demo 调用）：91,503 次请求，≈84 M 输入 token，发给 DeepSeek（27,747）和 Jev（63,756）。不要声称任何服务商滥用数据。

## 28. Take-aways: program-analysis guidance does most of the work（要点：程序分析的引导做了大部分工作） (0:30)
**讲：** "第一，相信分数之前先检查 benchmark。程序分析的引导做了大部分工作：未微调的 Qwen 缩小了三分之二的差距。unit 标签教会的是捷径。在事实上微调胜过所有未微调形式：89 % 的差距，快 1.9 倍。只问规则会读的东西。剩下的差距在路径可行性。"

**被问到时：**
- 第 2 条的数字：gen. L3 69 %，read-out L4-D 66 %；对 yes/no 模型，正是事实让它起作用，L1 .351 → L4-D .752。第 4 条：.826，比 gen. L3 高 +.067。

## 29. Limitations（局限） (0:20)
**讲：** "Clang SA 一样好而且快得多，还不需要 GPU，所以路径敏感分析仍然重要。数据是合成的，只在一台设备上。Intern 的 L4-D 阈值是在看过 eval 之后定的，对 Intern 有利。"

**被问到时：**
- Clang SA 18 ms 下 .855，FT L4-D 472 ms 下 .826。剪枝是在完整运行之后决定的；判断完全相同。τ 和 checkpoint 是在接近饱和的 dev 集上选的。只有一台本地设备（RTX 3090）。
- Intern L4-D：τ = 0.5（和 Intern L1–L3 一样）是在看过 eval 之后才设为主结果的；用冻结的 dev τ = 0.18，它只得 .373。

## 30. Team and division of labor（团队与分工） (0:05)
**讲：** "谁做了什么，都在幻灯片上。"

**被问到时：**
- 姓名和分工完全按表格。

## 31. Near-cloud quality on a local device?（本地设备能达到接近云端的质量吗？） (0:10)
**讲：** "还不是 near-cloud：缩小了 89 % 的差距，快 1.9 倍。要在事实上微调，而不是在判断上。有问题吗？"

**被问到时：**
- 幻灯片文字："Program-analysis guidance does most of the work; fine-tune on facts, not on verdicts."（程序分析的引导做了大部分工作；在事实上微调，而不是在判断上。）

## Q&A prep（问答准备）

**Is the privacy claim measured?（隐私的说法是测出来的吗？）**
不是——它按构造就成立：云端请求必须包含代码，本地的前向传播什么都不发送。我们测的是发出去了多少（91,503 次请求，≈84 M 输入 token）。我们不对服务商如何存储或使用数据做任何断言；要点是那是他们的政策，不是我们的。

**Is local cheaper?（本地更便宜吗？）**
按租用价格算，每个 unit 并不更便宜。在 DeadFree 上，FT L4-D 在租来的 RTX 3090 上每 1,000 个 unit 花 $0.070，和 DeepSeek L1（$0.065，非高峰时段加缓存的实际账单）差不多，比 Jev L3（$0.039）贵；它比 DeepSeek L4（$0.110）和 Jev L4-D（$0.182）便宜，所以加上 $1.23 的一次性成本（训练 + 标注），分别在 ≈31k 和 ≈11k 个 unit 后回本。在你已经有的 GPU 上，电费是每 1,000 个 unit $0.006，但这不含硬件。在本地跑的真正理由是延迟（472 ms 对 895 ms，1.9×），以及代码从不离开本机。

**Why not just use Clang SA?（为什么不直接用 Clang SA？）**
在 DeadFree 上 Clang SA 得 .855，略高于 FT L4-D（.826），而且在 CPU 上几毫秒就跑完。我们在局限那张幻灯片上就是这么说的。我们的问题不一样：一个*本地的学习型*模型能走多远，应该用什么来训练它。Clang 的 recall 有限（DeadFree 上 .771），而且需要能编译的 unit；L4-D 只需要源代码文本。事实归因从另一面说明了同一件事：缺的那一块是路径可行性，而这正是路径敏感分析器做的事。自然的下一步是把 Clang 的路径事实喂给 L4-D（作为 `exec_all` 的 L3 式证据）。

**Is L4-D really near-cloud?（L4-D 真的是 near-cloud 吗？）**
还不是，我们也明确这么说。相对 DeepSeek L1 的 Δ 是 −.037 [−.055, −.017]；预注册的阈值是点估计 −.02。唯一通过的本地方法是 Clang SA（−.008），它不是 LM。FT L4-D 缩小了到 DeepSeek L1 差距的 89 %，到 DeepSeek L4 的 ≈80 %。Jev 遥遥领先（.949）；即使用我们完全相同的事实问题和规则，Jev L4-D 也达到 .907（比 FT L4-D 高 +.081），所以剩下的差距在于 4B 模型给出的事实答案质量（主要是 exec_all），而不在 L4-D 接口。89 % 里的大部分来自程序分析的引导：未微调的 Qwen 靠 Clang SA 提示（gen. L3）已经缩小 69 %，靠事实问题（read-out L4-D）缩小 66 %。在同一份权重上，事实微调再加 +.074 [+.053, +.097]。

**Jev L4-D is below Jev L3 — does that sink L4-D?（Jev L4-D 低于 Jev L3——这会否定 L4-D 吗？）**
对一个强大的云端 decision model，整个 unit 的问题已经答得很好（L3 .949）；L4-D 在事先指定的 τ 0.5 下给出 .907（−.042 [−.071, −.013]），≈ DeepSeek L4。它的错误是误报的 leak（238 FP，7 FN），主要来自空洞的 `realloc(NULL)` + exit 情况下错误的 realloc_safe 回答（这是一个 gold 约定，我们的 LoRA 学到了）。用 dev 选出的 τ 0.27 它能到 .944（只在 backup 里；τ 0.5 是在任何调用之前定的）。L4-D 的价值在于本地模型：对每一个本地模型它都是最好的策略。

**Was the Intern L4-D threshold chosen fairly?（Intern L4-D 的阈值选得公平吗？）**
不公平——而且是偏向 baseline 的。冻结的 dev τ（0.18，在 Debiased 上调的）让 Intern 对每个 exec/release 问题都答 Yes，于是 dead free 被当成『在每条路径上都执行』，leak recall 只有 .037（macro-F1 .373）。主结果在看过 eval 之后改成了 τ = 0.5，与 Intern L1–L3 一致（校准过的默认值）。我们的微调模型保留它在 dev 上选的 τ。Backup 幻灯片 "Intern-Decision L4-D and its threshold"。

**If program-analysis guidance does most of the work, why fine-tune at all?（既然程序分析的引导做了大部分工作，为什么还要微调？）**
在同一份权重上，+.074 [+.053, +.097]（read-out L4-D .752 → .826），也就是从 66 % 到 89 % 的差距这一步；而且它是唯一胜过所有未微调 Qwen 形式的微调（比 gen. L3 高 +.067）。unit 标签微调做不到（L1 +.021 n.s.；FT L1/L3 都低于未微调的生成器）。但老实的标题是引导本身：未微调的 Qwen 靠 Clang SA 提示或事实问题就缩小了大约三分之二的差距。

**Is DeadFree fair?（DeadFree 公平吗？）**
标签不变，并且通过编译和运行每个 unit 重新核对过。dead free 在两种标签里都出现，所以『有没有 free』不提供任何信息。Placebo 对照（同样的条件，没有 free）表明多出来的分支本身没有伤害（例如 FT L1 .984 → Placebo .976，但 DeadFree 是 .372）。残留：G2B good 仍然可以用 ALLOCA/new 分开（BoW AUROC .986）；B2G good 不行（.609）。常量条件只是一种改动；真实代码里还有更多种。它就是故意针对『free ⇒ 安全』这条捷径的——那正是我们发现的捷径。

**Why is fine-tuned L1 worse than untuned?（为什么微调后的 L1 比未微调的还差？）**
在 Debiased 上，『有 free ⇒ 没有 leak』几乎总是对的，所以 unit 标签的损失会奖励它（Debiased .984）。DeadFree 恰好破坏了这个线索；recall 掉到 .041。

**Is the post-hoc pruning cheating?（事后剪枝算作弊吗？）**
它没有改变任何模型和阈值；它只是跳过那些没有规则会读其答案的问题。判断在全部四个数据集上完全相同（Original、Debiased、DeadFree、Placebo；0 个差异，在保存的答案上核对）。它只改变延迟。这是在 eval 运行之后决定的，我们在幻灯片上和局限里都说明了。

**Do the fact labels leak test information?（事实标签会泄露测试信息吗？）**
事实标签只在训练折上由动态分析得到；eval 折的 gold 事实只用于 oracle 和归因分析，从不用于训练或 τ。

**Why is Jev so much better?（为什么 Jev 好那么多？）**
Jev 是一个生产环境的 decision-model API；我们不知道它的规模和训练数据。它说明 decision model 在 DeadFree 上可以很强；我们的 4B 模型还没到那一步。

**Contamination?（数据污染？）**
Juliet 是公开的，所以云端模型可能见过它。DeadFree 的改动是新的，这也是用它来评判的原因之一。

**How long does training take / what does it cost?（训练要多久、花多少钱？）**
每折 ≈68 分钟，两张 RTX 3090（≈2.3 GPU-h）；本地推理不花钱。API 总费用在 cost backup 里。

**Does this generalize beyond CWE-401?（能推广到 CWE-401 以外吗？）**
没有测试。事实问题是针对泄漏的；但这套配方（带类型的事实 + 冻结的规则 + 来自动态分析的事实标签）是通用的。

**What facts does L4 extract?（L4 抽取哪些事实？）**
每个 unit 十种形式：alloc、realloc、free、assign、pass、retval、ret、call、global、dead——每个都带函数和行号（第 11 张幻灯片，第 12 张做了分组；事实形式、prompt 和规则集在 backup 里）。Soufflé 在它们上面跑调用图可达性和 Andersen 风格的 points-to。DeepSeek 写得很可靠；Qwen3.5-4B 只在 67 % 的 DeadFree unit 上能解析。

**How were the questions and rules chosen?（问题和规则是怎么选的？）**
在任何 L4-D 数据之前就定了（backup "how L4-D was designed"）：问题正好是规则体里由模型提供的谓词（heap、exec_any、exec_all、rel、realloc_safe），用固定模板，并把目标语句遮住；规则遵循 prompt 里用的 leak 定义（可能被分配、不是必然被释放，再加上 realloc 失败）。用 gold 事实它们在 dev 上得 1.000，所以什么都没改；eval .991，错误只出现在 variant-12 的 good 上。模板、prompt、规则和推导脚本都用 sha256 冻结。规则在 Soufflé 里运行；Python 重新实现在每个 unit 上给出相同的判断（backup "why these five L4-D facts"）。

**What is τ?（τ 是什么？）**
decision model 的 P(Yes) 上的判定阈值：如果 P(Yes) ≥ τ，事实就是 Yes（对 unit 判断：P(Yes) ≥ τ 就是 leak）。我们的模型在每一折的 dev variant 上选 τ（fold 0：FT L4-D 是 0.818）；Jev 和 Intern-Decision 对每种策略都用 0.5。

**Soundness?（可靠性 soundness？）**
没有：事实来自模型。真实的分析器大多也只是 "soundy"（第 18 讲），但我们的系统还可能在被问到的事实上出错；oracle 表明规则本身在这些数据上几乎完美。
