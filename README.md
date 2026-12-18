# Sovereign Offline AI for Scientific & Systems Engineering
**A Reproducible Blueprint for Local LLM Agents, Formal Verification, and Curated Knowledge Bases**

> **Status: Alpha / Experimental Prototype (v0.1-alpha)**  
> This repository represents an early architectural blueprint and experimental setup. It is currently in an **alpha stage** and requires extensive real-world testing across different hardware configurations, operating systems, and air-gapped workflows. Issues, benchmarks, and pull requests are welcome.


**Author:** J. C. Anders (2026)  
**Target Environment:** Ubuntu Linux (CUDA / NVIDIA GPU, Hybrid VRAM + System RAM)

---

## Abstract
Modern software engineering and mathematical formalization increasingly rely on Large Language Models (LLMs). However, cloud-hosted APIs introduce critical bottlenecks for foundational research: lack of data sovereignty, non-reproducible model weights, network dependency, and unverified hallucinations in formal proof assistants (Lean 4) or low-level systems code (C, C++, OpenCL, CUDA). 

This repository provides a complete, reproducible blueprint for building an air-gapped, high-throughput local AI engineering workstation. By combining a hybrid memory strategy (**12 GB VRAM + 96 GB System RAM**) with Mixture-of-Experts (MoE) coding models, specialized theorem provers, the **Google Antigravity SDK**, and a structured local repository library, engineers can run a sovereign, compiler-verified AI setup entirely offline.

---

## 1. The Hardware & Memory Hierarchy Strategy
A frequent misconception in local AI deployment is that model size is strictly limited by GPU VRAM, or conversely, that arbitrarily large models can be streamed from NVMe storage via memory mapping (`mmap`).

| Memory Tier | Typical Bandwidth | Role in Offline AI Workstation |
| :--- | :--- | :--- |
| **GPU VRAM (12 GB)** | ~300–900 GB/s | Holds active KV-caches, dense attention layers, and fast 7B–14B specialist models at 100% GPU speed. |
| **System RAM (96 GB)** | ~40–90 GB/s | Automatically absorbs overflowing expert layers via Ollama CPU/GPU offloading without stalling inference. |
| **NVMe SSD** | ~3–7 GB/s | **Avoid for model weights** (disk streaming drops throughput below 1 token/s). Used exclusively for the local code & paper knowledge base. |

### Why Mixture-of-Experts (MoE) Excels Here
Using a 30B MoE model (`qwen3-coder:30b`, ~3.3B active parameters per generated token) on a 12 GB VRAM / 96 GB RAM workstation allows critical layers to stay in VRAM while inactive experts reside in fast system RAM. This yields 30B-class reasoning across Python, C, C++, Java, and Lean 4 at near-8B generation speeds.

---

## 2. Multi-Model Routing Architecture
Instead of forcing one model to handle every task, this blueprint pairs a high-capacity coding generalist with lightweight specialists that fit 100% into 12 GB VRAM:

1. **Generalist Systems & Web Coder (`qwen3-coder:30b`):** Handles multi-file architecture, Python, C, C++, Java, OpenCL/CUDA, and CSS/Web design (~18–20 GB hybrid VRAM/RAM).
2. **Formal Verification Specialist (`DeepSeek-Prover-V2-7B`):** Dedicated to Lean 4 tactics and formal theorem proving (~5 GB, 100% VRAM).
3. **Symbolic Mathematics & Reasoning (`qwen2-math:7b` / `deepseek-r1:32b`):** Handles algebraic derivations, step-by-step proofs, and numerical verification.

---

## 3. Quick Start

### Automated Universal Setup (`install.py`)
Instead of configuring paths manually, run the hardware-aware installer:
```bash
python3 install.py
```
It automatically detects your available system RAM and NVIDIA VRAM, recommends matching models, clones all 29 repositories sequentially into your chosen directory, and generates a master `INDEX.md`.


### Step 1: Install Ollama & Pull Models (One-Time Online Setup)
```bash
sudo apt update && sudo apt install -y curl zstd python3-venv ripgrep
curl -fsSL https://ollama.com/install.sh | sh

ollama pull qwen3-coder:30b
ollama pull qwen2-math:7b
ollama pull yothgewalt/DeepSeek-Prover-V2-7B-GGUF:Q4_K_M
```

### Step 2: Build the Offline Knowledge Base
```bash
chmod +x scripts/setup_library.sh
./scripts/setup_library.sh
```

### Step 3: Launch the Local Antigravity Agent (Air-Gapped)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install google-antigravity

