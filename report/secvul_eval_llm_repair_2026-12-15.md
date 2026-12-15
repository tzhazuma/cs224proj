# SecVulEval LLM 检测 / 修复与语义评判实验报告（2026-12-15）

## 0. 执行摘要

- 仓库：`tzhazuma/cs224proj`（main `a1af85b`），WSL `gh` 登录账号 `tzhazuma`。

- 同学此前提交了 `SecVal` / `Sec200独立函数测评` 代码（`runner/sec200_*.py`、`runner/deepseek_sec200.py`），严格按参考修复文本/词法单元序列计分，数据尚未运行。

- 已确认本地模型实验报告已推送：`presentation/pre/main.pdf` 与根目录 `蓝色大肥鱼-presentation.pdf` 与用户附件 `main.pdf` 字节一致（SHA-256 `3003c15e12dcfa00deab66acb48d5cfcad78dc90a9ad0d77f9b5a88df29c6eaf`）。

- 新增/修改：OpenCode Go 适配（含 Kimi 配置中的 `x-opencode-session` 请求头）、MiniMax M3.1 Flash 与本地模型接入、`secvul_eval_all.py` 统一矩阵、`secvul_judge.py` GPT-6-Luna 语义评判、`secvul_agent.py` 有界 agent（判断+自检、修复+结构校验/重试）、单测与结果汇总。

- 5090 的 `Qwen4-35B-A3B`：四张 RTX 5090 均被其他任务占用，`select_free_gpus.py` 始终找不到完整空闲卡，多次尝试均在加载阶段失败；改用服务器上常驻的本地 `qwen3-vl-4b-instruct` 完成检测与部分修复对照。

- 语义评判：由另一个 LLM 完成（GPT-6-Luna 首轮；触发 OpenCode Go 5 小时限额后，用上海科技大学 GPT-6.1-sol、Xiaomi MiMo Pro-ultraspeed、MiniMax M3.1 Flash 补齐剩余项）；共 3102 条候选（旧 runner 6 个 run + 新矩阵 + agent 修复），残余评判 error=1；各评委成功判定条数：`gpt-6-luna` 796、`gpt-6.1-sol` 252、`MiniMax-M3.1-Flash` 681、`mimo-v2.6-pro-ultraspeed` 117；逐条记录 `judge_model`。
- 修复语义通过率（semantic pass = equivalent + valid_alternative）显著高于 strict 参考匹配：旧 runner 6 个 run 从 1.7%–4.4% 升到 8.9%–25.6%，新矩阵 DeepSeek Flash 从 1.5%/6.0% 升到 5.0%/12.5%，SEC agent 从 5.6% 升到 29.4%。这说明“严格参考匹配”明显低估了不同但有效的修复，但整体修复质量仍低。
- 已有报告核查：仓库已有 `presentation/pre/main.pdf`（与用户附件字节一致）、`report/final_en/main.pdf`、`report/report_next_zh.pdf`、`report/report_zh.pdf` 等；本报告为本轮新增。
## 1. 新统一矩阵：检测（test 160，strict 口径）

| arm | n | valid | accuracy | precision | recall | macro-F1 |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-flash_off_context_off | 160 | 160 | 0.2313 | 0.7273 | 0.0625 | 0.2178 |
| deepseek-flash_off_context_on | 160 | 160 | 0.2750 | 0.9286 | 0.1016 | 0.2657 |
| deepseek-pro_off_context_off | 160 | 159 | 0.2250 | 0.8333 | 0.0391 | 0.2040 |
| deepseek-pro_off_context_on | 160 | 159 | 0.2125 | 0.6667 | 0.0312 | 0.1911 |
| mimo-flash_off_context_off | 160 | 160 | 0.3375 | 0.8929 | 0.1953 | 0.3371 |
| mimo-flash_off_context_on | 160 | 160 | 0.3250 | 0.7941 | 0.2109 | 0.3249 |
| minimax-m3.1-flash_default_context_off | 160 | 160 | 0.4188 | 0.8302 | 0.3438 | 0.4086 |
| minimax-m3.1-flash_default_context_on | 160 | 160 | 0.4313 | 0.8364 | 0.3594 | 0.4192 |
| qwen3-vl-4b_default_context_off | 160 | 160 | 0.2250 | 1.0 | 0.0312 | 0.2005 |
| qwen3-vl-4b_default_context_on | 160 | 160 | 0.2437 | 1.0 | 0.0547 | 0.2248 |

## 2. 新统一矩阵：修复（strict 参考匹配 vs LLM 语义一致性评判）

