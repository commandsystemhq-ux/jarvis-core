import ast, base64, json, pickle, re, subprocess, sys, tempfile, time, zlib
from pathlib import Path

def decode_tests(raw):
    if isinstance(raw, list): return raw
    if not raw: return []
    try: return json.loads(raw)
    except Exception: pass
    try:
        dec = pickle.loads(zlib.decompress(base64.b64decode(raw.encode("utf-8"))))
        return json.loads(dec) if isinstance(dec, str) else dec
    except Exception: return []

def extract_code(text: str) -> str:
    if "</think>" in text:
        text = text.split("</think>")[-1]
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if blocks:
        return blocks[-1].strip()
    m = re.search(r"```(?:python|py)?\s*\n(.*)$", text, flags=re.DOTALL | re.IGNORECASE)
    return m.group(1).strip() if m else ""

def lint_code(code: str):
    if not code.strip(): return False, "empty_code"
    if re.search(r"#\s*TODO\b", code, re.IGNORECASE): return False, "todo_found"
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"SyntaxError: {e.msg} (line {e.lineno})"
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler) and len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
            return False, "cheat_except_pass"
    return True, "ok"

def norm_out(s: str) -> str:
    return "\n".join(l.rstrip() for l in s.strip().splitlines())

def safe_extract_vars(bf_code: str):
    """يستخرج SMALL_INPUTS و STRESS_INPUT بأمان من غير ما يعلّق على input()."""
    if not bf_code.strip():
        return [], ""
    script = (
        "import json\n"
        f"src = {bf_code!r}\n"
        "ns = {'__name__': 'extract_only'}\n"
        "try:\n"
        "    exec(src, ns)\n"
        "except Exception:\n"
        "    pass\n"
        "sm = ns.get('SMALL_INPUTS', [])\n"
        "st = ns.get('STRESS_INPUT', '')\n"
        "if not isinstance(sm, list): sm = []\n"
        "if not isinstance(st, str): st = str(st) if st else ''\n"
        "print(json.dumps({'small': [str(x) for x in sm[:20]], 'stress': st}))\n"
    )
    try:
        res = subprocess.run([sys.executable, "-c", script], input="", capture_output=True, text=True, timeout=4)
        if res.returncode == 0 and res.stdout.strip():
            d = json.loads(res.stdout.strip().splitlines()[-1])
            return d.get("small", []), d.get("stress", "")
    except Exception:
        pass
    return [], ""

