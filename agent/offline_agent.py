import os
import subprocess
from google.antigravity import Agent, LocalOpenAIAgentConfig

LIB_PATH = os.path.expanduser("~/UNIQUANT_Wissensbibliothek")

def search_knowledge_base(query: str, domain: str = "") -> str:
    """Sucht per grep nach Code, Taktiken oder Definitionen in der Wissensbibliothek."""
    target = os.path.join(LIB_PATH, domain) if domain else LIB_PATH
    if not os.path.exists(target):
        return f"Verzeichnis nicht gefunden: {target}"
    
    cmd = ["grep", "-rnI", "--max-count=3", query, target]
    res = subprocess.run(cmd, capture_output=True, text=True)
    lines = res.stdout.splitlines()[:30]
    return "\n".join(lines) if lines else "Keine Treffer gefunden."

def read_reference_file(relative_path: str, start_line: int = 1, num_lines: int = 120) -> str:
    """Liest einen Ausschnitt aus einer gefundenen Datei der Wissensbibliothek."""
    full_path = os.path.abspath(os.path.join(LIB_PATH, relative_path))
    if not full_path.startswith(os.path.abspath(LIB_PATH)) or not os.path.isfile(full_path):
        return "Ungültiger Dateipfad."
    
    with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    snippet = lines[max(0, start_line - 1):start_line - 1 + num_lines]
    return "".join(snippet)

cfg = LocalOpenAIAgentConfig(
    model="qwen3-coder:30b",
    base_url="http://localhost:11434/v1"
)

agent = Agent(
    cfg,
    tools=[search_knowledge_base, read_reference_file],
    system_prompt=(
        "Du bist ein souveräner Offline-Forschungs- und Systementwicklungs-Agent. "
        "Nutze search_knowledge_base und read_reference_file, um exakte Vorlagen in "
        "lean, mathe, coding, hardware, krypto, ai, grundlagen_os_mem, datenfluss und web nachzuschlagen. "
        "Halte bei Lean-4-Beweisen strikte Kernel-Korrektheit (0 sorry) ein."
    )
)

if __name__ == "__main__":
    print(agent.run("Suche in 'krypto' nach ML-KEM / Kyber Implementierungsdetails und fasse die Struktur zusammen."))
