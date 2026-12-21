#!/usr/bin/env python3
"""Use pwntools to run only the supplied safe local stack example."""
from pathlib import Path
from pwn import context, process

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "build" / "bin" / "stack_lab_safe"

if not TARGET.is_file():
    raise SystemExit("Build first: ./examples/build_and_test_stack.sh")

context.log_level = "error"
proc = process([str(TARGET), "Alice"])
output = proc.recvall(timeout=2).decode("utf-8", errors="replace")
print(output, end="")
if "Name accepted: Alice" not in output or proc.poll() != 0:
    raise SystemExit("Local safe-process assertion failed")
print("pwntools local-process assertion: PASS")