# Disconnect internet and run offline:
python agent/offline_agent.py
```

---

## 4. Curated Offline Knowledge Base (All 29 Repositories)

All repositories below are automatically shallow-cloned (`--depth 1`) into `~/UNIQUANT_Wissensbibliothek` by running `./scripts/setup_library.sh`:

### Lean 4 & Formal Verification
* **[leanprover-community/mathlib4](https://github.com/leanprover-community/mathlib4)** — Core mathematical library & proof tactics for Lean 4
* **[leanprover/theorem_proving_in_lean4](https://github.com/leanprover/theorem_proving_in_lean4)** — Official reference book & examples for Lean 4
* **[joesen88/UNIQUANT-Lab-Navier](https://github.com/joesen88/UNIQUANT-Lab-Navier)** — Machine-verified 3D Navier-Stokes, CUDA 128-bit solvers & Lean 4 proofs

### Mathematics
* **[openai/math](https://github.com/openai/math)** — 752 mathematical manuscripts, reasoning traces & Lean formalizations

### Systems Programming, Algorithms & Compilers
* **[TheAlgorithms/Python](https://github.com/TheAlgorithms/Python)** — Reference implementations of algorithms in Python
* **[TheAlgorithms/Java](https://github.com/TheAlgorithms/Java)** — Reference implementations of algorithms in Java
* **[TheAlgorithms/C](https://github.com/TheAlgorithms/C)** — Reference implementations of algorithms in C
* **[TheAlgorithms/C-Plus-Plus](https://github.com/TheAlgorithms/C-Plus-Plus)** — Reference implementations of algorithms in C++
* **[isocpp/CppCoreGuidelines](https://github.com/isocpp/CppCoreGuidelines)** — Official C++ Core Guidelines by Bjarne Stroustrup & Herb Sutter
* **[rui314/chibicc](https://github.com/rui314/chibicc)** — Clean, self-contained C compiler reference implementation

### GPU Computing & OpenCL Hardware
* **[KhronosGroup/OpenCL-Docs](https://github.com/KhronosGroup/OpenCL-Docs)** — Official OpenCL C/C++ API & kernel specifications
* **[KhronosGroup/OpenCL-SDK](https://github.com/KhronosGroup/OpenCL-SDK)** — OpenCL Software Development Kit & sample kernels
* **[KhronosGroup/OpenCL-Headers](https://github.com/KhronosGroup/OpenCL-Headers)** — Official OpenCL C headers
* **[KhronosGroup/OpenCL-CLHPP](https://github.com/KhronosGroup/OpenCL-CLHPP)** — Official OpenCL C++ bindings
* **[boostorg/compute](https://github.com/boostorg/compute)** — C++ GPU computing library built on OpenCL

### Cryptography & Post-Quantum Security
* **[PQClean/PQClean](https://github.com/PQClean/PQClean)** — Clean, standalone C implementations of Post-Quantum schemes (ML-KEM, ML-DSA)
* **[jedisct1/libsodium](https://github.com/jedisct1/libsodium)** — Modern, portable C cryptography library

### AI & Reinforcement Learning
* **[vwxyzjn/cleanrl](https://github.com/vwxyzjn/cleanrl)** — Clean, single-file Reinforcement Learning implementations (PPO, DQN, SAC)
* **[karpathy/llm.c](https://github.com/karpathy/llm.c)** — LLM training & inference in pure C/CUDA without heavy frameworks

### Operating Systems, Memory & Dataflow From Scratch
* **[munificent/craftinginterpreters](https://github.com/munificent/craftinginterpreters)** — Building bytecode VMs, garbage collectors & memory management in C
* **[mit-pdos/xv6-riscv](https://github.com/mit-pdos/xv6-riscv)** — MIT's clean Unix-like teaching OS for RISC-V in C
* **[microsoft/mimalloc](https://github.com/microsoft/mimalloc)** — Compact, high-performance general purpose memory allocator
* **[TimelyDataflow/timely-dataflow](https://github.com/TimelyDataflow/timely-dataflow)** — Low-latency cyclic dataflow computation engine
* **[kanaka/mal](https://github.com/kanaka/mal)** — Make-a-Lisp: building a language from scratch in 10 incremental steps

### Web Standards & CSS
* **[mdn/content](https://github.com/mdn/content)** — Complete MDN Web Docs source (HTML, CSS Grid/Flexbox, Web APIs)
* **[chalarangelo/30-seconds-of-code](https://github.com/chalarangelo/30-seconds-of-code)** — Curated CSS, HTML, and JavaScript code snippets

### Research Papers (Raw Text & Curated Lists)
* **[dair-ai/ML-Papers-of-the-Week](https://github.com/dair-ai/ML-Papers-of-the-Week)** — Weekly curated Machine Learning research milestones
* **[terryum/awesome-deep-learning-papers](https://github.com/terryum/awesome-deep-learning-papers)** — Foundational deep learning papers
* **[papers-we-love/papers-we-love](https://github.com/papers-we-love/papers-we-love)** — Classic computer science & systems engineering papers

