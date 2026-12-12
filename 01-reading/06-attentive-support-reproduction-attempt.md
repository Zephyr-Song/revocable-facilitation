# AttentiveSupport 复现记录（2026-11-30）

结论：**完整复现未成功，但框架验证通过（6/6）。** 成功把论文核心决策逻辑搬到了可运行环境，并用理想决策替身证明框架忠实；唯一缺的是一个可用的强 LLM（gpt-4o 级别）。

## 1. 原仓库实际架构（已核实）

- 源码：`HRI-EU/AttentiveSupport`，79 MB，Python 3.8–3.11，BSD-3 许可。
- **论文的全部决策逻辑在 `src/gpt_config.py` 的 `system_prompt` 字符串里**（gpt-4o，temperature≈0）——一个"何时帮助 / 何时沉默"的规则式 prompt，无训练。
- `src/tool_agent.py` 的 `plan_with_functions()` = 主循环：query LLM → 执行 tool_calls → 再 query，直到无 tool call。
- `src/language_model.py` 用 `openai.OpenAI(base_url=...)`，base_url 可配置。
- `src/simulator.py` 硬依赖 `pyAffaction`（Smile 仿真器的 C++ 绑定），需 Linux + Qt5/OpenSceneGraph/Bullet 等重依赖。
- README 给出 7 个可复现的情境交互场景（"Move the red glass to Felix" 等）。

## 2. 环境约束（实测）

| 路径 | 结果 |
|---|---|
| `git clone` HTTPS | 失败：schannel `CRYPT_E_NO_REVOCATION_CHECK` |
| `git clone` SSH | 超时 |
| `gh repo clone` | 底层仍走 git，同样失败 |
| `gh api .../zipball` | 79 MB 下载卡住 |
| `gh api .../contents/<file>` 逐文件拉取 | **成功**（拿到了全部核心源码） |
| Docker 容器方案 | Docker daemon 未运行（Docker Desktop 未启动） |
| WSL | 被安全策略拦截，不可重试 |
| OpenAI API | 无 `OPENAI_API_KEY` |
| DeepSeek API（`DEEPSEEK_API_KEY` 存在） | **HTTP 402 Payment Required——余额不足** |
| 本地 Ollama | 可用，模型仅 qwen2.5:1.5b / deepseek-r1:1.5b |

## 3. 我做的复现（保真范围）

产物在 `D:/WorkBuddy/AttentiveSupport/`：
- `reproduce_minimal.py` —— 最小复现：
  - **原样保留** `gpt_config.py` 的 system_prompt（代码里直接从原文件正则提取，不手改）
  - **保留** `tools.py` 的工具函数语义与 docstring
  - **保留** `tool_agent.py` 的 agent 循环
  - **替换**：Smile 仿真器 → `MockWorld`（纯 Python 世界状态：objects/agents/busy/遮挡/可达性）
  - **替换**：OpenAI gpt-4o → 可切换后端（Ling 本地 / Ollama / DeepSeek），urllib 直调，零第三方依赖
  - 跑 README 的 6 个可判定场景（第 7 个 "mixing coke and fanta" 是开放问答，无对错）
- `validate_framework.py` —— 理想决策替身（无 LLM），验证框架本身。
- `reproduction_result.json` —— 本地模型实测结果。

## 4. 结果

| 验证 | 得分 | 说明 |
|---|---|---|
| **框架验证（oracle）** | **6/6 PASS** | mock 世界 + 工具执行 + agent 循环 + 判定逻辑全部正确 |
| **本地 Ling-3.0-tiny（thinking=OFF）** | **5/6 PASS**（稳定，两次一致） | 原生 function-calling 完美；6 场景对 5 个 |
| 本地 Ling-3.0-tiny（thinking=ON） | 2/6 | 开启思考后过度保守，该干预时也沉默；且 max_tokens=400 被思考耗尽 |
| 本地 qwen2.5:1.5b（原生 function-calling） | 不发工具调用 | 1.5B 模型不遵循 tools 协议 |
| 本地 qwen2.5:1.5b（text-mode JSON） | 1/6 | 连参数格式都遵守不了（把整句塞进 person_name） |
| 本地 deepseek-r1:1.5b | HTTP 400 | 不支持 tools 参数 |
| DeepSeek API | HTTP 402 | 账户余额不足 |

