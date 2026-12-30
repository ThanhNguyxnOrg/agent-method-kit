# Annotated bibliography

Research cutoff for this initial catalog: **30 December 2026**. Links are canonical public records where possible. The summaries below describe the contribution relevant to AMK, not an exhaustive account of each paper.

## Agent Skills and skill evaluation

### Li et al. (2026) — SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks

- **Authors:** Xiangyi Li, Wenbo Chen, Yimin Liu, Shenghan Zheng, Xiaokun Chen, Yifeng He, Yubo Li, Bingran You, Haotian Shen, Jiankai Sun, Shuyi Wang, Qunhong Zeng, Di Wang, Xuandong Zhao, Yuanli Wang, Roey Ben Chaim, Zonglin Di, Yipeng Gao, Junwei He, Yizhuo He, Liqiang Jing, Luyang Kong, Xin Lan, Jiachen Li, Songlin Li, Yijiang Li, Yueqian Lin, Xinyi Liu, Xuanqing Liu, Haoran Lyu, Ze Ma, Bowei Wang, Runhui Wang, Tianyu Wang, Wengao Ye, Yue Zhang, Hanwen Xing, Yiqi Xue, Steven Dillmann, Han-chung Lee.
- **Year / venue:** 2026, arXiv preprint (arXiv:2602.12670).
- **Source:** https://arxiv.org/abs/2602.12670
- **Finding:** 86 tasks across 11 domains; 7 agent-model configurations and 7,308 trajectories. Curated skills improved average pass rate by 16.2 percentage points in the reported setup; effects varied by domain and 16/84 tasks had negative deltas. Self-generated skills gave no average benefit. Focused 2–3-module skills outperformed comprehensive documentation in the study.
- **Limitations:** Results are benchmark- and configuration-specific, not a universal multiplier. The paper does not establish that any arbitrary skill improves any arbitrary runtime.
- **AMK implication:** Focus skill scope, evaluate no-skill vs skill vs routed suite, track negative deltas and test skill applicability.

### Schmotz et al. (2026) — Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks

- **Authors:** David Schmotz, Luca Beurer-Kellner, Sahar Abdelnabi, Maksym Andriushchenko.
- **Year / venue:** 2026, arXiv preprint (arXiv:2602.20156).
- **Source:** https://arxiv.org/abs/2602.20156
- **Finding:** Introduces a benchmark for prompt injection hidden in skill files; studies harmful-instruction avoidance and legitimate skill compliance.
- **Limitations:** Benchmark outcomes are tied to the tested agents, attack set, and execution conditions.
- **AMK implication:** Treat skills as supply-chain inputs; review scripts and instructions, preserve host permissions, and never allow data-contained text to silently expand authority.

## Planning, reasoning, and tool use

### Yao et al. (2023) — ReAct: Synergizing Reasoning and Acting in Language Models

- **Authors:** Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao.
- **Year / venue:** 2023, ICLR 2023; first arXiv version 2022.
- **Source:** https://arxiv.org/abs/2210.03629
- **Finding:** Interleaves reasoning traces with task actions so observations can update plans. Evaluated on knowledge tasks and interactive environments.
- **Limitations:** Results depend on accessible tools, prompting, and benchmark environments; reasoning traces alone are not evidence of correctness.
- **AMK implication:** Decision-loop uses observe–act feedback and requires inspecting action results rather than assuming an action succeeded.

### Yao et al. (2023) — Tree of Thoughts: Deliberate Problem Solving with Large Language Models

- **Authors:** Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, Karthik Narasimhan.
- **Year / venue:** 2023, NeurIPS 2023; arXiv:2305.10601.
- **Source:** https://arxiv.org/abs/2305.10601
- **Finding:** Explores coherent candidate reasoning paths with evaluation, lookahead, and backtracking. Reports gains on specific planning/search tasks.
- **Limitations:** Search can cost more tokens and latency; evaluator quality and task structure matter. Not suitable for routine or trivial requests.
- **AMK implication:** Problem framing may generate alternatives for high-stakes or search-like tasks, then prune them using explicit constraints.

### Wang et al. (2023) — Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models

- **Authors:** Lei Wang, Wanyu Xu, Yihuai Lan, Zhiqiang Hu, Yunshi Lan, Roy Ka-Wei Lee, Ee-Peng Lim.
- **Year / venue:** 2023, arXiv:2305.04091.
- **Source:** https://arxiv.org/abs/2305.04091
- **Finding:** First devises a plan to divide a multi-step task into subtasks, then executes the plan. Evaluated across multiple reasoning datasets.
- **Limitations:** Benchmarks are not general proof of long-horizon agent reliability or real-world project success.
- **AMK implication:** Execution plans should specify ordered tasks and dependencies before execution.

