#!/usr/bin/env python3
"""
Sovereign Offline AI - Universal Installer & Knowledge Base Builder
Erkennt automatisch Hardware (VRAM & RAM), installiert Modelle, klont alle
29 kuratierten Repositories der Reihe nach und erstellt eine lokale Bibliothek.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

HOST = "github.com"

REPOSITORIES = {
    "lean": [
        "leanprover-community/mathlib4",
        "leanprover/theorem_proving_in_lean4",
        "joesen88/UNIQUANT-Lab-Navier",
    ],
    "mathe": [
        "openai/math",
    ],
    "coding": [
        "TheAlgorithms/Python",
        "TheAlgorithms/Java",
        "TheAlgorithms/C",
        "TheAlgorithms/C-Plus-Plus",
        "isocpp/CppCoreGuidelines",
        "rui314/chibicc",
    ],
    "hardware": [
        "KhronosGroup/OpenCL-Docs",
        "KhronosGroup/OpenCL-SDK",
        "KhronosGroup/OpenCL-Headers",
        "KhronosGroup/OpenCL-CLHPP",
        "boostorg/compute",
    ],
    "krypto": [
        "PQClean/PQClean",
        "jedisct1/libsodium",
    ],
    "ai": [
        "vwxyzjn/cleanrl",
        "karpathy/llm.c",
    ],
    "grundlagen_os_mem": [
        "munificent/craftinginterpreters",
        "mit-pdos/xv6-riscv",
        "microsoft/mimalloc",
    ],
    "datenfluss": [
        "TimelyDataflow/timely-dataflow",
        "kanaka/mal",
    ],
    "web": [
        "mdn/content",
        "chalarangelo/30-seconds-of-code",
    ],
    "papers": [
        "dair-ai/ML-Papers-of-the-Week",
        "terryum/awesome-deep-learning-papers",
        "papers-we-love/papers-we-love",
    ],
}

def detect_hardware():
    """Ermittelt System-RAM und NVIDIA VRAM (falls vorhanden)."""
    ram_gb = 0.0
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemTotal:"):
                    ram_gb = int(line.split()[1]) / (1024 ** 2)
                    break
    except Exception:
        ram_gb = 16.0

    vram_gb = 0.0
    if shutil.which("nvidia-smi"):
        try:
            out = subprocess.check_output(
                ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"],
                text=True
            )
            vram_gb = max(float(x.strip()) for x in out.strip().splitlines()) / 1024.0
        except Exception:
            pass

    return round(ram_gb, 1), round(vram_gb, 1)

def recommend_models(ram_gb: float, vram_gb: float):
    """Wählt passende Ollama-Modelle je nach erkannter Hardware."""
    if vram_gb >= 20 or (vram_gb >= 10 and ram_gb >= 48):
        return ["qwen3-coder:30b", "qwen2-math:7b"]
    elif vram_gb >= 8 or ram_gb >= 24:
        return ["qwen2.5-coder:14b", "qwen2-math:7b"]
    else:
        return ["qwen2.5-coder:7b"]

def build_knowledge_base(base_dir: Path):
    """Klont alle Repositories der Reihe nach und erstellt einen Gesamt-Index."""
    total = sum(len(v) for v in REPOSITORIES.values())
    current = 0
    index_lines = [
        "# Offline AI Knowledge Base Index\n",
        f"Location: `{base_dir}`\n\n",
    ]

    for domain, slugs in REPOSITORIES.items():
        domain_dir = base_dir / domain
        domain_dir.mkdir(parents=True, exist_ok=True)
        index_lines.append(f"## Domain: {domain}\n")

        for slug in slugs:
            current += 1
            repo_name = slug.split("/")[-1]
            target = domain_dir / repo_name
            url = f"https://{HOST}/{slug}.git"

            if target.exists():
                print(f"[{current}/{total}] [OK] {slug} bereits vorhanden.")
            else:
                print(f"[{current}/{total}] [KLONE] {slug} -> {target} ...")
                subprocess.run(["git", "clone", "--depth", "1", url, str(target)], check=True)

            index_lines.append(f"- `{domain}/{repo_name}` (Source: {slug})\n")
        index_lines.append("\n")

    index_file = base_dir / "INDEX.md"
    index_file.write_text("".join(index_lines), encoding="utf-8")
    print(f"\n[FERTIG] Alle {total} Repositories zusammengestellt. Gesamt-Index: {index_file}")

def main():
    print("=== Sovereign Offline AI - Universal Setup ===\n")
    ram_gb, vram_gb = detect_hardware()
    models = recommend_models(ram_gb, vram_gb)

    print(f"Erkannte Hardware: {ram_gb} GB System-RAM | {vram_gb} GB NVIDIA VRAM")
    print(f"Empfohlene Modelle für diesen Rechner: {', '.join(models)}\n")

    default_dir = Path.home() / "Offline_AI_KnowledgeBase"
    user_input = input(f"Zielordner für die Wissensbibliothek [{default_dir}]: ").strip()
    base_dir = Path(user_input).expanduser() if user_input else default_dir

    build_knowledge_base(base_dir)

    if shutil.which("ollama"):
        ans = input(f"\nSollen die empfohlenen Ollama-Modelle ({', '.join(models)}) jetzt geladen werden? [j/N]: ").strip().lower()
        if ans in ("j", "y", "ja", "yes"):
            for m in models:
                print(f"\n[OLLAMA] Lade {m} ...")
                subprocess.run(["ollama", "pull", m], check=True)
    else:
        print("\n[HINWEIS] Ollama ist noch nicht installiert. Installiere es zuerst, um die Modelle zu laden.")

    print("\nSetup abgeschlossen! Du kannst die Internetverbindung jetzt trennen.")

if __name__ == "__main__":
    main()
