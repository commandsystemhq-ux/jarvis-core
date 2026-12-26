import ast, json, re, subprocess, tempfile, time
from pathlib import Path
from typing import Dict, List

def strip_thinking(text: str) -> str:
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL | re.IGNORECASE)
    if "<think>" in text:
        text = text.split("<think>")[0]
    return text.strip()

def extract_python_code(text: str) -> str:
    cleaned = strip_thinking(text)
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if blocks:
        return blocks[-1].strip()
    m = re.search(r"```(?:python|py)?\s*\n(.*)$", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if m:
        return m.group(1).strip()
    return ""

def run_visible_tests(candidate_code: str, visible_test_code: str, timeout_sec: int = 10) -> Dict:
    if not candidate_code.strip():
        return {"ok": False, "stdout": "", "stderr": "No Python code block found in reply!", "elapsed_ms": 0.0, "timeout": False}
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        (tmp / "solution.py").write_text(candidate_code, encoding="utf-8")
        (tmp / "test_visible.py").write_text(visible_test_code, encoding="utf-8")
        t0 = time.perf_counter()
        try:
            res = subprocess.run(["python3", "test_visible.py"], cwd=tmpdir, capture_output=True, text=True, timeout=timeout_sec)
            return {"ok": res.returncode == 0, "stdout": res.stdout[:4000], "stderr": res.stderr[:4000], "elapsed_ms": round((time.perf_counter() - t0) * 1000, 1), "timeout": False}
        except subprocess.TimeoutExpired:
            return {"ok": False, "stdout": "", "stderr": f"Timeout after {timeout_sec}s", "elapsed_ms": timeout_sec * 1000, "timeout": True}
