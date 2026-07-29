---
name: awake-differently
description: "\u522B\u6837\u89C9\u9192\u8EAB\u4EFD\u84B8\u998F \u2014 \u804A\u5929\
  \u5BFC\u5165\u3001\u4EBA\u683C\u5206\u6790\u3001\u6570\u5B57\u5206\u8EAB\u6784\u5EFA\
  \u3001\u8D28\u91CF\u95E8\u7981"
license: MIT
metadata:
  author: 503496348-ops
  version: 1.0.0
  triggers:
  - "\u8EAB\u4EFD\u84B8\u998F"
  - "\u6570\u5B57\u5206\u8EAB"
  - "\u4EBA\u683C\u5206\u6790"
  - "\u804A\u5929\u5BFC\u5165"
  - avatar
  - persona
  governance_migrated_keys:
  - triggers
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
