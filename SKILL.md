---
name: awake-differently
description: "别样觉醒身份蒸馏 — 聊天导入、人格分析、数字分身构建、质量门禁"
license: MIT
metadata:
  author: 503496348-ops
  version: 1.0.0
triggers:
  - "身份蒸馏"
  - "数字分身"
  - "人格分析"
  - "聊天导入"
  - "avatar"
  - "persona"
---

# Awake Differently — 别样觉醒身份蒸馏

从聊天记录中蒸馏人格特征，构建可交互的数字分身。

## 核心能力

| 命令 | 说明 |
|------|------|
| `awake-differently import <source>` | 导入聊天数据 |
| `awake-differently analyze <input>` | 分析人格特征 |
| `awake-differently build` | 构建数字分身 |
| `awake-differently quality <input>` | 质量门禁检查 |
| `awake-differently info` | 产品信息 |

## 快速开始

```bash
# 导入聊天记录
python3 scripts/cli.py import /path/to/chats --output data/persona.jsonl

# 分析人格
python3 scripts/cli.py analyze data/persona.jsonl

# 构建数字分身
python3 scripts/cli.py build --persona data/persona.jsonl

# 质量检查
python3 scripts/cli.py quality output/avatar.json
```

## 架构

- `scripts/chat_importer.py` — 聊天数据导入器
- `scripts/persona_fidelity.py` — 人格保真度分析
- `scripts/digital_avatar.py` — 数字分身构建
- `scripts/quality_gate.py` — 质量门禁
- `scripts/workflow_engine.py` — 工作流引擎
- `scripts/model_router.py` — 模型路由

## 测试

```bash
python3 -m pytest tests/ -q
```
