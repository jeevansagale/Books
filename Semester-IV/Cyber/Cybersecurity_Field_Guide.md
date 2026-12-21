::: {.cover}
# CYBERSECURITY
## Binary Exploitation · Reverse Engineering · Web Security · Pentesting

**Type:** Practical self-study field guide and lab workbook  
**Audience:** C/C++ programmer, basic Python, Arch Linux user, new to security  
**Architecture focus:** Linux x86-64 / ELF / System V AMD64 ABI  
**Roadmap:** 9 phases · 27 staged exercises · 15 primary vulnerability cards  
**Prepared:** 21 December 2026 · **Version:** 2.0  
**Lab rule:** owned systems, local toy programs, CTFs and platform-authorized labs only

**Purpose:** build transferable security fundamentals, then compare Pwn, Reverse Engineering, Web AppSec, Malware Analysis and Red/Blue Team work before committing to a specialization.
:::

## How to use this guide

- Follow the phases in order, but spend more time on the areas that hold your interest.
- Every exploit exercise in this guide is limited to a local toy binary, a disposable VM/container, a CTF or an explicitly authorized training platform.
- Read the mitigation beside every vulnerability. Understanding how to prevent a bug is part of understanding the bug.
- Record tool versions, commands, observations and the root cause in `examples/writeup_template.md`.
- Each topic follows a learning loop: core idea and mental model → diagram/table → commands or code → verified / illustrative / not-executed output → common mistake → exercise → self-check.
- Treat challenge platforms as scoped environments: follow their current rules and disclosure policies; never publish active flags or spoilers before permitted.
- The hours below are estimates for focused theory + implementation + practice, not deadlines.

## Scope, authorization and safety

**A security tool is not permission.** A system being publicly reachable, having a login page, or appearing in a search result does not authorize testing it. The default scope is only your own local machine, a lab you created, a CTF target while the event rules allow it, or a platform's intentionally vulnerable training instance.

Before a third-party assessment, obtain written authorization that identifies assets, dates, tester identities, permitted tests, prohibited actions, rate limits, test accounts, data handling and emergency contacts. Use `examples/scope_template.md`. Stop immediately if you cross scope, affect availability, encounter real user data, or expose secrets.

**Never use these labs for:** public-IP or third-party scanning without approval; credential harvesting; phishing; denial-of-service; persistence; destructive changes; lateral movement outside scope; data exfiltration; or malware execution on a host machine.

![Safe lab topology](diagrams/lab_isolation.svg){width=100%}

### Lab isolation checklist

| Layer | Required setup |
|---|---|
| Binary exploitation | Local console process; no network listener; non-root user; disposable build directory |
| Web applications | Local Docker network or VM; bind ports to `127.0.0.1`; synthetic data only |
| VM networking | Host-only or isolated network; do not use bridged mode for intentionally vulnerable targets |
| Snapshots | Snapshot before each lab; revert after unexpected behavior |
| Secrets | Use fake credentials and test tokens; never reuse real passwords |
| Malware concepts | Static analysis first; isolated disposable VM; disable shared folders, clipboard, USB passthrough and normal network access |
| Evidence | Redact tokens, cookies, personal data and internal host details from write-ups |

### Local Docker network

Pull required lab images before isolating the lab, then create a Docker internal network. `--internal` restricts connectivity to other networks; containers on that network can communicate with one another. Bind any published service to loopback only [R10, R30, R33].

```bash
# Pull before creating the isolated run environment.
sudo docker pull bkimminich/juice-shop

# Create an internal-only bridge network.
sudo docker network create --driver bridge --internal cyber-lab

# Publish the lab only on this machine's loopback interface.
sudo docker run --rm --name juice-shop --network cyber-lab \
  -p 127.0.0.1:3000:3000 bkimminich/juice-shop

# In another terminal, verify the local lab responds.
curl -I http://127.0.0.1:3000/
```

Do not attach this container to a second, internet-connected network. Docker daemon access is highly privileged; treat membership in the `docker` group as root-equivalent, and use `sudo docker` unless you have deliberately reviewed that security trade-off.

## Roadmap and estimated effort

![Nine-phase roadmap](diagrams/roadmap.svg){width=100%}

::: {.roadmap-table}
### Planning range and exit evidence

| Phase | Focus | Estimated hours | Exit evidence |
|---:|---|---:|---|
| 0 | Linux, networking, Python, Git, safe labs | 10–14 | Bandit levels + local HTTP capture |
| 1 | x86-64, stack/heap, ELF, ABI, compile/link/load | 12–16 | Explain a C function from source to disassembly |
| 2 | Reverse engineering and debugging | 18–24 | Crackme-style program analysis + notes |
| 3 | Pwn fundamentals | 20–28 | Explain and reproduce local ret2win; describe defenses |
| 4 | Intermediate pwn | 25–32 | Trace a basic ROP chain and heap bug in a CTF lab |
| 5 | Web application security | 20–26 | Complete beginner PortSwigger labs + secure fixes |
| 6 | Pentest methodology | 12–18 | Written scope, evidence and report for a lab |
| 7 | Tooling, scripting, fuzzing, malware concepts | 16–22 | Local automation + fuzzing report |
| 8 | Capstone and specialization decision | 20–30 | CTFs, write-ups and portfolio review |

**Total planning range:** approximately 153–210 focused hours. Pwn, RE and web are deliberately all sampled before choosing a primary track.
:::

---

# Phase 0 — Foundations

## 0.1 Linux workflow

You already use Arch and C/C++; focus on security-relevant Linux behavior rather than relearning shell basics.

| Area | Commands / concepts | What to understand |
|---|---|---|
| Processes | `ps`, `top`, `pgrep`, `kill`, `/proc/<pid>/` | PID, parent process, environment, memory map |
| Files / permissions | `stat`, `file`, `chmod`, `chown`, `umask`, `getfacl` | owner/group/mode, execute bit, ACL |
| Services / logs | `systemctl`, `journalctl` | unit state, boot logs, service boundaries |
| Storage | `findmnt`, `lsblk`, `mount` | filesystems, mount options, removable media |
| Networking | `ip`, `ss`, `resolvectl`, `curl` | interfaces, routes, listeners, DNS |
| Packages | `pacman -Qi`, `pacman -Si`, `pacman -Qm` | package provenance and update state |
| Debugging | `file`, `readelf`, `objdump`, `strace` | binary type, ELF metadata, disassembly, syscalls |

**Exercise:** run `id`, `uname -a`, `ip addr`, `ip route`, `ss -tulpn`, `file /bin/ls`, `readelf -h /bin/ls`. Record what each command proves and what it does not prove.

## 0.2 Networking and HTTP essentials

| Concept | Minimum useful model |
|---|---|
| IP | Addressing and routing between networks |
| TCP | Reliable, ordered byte stream; connection state |
| UDP | Datagram transport without TCP's delivery/order guarantees |
| DNS | Name-to-record resolution; cache and TTL matter |
| Port | Transport-layer endpoint identifier, not an application by itself |
| TLS | Authenticated encrypted channel; certificate validation matters |
| HTTP | Request/response application protocol; methods, headers, status, body |
| Cookie | Browser-stored name/value metadata, often used for sessions |
| Same-origin | Scheme + host + port boundary used by browser security models |
| CORS | Server-controlled browser permission for cross-origin script reads; not authentication |

### HTTP request shape

```http
GET /account HTTP/1.1
Host: lab.local
Cookie: session=LAB_FAKE_TOKEN
Accept: text/html
User-Agent: LabBrowser/1.0
```

A response contains a status line, headers and an optional body. Inspect the request and response; do not assume that a browser button sends only the visible form fields.

![Web request flow](diagrams/web_flow.svg){width=100%}

**Executed local demonstration:** `examples/local_http_demo.py` binds to `127.0.0.1` on an ephemeral port, sends one HTTP request to itself and asserts the response. It never connects to an external host.

```text
Request: GET /health HTTP/1.1 to 127.0.0.1:<ephemeral-port>
Status: 200
Content-Type: text/plain; charset=utf-8
X-Lab-Only: true
Body: CYBER_LAB_HTTP_OK
Loopback HTTP assertions: PASS
```

## 0.3 Python, Git and note-taking

- Python: functions, bytes vs strings, `struct`, `subprocess`, sockets, exceptions, virtual environments and `requests`/`urllib`.
- Git: commits, branches, diff, tags and a clean repository per lab.
- Notes: keep a `README.md`, exact tool versions, commands, expected vs observed output, root cause, fix and citations.
- Never commit challenge flags from active events, secrets, real target data or credentials.