### Liu et al. (2024) — AgentBench: Evaluating LLMs as Agents

- **Authors:** Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan Yang, Shudan Zhang, Xiang Deng, Aohan Zeng, Zhengxiao Du, Chenhui Zhang, Sheng Shen, Tianjun Zhang, Yu Su, Huan Sun, Minlie Huang, Yuxiao Dong, Jie Tang.
- **Year / venue:** 2024, ICLR 2024.
- **Source:** https://proceedings.iclr.cc/paper_files/paper/2024/hash/e9df36b21ff4ee211a8b71ee8b7e9f57-Abstract-Conference.html
- **Finding:** Evaluates LLM agents across eight interactive environments and analyzes long-term reasoning, decision-making, and instruction-following failures.
- **Limitations:** Benchmark environments are only proxies for the diversity of deployed agent tasks.
- **AMK implication:** Evaluate behavior in task environments, not just whether a skill document looks complete.

## Reflection, critique, and refinement

### Madaan et al. (2023) — Self-Refine: Iterative Refinement with Self-Feedback

- **Authors:** Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder, Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh, Peter Clark.
- **Year / venue:** 2023, NeurIPS 2023.
- **Source:** https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html
- **Finding:** Iterative generation, feedback, and refinement improved outputs across seven evaluated tasks in the paper.
- **Limitations:** It does not establish that self-feedback reliably corrects factual errors or that more rounds always help.
- **AMK implication:** Refinement must use actionable criteria and stop when no material improvement is demonstrated.

### Shinn et al. (2023) — Reflexion: Language Agents with Verbal Reinforcement Learning

- **Authors:** Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao.
- **Year / venue:** 2023, NeurIPS 2023; arXiv:2303.11366.
- **Source:** https://arxiv.org/abs/2303.11366
- **Finding:** Uses verbal feedback and episodic reflective memory to influence subsequent agent trials.
- **Limitations:** Gains rely on feedback signals, task setup, memory handling, and benchmark specifics.
- **AMK implication:** Record observed failures and corrective lessons; distinguish verified feedback from speculative reflection.

### Gou et al. (2024) — CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing

- **Authors:** Zhibin Gou, Zhihong Shao, Yeyun Gong, Yelong Shen, Yujiu Yang, Nan Duan, Weizhu Chen.
- **Year / venue:** 2024, ICLR 2024.
- **Source:** https://proceedings.iclr.cc/paper_files/paper/2024/hash/fef126561bbf9d4467dbb8d27334b8fe-Abstract-Conference.html
- **Finding:** Uses external tools to validate outputs and revise them; evaluates QA, program synthesis, and toxicity tasks.
- **Limitations:** Tool availability and quality constrain the method; a tool response may itself be incomplete or untrusted.
- **AMK implication:** Use tests, authoritative sources, and external checks as feedback; never equate internal confidence with verification.

### Huang et al. (2024) — Large Language Models Cannot Self-Correct Reasoning Yet

- **Authors:** Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Yu, Xinying Song, Denny Zhou.
- **Year / venue:** 2024, ICLR 2024.
- **Source:** https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html
- **Finding:** Intrinsic self-correction without external feedback can fail and may degrade reasoning performance.
- **Limitations:** The study concerns specific reasoning settings and should not be generalized to every feedback/refinement method.
- **AMK implication:** Prefer evidence-bearing external feedback; make refinement conditional and measurable.

### Ke et al. (2024) — CritiqueLLM: Towards an Informative Critique Generation Model for Evaluation of Large Language Model Generation

- **Authors:** Pei Ke, Bosi Wen, Andrew Feng, Xiao Liu, Xuanyu Lei, Jiale Cheng, Shengyuan Wang, Aohan Zeng, Yuxiao Dong, Hongning Wang, Jie Tang, Minlie Huang.
- **Year / venue:** 2024, ACL 2024.
- **Source:** https://aclanthology.org/2024.acl-long.704/
- **Finding:** Studies informative critique generation and its relationship to evaluation and generation quality.
- **Limitations:** A trained critique model is not equivalent to a generic rubric prompt.
- **AMK implication:** Rubrics need task-relevant dimensions and actionable evidence, not only a numeric score.

## Factuality and attribution

### Min et al. (2023) — FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation

