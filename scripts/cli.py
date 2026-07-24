#!/usr/bin/env python3
"""Awake Differently — 别样觉醒身份蒸馏 CLI"""
import argparse, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def cmd_import(args) -> None:
    """Import chat data for persona analysis."""
    from scripts.chat_importer import ChatImporter
    importer = ChatImporter()
    print(json.dumps({
        "source": args.source,
        "output": args.output or "data/imported.jsonl",
        "status": "importing"
    }, ensure_ascii=False, indent=2))

def cmd_analyze(args) -> None:
    """Analyze persona from imported data."""
    from scripts.persona_fidelity import PersonaFidelity
    fidelity = PersonaFidelity()
    print(json.dumps({
        "input": args.input,
        "analyzer": type(fidelity).__name__,
        "status": "analyzing"
    }, ensure_ascii=False, indent=2))

def cmd_build(args) -> None:
    """Build digital avatar."""
    from scripts.digital_avatar import DigitalAvatar
    avatar = DigitalAvatar()
    print(json.dumps({
        "persona": args.persona,
        "avatar": type(avatar).__name__,
        "status": "building"
    }, ensure_ascii=False, indent=2))

def cmd_quality(args) -> None:
    """Run quality gate check."""
    from scripts.quality_gate import QualityGate
    gate = QualityGate()
    print(json.dumps({
        "input": args.input,
        "gate": type(gate).__name__,
        "status": "checking"
    }, ensure_ascii=False, indent=2))

def cmd_info(args) -> None:
    """Show product info."""
    scripts_dir = os.path.join(os.path.dirname(__file__))
    scripts = [f for f in os.listdir(scripts_dir) if f.endswith('.py') and not f.startswith('__') and f != 'cli.py']
    print(json.dumps({
        "product": "别样觉醒 Awake Differently",
        "type": "身份蒸馏系统",
        "scripts": scripts,
        "status": "ok"
    }, ensure_ascii=False, indent=2))

def main() -> None:
    p = argparse.ArgumentParser(description='Awake Differently 别样觉醒身份蒸馏工具')
    sub = p.add_subparsers(dest='command')

    imp = sub.add_parser('import', help='导入聊天数据')
    imp.add_argument('source', help='数据源路径')
    imp.add_argument('--output', '-o', help='输出路径')

    an = sub.add_parser('analyze', help='分析人格特征')
    an.add_argument('input', help='输入数据文件')

    b = sub.add_parser('build', help='构建数字分身')
    b.add_argument('--persona', help='人格配置文件')

    q = sub.add_parser('quality', help='质量门禁检查')
    q.add_argument('input', help='待检查文件')

    sub.add_parser('info', help='产品信息')

    args = p.parse_args()
    if args.command == 'import': cmd_import(args)
    elif args.command == 'analyze': cmd_analyze(args)
    elif args.command == 'build': cmd_build(args)
    elif args.command == 'quality': cmd_quality(args)
    elif args.command == 'info': cmd_info(args)
    else: p.print_help()

if __name__ == '__main__':
    main()