### Arch Linux tool setup

Arch is rolling-release. Refresh the system and inspect package details before installing; exact versions change independently of this guide. The following package names were checked against the Arch package database on 21 December 2026 [R11-R14].

```bash
sudo pacman -Syu
sudo pacman -S --needed base-devel gcc clang make binutils gdb pwndbg \
  radare2 ghidra strace ltrace file git python python-pip \
  nmap wireshark-qt tcpdump docker afl++ pax-utils openssl

# Inspect current versions and dependency changes before heavy installs.
pacman -Si gdb pwndbg ghidra radare2 nmap wireshark-qt docker afl++
pacman -Q gdb pwndbg ghidra radare2
archlinux-java status
```

Notes:

- `binutils` provides `objdump`, `readelf`, `nm` and related tools. `gdb` is the debugger; `pwndbg` is a GDB enhancement. GEF is an alternative. Enable one GDB enhancement at a time to avoid conflicting startup configurations [R11, R12].
- The current Arch `ghidra` package is Ghidra 12.2 and depends on a Java 25 environment. Your existing Android Studio JDK 21 may be used by other projects; inspect the transaction and `archlinux-java status` before installing. Do not switch the system default blindly [R13].
- `radare2` provides `r2`; Cutter is an optional GUI frontend. `strace` traces system calls; `ltrace` traces dynamic-library calls; Nmap is for authorized asset inventory; Wireshark/tcpdump inspect traffic; AFL++ fuzzes programs you own or are explicitly allowed to test [R11, R14].
- For optional AUR software, inspect the PKGBUILD, maintainer history, dependencies and build steps before installing. AUR recipes are user-submitted build instructions, not official binary packages. Do not run an unfamiliar install script as root.
- Docker is optional. Do not add yourself to the `docker` group casually: access to the Docker daemon is highly privileged and can effectively grant root-level host control [R10].
- Burp Suite Community Edition is installed using PortSwigger's official Linux installer. Community provides the manual proxy/history, Repeater, Decoder, Sequencer and Comparer; Intruder is limited and the automated vulnerability scanner is a Professional feature [R15].

### Python tool isolation

```bash
mkdir -p ~/security-labs/pwntools-demo
cd ~/security-labs/pwntools-demo
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pwntools
python -c 'from pwn import context; print("pwntools import: OK")'
```

Use a project virtual environment; do not use `sudo pip`. Pwntools documents Arch as a supported POSIX-like environment, while noting Ubuntu LTS as its best-supported platform [R16]. Record `python -c 'import pwnlib; print(pwnlib.__version__)'` in your lab notes.

## Phase 0 exit checklist

- [ ] Navigate `/proc`, inspect permissions, processes and listeners.
- [ ] Explain DNS lookup, TCP handshake, HTTP request and TLS certificate role.
- [ ] Capture one local request/response and explain its headers.
- [ ] Create a Git repository and Python virtual environment.
- [ ] Start and stop a disposable isolated lab without publishing it to a LAN.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — Bandit early levels | Use `ls`, `cat`, `file`, `find` and `grep`. | Read the challenge text; inspect hidden files and permissions. | Complete the beginner Bandit path; keep notes, never publish passwords. |
| Medium — local HTTP trace | Run `local_http_demo.py`. | Identify request line, response status and custom header. | Explain each field and show the saved output. |
| Hard — lab isolation | Create a local-only container network. | Use Docker's `--internal` and a `127.0.0.1` port bind. | Demonstrate local browser access and no external container route; remove the network afterwards. |

**Why does it work?** Why does a loopback bind reduce exposure compared with publishing on `0.0.0.0`?
:::

---

# Phase 1 — Computer internals for security

## 1.1 x86-64 registers and calling convention

| Register | Common role in System V AMD64 ABI |
|---|---|
| `RAX` | Return value; syscall number in Linux syscall ABI |
| `RDI`, `RSI`, `RDX`, `RCX`, `R8`, `R9` | First six integer/pointer function arguments in that order |
| `RSP` | Stack pointer |
| `RBP` | Common frame pointer when compiler uses one; not guaranteed |
| `RBX`, `RBP`, `R12`–`R15` | Callee-saved registers |
| `RIP` | Instruction pointer |
| `EFLAGS` | Condition/control flags |

The x86-64 System V ABI defines parameter passing, preserved registers, stack alignment and process calling conventions [R5]. Compiler optimization can omit frame pointers and rearrange local variables; never assume a fixed stack layout without inspecting the binary.

### Endianness: how multi-byte values occupy memory

**Idea:** Endianness defines the order of bytes in memory for a multi-byte scalar. x86-64 uses little-endian representation: the least-significant byte is stored at the lowest address [R5].

For the 32-bit value `0x12345678`:

| Address (low → high) | Byte | Meaning |
|---|---:|---|
| `p + 0` | `0x78` | least significant |
| `p + 1` | `0x56` | |
| `p + 2` | `0x34` | |
| `p + 3` | `0x12` | most significant |

The byte sequence is `78 56 34 12`, even though the numeric value is still `0x12345678`. This matters when reading memory dumps, network/file formats, binary protocols and packed structures. Network byte order is conventionally big-endian, so convert at protocol boundaries rather than assuming host order.

```c
// C17; build with: gcc -std=c17 -Wall -Wextra endianness_demo.c -o endianness_demo
#include <stdint.h>
#include <stdio.h>

int main(void) {
    uint32_t value = UINT32_C(0x12345678);
    const unsigned char *bytes = (const unsigned char *)&value;
    printf("numeric: 0x%08x\n", value);
    printf("memory:  %02x %02x %02x %02x\n",
           bytes[0], bytes[1], bytes[2], bytes[3]);
    return 0;
}
```

**Verified on this x86-64 build host:** `numeric: 0x12345678` and `memory: 78 56 34 12`. The included `examples/endianness_demo.c` is executable; output is recorded in the execution appendix.

## 1.2 Stack, heap and process memory

- **Stack:** automatic call frames and local storage; each thread has its own stack.
- **Heap:** dynamically allocated memory managed through allocators (`malloc`/`free`, `new`/`delete`).
- **Text/code:** executable instructions.
- **Data/BSS:** initialized and zero-initialized global/static storage.
- **Mapped regions:** shared libraries, memory-mapped files and other process mappings.

![ELF file and process view](diagrams/elf_layout.svg){width=100%}

## 1.3 From C/C++ source to process

| Stage | Main activity | Useful tool |
|---|---|---|
| Preprocess | Expand headers/macros and conditional compilation | `gcc -E` |
| Compile | Translate source into assembly / compiler IR | `gcc -S`, `clang -S` |
| Assemble | Produce relocatable object code | `as`, `gcc -c` |
| Link | Resolve symbols and relocations; create executable/shared object | `ld`, compiler driver |
| Load | Kernel + dynamic loader map segments and begin execution | `readelf -l`, `/proc/<pid>/maps` |

ELF has headers, segments, sections, symbols and relocations. The loader maps `PT_LOAD` segments into the process; sections are important for linking/debugging, but not every section is independently mapped at runtime.

## 1.4 Assembly-first workflow

```bash
gcc -std=c17 -O0 -g -fno-omit-frame-pointer -S demo.c -o demo.s
gcc -std=c17 -O0 -g demo.c -o demo
objdump -d -M intel demo | less
readelf -hW demo
readelf -lW demo
readelf -sW demo | less
```

Useful instruction patterns: `push`/`pop` save and restore values; `mov` copies values; `lea` computes an address; `call` transfers control and saves a return address; `ret` returns through the saved address; `cmp` + conditional jump implement branches; `test` often checks bits/zero.

### Syscalls vs library calls

A library function such as `printf` is not itself a Linux syscall. It may eventually use lower-level calls such as `write`. Use `strace` to observe kernel-interface activity and `ltrace` to observe dynamic-library calls:

```bash
strace -f -o trace.syscalls ./your-local-program
ltrace -o trace.libs ./your-local-program
```

Only trace programs you own or are authorized to inspect.

## Phase 1 exit checklist

