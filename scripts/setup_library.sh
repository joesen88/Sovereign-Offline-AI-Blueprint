#!/usr/bin/env bash
set -e

BASE_DIR="${1:-$HOME/UNIQUANT_Wissensbibliothek}"
H="github.com"

echo "Erstelle Wissensbibliothek unter: $BASE_DIR"
mkdir -p "$BASE_DIR"/{lean,mathe,coding,hardware,krypto,ai,grundlagen_os_mem,datenfluss,web,papers}

clone_repos() {
    local target_dir="$1"
    shift
    cd "$target_dir"
    for r in "$@"; do
        local name="${r##*/}"
        if [ -d "$name" ]; then
            echo "[OK] $name existiert bereits."
        else
            echo "[CLONE] Lade $r ..."
            git clone --depth 1 "https://$H/$r.git"
        fi
    done
}

clone_repos "$BASE_DIR/lean" \
    "leanprover-community/mathlib4" \
    "leanprover/theorem_proving_in_lean4" \
    "joesen88/UNIQUANT-Lab-Navier"

clone_repos "$BASE_DIR/mathe" \
    "openai/math"

clone_repos "$BASE_DIR/coding" \
    "TheAlgorithms/Python" \
    "TheAlgorithms/Java" \
    "TheAlgorithms/C" \
    "TheAlgorithms/C-Plus-Plus" \
    "isocpp/CppCoreGuidelines" \
    "rui314/chibicc"

clone_repos "$BASE_DIR/hardware" \
    "KhronosGroup/OpenCL-Docs" \
    "KhronosGroup/OpenCL-SDK" \
    "KhronosGroup/OpenCL-Headers" \
    "KhronosGroup/OpenCL-CLHPP" \
    "boostorg/compute"

clone_repos "$BASE_DIR/krypto" \
    "PQClean/PQClean" \
    "jedisct1/libsodium"

clone_repos "$BASE_DIR/ai" \
    "vwxyzjn/cleanrl" \
    "karpathy/llm.c"

clone_repos "$BASE_DIR/grundlagen_os_mem" \
    "munificent/craftinginterpreters" \
    "mit-pdos/xv6-riscv" \
    "microsoft/mimalloc"

clone_repos "$BASE_DIR/datenfluss" \
    "TimelyDataflow/timely-dataflow" \
    "kanaka/mal"

clone_repos "$BASE_DIR/web" \
    "mdn/content" \
    "chalarangelo/30-seconds-of-code"

clone_repos "$BASE_DIR/papers" \
    "dair-ai/ML-Papers-of-the-Week" \
    "terryum/awesome-deep-learning-papers" \
    "papers-we-love/papers-we-love"

echo "Fertig! Alle Repositories sind offline unter $BASE_DIR verfügbar."
