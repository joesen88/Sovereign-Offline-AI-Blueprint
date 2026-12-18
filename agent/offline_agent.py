import base64
import json
import os
import subprocess
import urllib.request
from google.antigravity import Agent, LocalOpenAIAgentConfig

LIB_PATH = os.path.expanduser("~/Offline_AI_KnowledgeBase")
WORK_DIR = os.getcwd()

def search_knowledge_base(query: str, domain: str = "") -> str:
    """Sucht per grep nach Code, Taktiken oder Definitionen in der Wissensbibliothek."""
    target = os.path.join(LIB_PATH, domain) if domain else LIB_PATH
    if not os.path.exists(target):
        return f"Verzeichnis nicht gefunden: {target}"
    res = subprocess.run(["grep", "-rnI", "--max-count=3", query, target], capture_output=True, text=True)
    lines = res.stdout.splitlines()[:30]
    return "\n".join(lines) if lines else "Keine Treffer gefunden."

def read_file(file_path: str, start_line: int = 1, num_lines: int = 150) -> str:
    """Liest eine Datei aus der Wissensbibliothek oder dem aktuellen Arbeitsordner."""
    if os.path.isabs(file_path):
        full_path = file_path
    elif os.path.exists(os.path.join(WORK_DIR, file_path)):
        full_path = os.path.join(WORK_DIR, file_path)
    else:
        full_path = os.path.join(LIB_PATH, file_path)

    if not os.path.isfile(full_path):
        return f"Datei nicht gefunden: {full_path}"
    with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    return "".join(lines[max(0, start_line - 1):start_line - 1 + num_lines])

def write_file(relative_path: str, content: str) -> str:
    """Schreibt oder aktualisiert eine Datei im aktuellen Arbeitsordner."""
    full_path = os.path.abspath(os.path.join(WORK_DIR, relative_path))
    if not full_path.startswith(os.path.abspath(WORK_DIR)):
        return "Zugriff außerhalb des Arbeitsordners blockiert."
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Erfolgreich gespeichert: {relative_path}"

def run_local_check(command: str) -> str:
    """Führt lokale Prüf- und Compiler-Befehle (z.B. python3, gcc, lake build) im Arbeitsordner aus."""
    allowed_prefixes = ("python3 ", "gcc ", "g++ ", "javac ", "lake ", "lean ")
    if not command.strip().startswith(allowed_prefixes):
        return f"Befehl nicht erlaubt. Erlaubte Präfixe: {allowed_prefixes}"
    res = subprocess.run(command, shell=True, cwd=WORK_DIR, capture_output=True, text=True, timeout=60)
    output = (res.stdout + "\n" + res.stderr).strip()
    return f"Exit-Code: {res.returncode}\n{output[:3000]}"

def analyze_image(image_path: str, question: str = "Beschreibe das Bild und transkribiere allen enthaltenen Text, Code oder mathematische Formeln exakt.") -> str:
    """Analysiert lokale Bilder (Screenshots, Diagramme, Formeln) über das lokale Vision-Modell qwen3-vl:8b."""
    full_path = image_path if os.path.isabs(image_path) else os.path.join(WORK_DIR, image_path)
    if not os.path.isfile(full_path):
        return f"Bilddatei nicht gefunden: {full_path}"

    with open(full_path, "rb") as img_file:
        b64_data = base64.b64encode(img_file.read()).decode("utf-8")

    payload = json.dumps({
        "model": "qwen3-vl:8b",
        "prompt": question,
        "images": [b64_data],
        "stream": False
    }).encode("utf-8")

    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read().decode("utf-8"))
        return result.get("response", "Keine Antwort vom Vision-Modell.")

cfg = LocalOpenAIAgentConfig(
    model="qwen3-coder-12gb",
    base_url="http://localhost:11434/v1",
    workspaces=[WORK_DIR, LIB_PATH],
    tools=[search_knowledge_base, read_file, write_file, run_local_check, analyze_image],
    system_instructions=(
        "Du bist ein souveräner Offline-Forschungs- und Systementwicklungs-Agent. "
        "Nutze search_knowledge_base und read_file für Vorlagen in lean, mathe, coding, hardware, "
        "krypto, ai, grundlagen_os_mem, datenfluss und web. Nutze analyze_image für Screenshots/Bilder, "
        "write_file für Code im Arbeitsordner und run_local_check zum Testen mit python3, gcc oder lake. "
        "Halte bei Lean-4-Beweisen strikte Korrektheit (0 sorry) ein."
    )
)

async def main():
    async with Agent(cfg) as agent:
        print("=== Sovereign Offline Agent (Tippe 'exit' zum Beenden) ===")
        print(f"Arbeitsordner: {WORK_DIR} | Bibliothek: {LIB_PATH}\n")
        while True:
            try:
                prompt = input("\nDu > ").strip()
                if not prompt:
                    continue
                if prompt.lower() in ("exit", "quit"):
                    break
                response = await agent.chat(prompt)
                print("\nAgent >", response.text() if callable(getattr(response, "text", None)) else getattr(response, "text", response))
            except KeyboardInterrupt:
                break

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