- [ ] Identify the first six integer argument registers and return-value register.
- [ ] Explain stack vs heap vs mapped libraries.
- [ ] Distinguish ELF section headers from program headers/segments.
- [ ] Compile a short C function to assembly and map source lines to instructions.
- [ ] Explain which activities happen at preprocessing, compilation, linking and loading.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — register trace | Compile a two-argument function. | Break at the first instruction and inspect `RDI`, `RSI`. | Match the arguments to registers using the ABI. |
| Medium — ELF survey | Run `file`, `readelf -h`, `readelf -l`. | Compare ELF type, machine and `PT_LOAD` segments. | Write a one-page map of the executable. |
| Hard — syscall/library trace | Trace a file-reading C program. | Compare `strace` and `ltrace` outputs. | Identify library calls separately from kernel syscalls. |

**Why does it work?** Why can one library call result in multiple kernel syscalls?
:::

---

# Phase 2 — Reverse engineering

## 2.1 Static vs dynamic analysis

| Static analysis | Dynamic analysis |
|---|---|
| Inspect file without executing it | Observe behavior while executing in an isolated environment |
| Imports, strings, symbols, control flow, decompiled pseudocode | Registers, memory, syscalls, files, network behavior |
| Tools: `file`, `strings`, `readelf`, `objdump`, Ghidra, radare2 | GDB, `strace`, `ltrace`, controlled VM, Wireshark |
| Limitation: obfuscation/packing can hide intent | Limitation: behavior may depend on inputs, environment or anti-debugging |

## 2.2 Repeatable RE workflow

1. **Identify:** `file sample`; record hash (`sha256sum`) and source/license.
2. **Metadata:** `readelf -hW`, `readelf -lW`, `readelf -dW`, `nm -D` where applicable.
3. **Strings/imports:** `strings -a`, `objdump -T`, `readelf -Ws`.
4. **Static flow:** open a copy in Ghidra or radare2; rename functions, annotate branches and track inputs/outputs.
5. **Dynamic behavior:** execute only benign owned challenge files in a disposable non-privileged sandbox; compare `strace`, `ltrace` and debugger observations.
6. **Hypothesis:** identify checks, transformations and success/failure branches.
7. **Patch only for study:** change a local toy binary or crackme you are permitted to modify; document the exact change and behavior difference.

### GDB command reference

```gdb
break main
run
next
step
continue
info registers
info args
info locals
disassemble /m main
x/16gx $rsp
x/8i $rip
bt
```

`x/nfu address` examines memory; `x/8gx $rsp` means eight giant-word (8-byte) units in hexadecimal from the current stack pointer. GDB documents `info registers`, `disassemble` and `x` in its current manual [R6]. The examples above are commands, not universal expected register values; values vary per run and build.

### Ghidra / radare2

- Ghidra: import file → analyze → inspect entry point and strings → locate cross-references → inspect functions and decompiler → rename variables and functions → write hypotheses.
- radare2: `r2 -A ./challenge`; `afl` lists functions, `pdf @ main` prints disassembly, `iz` lists strings, `axt @ address` searches cross-references, `q` exits. Command details can change; check `?` / help in the installed version.
- Do not interpret decompiler output as original source. It is a reconstruction that can be incomplete or misleading.

## 2.3 Crackme methodology

Start with simple license-check or password-check challenges explicitly offered for reverse-engineering practice. Identify input parsing, comparison functions, control-flow branches and success/failure outputs. First solve statically; then verify the hypothesis dynamically. Never use the workflow to bypass licensing, authentication or access controls in a commercial product.

### Anti-debugging and packing: recognition, not evasion

**Anti-debugging** is logic that changes behavior when a program detects or suspects observation. Examples include checking Linux `TracerPid`, calling `ptrace`, timing-sensitive checks, or inspecting the process environment. Treat such checks as evidence to record, not as instructions to defeat protections in third-party software. In a permitted crackme or malware-analysis lab, compare the static branch with the observed behavior and explain what assumption the check makes.

**Packing** transforms or compresses a program so the original code is not immediately visible in the on-disk file. A runtime stub may reconstruct or map the original code. Useful analyst clues include unusual section layouts, high-entropy regions, sparse imports and a mismatch between on-disk and in-memory code. None is proof on its own; ordinary software can also have unusual sections or compressed resources.

| Analyst step | Safe observation | Common mistake |
|---|---|---|
| Triage | `file`, SHA-256, ELF headers, section and segment tables | Calling a file malware because it is packed |
| Static inspection | Strings, imports, entry point, section names and cross-references | Treating missing strings as proof of maliciousness |
| Controlled runtime | Observe a benign, permitted sample in a disposable VM | Running unknown samples on the host or with shared folders |
| Report | Separate observed facts from hypotheses | Claiming a packer/anti-debug technique without evidence |

## Phase 2 exit checklist

- [ ] Produce a file triage note including SHA-256 and ELF metadata.
- [ ] Locate `main`, relevant strings and a success/failure branch.
- [ ] Set breakpoints and inspect registers/stack in GDB.
- [ ] Explain one function from Ghidra pseudocode and confirm the key behavior dynamically.
- [ ] Keep a clean reverse-engineering notebook with screenshots/commands.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — strings and imports | Start with `file`, `strings`, `readelf`. | Search for error and success messages. | Explain how each string is referenced or why it may be unused. |
| Medium — local crackme | Find input comparisons. | Trace data from input parsing to a conditional branch. | Solve the permitted challenge and document the check; no commercial software. |
| Hard — static vs dynamic | Form a hypothesis before running. | Compare imports/cross-references with observed syscalls. | Report at least one static prediction and the matching runtime observation. |

**Why does it work?** Why can static and dynamic observations disagree without either tool being broken?
:::

---

# Phase 3 — Binary exploitation fundamentals (Pwn)

**Boundary:** all demonstrations below use an intentionally vulnerable toy binary compiled locally. Do not expose it as a service or reuse its payload against another process.

## 3.1 Stack buffer overflow

A stack buffer overflow happens when a write exceeds a stack-allocated object's bounds and corrupts adjacent memory. The possible result ranges from a crash to corrupted control data; actual exploitability depends on compiler, ABI, binary layout and mitigations.

![Conceptual stack frame before overflow explanation](diagrams/stack_frame.svg){width=100%}

For a frame-pointer build, a common conceptual order is local buffer → padding → saved frame pointer → saved return address. This is not a guaranteed layout: the compiler may omit `RBP`, reorder locals, add padding, use a different prologue or optimize the object away. Inspect the exact disassembly.

### Vulnerability card — stack overflow

| Field | Notes |
|---|---|
| Root cause | Copy/read length is not bounded by destination capacity |
| Local CTF proof | In the supplied toy, `strcpy(name, input)` writes beyond `char name[16]` for long input |
| Detection | AddressSanitizer, compiler warnings, GDB, fuzzing, code review |
| Fix | Validate length; use a bounded API correctly; redesign interfaces around pointer + capacity |
| Defense in depth | Stack canary, ASLR, PIE, NX, RELRO, FORTIFY, CFI where available |

`strncpy` is not a universal drop-in fix: it can leave strings unterminated and can hide truncation. Prefer explicit length validation and APIs whose size contract is clear.

### Executed example: AddressSanitizer

Files: `examples/stack_lab.c` (deliberately unsafe) and `examples/stack_lab_safe.c` (bounded counterpart). Run:

```bash
./examples/build_and_test_stack.sh
```

Actual output excerpt from the build environment:

```text
Name accepted: Alice
Rejected: input is too long (maximum 15 bytes).
ERROR: AddressSanitizer: stack-buffer-overflow
WRITE of size 33
[32, 48) 'name' ... Memory access at offset 48 overflows this variable
SUMMARY: AddressSanitizer: stack-buffer-overflow
```

The sanitizer correctly identifies the 16-byte destination and the write beyond it. The exact addresses and stack trace are run-specific; do not copy them as constants.

## 3.2 Ret2win: local control-flow demonstration

![Local ret2win stack payload layout](diagrams/ret2win_layout.svg){width=100%}

In a simple CTF ret2win challenge, a controlled overflow changes the saved return address so the function returns to a benign `win()` function inside the same toy binary. This demonstrates control-flow corruption without launching a shell, opening a network connection or changing privileges.

The supplied `examples/ret2win_lab.c` has a fixed local `win()` function that only prints `CTF_LAB: ret2win reached` and exits. The helper derives the local symbol address from `nm` and uses the layout confirmed by this exact build's disassembly. The offset and address are compiler/build specific; they are not transferable.

```bash
./examples/build_ret2win.sh
```

Executed local output:

```text
0000000000401156 t win
<... vulnerable() disassembly: buffer at [rbp-0x20], read size 0x80 ...>
CTF_LAB: ret2win reached
CTF{local_ret2win}
RET2WIN local assertion: PASS
```