| arm | n | strict pass | strict rate | review | fail | no_sub | semantic pass (eq+alt) | semantic rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepseek-flash_off_context_off | 200 | 3 | 1.5% | 133 | 54 | 10 | 10 | 5.0% |
| deepseek-flash_off_context_on | 200 | 12 | 6.0% | 128 | 42 | 18 | 25 | 12.5% |
| deepseek-pro_off_context_off | 200 | 3 | 1.5% | 65 | 82 | 50 | 8 | 4.0% |
| deepseek-pro_off_context_on | 200 | 3 | 1.5% | 69 | 84 | 44 | 6 | 3.0% |
| mimo-flash_off_context_off | 200 | 2 | 1.0% | 153 | 20 | 25 | 6 | 3.0% |
| mimo-flash_off_context_on | 200 | 4 | 2.0% | 134 | 28 | 34 | 10 | 5.0% |
| minimax-m3.1-flash_default_context_off | 200 | 4 | 2.0% | 134 | 54 | 8 | 12 | 6.0% |
| minimax-m3.1-flash_default_context_on | 200 | 7 | 3.5% | 143 | 36 | 14 | 24 | 12.0% |
| qwen3-vl-4b_default_context_off | 121 | 0 | 0.0% | 32 | 57 | 32 | 1 | 0.8% |
| qwen3-vl-4b_default_context_on | 121 | 1 | 0.8% | 28 | 49 | 43 | 1 | 0.8% |

## 3. 旧 runner 修复 run 的语义评判（原先只有结构/参考匹配）

| arm | n | strict pass | strict rate | semantic pass | semantic rate | verdict 分布 |
|---|---:|---:|---:|---:|---:|---|
| test_v1_direct_pairs | 180 | 3 | 1.7% | 36 | 20.0% | {'unchanged': 40, 'incorrect': 75, 'equivalent': 14, 'no_submission': 29, 'valid_alternative': 22} |
| test_v1_few-shot_pairs | 180 | 8 | 4.4% | 34 | 18.9% | {'incorrect': 65, 'unchanged': 79, 'valid_alternative': 18, 'equivalent': 16, 'no_submission': 2} |
| test_v1_context_pairs | 180 | 7 | 3.9% | 43 | 23.9% | {'equivalent': 19, 'incorrect': 73, 'unchanged': 33, 'valid_alternative': 24, 'no_submission': 31} |
| test_v1_mimo_direct_pairs | 180 | 3 | 1.7% | 32 | 17.8% | {'incorrect': 98, 'unchanged': 48, 'valid_alternative': 20, 'equivalent': 12, 'no_submission': 2} |
| test_v1_mimo_few-shot_pairs | 180 | 4 | 2.2% | 16 | 8.9% | {'unchanged': 103, 'incorrect': 59, 'equivalent': 8, 'valid_alternative': 8, 'no_submission': 2} |
| test_v1_mimo_context_pairs | 180 | 5 | 2.8% | 46 | 25.6% | {'unchanged': 44, 'incorrect': 88, 'valid_alternative': 27, 'equivalent': 19, 'no_submission': 2} |

## 4. SEC Agent（DeepSeek V4.1 Flash，OpenCode Go，thinking disabled，危险片段已隔离）

- 检测（test 160，带自检 critique）：n=160，ok=159，accuracy=0.4813，macro-F1=0.4519，TP/TN/FP/FN=57/20/12/71，自检撤销 1 条。

- 修复（test 180，最多 2 次尝试，结构校验反馈）：n=180，ok=177，invalid=3，尝试次数分布 {1: 167, 2: 13}，structural_valid=177。

- 语义评判：strict pass=10/180 (5.6%)，semantic pass=53/180 (29.4%)，verdicts={'equivalent': 27, 'incorrect': 121, 'valid_alternative': 26, 'no_submission': 3, 'unchanged': 2, 'error': 1}。

- 修复阶段发现并修复了一个提示缺陷：早期版本允许模型输出无上限的 `evidence_lines`，导致长函数 8,192 token 截断；现限制为 1–5 行且验证最多 10 行，重跑后检测 159/160 ok。
- 检测准确率 0.4813 / macro-F1 0.4519（test 160，strict 口径）高于旧 runner 的 DeepSeek direct macro-F1 0.3828（但提示词不同，不能作纯模型比较）；自检仅撤销 1 条，未观察到大幅操作点变化。

## 5. SecVulEval 上已有方法结果（仓库已有真实产物）

### 5.1 检测（test 160）

| 方法 | 模型 | macro-F1 | accuracy | 备注 |
|---|---|---:|---:|---|
| runner context | test_v1_context_independent | 0.3813 | 0.3875 | 旧 runner prompt |
| runner direct | test_v1_direct_independent | 0.3828 | 0.3875 | 旧 runner prompt |
| runner few-shot | test_v1_few-shot_independent | 0.3995 | 0.4062 | 旧 runner prompt |
| runner context | test_v1_mimo_context_independent | 0.3650 | 0.3660 | 旧 runner prompt |
| runner direct | test_v1_mimo_direct_independent | 0.3456 | 0.3467 | 旧 runner prompt |
| runner few-shot | test_v1_mimo_few-shot_independent | 0.3463 | 0.3500 | 旧 runner prompt |
| evidence_prompt | DeepSeek | 0.4223 | 0.4375 | 召回+9.45pp、FPR也升 |
| evidence_prompt | MiMo | 0.4067 | 0.4188 | 召回+10.92pp、FPR也升 |
| interpretable length_short | 规则 | 0.5107 | 0.575 | MCC 0.094 |
| interpretable alloc_or_mem | 规则 | 0.3874 | 0.3875 | MCC 0.183 最高 |
| verifier_conservative | 4 臂 | post Δ ≤ 0 | — | 236 条仅撤 4 条，精度 25% |

