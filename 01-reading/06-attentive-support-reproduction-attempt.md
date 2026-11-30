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
  - **替换**：OpenAI gpt-4o → 可切换后端（Ollama / DeepSeek），urllib 直调，零第三方依赖
  - 跑 README 的 6 个可判定场景（第 7 个 "mixing coke and fanta" 是开放问答，无对错）
- `validate_framework.py` —— 理想决策替身（无 LLM），验证框架本身。
- `reproduction_result.json` —— 本地模型实测结果。

## 4. 结果

| 验证 | 得分 | 说明 |
|---|---|---|
| **框架验证（oracle）** | **6/6 PASS** | mock 世界 + 工具执行 + agent 循环 + 判定逻辑全部正确。换上 gpt-4o 即可跑论文结果 |
| 本地 qwen2.5:1.5b（原生 function-calling） | 不发工具调用 | 1.5B 模型不遵循 tools 协议 |
| 本地 qwen2.5:1.5b（text-mode JSON） | 1/6 | 连参数格式都遵守不了（把整句塞进 person_name） |
| 本地 deepseek-r1:1.5b | HTTP 400 | 不支持 tools 参数 |
| DeepSeek API | HTTP 402 | 账户余额不足 |

**失败的锅在模型，不在框架**：oracle 6/6 证明，只要 LLM 能正确输出工具调用，结果就对。

## 5. 要完成真正复现，需要（任选一）

1. **给一个 gpt-4o / gpt-4.1 可用的 OpenAI key**（最省事，直接 `REPRO_BACKEND=...` 配置）。
2. **给 DeepSeek 账户充值**，然后 `REPRO_BACKEND=deepseek python reproduce_minimal.py`。
3. **本地部署一个 ≥7B 且支持 function-calling 的模型**（如 qwen2.5:7b-instruct），`OLLAMA_MODEL=qwen2.5:7b-instruct REPRO_TEXT_MODE=... python reproduce_minimal.py`。1.5B 不够。
4. 若要**连 Smile 物理仿真也复现**：需在 Linux 机器装 Qt5/OpenSceneGraph/Bullet 等，按仓库 `build.sh` 编译（Windows 沙箱内不可行）。

## 6. 对 RFA 项目的意义

- AttentiveSupport 的决策是**无权限概念的静态规则**（prompt 里写死"何时帮/何时沉默"），验证了此前调研结论——它没有 grant/challenge/revoke，正是 RFA 的创新空间。
- 复现尝试产出的 `MockWorld` + 确定性门控思路可直接迁移到 RFA 的 NAO 实验脚手架（与 `revocable-facilitation/src/permission_checker.py` 同构）。
- 诚实边界：本复现**不是论文级复现**（缺 gpt-4o + 真 Smile），不可写进论文声称"已复现 AttentiveSupport 结果"。可作为复现尝试的方法记录。