### GDB trace for the same lab

GDB was not installed in the build environment, so this session is provided as a command sequence and is marked **not executed here**:

```bash
gdb -q build/bin/ret2win_lab
```

```gdb
set disassembly-flavor intel
break vulnerable
run
info registers
p/x $rbp
p/x $rsp
disassemble vulnerable
x/8gx $rbp-0x20
```

Expected observations (not fixed addresses): `vulnerable` has a local stack allocation, the input buffer begins at the address formed from `RBP` in this unoptimized build, and the epilogue uses `leave; ret`. Step through the `read` call and inspect the memory before and after a short input. Use the disassembly, not a memorized offset. The commands are **not executed here** because GDB is not installed in the PDF build environment.

### pwntools: automate local process I/O

Pwntools is a Python toolkit commonly used to automate CTF interactions. Start with process control and byte I/O; do not begin by copying exploit payloads. The following script only launches the supplied safe program with a short argument. It is **not executed here** because pwntools is not installed in this environment [R16].

```python
# Python 3; run inside the pwntools virtual environment.
from pwn import context, process

context.log_level = "error"  # Keep routine process output readable.
target = "build/bin/stack_lab_safe"
p = process([target, "Alice"])  # Spawn only the local, safe example.
output = p.recvall(timeout=2).decode("utf-8", errors="replace")
print(output, end="")
assert "Name accepted: Alice" in output
```

Run from the project root after `examples/build_and_test_stack.sh` creates `build/bin/stack_lab_safe`. Expected output is `Name accepted: Alice`; the assertion checks the known safe program result. Never point this example at a remote service.

## 3.3 Format-string and integer bugs

### Vulnerability card — format string

| Field | Notes |
|---|---|
| Root cause | Untrusted text is treated as a formatting template, e.g. `printf(user_input)` |
| Exploit idea in a local lab | Observe how format directives make the formatter read arguments that were not supplied; write-capable directives can be more dangerous |
| Fix | Use a constant format string: `printf("%s", user_input)`; validate log fields |
| Detection | Compiler format warnings, static analysis, review of `printf`/`syslog` call sites |

### Vulnerability card — integer overflow / truncation

| Field | Notes |
|---|---|
| Root cause | Arithmetic exceeds type range, signed overflow invokes undefined behavior in C, or conversion truncates a value |
| Exploit idea in a local lab | A byte-count calculation wraps or becomes smaller than the allocation requirement |
| Fix | Validate before arithmetic; use appropriate unsigned/range-checked types; check multiplication/addition; avoid trusting converted values |
| Detection | UBSan, static analysis, boundary tests, fuzzing |

## 3.4 Shellcode and memory protections

Shellcode is machine code supplied as data and executed by a vulnerable program. Study its history and calling conventions in a local CTF, but do not use shell-spawning payloads or test them against external services. The key defensive lesson is that data memory should not be executable and writable code/data transitions must be tightly controlled.

| Mitigation | What it changes | What it does not guarantee |
|---|---|---|
| NX / non-executable stack | Prevents instruction execution from marked non-executable memory pages | Does not stop return-oriented code reuse |
| Stack canary | Detects many stack-frame overwrites before function return | Does not protect every memory bug or every function |
| ASLR | Randomizes locations of stack, libraries and mappings | Information leaks and partial randomization can weaken it |
| PIE | Allows executable code to be relocated | PIE alone is not randomization; it works with ASLR |
| RELRO | Protects relocation-related data; `full RELRO` resolves relocations early and makes relevant tables read-only | Does not fix a memory corruption bug |
| FORTIFY / bounds checks | Adds checks for certain operations when size information is available | Coverage depends on compiler, optimization and code shape |
| CFI / CET | Restricts certain invalid control-flow transfers on supported toolchain/hardware | Coverage depends on build and runtime support |

GCC documents `-fstack-protector-strong` and related instrumentation; GCC link options document PIE behavior [R7, R8].

### Defensive build example

```bash
gcc -O2 -g -fstack-protector-strong -D_FORTIFY_SOURCE=3 \
  -fPIE -pie -Wl,-z,relro,-z,now -Wl,-z,noexecstack \
  safe_program.c -o safe_program

readelf -hW safe_program
readelf -lW safe_program | grep -E 'GNU_STACK|GNU_RELRO'
readelf -dW safe_program | grep -E 'BIND_NOW|FLAGS'
```

The flags are not magic. Verify the resulting ELF and test the actual build configuration. Do not compile normal production code with protections disabled.

## Phase 3 exit checklist

- [ ] Draw a stack frame and explain each field before discussing an overwrite.
- [ ] Reproduce the ASan report and explain the violated object bound.
- [ ] Explain ret2win using the exact local disassembly and symbol address.
- [ ] Distinguish NX, canary, ASLR, PIE and RELRO.
- [ ] Explain format-string and integer bugs with a safe correction.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — ASan overflow | Run the supplied build script. | Find the buffer range and overflowing write in the sanitizer output. | Explain why a 33-byte write crosses a 16-byte object. |
| Medium — ret2win | Inspect `vulnerable()` and `win()` symbols. | Compare the local disassembly with the stack diagram. | Run the supplied local helper; output must contain the lab marker. |
| Hard — hardening audit | Build the safe binary with all flags. | Inspect ELF type, GNU_STACK, GNU_RELRO and BIND_NOW. | Produce a one-page mitigation table; explain each defense's limit. |

**Why does it work?** Why is a security flag on the compile command not proof that the final ELF has the intended property?
:::

## Choose a direction after Phase 3

Do not specialize based on tool popularity. Compare the kind of problem you enjoy solving.

| Track | Main question | Core work | Good signal that you enjoy it |
|---|---|---|---|
| Pwn / binary exploitation | How can memory/control-flow bugs alter execution? | C, assembly, ABI, GDB, mitigations, ROP and heap internals | You enjoy tracing bytes/registers and reasoning about exact layouts |
| Reverse engineering | What does an unknown program actually do? | Disassembly, decompilation, tracing, file formats, program behavior | You enjoy reconstructing intent from incomplete evidence |
| Web AppSec | Where does trust break between browser, server and data? | HTTP, auth, access control, injection, Burp, secure code | You enjoy request/response analysis and application logic |
| Malware analysis | What does suspicious code do and how can it be contained? | Static/dynamic analysis, OS behavior, indicators, sandboxing | You enjoy careful behavioral analysis and defensive response |
| Red team | Can an approved attack simulation expose a security gap? | Scoping, assessment, exploitation within rules, reporting | You enjoy varied systems and communicating risk |
| Blue team / detection | Can suspicious behavior be found and contained? | Logs, telemetry, incident response, detections, hardening | You enjoy investigation, systems visibility and response |

You can combine tracks. RE supports malware analysis and pwn; web testing and blue-team detection overlap in logging, identity and incident response.

---

# Phase 4 — Intermediate pwn

## 4.1 Return-oriented programming (ROP)

![Conceptual ROP stack layout](diagrams/rop_layout.svg){width=100%}

ROP reuses short instruction sequences already present in executable memory. Each gadget ends with a control transfer, commonly `ret`, so the stack supplies the next gadget address and any data consumed by that gadget. ROP is a response to NX: the stack itself need not contain executable instructions.

On System V AMD64, integer/pointer arguments are passed in `RDI`, `RSI`, `RDX`, `RCX`, `R8`, `R9`. A CTF exercise may use a gadget that loads a value into one of these registers, followed by a call/return into an existing function. Stack alignment and gadget side effects matter. Always draw the chain and validate register state in GDB before running the local lab.

## 4.2 GOT, PLT and ret2libc

- **PLT (Procedure Linkage Table):** code stubs used by dynamically linked calls.
- **GOT (Global Offset Table):** data entries used for address resolution.
- **Dynamic linker:** resolves external symbols according to linking mode and relocation state.
- **Address disclosure:** a program accidentally reveals a pointer/address. It can weaken ASLR if the disclosure is useful and correctly interpreted.
- **ret2libc:** reuses existing library code rather than executing injected stack bytes. Learn it only against a local CTF binary with matching libraries.

RELRO affects relocation-related data permissions. Partial and full RELRO differ; inspect the resulting binary rather than trusting the compile command. Do not apply a leak or chain to a service outside a CTF/lab scope.

### Canary and ASLR bypass: threat-model concepts