### 5.2 配对判别（test 180）

| 方法 | DeepSeek | MiMo | 说明 |
|---|---:|---:|---|
| runner 配对 DA | 8.9%–12.2% | 9.1%–11.4% | 两侧都判 clean 为主 |
| pair_joint 强制 A/B | 76.67% | 86.67% | 长度启发式 74.44% |
| pair_debias 交换一致 | 61.67% | 74.44% | 单序高 DA 含位置效应 |
| pair_diff 交换一致 | 62.22% | 60.56% | ctrl 60.00/62.22；open 55.56/58.33 |

### 5.3 修复（旧 runner，严格参考匹配）

| arm | schema_valid/requested | exact reference match |
|---|---:|---:|
| test_v1_context_pairs | 149/180 | 4 |
| test_v1_direct_pairs | 151/180 | 3 |
| test_v1_few-shot_pairs | 178/180 | 9 |
| test_v1_mimo_context_pairs | 178/180 | 5 |
| test_v1_mimo_direct_pairs | 178/180 | 3 |
| test_v1_mimo_few-shot_pairs | 178/180 | 4 |
| repair_eval 盲评 | 30 案例/81 候选 | VR=2 17/81 (21.0%)，κ=0.015，compile 未运行 |

## 6. 本地模型与 5090

- `Qwen4-35B-A3B`（5090，llama-swap）尝试：多次调用均因 `Need 1 completely free GPU(s), found 0` 或加载中 24.4GB CUDA buffer 分配失败而未产生结果；未干扰其他用户的 GPU 进程。

- 本地替代模型：5090 上已常驻的 `qwen3-vl-4b-instruct`（端口 8000，经 SSH tunnel），完成 200 检测×2 上下文；修复每上下文 121/200 条（单条 17–25s、服务器共享导致较慢，已停止并如实按部分结果报告）。
- 5090 SSH 指令：`ssh -F C:/Users/tzh03/.ssh/config 5090`（HostName 10.19.138.148，User tangzh，key `~/.ssh/id_ed25519_kimi_5090`）；模型端点 `http://127.0.0.1:18001/v1`（Windows tunnel）或 `10.19.138.148:18000`。

## 7. 关键结论与限制

- 严格参考匹配率很低：新矩阵 DeepSeek Flash/Pro、MiMo V2.6 Flash、MiniMax M3.1 Flash 的 strict pass 仅 1.0%–6.0%（本地 qwen3-vl 0–0.8%）；语义评判后 semantic pass 仍只有 3.0%–12.5%（agent 为 29.4%），修复仍是主要瓶颈，不能宣称模型修复成功。

- 语义评判显示 strict 指标低估了相当一部分“不同但有效”的修复（尤其在旧 runner 与 agent 上），但整体错误仍以未修复/修复不完整为主；LLM 评判只给出语义参考，不是编译/PoC 或运行时正确性证明，且多位评委混用需结合 `judge_model` 字段解读。

- 新矩阵的 terse `sec200` system prompt 与旧 runner 的详细 prompt 不同，同一模型检测分数不能直接跨 prompt 比较；旧 runner 结果仅作历史对照。

- DeepSeek thinking-on 因单条 60–316s 且 repair 易在 32k token 截断，仅跑了 2 条 pilot，未跑全量；主矩阵为 thinking-off / MiniMax reasoning_effort=low / 本地无思考。

- 未做真实项目编译/PoC验证；所有修复结论仅为文本/语义评判。

## 8. 复现命令与产物

```bash
# 统一矩阵（示例：OpenCode Go DeepSeek/MiMo）
python3 runner/secvul_eval_all.py --models deepseek-flash,deepseek-pro,mimo-flash --thinking off --context both --task both --split all --workers 8
# MiniMax
python3 runner/secvul_eval_all.py --models minimax-m3.1-flash --thinking default --context both --task both --workers 6
# 语义评判
python3 runner/secvul_judge.py --matrix-dir runner/runs/secvul_eval_all --old-run runner/runs/test_v1_direct_pairs --old-run runner/runs/test_v1_few-shot_pairs --old-run runner/runs/test_v1_context_pairs --old-run runner/runs/test_v1_mimo_direct_pairs --old-run runner/runs/test_v1_mimo_few-shot_pairs --old-run runner/runs/test_v1_mimo_context_pairs --agent-run runner/runs/secvul_agent_rep --out-dir runner/runs/secvul_judge --workers 8 --judge-model gpt-6-luna
```

- 结果：`runner/runs/secvul_eval_all/`、`runner/runs/secvul_agent_det/`、`runner/runs/secvul_agent_rep/`、`runner/runs/secvul_judge/`、`runner/runs/secvul_eval_all/summary.md`。

- 代码：`runner/secvul_eval_all.py`、`runner/secvul_judge.py`、`runner/secvul_summary.py`、`runner/secvul_agent.py`、`runner/run_agent_kimi.py`、修改后的 `runner/deepseek_sec200.py` / `sec200_matrix.py` / `sec200_summary.py`。