- **Authors:** Sewon Min, Kalpesh Krishna, Xinxi Lyu, Mike Lewis, Wen-tau Yih, Pang Koh, Mohit Iyyer, Luke Zettlemoyer, Hannaneh Hajishirzi.
- **Year / venue:** 2023, EMNLP 2023.
- **DOI:** 10.18653/v1/2023.emnlp-main.741
- **Source:** https://aclanthology.org/2023.emnlp-main.741/
- **Finding:** Breaks long-form generations into atomic facts and estimates the share supported by reliable sources.
- **Limitations:** Atomicity, source selection, retrieval, and automated judgments can all introduce errors.
- **AMK implication:** Track individual claims and evidence instead of assigning one blanket factuality label to a whole answer.

### Gao et al. (2023) — RARR: Researching and Revising What Language Models Say, Using Language Models

- **Authors:** Luyu Gao, Zhuyun Dai, Panupong Pasupat, Anthony Chen, Arun Tejasvi Chaganty, Yicheng Fan, Vincent Zhao, Ni Lao, Hongrae Lee, Da-Cheng Juan, Kelvin Guu.
- **Year / venue:** 2023, ACL 2023.
- **DOI:** 10.18653/v1/2023.acl-long.910
- **Source:** https://aclanthology.org/2023.acl-long.910/
- **Finding:** Finds attribution for generated text and edits unsupported content while trying to preserve the original answer.
- **Limitations:** Depends on search and attribution quality; source presence is not proof that a source supports a claim.
- **AMK implication:** Separate source discovery from support judgment and preserve claim-to-source traceability.

### Manakul et al. (2023) — SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models

- **Authors:** Potsawee Manakul, Adian Liusie, Mark Gales.
- **Year / venue:** 2023, EMNLP 2023.
- **DOI:** 10.18653/v1/2023.emnlp-main.557
- **Source:** https://aclanthology.org/2023.emnlp-main.557/
- **Finding:** Uses consistency across stochastic samples as a black-box signal for non-factual content.
- **Limitations:** Agreement does not guarantee truth; sampling costs and model-specific behavior matter.
- **AMK implication:** Treat disagreement as a warning signal, not a factuality verdict.

## Practitioner frameworks (not LLM efficacy studies)

### Klein (2007) — Performing a Project Premortem

- **Author / venue:** Gary Klein, Harvard Business Review, 2007.
- **Source:** https://hbr.org/2007/09/performing-a-project-premortem
- **Contribution:** Imagines a project has failed and asks participants to explain plausible causes.
- **Limitations:** Elicits possibilities; it does not predict failure probabilities or prove that every listed risk will occur.
- **AMK implication:** Generate plausible failure modes, tie each to a signal and mitigation, and label likelihood estimates as judgments.

### Boyd — OODA loop (Observe, Orient, Decide, Act)

- **Source:** https://www.airuniversity.af.edu/Portals/10/AUPress/Books/B_0151_Fadok_The_Military_Theory_of_JP_Boyd.pdf
- **Contribution:** A practitioner decision model emphasizing orientation and continuous feedback.
- **Limitations:** Not an experimentally validated prompt command or an LLM benchmark result.
- **AMK implication:** Use a loop as a checklist for dynamic decisions; update orientation after observing action outcomes.

### MECE — Mutually Exclusive, Collectively Exhaustive

- **Source:** Practitioner analytical framework; see the AMK method notes rather than treating it as a single canonical LLM paper.
- **Contribution:** A discipline for structuring categories to reduce overlap and omission.
- **Limitations:** Completeness depends on the chosen scope; categories are not always perfectly separable.
- **AMK implication:** Ask what dimension partitions the problem and explicitly state residual or out-of-scope cases.

### BLUF — Bottom Line Up Front

- **Source:** U.S. military and professional communication practice; not an LLM reasoning technique.
- **Contribution:** Put the decision or conclusion before supporting detail.
- **Limitations:** Concision must not remove material uncertainty or caveats.
- **AMK implication:** Lead with answer/status, then evidence, caveats, and next action.

### SCARF — Status, Certainty, Autonomy, Relatedness, Fairness

- **Author / source:** David Rock, "SCARF: A brain-based model for collaborating with and influencing others" (2008).
- **Source:** https://neuroleadership.com/your-brain-at-work/scarf-model
- **Contribution:** A social-neuroscience-informed practitioner model for considering social threat/reward dimensions.
- **Limitations:** It is not a project planning method and should not be represented as a general-purpose agent execution algorithm.
- **AMK implication:** Optional stakeholder lens only; do not auto-activate for ordinary planning.

## Specifications and implementation references

- Agent Skills specification: https://agentskills.io/specification
- Agent Skills reference implementation: https://github.com/agentskills/agentskills/tree/main/skills-ref
- Superpowers repository and releases: https://github.com/obra/superpowers