A **stack-canary bypass concept** asks how an overwrite might avoid corrupting the guard value or how a challenge might reveal it. A **ASLR bypass concept** asks whether a useful address disclosure, weak entropy or a fixed mapping defeats the intended uncertainty. These are different problems: a canary protects a stack-frame boundary, while ASLR changes address placement. PIE makes the main executable relocatable so ASLR can randomize it. In a CTF, inspect the local build's protections and record what information the challenge provides; this guide does not provide a reusable canary/ASLR bypass procedure.

**Defensive review:** remove information leaks, preserve full randomization, compile position-independent executables, enable stack protection, avoid unsafe memory operations, and test the final binary with `checksec`/ELF inspection tools whose output you understand. A mitigation is defense in depth, not a fix for the root memory-safety bug.

## 4.3 Heap internals and bugs

| Term | Meaning | Main mitigation |
|---|---|---|
| `malloc` / `free` | Dynamic allocation and release | Ownership discipline, allocator checks, sanitizers |
| tcache | Per-thread cache used by glibc malloc for certain freed chunks | Avoid relying on allocator internals; update runtime; eliminate memory corruption |
| Use-after-free | Program accesses an object after release | Clear ownership/lifetime design; avoid stale aliases; sanitizers |
| Double free | Same allocation is released more than once | Single-owner rule; state/ownership tracking; sanitizer tests |
| Heap overflow | Write exceeds allocated object bounds | Bounds checking, safe abstractions, fuzzing and ASan |

Allocator metadata and tcache details vary across glibc versions. Treat offsets, freelist encoding and exploitability as version-specific; record `ldd --version` and the challenge's libc. This guide does not provide a reusable heap exploit recipe.

### Vulnerability cards — heap lifetime and bounds

| Bug | Root cause and local proof idea | Fix / detection |
|---|---|---|
| Use-after-free (UAF) | A pointer is used after its allocation is released; a tiny owner/alias exercise can show stale access under ASan. | Make ownership/lifetime explicit; clear or invalidate aliases; use sanitizers and static analysis. |
| Double free | The same allocation is released more than once; allocator checks may abort, but exact behavior is runtime-dependent. | Single-owner release path; state tracking; test error paths under sanitizers. |
| Heap overflow | A write exceeds the requested allocation and corrupts adjacent allocator/application data. | Validate lengths and arithmetic before allocation/copy; use bounded APIs, fuzzing and ASan. |

Do not build an exploit chain from these cards. The learning objective is to recognize the lifetime/bounds error, reproduce it in a local test where safe, and show the corrected ownership or size contract.

## 4.4 seccomp

seccomp filters restrict the system calls a process may make. They reduce the kernel attack surface for a process but do not make unsafe application logic safe. Review the allowed syscall set, architecture checks and filter mode. A seccomp policy must be tested against the actual application workload; overly broad allow-lists weaken containment, overly narrow lists break valid behavior [R31].

## Phase 4 exit checklist

- [ ] Draw a ROP chain before explaining gadget execution.
- [ ] Explain why NX does not prevent code-reuse attacks.
- [ ] Explain how PLT/GOT participate in dynamic linking.
- [ ] Distinguish a pointer disclosure from control of execution.
- [ ] Explain UAF, double free, tcache and seccomp at the concept level.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — gadget reading | Disassemble a local challenge binary. | Identify short instruction sequences ending in `ret`. | Annotate their register/stack side effects; no payload required. |
| Medium — dynamic linking | Inspect imports and relocations. | Compare `readelf -r`, `objdump -T` and `objdump -d`. | Explain one imported function's PLT/GOT path. |
| Hard — heap lifetime | Write a small C ownership exercise under ASan. | Track allocation, alias, free and later access. | Fix the ownership bug and show a clean sanitizer run. |

**Why does it work?** Why does freeing an object not automatically invalidate every pointer that referred to it?
:::

---

# Phase 5 — Web application security

## 5.1 HTTP deep dive and testing workflow

Study methods, status codes, content types, cookies, session lifecycle, redirects, caching, TLS, CORS, CSP, same-origin policy and browser storage. Use Burp Community's Proxy and Repeater to compare requests; change one variable at a time and observe server-side behavior. Keep Burp pointed only at the local lab or the authorized PortSwigger Academy target.

**OWASP Top 10:2025** is the current released Top 10 awareness document as of this guide date. Its categories are [R1]:

| ID | Category |
|---|---|
| A01:2025 | Broken Access Control |
| A02:2025 | Security Misconfiguration |
| A03:2025 | Software Supply Chain Failures |
| A04:2025 | Cryptographic Failures |
| A05:2025 | Injection |
| A06:2025 | Insecure Design |
| A07:2025 | Authentication Failures |
| A08:2025 | Software or Data Integrity Failures |
| A09:2025 | Security Logging and Alerting Failures |
| A10:2025 | Mishandling of Exceptional Conditions |

OWASP Top 10 is an awareness list, not a complete test plan. For test methodology use the versioned OWASP WSTG 4.2; the WSTG project states that 5.0 is still in development [R2]. For verifiable application security requirements, use OWASP ASVS 5.0.0 as a checklist and map requirements to application context; it is a stable release published 30 May 2025 [R26]. PortSwigger Academy provides interactive labs across SQLi, XSS, CSRF, SSRF, access control, authentication, file upload, command injection, deserialization and more [R3].

## 5.2 Vulnerability cards

### SQL injection (SQLi)

| Field | Notes |
|---|---|
| Root cause | User-controlled input becomes part of SQL syntax rather than a bound value |
| Impact | Data disclosure or modification, depending on query privileges and database features |
| Lab idea | Use a PortSwigger SQLi lab or a local SQLite toy; compare raw concatenation with parameter binding |
| Fix | Parameterized queries; allow-list identifiers that cannot be parameterized; least-privilege DB account |
| Detection | Code review, SAST, authorized DAST, SQL error analysis and regression tests |

**Unsafe pattern (do not use in a real app):** `query = "... WHERE name = '" + name + "'"`. **Safe pattern:** `cursor.execute("SELECT ... WHERE name = ?", (name,))`. OWASP recommends parameterized queries and allow-listed structural choices over manual escaping [R17].

The supplied `examples/secure_query_demo.py` executes only against an in-memory SQLite database and asserts that an injection-shaped input is treated as data, not SQL syntax.

### Cross-site scripting (XSS)

| Field | Notes |
|---|---|
| Root cause | Untrusted data is inserted into an executable browser context without the correct encoding/sanitization |
| Types | Reflected, stored and DOM-based |
| Lab idea | PortSwigger XSS labs; inspect where data enters the DOM and which context receives it |
| Fix | Context-aware output encoding; safe templating; avoid unsafe HTML sinks; sanitize only when HTML is truly required; CSP as defense in depth |
| Detection | Source/sink review, browser devtools, authorized tests and regression cases |

For plain text in JavaScript, prefer `element.textContent = userInput` over `innerHTML`. HTML, attribute, URL and JavaScript contexts require different handling. OWASP's XSS prevention guidance emphasizes context-appropriate encoding and safe sinks [R18].

### Cross-site request forgery (CSRF)

| Field | Notes |
|---|---|
| Root cause | A browser sends ambient credentials with a request that the user did not intentionally initiate |
| Lab idea | PortSwigger CSRF lab using a test account and controlled browser |
| Fix | Unpredictable anti-CSRF token bound to session, SameSite cookie policy, origin checks where appropriate, re-authentication for sensitive actions |
| Detection | Test state-changing requests with and without token/origin context; verify server validation |

SameSite is defense in depth, not a replacement for robust server-side request validation in every application design.

### Server-side request forgery (SSRF)

| Field | Notes |
|---|---|
| Root cause | Server fetches a user-controlled URL without adequately restricting destination and redirects |
| Lab idea | PortSwigger SSRF labs or a local mock service; observe the trust boundary, not real internal services |
| Fix | Strict destination allow-list; resolve and validate addresses; block private/link-local/loopback ranges unless explicitly required; revalidate redirects; enforce egress policy |
| Detection | Review URL-fetching code, DNS/redirect behavior, outbound logs and allow-list tests |

Do not probe cloud metadata endpoints or internal corporate ranges. Demonstrate SSRF only in a platform-provided lab or with mock services you own.

### Broken access control / IDOR

| Field | Notes |
|---|---|
| Root cause | Server trusts a client-supplied object identifier or UI hiding instead of checking permission for that object and action |
| Lab idea | Use two fake users in a PortSwigger access-control lab; compare server authorization for each object |
| Fix | Enforce authorization server-side on every object/action; deny by default; use role/attribute checks; audit sensitive changes |
| Detection | Role matrix tests, direct-object reference tests with test accounts, authorization unit tests |

