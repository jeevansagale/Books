# Example execution evidence

**Date:** 21 December 2026 (Asia/Kolkata)  
**Purpose:** verify only the self-contained local teaching examples. No public host was scanned, fuzzed or exploited.

| Example | Command / method | Result | Evidence |
|---|---|---|---|
| Stack overflow vs safe counterpart | `./examples/build_and_test_stack.sh` | PASS: safe input accepted; oversized input rejected; ASan reports expected stack-buffer-overflow in deliberately vulnerable local binary; ELF hardening inspected | `stack_test_full.log` |
| Local ret2win | `./examples/build_ret2win.sh` | PASS: local toy reaches benign `win()` marker and exits; no shell/network/persistence/privilege change | `ret2win_test_full.log` |
| Endianness | GCC compile + run `endianness_demo.c` | PASS: `0x12345678` stored as `78 56 34 12` on this x86-64 host | `example_test_outputs.txt` |
| SQL injection prevention | `python examples/secure_query_demo.py` | PASS: parameterized SQLite query returns expected row; injection-shaped input returns no rows; unsafe concatenated string is printed but not executed | `example_test_outputs.txt` |
| Loopback HTTP | `python examples/local_http_demo.py` | PASS: HTTP 200, expected content type/header/body over `127.0.0.1` only | `example_test_outputs.txt` |
| Toy parser | Clang ASan/UBSan compile + valid/malformed/oversized/nonprintable inputs | PASS: valid payload accepted; other three cases rejected with expected exit codes | `example_test_outputs.txt` |
| Python source syntax | `python -m py_compile examples/*.py` | PASS | build command history |
| Shell source syntax | `bash -n examples/*.sh` | PASS | build command history |
| Graphviz | All `.dot` sources re-rendered to SVG; XML parsed | PASS | QA notes |

## Not executed

GDB, Ghidra, Burp Suite, Nmap, Wireshark/tshark, Docker, AFL++ and pwntools were not installed on the build host. Their workflows and commands are documented, but no runtime result is claimed. The toy parser was compiled and boundary-tested; an AFL++ fuzzing campaign was not run. The local Docker/VM topology was diagrammed and documented; no container lab was started because Docker was unavailable.

## Safety scope

- All binaries were built from the included local source files in a disposable build directory.
- The ret2win target is an stdin/stdout toy and only prints a lab marker/flag.
- The HTTP server bound to `127.0.0.1` on an ephemeral port.
- SQLite used an in-memory database.
- No third-party system was scanned or tested.