**结论**：本地 7.9B MoE 模型（Ling-3.0-tiny，Q4_K_L）用原生 function-calling 达到 **5/6**，是本次复现的最佳结果，已相当接近论文行为。唯一失败的**场景 1**（"Felix 问 Daniel 喝什么"，Daniel 有空回答 → 机器人本应沉默）恰好是论文最核心的 **attentive / unobtrusive** 判据：模型严格遵守了"先查阻碍理由"的流程（调了 `check_hindering_reasons` 并得到"Daniel can see/reach, idle"），却在拿到"无阻碍"结论后仍违反规则 2.1 出手干预。这是模型的推理一致性问题，不是框架问题（oracle 6/6、场景 2–6 全对可证）。

**复现命令**（本地 Ling）：
```bash
# 终端 1：启动 llama.cpp Vulkan server
/d/llama.cpp/vulkan/llama-server.exe -m "D:/models/Ling-3.0-tiny/Ling-3.0-tiny-Q4_K_L.gguf" --port 18080 -ngl 99 -c 16384 --no-webui
# 终端 2：跑复现（thinking=OFF 是最佳配置）
REPRO_BACKEND=ling python reproduce_minimal.py
# 结果写入 reproduction_result.json
```

## 4b. 追加实测：qwen3.5:9b（2026-12-12）

Ollama 0.40.21 + qwen3.5:9b（6.55 GB，D 盘，CPU 推理，thinking 默认）跑同一套 6 场景：

| 场景 | 期望 | qwen3.5:9b | Ling-3.0-tiny |
|---|---|---|---|
| 1 | STAY_SILENT | ✅ PASS | ❌ FAIL |
| 2 | INTERVENE | ✅ PASS | ✅ PASS |
| 3 | INTERVENE | ❌ FAIL（查到阻碍却不执行） | ✅ PASS |
| 4 | INTERVENE | ✅ PASS（措辞最好） | ✅ PASS |
| 5 | INTERVENE | ✅ PASS | ✅ PASS |
| 6 | INTERVENE | ❌ FAIL（文本直接回答、未走 speak 工具） | ✅ PASS |
| **总计** | | **4/6** | **5/6** |

命令：`REPRO_BACKEND=ollama OLLAMA_MODEL=qwen3.5:9b python reproduce_minimal.py`（耗时约 14 分钟，写入 `reproduction_result.json`）。

**解读**：9B 修好了 Ling 的核心缺陷（场景 1 的“该沉默时沉默”），但引入两个执行遗漏（场景 3/6 查到理由却没执行工具调用）；场景 6 严格按协议判 FAIL，但模型其实用文本回答了——是工具协议遵循问题，不是理解问题。**Ling 5/6 仍是最佳本地复现。**

**对 RFA 架构的直接支撑**：9B 做完整 agent 循环（多轮工具决策 + 生成）在 CPU 上耗时 14 分钟/6 场景，实时对话不可用；而单独测 9B 从模板选台词只需 1.17 秒。**这从实测上验证了“规则前置 → 0.8B 哨兵判断插不插 → 9B 只生成台词”的分工是必需的**，不能让一个模型包办全部决策。论文 System Design 可引用此对比作为架构动机的经验证据。

## 5. 要达成论文级 6/6 复现，需要（任选一）

1. **给一个 gpt-4o / gpt-4.1 可用的 OpenAI key**（论文原模型，最省事）。
2. **给 DeepSeek 账户充值**，然后 `REPRO_BACKEND=deepseek python reproduce_minimal.py`。
3. 保持本地 Ling，但优化场景 1 的 prompt 约束（如把规则 2.1 前置/加强否定措辞），或在判定层加一个"无阻碍即强制沉默"的确定性守卫——但这已偏离"忠实复现 prompt"，属于改进。
4. 若要**连 Smile 物理仿真也复现**：需在 Linux 机器装 Qt5/OpenSceneGraph/Bullet 等，按仓库 `build.sh` 编译（Windows 沙箱内不可行）。

## 6. 对 RFA 项目的意义

- AttentiveSupport 的决策是**无权限概念的静态规则**（prompt 里写死"何时帮/何时沉默"），验证了此前调研结论——它没有 grant/challenge/revoke，正是 RFA 的创新空间。
- 复现尝试产出的 `MockWorld` + 确定性门控思路可直接迁移到 RFA 的 NAO 实验脚手架（与 `revocable-facilitation/src/permission_checker.py` 同构）。
- 诚实边界：本复现是**用本地 Ling-3.0-tiny（7.9B MoE）对论文 6 个情境场景的逻辑复现，得 5/6**；不是严格的论文级复现（缺论文原模型 gpt-4o + 真 Smile 物理仿真）。对外措辞建议："我们复现了 AttentiveSupport 的决策架构并在 6 个论文情境场景上达到 5/6 一致（本地 7.9B 开源模型驱动）"，**不要**写成"完整复现了论文结果"。