### Authentication and session flaws

| Field | Notes |
|---|---|
| Root cause | Weak recovery/reset flows, predictable tokens, missing rate limits, insecure session lifecycle or inconsistent identity checks. |
| Lab idea | Use dedicated fake accounts in platform authentication labs. |
| Fix | Strong password hashing (Argon2id/bcrypt/scrypt per platform guidance), MFA, secure random session IDs, rotate on login/privilege change, revoke on logout/reset, rate limits and safe recovery. |
| Detection | Threat-model auth flows, inspect cookie flags, test recovery and session invalidation. |

### File upload flaws

| Field | Notes |
|---|---|
| Root cause | Trusting filename or browser-provided MIME type; unsafe storage location; missing size/content checks. |
| Lab idea | Use a purpose-built PortSwigger file-upload lab; never upload executable files to a production system. |
| Fix | Allow-list required file types; verify content/signature; generate server-side names; store outside web root; size limits; malware scanning where appropriate; serve as inert downloads. |
| Detection | Upload validation tests, storage permission review, response/header checks. |

### Command injection

| Field | Notes |
|---|---|
| Root cause | Untrusted input is concatenated into a shell command. |
| Lab idea | Use a local toy program or PortSwigger command-injection lab only. |
| Fix | Avoid invoking a shell; call a process with an argument array; allow-list arguments; run with least privilege; isolate the process. |
| Detection | Search for shell execution APIs and string concatenation; use SAST and controlled regression tests. |

### Insecure deserialization

| Field | Notes |
|---|---|
| Root cause | Application trusts serialized object data from an untrusted source or invokes unsafe constructors/hooks. |
| Lab idea | Controlled PortSwigger deserialization lab with synthetic data. |
| Fix | Prefer simple data formats; validate schema; avoid polymorphic/unsafe type resolution; authenticate data where appropriate; keep libraries patched. |
| Detection | Inventory serialization APIs and types; inspect trust boundaries and dependency versions. |

### Additional classes from the prompt

| Class | Main failure | Defensive control |
|---|---|---|
| NoSQL injection | Untrusted input changes a query object/operator | Validate types and schema; build query objects from fixed keys; never pass raw client objects as filters |
| SSRF / XXE | Server-side parser or fetcher accesses untrusted destinations/resources | Disable unsafe external entity resolution; allow-list destinations; restrict egress |
| Security misconfiguration | Defaults, debug endpoints, weak headers, excess permissions | Hardened baselines, secure defaults, configuration review and drift detection |
| Software supply-chain failure | Compromised dependency/build/update path | Pin and review dependencies, verify provenance/signatures, protect CI secrets and build permissions |
| Exceptional-condition mishandling | Errors expose data, bypass authorization or leave partial state | Fail safely, roll back operations, avoid verbose production errors, log with correlation IDs |

## 5.3 Burp Suite Community workflow

1. Start Burp and use a dedicated browser profile.
2. Configure browser proxy to `127.0.0.1:8080` (default; verify your Burp listener).
3. Install Burp's CA certificate only in that dedicated test profile when HTTPS interception is needed; never globally trust it for normal browsing.
4. Browse only the local lab / explicitly authorized Academy lab.
5. Use Proxy history to understand traffic; send a request to Repeater to change one parameter at a time.
6. Record request, response, hypothesis, evidence and mitigation. Clear cookies/project history containing lab tokens after the exercise.

## Phase 5 exit checklist

- [ ] Explain HTTP request/response, cookies, session, origin and CORS.
- [ ] Complete beginner SQLi and XSS labs with mitigations written down.
- [ ] Explain CSRF, SSRF and IDOR using a trust-boundary diagram.
- [ ] Test authentication and upload behavior with fake accounts/files.
- [ ] Map observed issues to OWASP Top 10:2025 and WSTG test areas.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — SQLi prevention | Run `secure_query_demo.py`. | Compare raw concatenation with `?` parameter binding. | Explain why the probe string remains a value; assertions pass. |
| Medium — access control | Use a two-user Academy lab. | Change only the object identifier and observe server authorization. | Show the authorization flaw and the server-side ownership/role fix. |
| Hard — SSRF reasoning | Use the SSRF Academy topic. | Draw browser → app → URL fetcher → destination trust boundaries. | Produce a defense checklist: allow-list, DNS/redirect validation, egress block, logging. |

**Why does it work?** Why is validating only the URL string before DNS resolution insufficient?
:::

---

# Phase 6 — Pentesting methodology

## 6.1 Rules of engagement and assessment flow

![Controlled assessment workflow](diagrams/pentest_method.svg){width=100%}

| Stage | Work | Output |
|---|---|---|
| Authorization | Confirm owner, scope, testing dates, identities and rules | Signed scope / rules of engagement |
| Plan | Test accounts, safe windows, rate limits, stop conditions | Test plan |
| Reconnaissance | Discover only listed assets; passive before active where possible | Asset inventory |
| Enumeration | Identify exposed services/features and versions within scope | Evidence-backed service map |
| Validation | Confirm suspected weaknesses with minimal non-destructive proof | Reproducible finding |
| Risk analysis | Assess demonstrated impact, likelihood and affected assets | Severity rationale |
| Reporting | State evidence, root cause, impact, fix and retest steps | Technical + executive report |
| Retest / closure | Verify remediation, remove lab artifacts, close access | Retest record and closure |

## 6.2 Authorized reconnaissance on localhost

Use Nmap only against `127.0.0.1` or an explicit lab IP included in written scope.

```bash
# Safe local example: inspect services listening on this machine.
nmap -sV -oN localhost-services.txt 127.0.0.1
```

The result is an inventory, not a vulnerability verdict. A service banner may be wrong, hidden, proxied or patched. Validate versions and configuration with the owner before reporting.

For web path discovery (`gobuster`, `ffuf`) or exploitation frameworks (Metasploit), use only a deliberately vulnerable local app or a named platform lab. Keep request rate low and follow the lab terms. Metasploit is a framework for validating known weaknesses in controlled exercises; a module's availability is not proof that a target is vulnerable. Record the exact target version and the lab rule authorizing the test.

**Privilege escalation** studies how a low-privilege account may gain permissions because of an unsafe local configuration or software flaw. For Linux, learn the categories (overly broad sudo rules, writable service paths, unsafe file permissions/capabilities, exposed secrets); for Windows, learn service permissions, scheduled tasks, token/ACL boundaries and insecure configuration. Practice only in purpose-built local VMs/rooms and write the remediation beside the finding.

**Pivoting** is a network-topology concept: an approved assessment may include a second lab subnet reachable only through a designated jump host. For this guide, draw the permitted route, list every in-scope subnet and explain where segmentation should block traffic. Do not use pivoting techniques to move beyond an explicitly authorized lab boundary; no tunnelling or lateral-movement recipe is provided here.

## 6.3 Finding quality and reporting

A useful finding includes: title, severity rationale, affected endpoint/component, preconditions, concise reproduction in authorized scope, observed evidence, impact that was actually demonstrated, root cause, remediation, references and retest case. Avoid exaggerated severity and do not include real tokens or personal information.

### Example finding shape

| Field | Example (illustrative only) |
|---|---|
| Title | Authenticated user can access another test user's record |
| Root cause | Server checks login state but not record ownership |
| Evidence | Test user A requested a record ID assigned to test user B; server returned it |
| Impact | Cross-account data exposure within the tested application role model |
| Fix | Enforce owner/role authorization on every read and write; add regression tests |
| Retest | Repeat cross-user request; expect a deny response and no data in body |

## Phase 6 exit checklist

- [ ] Produce written scope before any third-party assessment.
- [ ] Inventory only authorized local/lab services.
- [ ] Separate observation, hypothesis and confirmed finding.
- [ ] Include minimal evidence and a concrete fix.
- [ ] State what was not tested and any limitations.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — scope draft | Use `scope_template.md`. | Define hosts, dates, exclusions and stop conditions. | Complete a sample scope for Juice Shop on localhost. |
| Medium — local recon | Start a local lab service. | Scan only `127.0.0.1`. | Save Nmap output and distinguish open service from a confirmed vulnerability. |
| Hard — mini assessment | Use two test roles in a local app. | Test one access-control boundary and stop at proof. | Deliver a concise finding with evidence, impact, fix and retest case. |