def run_tests(code: str, row: dict, tests: list, timeout_each: int = 4):
    ok_lint, msg_lint = lint_code(code)
    if not ok_lint: return False, -1, msg_lint
    if not tests: return True, 0, "no_tests"
    meta = row.get("metadata", "{}")
    if isinstance(meta, str):
        try: meta = json.loads(meta) if meta.strip() else {}
        except Exception: meta = {}
    fn_name = meta.get("func_name")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        if fn_name:
            header = (
                "import sys, json, math, heapq, bisect, itertools, functools, collections, re\n"
                "from typing import List, Optional, Dict, Set, Tuple, Any\n"
                "from collections import defaultdict, Counter, deque\n"
                "from math import gcd, lcm, inf, isqrt, comb, ceil, floor, sqrt\n"
                "sys.setrecursionlimit(200000)\n"
            )
            (tmp / "sol.py").write_text(header + "\n" + code + "\n", encoding="utf-8")
            (tmp / "run.py").write_text(
                "import json, sys, sol\n"
                "def norm(x):\n"
                "    if isinstance(x, (list, tuple)): return [norm(v) for v in x]\n"
                "    return x\n"
                f"fn = getattr(sol.Solution(), {fn_name!r}) if hasattr(sol, 'Solution') and hasattr(sol.Solution(), {fn_name!r}) else getattr(sol, {fn_name!r})\n"
                "tc = json.loads(sys.stdin.read())\n"
                "args = [json.loads(l) for l in tc['input'].splitlines() if l.strip() != '']\n"
                "got = fn(*args)\n"
                "exp = json.loads(tc['output'])\n"
                "assert norm(got) == norm(exp), f'got={got!r} expected={exp!r}'\n",
                encoding="utf-8",
            )
            for idx, tc in enumerate(tests):
                try:
                    res = subprocess.run([sys.executable, str(tmp / "run.py")], cwd=tmpdir, input=json.dumps(tc), capture_output=True, text=True, timeout=timeout_each)
                    if res.returncode != 0:
                        lines = [l for l in (res.stderr or res.stdout).strip().splitlines() if l.strip()]
                        err = '\n'.join(lines[-4:])[:350]
                        return False, idx, f"input={tc['input'][:120]} | {err}"
                except subprocess.TimeoutExpired:
                    return False, idx, f"timeout>{timeout_each}s on input={tc['input'][:80]}"
            return True, len(tests), f"PASS {len(tests)}/{len(tests)}"
        else:
            sol_file = tmp / "sol.py"
            sol_file.write_text(code, encoding="utf-8")
            for idx, tc in enumerate(tests):
                try:
                    res = subprocess.run([sys.executable, str(sol_file)], cwd=tmpdir, input=tc["input"], capture_output=True, text=True, timeout=timeout_each)
                    if res.returncode != 0:
                        err = (res.stderr or "")[-400:].strip()
                        return False, idx, f"input={tc['input'][:120]} | {err}"
                    got, exp = norm_out(res.stdout), norm_out(tc["output"])
                    if got != exp:
                        return False, idx, f"input={tc['input'][:120]} | got={got[:100]} | expected={exp[:100]}"
                except subprocess.TimeoutExpired:
                    return False, idx, f"timeout>{timeout_each}s on input={tc['input'][:80]}"
            return True, len(tests), f"PASS {len(tests)}/{len(tests)}"

def run_code_get_output(code: str, row: dict, inp_str: str, timeout_each: float = 3.0):
    meta = row.get("metadata", "{}")
    if isinstance(meta, str):
        try: meta = json.loads(meta) if meta.strip() else {}
        except Exception: meta = {}
    fn_name = meta.get("func_name")
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        if fn_name:
            header = "import sys, json, math, heapq, bisect, itertools, collections\nfrom typing import *\nfrom collections import *\nfrom math import *\nsys.setrecursionlimit(200000)\n"
            (tmp / "sol.py").write_text(header + "\n" + code + "\n", encoding="utf-8")
            (tmp / "run.py").write_text(
                "import json, sys, sol\n"
                f"fn = getattr(sol.Solution(), {fn_name!r}) if hasattr(sol, 'Solution') and hasattr(sol.Solution(), {fn_name!r}) else getattr(sol, {fn_name!r})\n"
                "args = [json.loads(l) for l in sys.stdin.read().splitlines() if l.strip() != '']\n"
                "print(json.dumps(fn(*args)))\n",
                encoding="utf-8",
            )
            res = subprocess.run([sys.executable, str(tmp / "run.py")], cwd=tmpdir, input=inp_str, capture_output=True, text=True, timeout=timeout_each)
            return res.returncode == 0, res.stdout.strip(), res.stderr.strip()
        else:
            (tmp / "sol.py").write_text(code, encoding="utf-8")
            res = subprocess.run([sys.executable, str(tmp / "sol.py")], cwd=tmpdir, input=inp_str, capture_output=True, text=True, timeout=timeout_each)
            return res.returncode == 0, norm_out(res.stdout), res.stderr.strip()

def run_stress_timing(code: str, row: dict, stress_inp: str, max_secs: float = 2.0):
    if not stress_inp or not stress_inp.strip():
        return True, "no_stress_inp"
    ts = time.perf_counter()
    try:
        ok, _, err = run_code_get_output(code, row, stress_inp, timeout_each=max_secs)
        dt = time.perf_counter() - ts
        if not ok:
            return False, f"stress_error: {err[:140]}"
        return True, f"stress_ok ({dt:.2f}s)"
    except subprocess.TimeoutExpired:
        return False, f"TLE_STRESS (>{max_secs}s — solution is too slow / O(n^2)!)"
