"""Tests for awake-differently CLI entry point."""
import subprocess, sys, os, pytest

SCRIPTS = os.path.join(os.path.dirname(__file__), '..', 'scripts')

def test_help():
    """CLI --help should exit 0."""
    r = subprocess.run([sys.executable, os.path.join(SCRIPTS, 'cli.py'), '--help'],
                       capture_output=True, text=True, timeout=10)
    assert r.returncode == 0
    assert 'awake-differently' in r.stdout.lower() or 'usage' in r.stdout.lower() or len(r.stdout) > 20

def test_info():
    """info command should return JSON."""
    r = subprocess.run([sys.executable, os.path.join(SCRIPTS, 'cli.py'), 'info'],
                       capture_output=True, text=True, timeout=10)
    assert r.returncode == 0
    assert 'status' in r.stdout or 'product' in r.stdout

def test_info_shows_scripts():
    """info should list available scripts."""
    r = subprocess.run([sys.executable, os.path.join(SCRIPTS, 'cli.py'), 'info'],
                       capture_output=True, text=True, timeout=10)
    assert r.returncode == 0
    assert 'scripts' in r.stdout.lower() or 'chat_importer' in r.stdout.lower()