**Why does it work?** Why is a confirmed authorization defect stronger evidence than a service banner or scanner alert?
:::

---

# Phase 7 — Tools, automation and fuzzing

## 7.1 Python automation

Automate repeatable tasks: parse a local file, compare HTTP responses in a lab, normalize findings, compute hashes, generate a report, or run test cases. Avoid building a broad scanner before you understand its target, scope and false-positive behavior.

**Acceptance for a small lab helper:**

- accepts an explicit local target / input file;
- validates user-provided values;
- sets a timeout and a low request rate;
- never scans a range or arbitrary URL by default;
- logs only non-sensitive metadata;
- returns exit codes and structured output;
- has a regression test.

**Local pwntools example:** `examples/pwntools_local_demo.py` launches only `build/bin/stack_lab_safe` with the safe argument `Alice`. It demonstrates process I/O without crafting an exploit payload. This example is syntax-checked but not run here because pwntools is not installed in the build environment.

## 7.2 Wireshark and tcpdump

Capture traffic only on your own machine/lab interface. Useful Wireshark display filters include:

| Filter | Meaning |
|---|---|
| `dns` | DNS messages |
| `tcp` | TCP packets |
| `http` | Decoded HTTP where visible |
| `tcp.port == 8080` | TCP packets using port 8080 |
| `ip.addr == 127.0.0.1` | Loopback-address traffic |
| `tls` | TLS protocol records |

TLS encrypts application content; a packet capture alone does not reveal HTTPS plaintext. Use an explicitly configured local proxy and test browser profile only when authorized.

## 7.3 Fuzzing with AFL++

Fuzzing repeatedly mutates input to explore program behavior and detect crashes or sanitizer findings. Use it against a small parser/program you own and build with AFL++ instrumentation. Keep corpus, output directory and resource limits separate.

```bash
# Run from the guide's examples directory; only the supplied local parser is targeted.
mkdir -p ../build/afl-seeds ../build/afl-findings
echo 'MSG:hello' > ../build/afl-seeds/seed1
AFL_USE_ASAN=1 afl-cc -g -O1 toy_parser.c -o ../build/toy_parser_fuzz
afl-fuzz -i ../build/afl-seeds -o ../build/afl-findings -- ../build/toy_parser_fuzz @@
```

`examples/toy_parser.c` is a bounded toy parser included with the package. AFL++ is not installed in the build environment, so the AFL++ run is **not executed**; the source is compiled and boundary-tested with the available compiler. A crash is a starting point, not automatically a security vulnerability. Minimize the input, reproduce, identify root cause, fix and add a regression test.

## 7.4 Malware analysis concepts

Start with hashes, metadata, strings, imports, file format, static behavior and sandbox reports from reputable training sources. Dynamic analysis belongs in a disposable VM with snapshots, no shared folders/clipboard/USB, no personal accounts and no normal network path. Do not fetch or execute live malware samples on your everyday host. Do not attempt persistence, evasion or deployment; the goal here is classification, containment and defensive indicators.

## Phase 7 exit checklist

- [ ] Write a Python helper with explicit input scope and timeouts.
- [ ] Explain a packet capture while distinguishing TLS metadata from plaintext.
- [ ] Run a fuzzer against a small owned parser and triage a crash.
- [ ] Produce a minimal reproduction and regression test.
- [ ] Explain safe static/dynamic malware-analysis boundaries.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — HTTP metadata parser | Use `local_http_demo.py` output. | Extract status, headers and body into a dictionary. | Unit tests pass; script only uses loopback. |
| Medium — packet reading | Capture a local HTTP exchange. | Filter on loopback and the local port. | Annotate one request and response; do not claim TLS payload is readable. |
| Hard — fuzz a toy parser | Build with AFL++ instrumentation and ASan. | Begin with one valid seed and a small time budget. | Save one minimized crash or document no crash found; fix and regression-test if found. |

**Why does it work?** Why must a fuzz crash be minimized and reproduced before it becomes a reported defect?
:::

---

# Phase 8 — Capstone and specialization

## Capstone requirements

- Participate in **3 live CTF events** or official practice competitions. Follow event rules and do not publish active flags/solutions.
- Publish **5 high-quality write-ups** after the relevant challenge/event permits disclosure.
- Solve **10 Pwn + 10 RE + 10 Web** challenges across legal platforms. Track difficulty and the concepts learned, not only completion count.
- Build one small portfolio project: local binary triage helper, CTF note/report generator, HTTP diff tool or a safe test harness.

### Capstone acceptance table

| Deliverable | Acceptance criteria |
|---|---|
| Challenge tracker | 30 solves with category, date, difficulty, source and key concept |
| Write-ups | 5 posts with summary, environment, evidence, root cause, impact, mitigation and references |
| CTF participation | 3 event records; no rule violations; write-ups published only when permitted |
| Automation project | Reproducible install, tests, scoped inputs, clear README and no hardcoded secrets |
| Specialization choice | Choose primary track + secondary track using evidence from phases 2–7 |

## Final specialization comparison

| Track | Foundation | Next advanced topics | Portfolio evidence |
|---|---|---|---|
| Pwn | C, x86-64, GDB, ELF | ROP, libc, heap, mitigations, fuzzing | Local CTF write-ups and root-cause/fix analyses |
| RE | ELF, assembly, control flow, Ghidra | compiler optimizations, packers, obfuscation, dynamic tracing | Crackme/reversing notes and a benign binary-analysis tool |
| Web | HTTP, sessions, access control, Burp | API testing, OAuth, SSRF, business logic, secure code | PortSwigger progress + secure code patches |
| Malware analysis | OS internals, ELF/PE, static analysis | sandboxing, behavior analysis, detection engineering | Safe sample reports with indicators and containment notes |
| Red team | networks, identity, methodology | enterprise assessment, AD labs, reporting | Approved lab assessment report and rules-of-engagement evidence |
| Blue team | Linux/Windows logs, networking | SIEM, detection engineering, incident response, threat hunting | Detection rules, incident timeline and hardening guide |

## Final exit checklist

- [ ] Three CTF participation records and permitted write-ups.
- [ ] Ten completed challenges in each of Pwn, RE and Web.
- [ ] Five public write-ups reviewed for safety, accuracy and clarity.
- [ ] One automation/project repository with tests and documentation.
- [ ] Specialization decision supported by actual challenge experience.

::: {.challenge-set}
| Challenge | Hint 1 | Hint 2 | Solution / acceptance |
|---|---|---|---|
| Easy — portfolio audit | Review the last five lab notes. | Add tool versions, mitigations and sources. | Every write-up is reproducible and has no secrets/active flags. |
| Medium — specialization trial | Pick one Pwn, one RE and one Web challenge. | Compare time, curiosity, frustration and learning retention. | Write a one-page decision with evidence for primary + secondary tracks. |
| Hard — capstone review | Audit all deliverables against acceptance criteria. | Ask a peer to reproduce one lab from your write-up. | Fix gaps and publish only after scope, accuracy and disclosure checks pass. |

**Why does it work?** What evidence would convince another learner that your write-up is reproducible and safe to publish?
:::

---

# Quick reference

## GDB essentials

| Command | Use |
|---|---|
| `break main` | Set breakpoint at function |
| `run` | Start the program |
| `next` / `step` | Step over / into source line |
| `continue` | Continue to next stop |
| `info registers` | Inspect registers |
| `disassemble /m function` | Source + machine code |
| `x/16gx $rsp` | Examine 16 8-byte words at stack pointer |
| `x/8i $rip` | Examine next eight instructions |
| `bt` | Backtrace |
| `info proc mappings` | Inspect process mappings (platform support varies) |

## Binary triage quick sheet

```bash
file ./challenge
sha256sum ./challenge
readelf -hW ./challenge
readelf -lW ./challenge
readelf -dW ./challenge
readelf -sW ./challenge | less
strings -a ./challenge | less
objdump -d -M intel ./challenge | less
nm -D ./challenge
```

## Web test quick sheet

| Task | Tool / observation |
|---|---|
| Inspect request | Burp Proxy history or browser DevTools |
| Change one parameter | Burp Repeater (lab only) |
| Check access control | Two test accounts / role matrix |
| Check SQLi defenses | Code review for parameterized queries; authorized training lab |
| Check XSS defenses | Context-aware output encoding and safe DOM sinks |
| Check CSRF defenses | Token/session/origin checks on state-changing routes |
| Check SSRF defenses | URL allow-list, DNS/redirect validation, egress policy |

