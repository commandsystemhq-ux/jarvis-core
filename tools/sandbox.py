import ast
import json
import re
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Dict, List


def extract_python_code(text: str) -> str:
    """يستخرج آخر بلوك كود بايثون من رد الموديل."""
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if blocks:
        return blocks[-1].strip()
    return text.strip()


def run_python_sandbox(code: str, timeout_sec: int = 5) -> Dict:
    """يشغّل كود بايثون في عملية معزولة بحد وقت (مناسبة لبيئة Kaggle/Docker)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        script = Path(tmpdir) / "run.py"
        script.write_text(code, encoding="utf-8")
        t0 = time.perf_counter()
        try:
            res = subprocess.run(
                ["python3", "-I", str(script)],
                cwd=tmpdir,
                capture_output=True,
                text=True,
                timeout=timeout_sec,
            )
            return {
                "ok": res.returncode == 0,
                "stdout": res.stdout[:4000],
                "stderr": res.stderr[:4000],
                "elapsed_ms": round((time.perf_counter() - t0) * 1000, 1),
                "timeout": False,
            }
        except subprocess.TimeoutExpired:
            return {
                "ok": False,
                "stdout": "",
                "stderr": f"Timeout after {timeout_sec}s",
                "elapsed_ms": timeout_sec * 1000,
                "timeout": True,
            }


def ast_inspect(file_path: str) -> List[Dict]:
    """يستخرج هيكل الدوال والكلاسات وأرقام الأسطر لتقليل زحمة السياق."""
    src = Path(file_path).read_text(encoding="utf-8")
    tree = ast.parse(src)
    items = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            items.append({
                "type": type(node).__name__,
                "name": node.name,
                "line_start": node.lineno,
                "line_end": getattr(node, "end_lineno", node.lineno),
            })
    return items


def append_trace(trace_path: str, record: Dict) -> None:
    p = Path(trace_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
