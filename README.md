# Sovereign Offline AI for Scientific & Systems Engineering
**A Reproducible Blueprint for Local LLM Agents, Formal Verification, and Curated Knowledge Bases**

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