## Tool roles

| Tool | Main role | Reminder |
|---|---|---|
| GDB + pwndbg | Debugging, registers, stack and control flow | Local binaries / authorized labs |
| objdump / readelf / nm | Disassembly, ELF metadata and symbols | Static inspection |
| Ghidra | Static analysis and decompiler | Decompiler output is an approximation |
| radare2 / Cutter | RE, disassembly and analysis | Check command version/help |
| pwntools | Python CTF automation | Use a virtual environment |
| Burp Community | Manual web proxy and request analysis | Only local or authorized targets |
| Nmap | Authorized service inventory | Explicit scope only |
| Wireshark / tcpdump | Traffic capture and protocol analysis | Capture your own lab traffic |
| AFL++ | Coverage-guided fuzzing | Fuzz software you own or may test |

## Learning resources

| Resource | Best use |
|---|---|
| [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) | Linux CLI and basic security workflow |
| [pwn.college](https://pwn.college/) | Structured systems, binary exploitation and related learning |
| picoCTF | Beginner-friendly CTF practice across categories |
| [ROP Emporium](https://ropemporium.com/) | Focused, staged ROP challenges |
| [Nightmare](https://guyinatuxedo.github.io/) | Binary exploitation notes and challenge walkthroughs; cross-check tool/version assumptions |
| [crackmes.one](https://crackmes.one/) | Purpose-built permitted reverse-engineering practice programs; not commercial software cracking |
| PortSwigger Web Security Academy | Free interactive web-security topics and labs |
| [CTFtime](https://ctftime.org/) | CTF event discovery; check team/individual eligibility and each event's rules |
| [LiveOverflow](https://liveoverflow.com/) | Conceptual videos on binary exploitation and security |

## References — sources used

- [R1] OWASP, *Top 10:2025*. <https://top10.owasp.org/>
- [R2] OWASP, *Web Security Testing Guide*; v4.2 is the latest versioned release and v5.0 is in development. <https://owasp.org/www-project-web-security-testing-guide/>
- [R3] PortSwigger, *Web Security Academy — all topics and labs*. <https://portswigger.net/web-security/all-labs>
- [R4] OverTheWire, *Bandit*. <https://overthewire.org/wargames/bandit/>
- [R5] Linux Foundation, *System V Application Binary Interface: AMD64 Architecture Processor Supplement*. <https://refspecs.linuxfoundation.org/elf/x86_64-SysV-psABI.pdf>
- [R6] GNU Project, *Debugging with GDB* (current online manual). <https://sourceware.org/gdb/current/onlinedocs/gdb.html>
- [R7] GNU Compiler Collection, *Instrumentation Options* (`-fstack-protector-strong`, sanitizers and hardening). <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
- [R8] GNU Compiler Collection, *Link Options* (`-pie`, `-no-pie`). <https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html>
- [R9] Docker, *docker network create* — `--internal` behavior. <https://docs.docker.com/reference/cli/docker/network/create/>
- [R10] Docker, *docker run* networking reference. <https://docs.docker.com/reference/cli/docker/container/run/>
- [R11] Arch Linux package database: GDB, radare2, Nmap, Docker, binutils, tcpdump and related package details. <https://archlinux.org/packages/>
- [R12] Arch Linux package database: `pwndbg`. <https://archlinux.org/packages/extra/any/pwndbg/>
- [R13] Arch Linux package database: `ghidra` and its Java environment dependency. <https://archlinux.org/packages/extra/x86_64/ghidra/>
- [R14] Arch Linux package database: `wireshark-qt` and `afl++`. <https://archlinux.org/packages/extra/x86_64/wireshark-qt/> and <https://archlinux.org/packages/extra/x86_64/afl%2B%2B/>
- [R15] PortSwigger, *Burp Suite Community Edition*. <https://portswigger.net/burp/communitydownload>
- [R16] Pwntools, *Installation Guide* (4.15.1 docs). <https://docs.pwntools.com/en/stable/install.html>
- [R17] OWASP, *SQL Injection Prevention Cheat Sheet*. <https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html>
- [R18] OWASP, *Cross Site Scripting Prevention Cheat Sheet*. <https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html>
- [R19] AFL++, official documentation and project site. <https://aflplus.plus/>
- [R20] pwn.college, official learning platform. <https://pwn.college/>
- [R21] ROP Emporium, official challenge site. <https://ropemporium.com/>
- [R22] crackmes.one, FAQ and submission policy for educational reverse-engineering challenges. <https://crackmes.one/faq>
- [R23] guyinatuxedo, *Nightmare* binary exploitation / reverse-engineering course. <https://guyinatuxedo.github.io/>
- [R24] LiveOverflow, educational security and CTF material. <https://liveoverflow.com/>
- [R25] CTFtime, competition calendar and organizer information. <https://ctftime.org/>
- [R26] OWASP, *Application Security Verification Standard 5.0.0* — stable release published 30 May 2025. <https://asvs.owasp.org/> and <https://asvs.owasp.org/downloads/>
- [R27] Arch Linux package database, *Ghidra 12.2-1* — current package and Java 25 dependency, checked 21 December 2026. <https://archlinux.org/packages/extra/x86_64/ghidra/>
- [R28] Arch Linux package database, *GDB 18.1-4* and *pwndbg 2026.09.15-1*, checked 21 December 2026. <https://archlinux.org/packages/extra/x86_64/gdb/> and <https://archlinux.org/packages/extra/any/pwndbg/>
- [R29] Arch Linux security package database, *radare2 6.2.2-1* in Extra, checked 21 December 2026. <https://security.archlinux.org/package/radare2>
- [R30] Docker Docs, *docker network create* — `--internal` isolates containers from other networks. <https://docs.docker.com/reference/cli/docker/network/create/>
- [R31] Linux man-pages project, *seccomp(2)* — syscall filtering modes and caveats. <https://man7.org/linux/man-pages/man2/seccomp.2.html>
- [R32] AFL++, *Quick Start Guide* — instrumented target, seed corpus and bounded fuzz workflow. <https://aflplus.plus/docs/quickstartguide/>
- [R33] Docker Docs, *docker run* — port publishing and host bind-address behavior. <https://docs.docker.com/reference/cli/docker/container/run/>

## Execution and version notes

**Build environment checked 21 December 2026:** Python 3.13.5; GCC 14.2.0; Clang 17.0.0; Node.js 22.16.0; Graphviz 2.42.4; Pandoc 3.1.11.1; WeasyPrint 68.0. The PDF build environment did not contain GDB, Ghidra, Burp Suite, Nmap, Wireshark/tshark, Docker, AFL++ or pwntools.

- **Endianness demonstration:** compiled and executed on x86-64; output was `numeric: 0x12345678` and `memory: 78 56 34 12`.
- **Toy parser:** compiled with Clang AddressSanitizer + UndefinedBehaviorSanitizer; valid input accepted, bad header rejected and oversized input rejected; all boundary assertions passed. AFL++ itself was not installed, so a fuzz campaign was not executed.
- **Python SQL-injection demonstration:** executed successfully against an in-memory SQLite database; parameterized-query assertions passed.
- **Local HTTP demonstration:** executed successfully; request/response assertions passed on `127.0.0.1`.
- **ASan stack-overflow demonstration:** intentionally unsafe toy program compiled and executed; AddressSanitizer reported a stack-buffer-overflow. The safe counterpart rejected oversized input.
- **Local ret2win demonstration:** intentionally vulnerable x86-64 toy program compiled; the local-only helper reached the benign `win()` function and assertion passed. This exact offset/address belongs only to this build.
- **ELF hardening inspection:** executed using `file`, `readelf`, `objdump` and `nm`; the safe binary was PIE, had a non-executable GNU_STACK, GNU_RELRO and BIND_NOW.
- **GDB command session:** not executed in the build environment because GDB was not installed here. Commands are provided for the user's Arch environment.
- **Burp, Ghidra, Nmap, Wireshark, Docker and AFL++ labs:** not executed in the build environment. Setup commands and exercises are supplied; install and run them only in the intended authorized lab.

**Version 2.0 · 21 Dec 2026:** Rebuilt using the `create-educational-pdfs` skill; added a 56-item coverage matrix, improved page design and print typography, explicit missing topics (endianness, anti-debugging/packing, heap bug cards, pwntools, Metasploit/privesc/pivoting), updated OWASP/Arch references and repeated PDF render/inspect QA.

